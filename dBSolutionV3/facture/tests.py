"""Maximum des paiements en espèces selon le pays du tenant."""
from datetime import date
from decimal import Decimal as D
from unittest import TestCase

from facture.paiements import (DATE_PLAFOND_UE, PAYS_UE, PLAFONDS_ESPECES, depasse_plafond, format_montant,
                               plafond_especes)

AVANT = date(2027, 1, 2)
APRES = DATE_PLAFOND_UE


class PlafondEspecesTests(TestCase):
    def refuse(self, pays, montant, jour=AVANT, **kw):
        return depasse_plafond(D(montant), plafond_especes(pays, jour, **kw))

    def test_belgique(self):
        self.assertFalse(self.refuse("BE", "3000"))
        self.assertTrue(self.refuse("BE", "3000.01"))
        self.assertFalse(self.refuse("BE", "20000", prive=True))

    def test_montant_atteint(self):
        # Espagne, Pays-Bas, Italie, Danemark : interdit dès le montant
        for pays, montant in (("ES", "1000"), ("NL", "3000"), ("IT", "5000"), ("DK", "15000"), ("PT", "3000")):
            self.assertTrue(self.refuse(pays, montant), pays)
            self.assertFalse(self.refuse(pays, D(montant) - D("0.01")), pays)

    def test_non_resident_et_entreprise(self):
        self.assertTrue(self.refuse("FR", "1500"))
        self.assertFalse(self.refuse("FR", "1500", non_resident=True))
        self.assertTrue(self.refuse("FR", "1500", non_resident=True, entreprise=True))
        self.assertIsNone(plafond_especes("PL", AVANT))
        self.assertTrue(self.refuse("PL", "15001", entreprise=True))
        self.assertTrue(self.refuse("RO", "6000", entreprise=True))
        self.assertFalse(self.refuse("RO", "6000"))

    def test_vehicule_malte(self):
        self.assertIsNone(plafond_especes("MT", AVANT))
        self.assertTrue(self.refuse("MT", "10000", vehicule=True))

    def test_plafond_europeen(self):
        self.assertIsNone(plafond_especes("DE", date(2027, 7, 9)))
        self.assertFalse(self.refuse("DE", "10000", APRES))
        self.assertTrue(self.refuse("DE", "10000.01", APRES))
        self.assertEqual(plafond_especes("BE", APRES)["montant"], D("3000"))
        self.assertEqual(plafond_especes("HR", APRES)["montant"], D("10000"))
        self.assertEqual(plafond_especes("CZ", APRES)["montant"], D("245040"))
        self.assertEqual(plafond_especes("IT", APRES, non_resident=True)["montant"], D("10000"))
        for pays in ("GB", "CH", "US"):
            self.assertIsNone(plafond_especes(pays, APRES))
        for pays in PAYS_UE:
            self.assertIsNotNone(plafond_especes(pays, APRES), pays)

    def test_devises(self):
        self.assertEqual(plafond_especes("DK", AVANT)["texte"], "15 000 kr.")
        self.assertEqual(format_montant("3000"), "3 000 €")
        self.assertEqual(format_montant("5112.92"), "5 112,92 €")

    def test_regles_completes(self):
        for pays, regle in PLAFONDS_ESPECES.items():
            self.assertTrue(regle.get("general") or regle.get("entreprise") or regle.get("vehicule") or regle.get("note"), pays)
