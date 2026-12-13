"""Indépendant (Belgique) : livres de la comptabilité simplifiée, cotisations sociales, IPP."""
from datetime import date
from decimal import Decimal as D

from django.test import SimpleTestCase

from .independant import (cotisations_sociales, cotisations_sur_benefice, estimations, ipp, journal_achats,
                          journal_financier, journal_ventes)


def L(journal, jour, piece, compte, debit="0", credit="0", libelle=""):
    return {"journal": journal, "date": jour, "piece": piece, "compte": compte, "intitule": "", "libelle": libelle,
            "debit": D(debit), "credit": D(credit)}


class LivresTests(SimpleTestCase):
    E = [
        L("VEN", date(2026, 2, 1), "F1", "400000", debit="121"), L("VEN", date(2026, 2, 1), "F1", "700200", credit="100"),
        L("VEN", date(2026, 2, 1), "F1", "451000", credit="21"),
        L("ACH", date(2026, 2, 3), "A1", "612700", debit="50"), L("ACH", date(2026, 2, 3), "A1", "411000", debit="10.50"),
        L("ACH", date(2026, 2, 3), "A1", "440000", credit="60.50"),
        L("BQ", date(2026, 2, 10), "", "550000", debit="121", libelle="Paiement F1"),
        L("BQ", date(2026, 2, 10), "", "400000", credit="121"),
        L("BQ", date(2026, 2, 12), "", "570000", credit="20", libelle="Caisse"),
        L("BQ", date(2026, 2, 12), "", "610000", debit="20"),
    ]

    def test_ventes(self):
        v = journal_ventes(self.E)
        self.assertEqual([(l["htva"], l["tva"], l["tvac"]) for l in v], [(D("100"), D("21"), D("121"))])

    def test_achats(self):
        a = journal_achats(self.E)
        self.assertEqual([(l["htva"], l["tva"], l["total"]) for l in a], [(D("50"), D("10.50"), D("60.50"))])

    def test_financier(self):
        f = journal_financier(self.E, {"550000": D("1000")})
        self.assertEqual([(l["recette"], l["depense"], l["solde"]) for l in f],
                         [(D("121"), D("0"), D("1121")), (D("0"), D("20"), D("-20"))])


class CotisationsTests(SimpleTestCase):
    def test_bareme(self):
        self.assertEqual(cotisations_sociales(D("10000")), D("3561.68"))   # minimum 4 × 890,42
        self.assertEqual(cotisations_sociales(D("40000")), D("8200.00"))   # 20,50 %
        self.assertEqual(cotisations_sociales(D("200000")), D("20412.20"))  # maximum 4 × 5 103,05

    def test_deduites_du_benefice(self):
        c, r = cotisations_sur_benefice(D("48200"))
        self.assertEqual((c, r), (D("8200.00"), D("40000.00")))


class IppTests(SimpleTestCase):
    def test_bareme(self):
        # 16 720 × 25 % + 12 790 × 40 % + 10 490 × 45 % = 4 180 + 5 116 + 4 720,50 ; − 11 550 × 25 %
        self.assertEqual(ipp(D("40000")), (D("11129.00"), D("14016.50"), D("2887.50")))
        self.assertEqual(ipp(D("5000"))[0], D("0.00"))

    def test_estimations(self):
        ca = {"resultat": {"chiffre_affaires": D("90000"), "services": D("30000"), "amortissements": D("11800")}}
        e = estimations(ca)
        self.assertEqual(e["benefice"], D("48200"))
        self.assertEqual(e["cotisations"], D("8200.00"))
        self.assertEqual(e["ipp"], D("11129.00"))
