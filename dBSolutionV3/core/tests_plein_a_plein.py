from decimal import Decimal

from django.test import SimpleTestCase

from core.plein_a_plein import consommation, troncons


def r(km, q, complet=True, cout=0):
    return {"km": km, "quantite": q, "complet": complet, "cout": cout, "date": None}


class PleinAPleinTests(SimpleTestCase):
    def test_pleins_partiels_additionnes(self):
        # plein complet à 1000, partiel 20 L à 1300, complet 25 L à 1600 → 45 L / 600 km = 7,5
        conso, methode = consommation([r(1000, 40), r(1300, 20, False), r(1600, 25)])
        self.assertEqual(methode, "plein_a_plein")
        self.assertEqual(conso, Decimal("7.5"))

    def test_partiels_avant_le_premier_complet_ignores(self):
        tr, _m = troncons([r(500, 10, False), r(1000, 40), r(1500, 30)])
        self.assertEqual(len(tr), 1)
        self.assertEqual((tr[0]["km"], tr[0]["quantite"]), (Decimal("500"), Decimal("30")))

    def test_repli_sans_pleins_complets(self):
        conso, methode = consommation([r(1000, 40, False), r(1500, 30, False)])
        self.assertEqual(methode, "plein_par_plein")
        self.assertEqual(conso, Decimal("6"))
        self.assertEqual(consommation([r(1000, 40, False), r(1500, 30, False)], repli=False), (None, None))

    def test_identique_a_l_ancienne_methode_si_tout_est_complet(self):
        conso, _m = consommation([r(0, 50), r(800, 48), r(1600, 52)])
        self.assertEqual(conso, Decimal("100") * 100 / 1600)
