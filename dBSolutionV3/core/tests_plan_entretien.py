from datetime import date
from decimal import Decimal

from django.test import SimpleTestCase

from core import plan_entretien as pe


class CoutEntretienTests(SimpleTestCase):
    """Coût estimé des entretiens : historique, moyennes modèle / marque, prix indicatif × gamme."""

    def test_gammes(self):
        self.assertEqual(pe.gamme_marque("Dacia")[0], "economique")
        self.assertEqual(pe.gamme_marque("Renault")[0], "generaliste")
        self.assertEqual(pe.gamme_marque("Mercedes-Benz")[0], "premium")
        self.assertEqual(pe.gamme_marque("Porsche")[0], "sport")
        self.assertEqual(pe.gamme_marque("Ferrari")[0], "exception")
        self.assertEqual(pe.gamme_marque("Marque inconnue"), ("moyenne", Decimal("1")))

    def test_prix_indicatif(self):
        self.assertEqual(pe.poste("petit_entretien", 15000, 12)["cout"], Decimal("350.00"))
        self.assertEqual(pe.poste("gros_entretien", 30000, 24)["cout"], Decimal("650.00"))
        self.assertEqual(pe.poste("petit_entretien", 15000, 12, marque="Renault")["cout"], Decimal("315.00"))
        self.assertEqual(pe.poste("petit_entretien", 15000, 12, marque="BMW")["cout"], Decimal("525.00"))

    def test_ordre_des_sources(self):
        refs = {"modele": (Decimal("520"), 3), "marque": (Decimal("480"), 12)}
        p = pe.poste("gros_entretien", 30000, 24, marque="Renault", references=refs)
        self.assertEqual((p["cout"], p["source_cout"]), (Decimal("520.00"), "modele"))
        p = pe.poste("gros_entretien", 30000, 24, marque="Renault",
                     references={"modele": (Decimal("520"), 1), "marque": (Decimal("480"), 12)})
        self.assertEqual(p["source_cout"], "marque")
        p = pe.poste("gros_entretien", 30000, 24, marque="Renault", references=refs,
                     historique=[{"date": date(2025, 1, 1), "km": 30000, "montant": Decimal("610")}])
        self.assertEqual((p["cout"], p["source_cout"]), (Decimal("610.00"), "historique"))
