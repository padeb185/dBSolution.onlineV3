from datetime import date
from decimal import Decimal

from django.test import SimpleTestCase

from core.plein_a_plein import bilan, bilan_periode, consommation, restant_avant, troncons


def r(km, q, complet=False, cout=0, jour=None, **k):
    return dict({"km": km, "quantite": q, "complet": complet, "cout": cout, "date": jour}, **k)


class DernierPleinNonCompteTests(SimpleTestCase):
    def test_dernier_plein_exclu_avant_dernier_inclus(self):
        # 40 L à 1000, 30 L à 1500, 50 L à 2000 → (40 + 30) L sur 1000 km = 7 ; les 50 L ne comptent pas
        conso, methode = consommation([r(1000, 40), r(1500, 30), r(2000, 50)])
        self.assertEqual(methode, "plein_suivant")
        self.assertEqual(conso, Decimal("7"))

    def test_cout_au_kilometre_sans_le_dernier_plein(self):
        tr, _m = troncons([r(1000, 40, cout=80), r(1500, 30, cout=60), r(2000, 50, cout=100)])
        b = bilan(tr)
        self.assertEqual((b["km"], b["cout"]), (Decimal("1000"), Decimal("140")))
        self.assertEqual(b["cout_km"], Decimal("0.14"))

    def test_un_seul_plein_pas_de_consommation(self):
        self.assertEqual(consommation([r(1000, 40)]), (None, None))

    def test_restant_plein_complet_par_la_capacite(self):
        self.assertEqual(restant_avant(42, complet=True, capacite=50), Decimal("8"))
        self.assertEqual(restant_avant(42, complet=False, capacite=50), None)
        self.assertEqual(restant_avant(42, complet=True, capacite=None), None)
        self.assertEqual(restant_avant(10, niveau="1/2", capacite=50), Decimal("25.0"))

    def test_pleins_complets_avec_capacite(self):
        # Réservoir 50 L : restait 10 L à 1000 (40 L ajoutés), restait 20 L à 1500 (30 L ajoutés)
        # → consommé = 40 + 10 − 20 = 30 L sur 500 km = 6
        tr, methode = troncons([r(1000, 40, True, cout=80, capacite=50), r(1500, 30, True, cout=60, capacite=50)])
        self.assertEqual(methode, "niveaux")
        self.assertEqual((tr[0]["km"], tr[0]["quantite"], tr[0]["cout"]), (Decimal("500"), Decimal("30"), Decimal("60")))

    def test_sans_capacite_regle_simple(self):
        tr, methode = troncons([r(1000, 40, True), r(1500, 30, True)])
        self.assertEqual(methode, "plein_suivant")
        self.assertEqual(tr[0]["quantite"], Decimal("40"))

    def test_niveau_saisi_et_plein_partiel(self):
        # Réservoir 60 L : ½ (30 L) + 20 L à 1000 ; ¼ (15 L) avant le plein à 1400 → 35 L sur 400 km
        tr, _m = troncons([r(1000, 20, niveau="1/2", capacite=60), r(1400, 10, niveau="1/4", capacite=60)])
        self.assertEqual(tr[0]["quantite"], Decimal("35.00"))

    def test_plein_partiel_entre_deux_complets_total_exact(self):
        # Réservoir 50 L. Complet 42 L à 10600 (plein = 50 L), partiel 20 L à 11100, complet 45 L à 11500 (restait 5 L)
        # → consommé de 10600 à 11500 = 50 + 20 − 5 = 65 L sur 900 km
        tr, methode = troncons([r(10600, 42, True, capacite=50), r(11100, 20, capacite=50), r(11500, 45, True, capacite=50)])
        self.assertEqual(methode, "mixte")
        self.assertEqual([t["quantite"] for t in tr], [Decimal("42"), Decimal("23")])
        self.assertEqual(bilan(tr)["quantite"], Decimal("65"))

    def test_meme_kilometrage_cumule(self):
        tr, _m = troncons([r(1000, 20), r(1000, 15), r(1500, 30)])
        self.assertEqual(len(tr), 1)
        self.assertEqual((tr[0]["km"], tr[0]["quantite"], tr[0]["nb"]), (Decimal("500"), Decimal("35"), 2))

    def test_bilan_periode_par_date_de_cloture(self):
        tr, _m = troncons([r(1000, 40, jour=date(2026, 1, 10)), r(1500, 30, jour=date(2026, 1, 25)),
                           r(2100, 50, jour=date(2026, 2, 5))])
        self.assertEqual(bilan_periode(tr, date(2026, 1, 1), date(2026, 1, 31))["km"], Decimal("500"))
        self.assertEqual(bilan_periode(tr, date(2026, 2, 1), date(2026, 2, 28))["quantite"], Decimal("30"))
        self.assertEqual(bilan_periode(tr)["km"], Decimal("1100"))
