import datetime
from decimal import Decimal
from types import SimpleNamespace

from django.template.loader import get_template
from django.test import SimpleTestCase
from django.urls import reverse

from societe.modules import MODULES, module_de_chemin

from . import calculs
from . import reglementation as reg
from .models import ChauffeurVTC, DocumentVTC, ReleveVTC

D = Decimal


class ReglementationTests(SimpleTestCase):
    def test_documents_france(self):
        codes = {c for c, _cible, _l, _o in reg.documents_pays("FR")}
        self.assertTrue({"CARTE_VTC", "REGISTRE", "SIGNALETIQUE", "PERMIS", "RC_PRO"} <= codes)

    def test_pays_inconnu_generique(self):
        codes = {c for c, *_ in reg.documents_pays("US")}
        self.assertIn("LICENCE_CHAUFFEUR", codes)
        self.assertIn("PERMIS", codes)

    def test_codes_uniques(self):
        for pays in ("FR", "BE", "DE", "NL", "GB", ""):
            codes = [c for c, *_ in reg.documents_pays(pays)]
            self.assertEqual(len(codes), len(set(codes)), pays)

    def test_pays_remplace_le_commun(self):
        libelles = dict((c, l) for c, _ci, l, _o in reg.documents_pays("FR"))
        self.assertIn("préfectorale", str(libelles["APTITUDE_MEDICALE"]))

    def test_choix_avec_autre(self):
        self.assertEqual(reg.choix_types("BE", reg.CHAUFFEUR)[-1][0], reg.AUTRE)


class ReleveTests(SimpleTestCase):
    def _releve(self, remuneration, taux=None, redevance=None):
        c = ChauffeurVTC(nom="Test", remuneration=remuneration, taux_redevance=taux)
        r = ReleveVTC(chauffeur=c, date_debut=datetime.date(2026, 12, 1), montant_brut=D("1000"),
                      commission=D("250"), pourboires=D("20"), redevance=redevance)
        r.calculer()
        return r

    def test_salarie(self):
        r = self._releve(ChauffeurVTC.Remuneration.SALARIE)
        self.assertEqual(r.net, D("770.00"))
        self.assertEqual(r.revenu_societe, D("770.00"))
        self.assertIsNone(r.redevance)

    def test_redevance_pourcentage(self):
        r = self._releve(ChauffeurVTC.Remuneration.REDEVANCE_POURCENT, taux=D("25"))
        self.assertEqual(r.redevance, D("192.50"))
        self.assertEqual(r.revenu_societe, D("192.50"))

    def test_redevance_saisie_prioritaire(self):
        r = self._releve(ChauffeurVTC.Remuneration.REDEVANCE_POURCENT, taux=D("25"), redevance=D("150"))
        self.assertEqual(r.revenu_societe, D("150.00"))

    def test_redevance_fixe_sans_montant(self):
        r = self._releve(ChauffeurVTC.Remuneration.REDEVANCE_FIXE)
        self.assertEqual(r.revenu_societe, D("0.00"))


class CalculsTests(SimpleTestCase):
    def test_totaux(self):
        rs = [SimpleNamespace(nb_courses=10, km=100, montant_brut=D("200"), commission=D("50"), pourboires=D("0"),
                              net=D("150"), redevance=None, revenu_societe=D("150")),
              SimpleNamespace(nb_courses=5, km=None, montant_brut=D("100"), commission=D("25"), pourboires=D("5"),
                              net=D("80"), redevance=D("20"), revenu_societe=D("20"))]
        t = calculs.totaux(rs)
        self.assertEqual(t["nb_courses"], 15)
        self.assertEqual(t["net"], D("230.00"))
        self.assertEqual(t["commission_pct"], D("25.00"))
        self.assertEqual(t["revenu_societe"], D("170.00"))

    def test_etat_documents(self):
        today = datetime.date(2026, 12, 13)
        d = DocumentVTC(date_expiration=datetime.date(2026, 12, 1))
        self.assertEqual(d.etat(today), "expire")
        d.date_expiration = datetime.date(2027, 1, 20)
        self.assertEqual(d.etat(today), "bientot")
        d.date_expiration = datetime.date(2027, 6, 1)
        self.assertEqual(d.etat(today), "valide")
        d.date_expiration = None
        self.assertEqual(d.etat(today), "sans_date")

    def test_documents_manquants(self):
        c = SimpleNamespace(pk=1)
        docs = [SimpleNamespace(cible=reg.CHAUFFEUR, chauffeur_id=1, vehicule_id=None, type_document="CARTE_VTC")]
        manque = calculs.documents_manquants("FR", reg.CHAUFFEUR, [c], docs)
        self.assertEqual(len(manque), 1)
        libelles = [str(x) for x in manque[0][1]]
        self.assertNotIn(str(reg.libelle_type("FR", "CARTE_VTC")), libelles)
        self.assertIn(str(reg.libelle_type("FR", "PERMIS")), libelles)


class ModuleTests(SimpleTestCase):
    def test_module_declare(self):
        self.assertIn("vtc", MODULES)
        self.assertEqual(module_de_chemin("vtc/chauffeurs/"), "vtc")

    def test_urls(self):
        for nom in ("accueil", "chauffeurs", "vehicules", "documents", "plateformes", "releves", "rapport",
                    "mon_espace", "exploitant"):
            self.assertTrue(reverse(f"vtc:{nom}"))

    def test_gabarits(self):
        for nom in ("accueil", "form", "exploitant", "chauffeurs", "chauffeur_detail", "mon_espace", "vehicules",
                    "vehicule_detail", "documents", "document_form", "plateformes", "releves", "releve_form",
                    "rapport", "_postes_couts"):
            get_template(f"vtc/{nom}.html")


class SynchroTests(SimpleTestCase):
    def test_signal_ignore_autres_types(self):
        from .synchro import vehicule_enregistre
        # aucun accès base pour un véhicule qui n'est pas « VTC / taxi »
        vehicule_enregistre(None, SimpleNamespace(type_utilisation="client", pk=1, societe_id=1))

    def test_signal_connecte(self):
        from django.db.models.signals import post_save
        from voiture.voiture_exemplaire.models import VoitureExemplaire
        self.assertTrue(any("vtc_vehicule_enregistre" in str(k[0]) for k in post_save.receivers)
                        or post_save.has_listeners(VoitureExemplaire))


class PostesTests(SimpleTestCase):
    def test_postes(self):
        self.assertEqual(calculs.poste_maintenance("pneus"), "pneus")
        self.assertEqual(calculs.poste_maintenance("CREVAISON"), "pneus")
        self.assertEqual(calculs.poste_maintenance("entretien"), "entretien")
        self.assertEqual(calculs.poste_maintenance("CARROSSERIE_EXTERNE"), "carrosserie")
        self.assertEqual(calculs.poste_maintenance("freins"), "mecanique")
        self.assertEqual(calculs.poste_maintenance(""), "mecanique")

    def test_immat(self):
        self.assertEqual(calculs._normaliser_immat("1-abc-234 "), "1ABC234")

    def test_rentabilite_postes(self):
        from unittest import mock
        couts = {"achat": D("20000"), "financement": False, "carburant_estime": D("0"), "carburant": D("3000"),
                 "electricite": D("0"), "adblue": D("0"), "entretien": D("500"), "pneus": D("400"),
                 "mecanique": D("600"), "carrosserie": D("0"), "annuels": D("1500"), "total_exploitation": D("6000"),
                 "energie": D("3000"), "amortissement": {"cumul": D("8000")}, "valeur_revente": D("9000"),
                 "revente_auto": True, "cout_net": D("17000"), "km": 60000}
        rel = [SimpleNamespace(nb_courses=100, km=None, montant_brut=D("0"), commission=D("0"), pourboires=D("0"),
                               net=D("0"), redevance=None, revenu_societe=D("30000"))]
        with mock.patch.object(calculs, "couts_vehicule", return_value=couts):
            l = calculs.rentabilite_vehicule(SimpleNamespace(voiture_exemplaire=None), rel)
        self.assertEqual(l["resultat_utilisation"], D("24000.00"))
        self.assertEqual(l["resultat_amorti"], D("16000.00"))
        self.assertEqual(l["resultat"], D("13000.00"))
        self.assertEqual(l["cout_km"], D("0.10"))


class AchatImmobilisationTests(SimpleTestCase):
    def _r(self):
        zero = {"ht": D("0")}
        return {"energie": {"carburant": {"ht": D("85.13")}, "electricite": zero, "adblue": zero},
                "maintenances": {"lignes": []}, "couts_annuels": {"total": D("0")},
                "acquisition": {"total": D("0")}, "financement": None, "valeur_revente": D("0"),
                "revente_auto": None, "vente": None, "frais_vente": D("0"), "cout_net": D("85.13"), "km": 650}

    def _immo(self):
        return SimpleNamespace(valeur_comptable_brute=D("35000"), valeur_acquisition=D("35000"),
                               valeur_residuelle=D("17000"), date_acquisition=datetime.date(2026, 12, 1))

    def _ex(self):
        return SimpleNamespace(voiture_modele=None, voiture_moteur=None, date_mise_en_circulation=None,
                               date_achat=None, kilometres_chassis=None, kilometrage_achat=None)

    def test_achat_et_residuelle(self):
        from unittest import mock
        amort = {"immobilisation": self._immo(), "cumul": D("300")}
        with mock.patch("voiture.voiture_exemplaire.rentabilite.rentabilite", return_value=self._r()), \
                mock.patch.object(calculs, "amortissement_vehicule", return_value=amort), \
                mock.patch("core.decote.estimer", return_value=None):
            c = calculs.couts_vehicule(self._ex())
        self.assertEqual(c["achat"], D("35000.00"))
        self.assertEqual(c["source_achat"], "immobilisation")
        self.assertEqual(c["valeur_revente"], D("17000.00"))
        self.assertEqual(c["source_revente"], "residuelle")
        self.assertEqual(c["cout_net"], D("18085.13"))

    def test_residuelle_avant_estimation(self):
        from unittest import mock
        amort = {"immobilisation": self._immo(), "cumul": D("300")}
        r = self._r()
        r["valeur_revente"], r["revente_auto"] = D("35000"), {"valeur": D("35000")}
        with mock.patch("voiture.voiture_exemplaire.rentabilite.rentabilite", return_value=r), \
                mock.patch.object(calculs, "amortissement_vehicule", return_value=amort):
            c = calculs.couts_vehicule(self._ex())
        self.assertEqual(c["valeur_revente"], D("17000.00"))
        self.assertEqual(c["source_revente"], "residuelle")

    def test_estimation_sans_residuelle(self):
        from unittest import mock
        immo = self._immo()
        immo.valeur_residuelle = D("0")
        amort = {"immobilisation": immo, "cumul": D("300")}
        with mock.patch("voiture.voiture_exemplaire.rentabilite.rentabilite", return_value=self._r()), \
                mock.patch.object(calculs, "amortissement_vehicule", return_value=amort), \
                mock.patch("core.decote.estimer", return_value={"valeur": D("31000")}):
            c = calculs.couts_vehicule(self._ex())
        self.assertEqual(c["source_revente"], "estimation")
        self.assertEqual(c["valeur_revente"], D("31000.00"))
