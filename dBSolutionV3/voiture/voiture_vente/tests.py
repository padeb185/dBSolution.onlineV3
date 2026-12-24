from datetime import date
from decimal import Decimal as D
from types import SimpleNamespace

from django.test import SimpleTestCase

from . import calculs


class CalculPrixTests(SimpleTestCase):
    def test_regime_normal_htva(self):
        p = calculs.calculer_prix("NORMAL", D("10000"), False, D("21"))
        self.assertEqual((p["htva"], p["tva"], p["tvac"]), (D("10000.00"), D("2100.00"), D("12100.00")))

    def test_regime_normal_tvac(self):
        p = calculs.calculer_prix("NORMAL", D("12100"), True, D("21"))
        self.assertEqual((p["htva"], p["tva"], p["tvac"]), (D("10000.00"), D("2100.00"), D("12100.00")))

    def test_regime_normal_base_limitee_50(self):
        # Tolérance belge : base imposable limitée au pourcentage de déduction (50 %)
        p = calculs.calculer_prix("NORMAL", D("10000"), False, D("21"), D("50"))
        self.assertEqual((p["base_tva"], p["tva"], p["tvac"]), (D("5000.00"), D("1050.00"), D("11050.00")))

    def test_regime_marge(self):
        p = calculs.calculer_prix("MARGE", D("15000"), False, D("21"), prix_achat_marge=D("12000"))
        self.assertEqual(p["marge"], D("3000.00"))
        self.assertEqual(p["tva"], D("520.66"))          # 3000 × 21 / 121
        self.assertEqual(p["htva"], D("14479.34"))
        self.assertEqual(p["tvac"], D("15000.00"))

    def test_regime_marge_negative(self):
        p = calculs.calculer_prix("MARGE", D("9000"), False, D("21"), prix_achat_marge=D("12000"))
        self.assertEqual((p["tva"], p["htva"], p["base_tva"]), (D("0.00"), D("9000.00"), D("0.00")))

    def test_exoneres(self):
        for regime in ("INTRACOM", "EXPORT", "EXONERE"):
            p = calculs.calculer_prix(regime, D("8000"), True, D("21"))
            self.assertEqual((p["htva"], p["tva"], p["tvac"]), (D("8000.00"), D("0.00"), D("8000.00")))


class MentionsTests(SimpleTestCase):
    def test_mentions_par_pays(self):
        self.assertIn("39bis", str(calculs.mention_legale("INTRACOM", "BE")))
        self.assertIn("25a", str(calculs.mention_legale("MARGE", "DE")))
        self.assertIn("2006/112", str(calculs.mention_legale("EXPORT", "IT")))
        self.assertEqual(calculs.mention_legale("NORMAL", "BE"), "")


class OutilsTests(SimpleTestCase):
    def test_mois_entre(self):
        self.assertEqual(calculs.mois_entre(date(2024, 3, 15), date(2026, 3, 14)), 23)
        self.assertEqual(calculs.mois_entre(date(2024, 3, 15), date(2026, 3, 15)), 24)

    def test_revision_tva(self):
        immo = SimpleNamespace(tva_recuperable=D("4200"), tva_deductible=D("100"), date_acquisition=date(2024, 5, 1))
        vente = SimpleNamespace(regime_tva="EXONERE", immobilisation=immo, exemplaire=None, exemplaire_id=None,
                                date_vente=date(2026, 6, 1))
        r = calculs.revision_tva(vente, "BE")
        # Période 2024–2028 : vente en 2026 → 2027 et 2028 restent (2/5)
        self.assertEqual((r["annees_restantes"], r["montant"]), (2, D("1680.00")))
        vente.regime_tva = "NORMAL"
        self.assertIsNone(calculs.revision_tva(vente, "BE"))


class StatistiquesTests(SimpleTestCase):
    """Statistiques des ventes émises : totaux, périodes, regroupements et bilan."""

    def _vente(self, jour, htva, marque, payee=True, regime="NORMAL", acheteur="PARTICULIER"):
        return SimpleNamespace(
            date_vente=jour, numero=f"VH-{jour:%m%d}", prix_htva=D(htva), montant_tva=D(htva) * D("0.21"),
            prix_tvac=D(htva) * D("1.21"), frais_vente_htva=D("100"), date_paiement=jour if payee else None,
            exemplaire=SimpleNamespace(voiture_marque=marque), regime_tva=regime, type_acheteur=acheteur,
            get_regime_tva_display=lambda: regime, get_type_acheteur_display=lambda: acheteur)

    def test_totaux_et_regroupements(self):
        from .stats import statistiques
        ventes = [self._vente(date(2026, 3, 5), "10000", "Audi"),
                  self._vente(date(2026, 3, 20), "20000", "BMW", payee=False),
                  self._vente(date(2025, 6, 1), "5000", "Audi")]
        bilan = lambda v: {"plus_value": D("500.00"), "ecart_estimation": D("-100.00"), "resultat": D("1000.00"),
                           "mois": 24, "km": 30000}
        s = statistiques(ventes, annee=2026, bilan=bilan)
        t = s["totaux"]
        self.assertEqual((t["nb"], t["htva"], t["frais"]), (2, D("30000.00"), D("200.00")))
        self.assertEqual((t["a_encaisser_nb"], t["a_encaisser"]), (1, D("24200.00")))
        self.assertEqual((t["plus_value"], t["resultat"], t["duree_moyenne"]), (D("1000.00"), D("2000.00"), 24.0))
        self.assertEqual(len(s["periodes"]), 12)                       # année choisie : 12 mois
        self.assertEqual(s["periodes"][2]["nb"], 2)                    # mars
        self.assertEqual([g["libelle"] for g in s["par_marque"]], ["BMW", "Audi"])
        toutes = statistiques(ventes, avec_bilan=False)
        self.assertEqual([p["libelle"] for p in toutes["periodes"]], ["2025", "2026"])
        self.assertEqual(toutes["totaux"]["prix_moyen"], D("11666.67"))


class FichesClientsTests(SimpleTestCase):
    """Formulaire de vente : fiche du client choisi (coordonnées reportées, données affichées)."""

    def test_fiches(self):
        from .forms import VenteVehiculeForm

        class QS(list):
            def select_related(self, *a):
                return self

        adr = SimpleNamespace(rue="Rue Neuve", numero="12", boite="", code_postal="1000", ville="Bruxelles",
                              pays="Belgique", code_pays="BE")
        part = SimpleNamespace(pk=1, prenom="Jean", nom="Dupont", adresse=adr, adresse_id=1, email="j@d.be",
                               numero_telephone="+32470000000", date_naissance=date(1980, 5, 4),
                               numero_carte_id="592-1234567-89", numero_registre_national="80.05.04-123.45",
                               numero_permis="", numero_compte="BE68 5390 0754 7034", numero_carte_bancaire="4111111111111111")
        pro = SimpleNamespace(pk=2, nom_societe_cliente="Garage SA", adresse=None, adresse_id=None, email="",
                              numero_telephone="", numero_tva="BE0123456789", numero_entreprise="0123.456.789",
                              peppol_id="", directeur_nom_prenom="", numero_compte="")
        form = VenteVehiculeForm.__new__(VenteVehiculeForm)
        form.fields = {"client_particulier": SimpleNamespace(queryset=QS([part])),
                       "societe_cliente": SimpleNamespace(queryset=QS([pro]))}
        f = form.fiches_clients()
        p = f["PARTICULIER"]["1"]
        self.assertEqual(p["champs"]["acheteur_nom"], "Jean Dupont")
        self.assertEqual((p["champs"]["acheteur_adresse"], p["champs"]["acheteur_pays"]),
                         ("Rue Neuve 12\n1000 Bruxelles\nBelgique", "BE"))
        libelles = dict(p["details"])
        self.assertEqual(libelles["Carte d'identité"], "592-1234567-89")
        self.assertEqual(libelles["IBAN"], "BE68 5390 0754 7034")
        self.assertNotIn("4111111111111111", str(f))                 # carte bancaire jamais transmise
        self.assertNotIn("Permis de conduire", libelles)               # champs vides non affichés
        self.assertEqual(f["PROFESSIONNEL"]["2"]["champs"]["acheteur_tva"], "BE0123456789")


class GarantieTests(SimpleTestCase):
    """Garantie commerciale en mois ou en années."""

    def test_libelle_et_conversion(self):
        from unittest import mock
        from django.utils import translation
        from .models import UniteGarantie, VenteVehicule
        with translation.override("fr"):
            v = VenteVehicule(garantie_duree=2, garantie_unite=UniteGarantie.ANS)
            self.assertEqual(v.garantie_libelle, "2 ans")
            v.garantie_duree = 1
            self.assertEqual(v.garantie_libelle, "1 an")
            v.garantie_duree, v.garantie_unite = 18, UniteGarantie.MOIS
            self.assertEqual(v.garantie_libelle, "18 mois")
            v.garantie_duree = None
            self.assertEqual(v.garantie_libelle, "")
        v = VenteVehicule(garantie_duree=2, garantie_unite=UniteGarantie.ANS)
        with mock.patch("django.db.models.Model.save"), mock.patch.object(VenteVehicule, "recalculer"):
            v.save()
        self.assertEqual(v.garantie_mois, 24)


class ConditionsGeneralesVenteTests(SimpleTestCase):
    """Modèles standard de conditions générales de vente de véhicules."""

    def test_professionnel_par_pays(self):
        from .cgv import texte_professionnel
        be, fr, gb = texte_professionnel("BE"), texte_professionnel("FR"), texte_professionnel("GB")
        self.assertIn("1649bis", be)
        self.assertIn("15 %", be)
        self.assertIn("L217-3", fr)
        self.assertNotIn("1649bis", gb)
        self.assertTrue(be.startswith("1. "))

    def test_particulier(self):
        from .cgv import texte_particulier
        self.assertIn("Car-Pass", texte_particulier("be"))
        self.assertIn("situation", texte_particulier("FR"))

    def test_blocs(self):
        from .cgv import blocs, texte_particulier
        b = blocs(texte_particulier("BE"))
        self.assertEqual(len(b), 8)
        self.assertTrue(b[0]["titre"].startswith("1. "))
        self.assertEqual(blocs(""), [])


class ReglesVenteTests(SimpleTestCase):
    """Règles de vente d'un véhicule d'occasion par pays et par Région belge (regles.py)."""

    def _vente(self, **kw):
        base = dict(type_acheteur="PARTICULIER", date_vente=date(2026, 12, 24), acheteur_pays="BE",
                    acheteur_adresse="Rue Haute 1\n1000 Bruxelles", doc_car_pass=False, doc_controle_technique=False,
                    exemplaire=SimpleNamespace(date_mise_en_circulation=date(2018, 5, 1)))
        base.update(kw)
        return SimpleNamespace(**base)

    def test_region_par_code_postal(self):
        from . import regles
        self.assertEqual(regles.region_belge("1050"), regles.BRUXELLES)
        self.assertEqual(regles.region_belge(1300), regles.WALLONIE)
        self.assertEqual(regles.region_belge("9000"), regles.FLANDRE)
        self.assertEqual(regles.region_belge("4000"), regles.WALLONIE)
        self.assertIsNone(regles.region_belge("abc"))
        self.assertEqual(regles.region_acheteur(self._vente(acheteur_adresse="Korenmarkt 12\n9000 Gent")), regles.FLANDRE)
        self.assertIsNone(regles.region_acheteur(self._vente(acheteur_pays="FR", acheteur_adresse="75001 Paris")))

    def test_belgique_avant_2027(self):
        from . import regles
        niveaux = [n for n, _m in regles.alertes_regles(self._vente(), "BE")]
        self.assertEqual(niveaux, ["attention", "attention"])           # Car-Pass + contrôle occasion
        self.assertEqual(regles.alertes_regles(self._vente(doc_car_pass=True, doc_controle_technique=True), "BE"), [])

    def test_belgique_2027_selon_la_region_de_l_acheteur(self):
        from . import regles
        flandre = self._vente(date_vente=date(2027, 1, 15), doc_car_pass=True, acheteur_adresse="Korenmarkt 12\n9000 Gent")
        self.assertEqual([n for n, _m in regles.alertes_regles(flandre, "BE")], ["info"])
        wallonie = self._vente(date_vente=date(2027, 1, 15), doc_car_pass=True, acheteur_adresse="Rue Neuve 3\n5000 Namur")
        self.assertEqual([n for n, _m in regles.alertes_regles(wallonie, "BE")], ["attention"])
        bruxelles = self._vente(date_vente=date(2027, 1, 15), doc_car_pass=True)
        self.assertEqual([n for n, _m in regles.alertes_regles(bruxelles, "BE")], ["attention"])

    def test_professionnel_et_autres_pays(self):
        from . import regles
        pro = self._vente(type_acheteur="PROFESSIONNEL")
        self.assertEqual([n for n, _m in regles.alertes_regles(pro, "BE")], ["info"])
        fr = self._vente(acheteur_pays="FR")
        self.assertEqual([n for n, _m in regles.alertes_regles(fr, "FR")], ["attention", "info"])
        recent = self._vente(acheteur_pays="FR", exemplaire=SimpleNamespace(date_mise_en_circulation=date(2025, 1, 1)))
        self.assertEqual([n for n, _m in regles.alertes_regles(recent, "FR")], ["info"])
        self.assertEqual(regles.alertes_regles(self._vente(acheteur_pays="ES"), "ES"), [])

    def test_fiches(self):
        from . import regles
        fiche = regles.regles_vente("BE", self._vente())
        self.assertEqual(str(fiche["region"]), "Région de Bruxelles-Capitale")
        self.assertEqual(sum(1 for r in fiche["regles"] if r["concerne"]), 1)
        self.assertTrue(all(r["sources"] for r in fiche["regles"]))
        self.assertIsNone(regles.regles_vente("SE"))
        self.assertEqual([p["pays"] for p in regles.autres_pays("BE")],
                         ["FR", "DE", "NL", "LU", "ES", "IT", "GB", "CH", "AT", "PT", "US", "CA"])

    def test_pays_d_immatriculation_prioritaire(self):
        from . import regles
        # Société belge, véhicule immatriculé en France : règles et alertes françaises
        vente = self._vente(acheteur_pays="FR", exemplaire=SimpleNamespace(pays="FR", date_mise_en_circulation=date(2018, 5, 1)))
        self.assertEqual(regles.pays_immatriculation(vente), "FR")
        self.assertEqual(regles.regles_vente("BE", vente)["pays"], "FR")
        self.assertTrue(regles.regles_vente("BE", vente)["par_immatriculation"])
        self.assertEqual([n for n, _m in regles.alertes_regles(vente, "BE")], ["attention", "info"])
        self.assertNotIn("FR", [p["pays"] for p in regles.autres_pays("BE", vente)])
        # Pays d'immatriculation inconnu : pays de la société
        self.assertEqual(regles.regles_vente("BE", self._vente())["pays"], "BE")
        self.assertFalse(regles.regles_vente("BE", self._vente())["par_immatriculation"])
        # États-Unis et Canada : règles de l'État / de la province d'immatriculation
        us = self._vente(acheteur_pays="US", exemplaire=SimpleNamespace(pays="US", etat_us="CA", region_plaque="",
                                                                        date_mise_en_circulation=None))
        fiche = regles.regles_vente("BE", us)
        self.assertEqual((fiche["pays"], fiche["subdivision"], len(fiche["regles"])), ("US", "California", 2))
        qc = self._vente(exemplaire=SimpleNamespace(pays="CA", etat_us="", region_plaque="QC", date_mise_en_circulation=None))
        self.assertEqual(regles.regles_vente("BE", qc)["subdivision"], "Québec")
        inconnu = self._vente(exemplaire=SimpleNamespace(pays="US", etat_us="IL", region_plaque="", date_mise_en_circulation=None))
        fiche = regles.regles_vente("BE", inconnu)
        self.assertEqual((fiche["subdivision_manquante"], fiche["regles"]), ("IL", []))
        vide = self._vente(exemplaire=SimpleNamespace(pays="US", etat_us="", region_plaque="", date_mise_en_circulation=None))
        self.assertIs(regles.regles_vente("BE", vide)["subdivision_manquante"], True)
        tous = [p for p in regles.autres_pays("BE") if p["pays"] == "US"][0]
        self.assertEqual({r["region"] for r in tous["regles"]}, {"California", "Texas", "Florida", "New York", "Pennsylvania", "Ohio", "Georgia", "North Carolina",
                          "Michigan", "New Jersey", "Virginia", "Washington", "Arizona",
                          "Massachusetts", "Tennessee", "Indiana", "Missouri", "Maryland", "Wisconsin",
                          "Colorado", "Minnesota", "South Carolina", "Alabama", "Louisiana", "Kentucky",
                          "Oregon", "Oklahoma", "Connecticut", "Utah", "Iowa", "Nevada",
                          "Arkansas", "Mississippi", "Kansas", "New Mexico", "Nebraska", "Idaho",
                          "West Virginia", "Hawaii", "New Hampshire", "Maine", "Montana", "Rhode Island",
                          "Delaware", "South Dakota", "North Dakota", "Alaska", "Vermont", "Wyoming",
                          "District of Columbia"})
        canada = [p for p in regles.autres_pays("BE") if p["pays"] == "CA"][0]
        self.assertEqual(len({r["region"] for r in canada["regles"]}), 8)
        self.assertEqual(regles.alertes_regles(us, "BE"), [])
        for code in ("ES", "IT", "GB", "CH", "AT", "PT"):
            fiche = regles.regles_vente(code)
            self.assertTrue(fiche["regles"] and all(r["sources"] for r in fiche["regles"]), code)
