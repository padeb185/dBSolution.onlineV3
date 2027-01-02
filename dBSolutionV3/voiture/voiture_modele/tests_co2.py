"""Taux de CO2 des variantes du référentiel (voiture_modele/data/co2.py)."""
from django.test import SimpleTestCase

from voiture.voiture_modele.data import co2


class Co2VarianteTests(SimpleTestCase):
    def test_electrique_zero(self):
        d = {"modele": "e-208", "variante": "e-208 136", "batterie": 50, "reservoir": 0, "annee_debut": 2019}
        self.assertEqual(co2.co2_variante("Peugeot", d), (0, "WLTP"))

    def test_electrique_ancienne_en_nedc(self):
        d = {"modele": "iOn", "variante": "iOn 67", "batterie": 16, "reservoir": 0, "annee_debut": 2010, "annee_fin": 2016}
        self.assertEqual(co2.co2_variante("Peugeot", d), (0, "NEDC"))

    def test_hybride_rechargeable_pas_deduit(self):
        d = {"modele": "308", "variante": "Hybrid 180", "batterie": 12, "reservoir": 40, "annee_debut": 2021}
        self.assertIsNone(co2.co2_variante("Peugeot", d))

    def test_avant_1987_ignore(self):
        d = {"modele": "106", "variante": "Electric", "batterie": 12, "reservoir": 0, "annee_debut": 1982, "annee_fin": 1986}
        self.assertIsNone(co2.co2_variante("Peugeot", d))

    def test_valeurs_sourcees_coherentes(self):
        for marque, lignes in list(co2.CO2.items()) + list(co2.CO2_VCA.items()):
            for ligne in lignes:
                self.assertEqual(len(ligne), 7, (marque, ligne))
                self.assertTrue(0 <= ligne[4] <= 700, (marque, ligne))
                self.assertIn(ligne[5], ("WLTP", "NEDC", "EPA"), (marque, ligne))
                self.assertIn(ligne[6], co2.SOURCES, (marque, ligne))

    def test_epa_et_rdw_coherents(self):
        for table, normes in ((co2.CO2_EPA, ("EPA",)), (co2.CO2_RDW, ("WLTP", "NEDC"))):
            for marque, lignes in table.items():
                cles = [ligne[:4] for ligne in lignes]
                self.assertEqual(len(cles), len(set(cles)), marque)
                for ligne in lignes:
                    self.assertEqual(len(ligne), 7, (marque, ligne))
                    self.assertTrue(20 <= ligne[4] <= 700, (marque, ligne))
                    self.assertIn(ligne[5], normes, (marque, ligne))

    def test_valeur_sourcee_prioritaire(self):
        ancien, ancien_index = dict(co2.CO2), co2._INDEX
        try:
            co2.CO2["Marque test"] = [("Modele", "G1", "", "1.0 100", 118, "WLTP", "x")]
            co2._INDEX = None
            d = {"modele": "Modele", "generation": "G1", "phase": "2", "variante": "1.0 100", "reservoir": 40}
            self.assertEqual(co2.co2_variante("Marque test", d), (118, "WLTP"))
            self.assertIsNone(co2.co2_variante("Marque test", {**d, "generation": "G2"}))
        finally:
            co2.CO2.clear(); co2.CO2.update(ancien); co2._INDEX = ancien_index


class PoidsVarianteTests(SimpleTestCase):
    def test_valeurs_sourcees_coherentes(self):
        from voiture.voiture_modele.data import poids
        for marque, lignes in poids.POIDS.items():
            for ligne in lignes:
                self.assertEqual(len(ligne), 6, (marque, ligne))
                self.assertTrue(200 <= ligne[4] <= 4500, (marque, ligne))
                self.assertIn(ligne[5], poids.SOURCES, (marque, ligne))

    def test_poids_d_une_variante(self):
        from voiture.voiture_modele.data import poids
        d = {"modele": "RAV4", "generation": "XA60", "phase": "1", "variante": "2.5 Hybrid 185"}
        self.assertEqual(poids.poids_variante("Toyota", d), 1709)
        self.assertIsNone(poids.poids_variante("Toyota", {**d, "variante": "2.5 Hybrid 999"}))
