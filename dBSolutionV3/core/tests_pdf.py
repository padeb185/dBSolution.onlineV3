from decimal import Decimal as D

from django.test import SimpleTestCase
from django.utils import translation

from core.pdf import _avec_classes, montant, nom_fichier
from voiture.voiture_vente.checklist import rubriques_numerotees


class PdfTests(SimpleTestCase):
    def test_montant(self):
        with translation.override("fr"):
            self.assertEqual(montant(D("0")), "")
            self.assertEqual(montant(None, "0"), "0,00")
            self.assertTrue(montant(D("-12.5")).endswith("12,50"))

    def test_nom_fichier(self):
        self.assertEqual(nom_fichier("Reçu", "", None, 'A/B "x"\n1'), "Reçu_A_B_x_1.pdf")

    def test_alignement(self):
        s = _avec_classes({"colonnes": [("Date", "g"), ("Solde", "d")], "lignes": [["01/01", "5"]]})
        self.assertEqual(s["lignes"], [[("", "01/01"), ("r", "5")]])
        self.assertEqual(s["totaux"], [])

    def test_check_list_belge_113_points(self):
        r = rubriques_numerotees()
        self.assertEqual([len(points) for _l, _t, points in r], [7, 14, 4, 14, 22, 10, 19, 14, 8, 1])
        self.assertEqual(r[-1][2][-1][0], 113)
