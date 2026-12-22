"""Prix historiques des carburants (constantes du Bulletin pétrolier) et prix retenu pour un véhicule."""
from datetime import date, datetime
from decimal import Decimal as D
from types import SimpleNamespace as N

from django.test import SimpleTestCase

from core import prix_carburant_historique as h
from core.prix_carburant_data import DERNIER_MOIS, PREMIER_MOIS, PRIX


class DonneesTests(SimpleTestCase):
    def test_series_completes_et_plausibles(self):
        nb = (DERNIER_MOIS[0] - PREMIER_MOIS[0]) * 12 + DERNIER_MOIS[1] - PREMIER_MOIS[1] + 1
        self.assertEqual(len(PRIX), 27)
        for pays, series in PRIX.items():
            self.assertIn("ESS", series, pays)
            self.assertIn("DSL", series, pays)
            for carburant, serie in series.items():
                self.assertEqual(len(serie), nb, (pays, carburant))
                for v in serie:
                    self.assertTrue(v == 0 or 250 <= v <= 3500, (pays, carburant, v))

    def test_hors_union_absent(self):
        for pays in ("GB", "UK", "CH", "US"):
            self.assertNotIn(pays, PRIX)


class PrixMoisTests(SimpleTestCase):
    def test_prix_d_un_mois(self):
        self.assertEqual(h.prix_mois("BE", "ESS", 2022, 6), D("2.071"))
        self.assertEqual(h.prix_mois("be", "Diesel", 2020, 5), h.prix_mois("BE", "DSL", 2020, 5))

    def test_sans_releve(self):
        self.assertIsNone(h.prix_mois("BE", "ESS", 2004, 12))
        self.assertIsNone(h.prix_mois("BE", "ELEC", 2020, 1))
        self.assertIsNone(h.prix_mois("CH", "ESS", 2020, 1))


class PrixMoyenPeriodeTests(SimpleTestCase):
    def test_moyenne_des_mois(self):
        r = h.prix_moyen_periode("BE", "DSL", date(2019, 3, 15), date(2024, 6, 2))
        self.assertEqual(r["mois"], 64)
        self.assertEqual(r["mois_periode"], 64)
        self.assertFalse(r["partiel"])
        self.assertEqual((r["debut"], r["fin"]), (date(2019, 3, 1), date(2024, 6, 1)))
        self.assertEqual(r["annees"], D("5.3"))
        serie = PRIX["BE"]["DSL"]
        i = (2019 - PREMIER_MOIS[0]) * 12 + 2
        attendu = (D(sum(serie[i:i + 64])) / 64 / 1000).quantize(D("0.001"))
        self.assertEqual(r["prix"], attendu)
        self.assertTrue(r["mini"] <= r["prix"] <= r["maxi"])

    def test_detail_par_annee(self):
        r = h.prix_moyen_periode("FR", "ESS", date(2021, 11, 1), date(2023, 2, 28))
        self.assertEqual([(a["annee"], a["mois"]) for a in r["par_annee"]], [(2021, 2), (2022, 12), (2023, 2)])
        self.assertEqual(sum(a["mois"] for a in r["par_annee"]), r["mois"])

    def test_un_seul_mois(self):
        r = h.prix_moyen_periode("DE", "ESS", date(2020, 4, 3), date(2020, 4, 28))
        self.assertEqual(r["mois"], 1)
        self.assertEqual(r["prix"], h.prix_mois("DE", "ESS", 2020, 4))

    def test_periode_avant_2005_partielle(self):
        r = h.prix_moyen_periode("FR", "ESS", date(2001, 1, 1), date(2006, 12, 31))
        self.assertEqual((r["mois"], r["mois_periode"]), (24, 72))
        self.assertTrue(r["partiel"])
        self.assertEqual(r["debut"], date(2005, 1, 1))

    def test_datetime_accepte(self):
        a = h.prix_moyen_periode("IT", "DSL", date(2018, 1, 1), datetime(2019, 12, 31, 23, 0))
        b = h.prix_moyen_periode("IT", "DSL", date(2018, 1, 1), date(2019, 12, 31))
        self.assertEqual(a["prix"], b["prix"])

    def test_non_couvert(self):
        self.assertIsNone(h.prix_moyen_periode("GB", "ESS", date(2019, 1, 1), date(2020, 1, 1)))
        self.assertIsNone(h.prix_moyen_periode("BE", "ELEC", date(2019, 1, 1), date(2020, 1, 1)))
        self.assertIsNone(h.prix_moyen_periode("BE", "ESS", None, date(2020, 1, 1)))
        self.assertIsNone(h.prix_moyen_periode("BE", "ESS", date(2021, 1, 1), date(2020, 1, 1)))
        self.assertIsNone(h.prix_moyen_periode("BE", "ESS", date(1998, 1, 1), date(2001, 1, 1)))

    def test_grece_sous_les_deux_codes(self):
        a = h.prix_moyen_periode("GR", "ESS", date(2015, 1, 1), date(2015, 12, 31))
        b = h.prix_moyen_periode("EL", "ESS", date(2015, 1, 1), date(2015, 12, 31))
        self.assertEqual(a["prix"], b["prix"])


class PrixHistoriqueVehiculeTests(SimpleTestCase):
    def _ex(self, carburant="DSL", achat=date(2019, 3, 15), creation=datetime(2024, 6, 2, 10, 0)):
        moteur = N(carburant=carburant, type_moteur="") if carburant else None
        return N(voiture_moteur=moteur, date_achat=achat, created_at=creation)

    def test_vehicule_diesel_belge(self):
        from voiture.voiture_exemplaire.rentabilite import prix_historique_vehicule
        r = prix_historique_vehicule(self._ex(), "BE")
        self.assertTrue(r["disponible"])
        self.assertEqual(r["prix"], h.prix_moyen_periode("BE", "DSL", date(2019, 3, 15), date(2024, 6, 2))["prix"])

    def test_raisons_d_indisponibilite(self):
        from voiture.voiture_exemplaire.rentabilite import prix_historique_vehicule
        self.assertEqual(prix_historique_vehicule(self._ex("ELEC"), "BE")["raison"], "carburant")
        self.assertEqual(prix_historique_vehicule(self._ex(None), "BE")["raison"], "carburant")
        self.assertEqual(prix_historique_vehicule(self._ex(), "GB")["raison"], "pays")
        self.assertEqual(prix_historique_vehicule(self._ex(achat=None), "BE")["raison"], "date_achat")
        self.assertEqual(prix_historique_vehicule(self._ex(achat=date(2025, 1, 1)), "BE")["raison"], "periode")
