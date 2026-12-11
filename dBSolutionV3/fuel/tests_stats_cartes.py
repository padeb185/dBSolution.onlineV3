from datetime import date
from decimal import Decimal as D

from django.http import QueryDict
from django.test import SimpleTestCase

from .stats_cartes import periode_demandee, statistiques


def _op(jour, ttc, quantite, unite="L", carte=None):
    return {"date": jour, "ttc": D(ttc), "ht": D(ttc), "quantite": D(quantite), "unite": unite,
            "categorie_label": "Diesel", "immatriculation": "1-ABC-123", "vehicule": "VW", "station": "Shell",
            "carte": carte}


class PeriodeTests(SimpleTestCase):
    def test_mois_annee_libre(self):
        p = periode_demandee(QueryDict("periode=mois&mois=2026-02"))
        self.assertEqual((p["debut"], p["fin"]), (date(2026, 2, 1), date(2026, 2, 28)))
        self.assertEqual(p["precedente"], (date(2026, 1, 1), date(2026, 1, 31)))
        p = periode_demandee(QueryDict("periode=annee&annee=2025"))
        self.assertEqual((p["debut"], p["fin"], p["precedente"][0]), (date(2025, 1, 1), date(2025, 12, 31), date(2024, 1, 1)))
        p = periode_demandee(QueryDict("debut=2026-03-10&fin=2026-03-01"))
        self.assertEqual((p["mode"], p["debut"], p["fin"]), ("libre", date(2026, 3, 1), date(2026, 3, 10)))


class StatistiquesTests(SimpleTestCase):
    def test_totaux_moyennes_mois(self):
        p = periode_demandee(QueryDict("periode=annee&annee=2025"))
        s = statistiques([_op(date(2025, 3, 1), "80", "40"), _op(date(2025, 3, 9), "40", "20")], p,
                         [_op(date(2024, 3, 1), "100", "50")])
        self.assertEqual((s["ttc"], s["nb"], s["moyenne"], s["variation"]), (D("120.00"), 2, D("60.00"), D("20.0")))
        self.assertEqual(s["quantites"][0]["prix_moyen"], D("2.000"))
        self.assertEqual(len(s["mois"]), 12)
        self.assertEqual(s["mois"][2]["pct"], 100)
