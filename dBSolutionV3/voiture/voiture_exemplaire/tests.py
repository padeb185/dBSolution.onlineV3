from django.test import TestCase

# Create your tests here.


from decimal import Decimal as _D

from django.test import SimpleTestCase as _SimpleTestCase


class RapportVoituresTests(_SimpleTestCase):
    """Rapport des voitures (Direction) : parts des camemberts."""

    def test_parts_ignore_les_valeurs_nulles(self):
        from .rapport import _parts
        self.assertEqual(_parts([("A", _D("10")), ("B", _D("0")), ("C", None)]), [{"label": "A", "valeur": 10.0}])

    def test_top_regroupe_au_dela_de_sept_vehicules(self):
        from .rapport import TOP_VEHICULES, _top
        items = [{"label": f"V{i}", "total": _D(i)} for i in range(1, 11)]
        parts = _top(items, "total", "label")
        self.assertEqual(len(parts), TOP_VEHICULES + 1)
        self.assertEqual(parts[0]["label"], "V10")
        self.assertEqual(parts[-1]["valeur"], 1.0 + 2.0 + 3.0)

    def test_url(self):
        from django.urls import reverse
        self.assertTrue(reverse("voiture_exemplaire:rapport_voitures").endswith("/rapport/"))


class RentabiliteVenteTests(_SimpleTestCase):
    """Après la vente : prix de vente réel, frais de vente et libellé de la facture dans les postes."""

    def _r(self, vente):
        from types import SimpleNamespace as N
        z = _D("0.00")
        e = lambda ht: {"ht": _D(ht)}
        return {
            "acquisition": {"prix_achat": _D("20000"), "taxe_mise_en_circulation": z, "frais_achat": z, "total": _D("20000")},
            "energie": {"carburant": e("1000"), "electricite": e("0"), "adblue": e("0")},
            "maintenances": {"total_internes": _D("500"), "total_externes": z, "total_carrosseries": z,
                             "total_pieces": _D("300"), "total_main_oeuvre": _D("200"), "total": _D("500")},
            "couts_annuels": {"annees": []}, "locations": {"htva": _D("3000"), "nb": 2}, "km": 10000,
            "valeur_revente": _D("15000") if vente else _D("12000"),
            "frais_vente": _D("400") if vente else z,
            "vente": ({"numero": "VH20260001", "date": __import__("datetime").date(2026, 11, 2), "prix_htva": _D("15000"),
                       "frais": _D("400"), "km": 12000, "objet": N(pk=1)} if vente else None),
        }

    def test_postes_apres_vente(self):
        from types import SimpleNamespace as N
        from .rapport import _postes_vehicule
        p = _postes_vehicule(N(), self._r(True))
        self.assertEqual(p["couts"]["cession"][1]["frais_vente"][1], _D("400"))
        libelle, montant = p["gains"]["revente"]
        self.assertIn("VH20260001", str(libelle))
        self.assertEqual(montant, _D("15000"))

    def test_postes_sans_vente(self):
        from types import SimpleNamespace as N
        from .rapport import _postes_vehicule
        p = _postes_vehicule(N(), self._r(False))
        self.assertEqual(p["couts"]["cession"][1]["frais_vente"][1], _D("0.00"))
        self.assertNotIn("VH", str(p["gains"]["revente"][0]))


class ChoixBoiteTests(_SimpleTestCase):
    """Création d'un véhicule : boîte manuelle ou automatique selon le référentiel du modèle."""

    def _boite(self, type_, rapports, nom):
        from ..voiture_boite.models import VoitureBoite
        return VoitureBoite(type_de_boite=type_, nombre_rapport=rapports, fabricant="Volkswagen", nom_du_type=nom)

    def test_libelles_et_groupes(self):
        from ..voiture_boite.choix import choix_boites, libelle_boite
        manuelle = self._boite("MANUELLE", 6, "MQ250")
        auto = self._boite("AUTOMATIQUE", 7, "DSG DQ200")
        self.assertEqual(libelle_boite(manuelle), "Manuelle 6 rapports – Volkswagen MQ250")
        groupes = choix_boites([manuelle, auto])
        self.assertEqual([g for g, _c in groupes], ["Boîte manuelle", "Boîte automatique"])

    def _form(self, boites, valeur=""):
        from unittest import mock
        from .forms import VoitureExemplaireForm
        with mock.patch("voiture.voiture_boite.choix.boites_compatibles", return_value=boites):
            form = VoitureExemplaireForm.__new__(VoitureExemplaireForm)
            form.fields = {"boite_vitesse": None}
            form.modele_impose = object()
            form.boite_choisie = None
            erreurs = []
            form.add_error = lambda champ, msg: erreurs.append(champ)
            form._valider_boite({"boite_vitesse": valeur})
        return form, erreurs

    def test_manuelle_et_automatique_choix_obligatoire(self):
        manuelle, auto = self._boite("MANUELLE", 6, "MQ250"), self._boite("AUTOMATIQUE", 7, "DSG")
        _f, erreurs = self._form([manuelle, auto])
        self.assertEqual(erreurs, ["boite_vitesse"])
        form, erreurs = self._form([manuelle, auto], str(auto.pk))
        self.assertEqual(erreurs, [])
        self.assertIs(form.boite_choisie, auto)

    def test_seulement_automatique_liee_d_office(self):
        auto = self._boite("AUTOMATIQUE", 8, "ZF 8HP")
        form, erreurs = self._form([auto])
        self.assertEqual(erreurs, [])
        self.assertIs(form.boite_choisie, auto)

    def test_boites_heritees_de_la_generation_puis_du_modele(self):
        """Variante sans boîte liée : boîtes des autres variantes de sa génération, sinon du modèle."""
        from types import SimpleNamespace
        from ..voiture_boite.choix import boites_par_variante
        manuelle, auto, dsg = (self._boite("MANUELLE", 6, "MQ250"), self._boite("AUTOMATIQUE", 8, "AQ8"),
                               self._boite("AUTOMATIQUE", 7, "DQ381"))

        def variante(nom, gen, boites):
            return SimpleNamespace(pk=nom, nom_modele="Golf", generation=gen, phase="",
                                   boites=SimpleNamespace(all=lambda: boites))
        v1, v2 = variante("v1", "VIII", [manuelle, auto]), variante("v2", "VIII", [])
        v3, v4 = variante("v3", "VII", [dsg]), variante("v4", "VI", [])
        r = boites_par_variante([v1, v2, v3, v4])
        self.assertEqual(r["v1"], [manuelle, auto])          # boîtes propres
        self.assertEqual(r["v2"], [manuelle, auto])          # héritées de la génération VIII
        self.assertEqual(r["v3"], [dsg])                     # une seule : liée d'office (pas de choix)
        self.assertEqual(r["v4"], [manuelle, dsg, auto])     # génération sans boîte : celles du modèle

    def test_boite_d_un_autre_modele_refusee(self):
        from ..voiture_boite.models import VoitureBoite
        _f, erreurs = self._form([self._boite("MANUELLE", 5, "02T")], str(VoitureBoite().pk))
        self.assertEqual(erreurs, ["boite_vitesse"])


class SaisiePlaqueTests(_SimpleTestCase):
    """Plaque tapée sans séparateurs → format officiel du pays ; plaque personnalisée (tous pays)."""

    def test_exemples_benelux_france(self):
        from .immatriculation import valider_immatriculation as v
        self.assertEqual(v("1EJH814", "Belgique"), "1-EJH-814")
        self.assertEqual(v("ht3251", "Luxembourg"), "HT 3251")
        self.assertEqual(v("AB232RG", "France"), "AB-232-RG")

    def test_autres_pays(self):
        from .immatriculation import valider_immatriculation as v
        cas = {
            ("ab12345", "Norvège"): "AB 12345", ("ca1234ab", "Bulgarie"): "CA 1234 AB",
            ("191D12345", "Irlande"): "191-D-12345", ("ABC12A", "Suède"): "ABC 12A",
            ("ab12345", "Danemark"): "AB 12 345", ("1AB2345", "Tchéquie"): "1AB 2345",
            ("ZG1234AB", "Croatie"): "ZG 1234-AB", ("B123ABC", "Roumanie"): "B 123 ABC",
            ("AB1234", "Royaume-Uni"): "AB 1234", ("AB12CDE", "Royaume-Uni"): "AB12 CDE",
            ("AA AA 123", "Hongrie"): "AA AA-123",
        }
        for (saisie, pays), attendu in cas.items():
            self.assertEqual(v(saisie, pays), attendu, pays)

    def test_plaque_personnalisee(self):
        from django.core.exceptions import ValidationError
        from .immatriculation import valider_immatriculation as v
        self.assertEqual(v("1pierre", "Belgique", perso=True), "1-PIERRE")
        self.assertEqual(v("p 1 erre", "Belgique", perso=True), "P-1-ERRE")
        self.assertEqual(v("PHILIPPE", "Belgique", perso=True), "PHILIPPE")
        for invalide in ("12345", "PHILIPPE1"):          # chiffres seuls ; plus de 8 caractères
            with self.assertRaises(ValidationError):
                v(invalide, "Belgique", perso=True)
        self.assertEqual(v("papa 1", "France", perso=True), "PAPA 1")
        with self.assertRaises(ValidationError):            # format inconnu sans la case « personnalisée »
            v("PAPA1", "France")

    def test_plaques_de_professionnels(self):
        from django.core.exceptions import ValidationError
        from .immatriculation import valider_immatriculation as v
        self.assertEqual(v("zabc123", "Belgique"), "Z-ABC-123")        # marchand
        self.assertEqual(v("Y ABC 123", "Belgique"), "Y-ABC-123")      # essai
        self.assertEqual(v("v-abc-123", "Belgique"), "V-ABC-123")      # professionnelle
        self.assertEqual(v("ZZA123", "Belgique"), "ZZA-123")           # essai, ancien format
        self.assertEqual(v("w123ab", "France"), "W-123-AB")
        self.assertEqual(v("WW 123 AB", "France"), "WW-123-AB")
        self.assertEqual(v("b 06123", "Allemagne"), "B 06123")
        self.assertEqual(v("B AB 1234", "Allemagne"), "B-AB 1234")
        with self.assertRaises(ValidationError):
            v("X-ABC-123", "Belgique")
        cas = {("ha1234", "Pays-Bas"): "HA-12-34", ("12345", "Royaume-Uni"): "12345",
               ("w123456", "Pologne"): "W 123456", ("bam123", "Slovaquie"): "BA-M 123",
               ("BAMA123", "Slovaquie"): "BA-MA123", ("123b456", "Bulgarie"): "123 B 456",
               ("a599", "Finlande"): "A-599", ("b123probe", "Roumanie"): "B 123 PROBE",
               ("BA123AB", "Slovaquie"): "BA-123AB", ("WA12345", "Pologne"): "WA 12345"}
        for (saisie, pays), attendu in cas.items():
            self.assertEqual(v(saisie, pays), attendu, pays)

    def test_allemagne(self):
        from django.core.exceptions import ValidationError
        from .immatriculation import valider_immatriculation as v
        cas = {"HHAB1234": "HH-AB 1234", "wüab12": "WÜ-AB 12", "GAPAB123H": "GAP-AB 123H", "MXY6": "M-XY 6",
               "ka123": "K-A 123", "M AB 1234": "M-AB 1234", "MA-B 1234E": "MA-B 1234E", "B06123": "B 06123",
               "k04123": "K 04123", "HH1234A": "HH 1234 A", "B 123 C": "B 123 C", "HH-1234": "HH-1234"}
        for saisie, attendu in cas.items():
            self.assertEqual(v(saisie, "Allemagne"), attendu, saisie)
            self.assertEqual(v(attendu, "Allemagne"), attendu, attendu)      # réenregistrement sans changement
        with self.assertRaises(ValidationError) as e:                        # M-AB ou MA-B : à l'utilisateur de couper
            v("MAB1234", "Allemagne")
        self.assertIn("M-AB 1234 ; MA-B 1234", str(e.exception))
        for invalide in ("QQQ12345", "HH", "1234", "HHABC123", "DEL242E"):
            with self.assertRaises(ValidationError):
                v(invalide, "Allemagne")

    def test_regles_transmises_au_navigateur(self):
        from .immatriculation import FORMATS, regles_par_pays
        r = regles_par_pays()
        self.assertEqual(set(r), set(FORMATS))
        self.assertEqual(r["Belgique"][0][2], "{0}-{1}-{2}")


class EntretienTemoinTests(_SimpleTestCase):
    """Voitures électriques : entretien au déclenchement du témoin (et non au kilométrage)."""

    def test_intervalle_valide_ne_propose_jamais_le_temoin(self):
        from .models import KilometresEntretien, intervalle_entretien_valide, intervalle_moteur
        from types import SimpleNamespace
        self.assertEqual(intervalle_entretien_valide(2000), 5000)
        self.assertEqual(intervalle_entretien_valide(31000), 30000)
        self.assertEqual(intervalle_moteur(SimpleNamespace(type_moteur="ELEC", carburant="ELEC",
                                                           intervalle_km_entretien=30000)), KilometresEntretien.TEMOIN)
        self.assertEqual(intervalle_moteur(SimpleNamespace(type_moteur="TURBO", carburant="ESS",
                                                           intervalle_km_entretien=14500)), 15000)

    def test_alerte_au_temoin(self):
        from datetime import date
        from unittest import mock
        from .models import KilometresEntretien, VoitureExemplaire
        ex = VoitureExemplaire(kilometres_entretien=KilometresEntretien.TEMOIN, kilometres_chassis=90000,
                               kilometres_moteur=90000)
        with mock.patch.object(VoitureExemplaire, "premier_entretien_fait", new=True), \
                mock.patch.object(VoitureExemplaire, "km_rodage_effectue", new=None):
            self.assertTrue(ex.entretien_au_temoin)
            self.assertIsNone(ex.alerte_entretien)            # 90 000 km mais témoin éteint : pas d'alerte
            self.assertIsNone(ex.prochain_entretien_km)
            ex.temoin_entretien_le = date(2026, 12, 1)
            self.assertEqual(ex.alerte_entretien["temoin"], date(2026, 12, 1))
            ex.kilometres_entretien = 15000                      # intervalle kilométrique : comportement inchangé
            self.assertIsNotNone(ex.alerte_entretien)


class PlaquesUsaTests(_SimpleTestCase):
    """Plaques US : plaque standard actuelle (légendes, couleurs, décor) et comté imprimé."""

    def test_californie(self):
        from .plaques_usa import style_plaque_usa
        st = style_plaque_usa("CA")
        self.assertEqual(st["bas"], "dmv.ca.gov")          # pas de devise : le site du DMV
        self.assertEqual(st["police"], "script")             # « California » rouge manuscrit
        self.assertEqual(st["couleur_nom"], "#C8102E")

    def test_comte_remplace_la_devise(self):
        from .plaques_usa import style_plaque_usa
        self.assertEqual(style_plaque_usa("GA", "Fulton County")["bas"], "FULTON COUNTY")
        self.assertEqual(style_plaque_usa("GA")["bas"], "Peach State")
        self.assertEqual(style_plaque_usa("CA", "Los Angeles County")["bas"], "dmv.ca.gov")  # pas de comté en Californie

    def test_designs_et_territoires(self):
        from .plaques_usa import DESIGNS, ETATS, comtes, style_plaque_usa
        self.assertTrue(set(DESIGNS) <= set(ETATS))
        for code in ("GU", "VI", "AS", "MP"):
            self.assertTrue(comtes(code), code)
        self.assertIn("linear-gradient", style_plaque_usa("AZ")["degrade_css"])
        self.assertEqual(style_plaque_usa("DC")["nom"], "Washington, DC")
        self.assertEqual(style_plaque_usa("ID")["haut"], "Scenic Idaho")

    def test_comte_et_slogan(self):
        """Comté imprimé : le slogan reste, sous le nom de l'État ; code dans un coin (Indiana, Kansas)."""
        from .plaques_usa import style_plaque_usa
        ga = style_plaque_usa("GA", "Fulton County")
        self.assertEqual((ga["bas"], ga["haut"]), ("FULTON COUNTY", "Peach State"))
        self.assertEqual(style_plaque_usa("IN", "Marion County")["coin"], "49")
        ks = style_plaque_usa("KS", "Johnson County")
        self.assertEqual((ks["coin"], ks["coin_position"], ks["bas"]), ("JO", "haut_gauche", "To The Stars"))
        self.assertEqual(style_plaque_usa("FL", "Miami-Dade County")["bas"], "Sunshine State")  # comté non standard

    def test_codes_comtes_dans_le_numero(self):
        from .plaques_usa import CODES_COMTES, comtes, comtes_du_numero, controle_numero_comte, nom_court
        for etat, codes in CODES_COMTES.items():
            noms = {nom_court(c) for c in comtes(etat)}
            self.assertTrue(set(codes) <= noms, etat)
        self.assertEqual(comtes_du_numero("MT", "10-1234A"), ["Carbon County"])
        self.assertEqual(comtes_du_numero("AL", "1A2345B"), ["Jefferson County"])
        self.assertEqual(comtes_du_numero("ID", "10B 123U"), ["Butte County"])
        self.assertEqual(comtes_du_numero("HI", "HKL 482"), ["Hawaii County"])
        self.assertEqual(comtes_du_numero("MS", "HP 472"), ["Hinds County"])
        self.assertEqual(comtes_du_numero("WY", "1/0A-123A"), ["Fremont County"])
        self.assertEqual(controle_numero_comte("MT", "Carbon County", "10-1234A"), "")
        self.assertTrue(controle_numero_comte("MT", "Carbon County", "1-1234A"))
        self.assertEqual(controle_numero_comte("NE", "Douglas County", "ABC 123"), "")
