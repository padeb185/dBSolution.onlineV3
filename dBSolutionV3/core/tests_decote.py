from datetime import date
from decimal import Decimal

from django.test import SimpleTestCase

from core.decote import coefficient_marque, correction_km, decote_base, estimer


class DecoteTests(SimpleTestCase):
    """Décote automatique (valeur de revente estimée)."""

    def test_coefficients(self):
        porsche, _ = coefficient_marque("Porsche")
        renault, _ = coefficient_marque("Renault")
        self.assertLess(porsche, 0.5)
        self.assertGreater(renault, 1)
        self.assertEqual(coefficient_marque("BMW M")[1], "BMW")
        self.assertEqual(coefficient_marque("Mercedes-Benz")[1], "MERCEDES")
        self.assertEqual(coefficient_marque("Ferrari"), (1.0, None))

    def test_courbe(self):
        self.assertAlmostEqual(decote_base(3, "diesel"), 0.361)
        self.assertAlmostEqual(decote_base(2.5, "essence"), (26.9 + 29.9) / 2 / 100)
        self.assertEqual(decote_base(0, "essence"), 0)
        self.assertAlmostEqual(decote_base(12, "essence"), 0.535)

    def test_correction_km(self):
        self.assertEqual(correction_km(45000, 3, "essence"), Decimal("0"))
        self.assertEqual(correction_km(55000, 3, "essence"), Decimal("-0.04"))
        self.assertEqual(correction_km(500000, 3, "essence"), Decimal("-0.30"))
        self.assertEqual(correction_km(75000, 3, "diesel"), Decimal("0"))

    def test_estimer(self):
        jour = date(2026, 12, 10)
        porsche = estimer(100000, "Porsche", "essence", date(2021, 12, 10), None, 75000, 0, aujourdhui=jour)
        renault = estimer(100000, "Renault", "essence", date(2021, 12, 10), None, 75000, 0, aujourdhui=jour)
        self.assertGreater(porsche["valeur"], renault["valeur"])
        self.assertIsNone(estimer(None, "Renault", "essence", date(2021, 1, 1)))
        self.assertIsNone(estimer(20000, "Renault", "essence"))
        # Achat d'occasion : la décote part du prix payé
        occasion = estimer(20000, "Renault", "essence", date(2019, 1, 1), jour, 90000, 90000, aujourdhui=jour)
        self.assertEqual(occasion["valeur"], Decimal("20000.00"))
