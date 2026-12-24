from decimal import Decimal

from django.test import SimpleTestCase

from investissements.commande_calcul import ecrire_options, lire_options, prix_total, total_options


class CommandeCalculTests(SimpleTestCase):
    def test_options_lues(self):
        options = lire_options("Toit ouvrant ; 1 250,50 €\nPeinture ; 890\nAttelage\n\nPack ; hiver ; 300")
        self.assertEqual([o["prix"] for o in options], ["1250.50", "890.00", "0.00", "300.00"])
        self.assertEqual(options[3]["libelle"], "Pack ; hiver")
        self.assertEqual(total_options(options), Decimal("2440.50"))

    def test_aller_retour(self):
        options = lire_options("Toit ouvrant ; 1250,5\nAttelage")
        self.assertEqual(lire_options(ecrire_options(options)), options)

    def test_prix_total(self):
        options = lire_options("Toit ; 1250\nJantes ; 900")
        self.assertEqual(prix_total(32000, options, 1500, 350), Decimal("33000.00"))
        self.assertEqual(prix_total(1000, [], 5000, 0), Decimal("0.00"))
