"""TVA belge de l'activité VTC : grilles, autoliquidation des commissions, franchise."""
from decimal import Decimal as D
from types import SimpleNamespace as N

from django.test import SimpleTestCase

from vtc.fiscalite import tva_belgique

UBER = N(autoliquidation=True)
LOCALE = N(autoliquidation=False)


def _rel(commission, plateforme, tva=None):
    return N(commission=D(commission), plateforme=plateforme, tva=tva)


class TVABelgique(SimpleTestCase):
    def setUp(self):
        self.rel = [_rel("250", UBER), _rel("100", LOCALE), _rel("0", None)]
        self.tot = {"montant_brut": D("10000")}

    def test_hors_belgique(self):
        self.assertIsNone(tva_belgique("FR", None, self.rel, self.tot, D("50")))

    def test_ordinaire(self):
        b = tva_belgique("BE", N(regime_tva="NORMAL"), self.rel, self.tot, D("50"))
        g = b["grilles"]
        self.assertEqual(g["01"], D("10000.00"))
        self.assertEqual(g["54"], D("600.00"))                 # 6 %
        self.assertEqual(g["88"], D("250.00"))                 # seule la commission autoliquidée
        self.assertEqual(g["55"], D("52.50"))                  # 21 %
        self.assertEqual(g["59"], D("102.50"))                 # énergie 50 + 52,50
        self.assertEqual(b["solde"], D("550.00"))              # 600 + 52,50 − 102,50
        self.assertEqual(b["non_deductible"], D("0"))
        self.assertTrue(b["franchise_possible"])

    def test_tva_des_releves_prioritaire(self):
        rel = [_rel("0", None, tva=D("580"))]
        b = tva_belgique("BE", None, rel, self.tot, D("0"))
        self.assertEqual(b["grilles"]["54"], D("580.00"))

    def test_franchise(self):
        b = tva_belgique("BE", N(regime_tva="FRANCHISE"), self.rel, self.tot, D("50"))
        self.assertEqual(b["grilles"]["54"], D("0"))
        self.assertEqual(b["grilles"]["59"], D("0"))
        self.assertEqual(b["solde"], D("52.50"))               # autoliquidation due, non déductible
        self.assertEqual(b["non_deductible"], D("102.50"))     # énergie + autoliquidation : charges
        self.assertFalse(b["depasse_franchise"])
        b = tva_belgique("BE", N(regime_tva="FRANCHISE"), self.rel, {"montant_brut": D("25000.01")}, D("0"))
        self.assertTrue(b["depasse_franchise"])
