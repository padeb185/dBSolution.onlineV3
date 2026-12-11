from decimal import Decimal

from django.test import SimpleTestCase

from core.seuil_rentabilite import annualiser, seuil


class SeuilRentabiliteTests(SimpleTestCase):
    """Seuil de rentabilité VTC : revenus nets à réaliser par jour, semaine, mois et an."""

    def test_seuil(self):
        s = seuil(12000, Decimal("0.12"), 5, 46, 200, taux_commission=25, net_par_course=15, net_par_heure=22,
                  reel={"jour": 180, "annee": 10000})
        p = s["periodes"]
        self.assertEqual(p["annee"]["net"], Decimal("17520.00"))      # 12 000 + 0,12 × 200 × 230
        self.assertEqual(p["jour"]["net"], Decimal("76.17"))          # 17 520 / 230
        self.assertEqual(p["semaine"]["net"], Decimal("380.87"))
        self.assertEqual(p["mois"]["net"], Decimal("1460.00"))
        self.assertEqual(p["jour"]["brut"], Decimal("101.57"))        # net / (1 − 25 %)
        self.assertEqual(p["jour"]["courses"], Decimal("5.1"))
        self.assertTrue(p["jour"]["couvert"])
        self.assertFalse(p["annee"]["couvert"])
        self.assertIsNone(p["mois"]["reel"])

    def test_defauts_et_annualisation(self):
        s = seuil(0, 0)
        self.assertEqual(s["hypotheses"]["jours_an"], 230.0)
        self.assertEqual(s["periodes"]["annee"]["net"], Decimal("0.00"))
        self.assertEqual(annualiser(100, 73), Decimal(500))
        self.assertEqual(annualiser(100, 0), Decimal(0))
