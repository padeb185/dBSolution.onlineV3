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
        from .independant import _Defaut
        sans_frais = _Defaut()
        sans_frais.frais_gestion = D("0")
        e = estimations(ca, sans_frais)   # sans revenu N-3 : cotisations calculées sur le revenu de l'année
        self.assertEqual(e["benefice"], D("48200"))
        self.assertEqual(e["cotisations"], D("8200.00"))
        self.assertEqual(e["ipp"], D("11129.00"))


class EstimationCompleteTests(SimpleTestCase):
    """Cotisations provisoires (N-3), frais de gestion, PLCI, quotient conjugal, enfants, communes, VA."""

    @staticmethod
    def ca(chiffre):
        from collections import defaultdict
        R = defaultdict(lambda: D("0"), {"chiffre_affaires": D(chiffre)})
        return {"resultat": R}

    @staticmethod
    def p(**k):
        from .independant import _Defaut
        o = _Defaut()
        for a, v in k.items():
            setattr(o, a, v)
        return o

    def test_provisoires_n3(self):
        e = estimations(self.ca("60000"), self.p(revenu_reference=D("40000"), frais_gestion=D("4.05")))
        self.assertEqual(e["base_provisoire"], D("42894.51"))
        self.assertEqual(e["provisoires"], D("8793.36"))
        self.assertEqual(e["provisoires_frais"], D("356.13"))
        self.assertEqual(e["cotisations"], D("9149.49"))
        self.assertEqual(e["revenu_net"], D("50850.51"))
        self.assertEqual(e["regularisation"], e["definitives_total"] - D("9149.49"))

    def test_debutant(self):
        from .independant import debutant
        self.assertTrue(debutant(date(2025, 3, 1), 2028))
        self.assertFalse(debutant(date(2025, 3, 1), 2029))
        self.assertTrue(debutant(date(2026, 1, 1), 2028))
        self.assertFalse(debutant(date(2026, 1, 1), 2029))
        e = estimations(self.ca("30000"), self.p(debut_activite=date(2026, 4, 1), frais_gestion=D("3.05")))
        self.assertEqual(e["provisoires"], D("3561.68"))   # minimum 4 × 890,42

    def test_plci_plafonnee(self):
        e = estimations(self.ca("100000"), self.p(revenu_reference=D("80000"), plci=D("9000")))
        self.assertEqual(e["plci_deductible"], D("4251.39"))

    def test_quotient_conjugal(self):
        e = estimations(self.ca("60000"), self.p(cotisations_payees=D("10000"), situation="couple"))
        self.assertEqual(e["quotient"], D("11780"))
        self.assertEqual(e["contribuable"]["imposable"], D("38220.00"))
        self.assertEqual(e["conjoint"]["imposable"], D("11780.00"))

    def test_enfants_isole(self):
        e = estimations(self.ca("60000"), self.p(cotisations_payees=D("10000"), enfants=2))
        self.assertEqual(e["contribuable"]["quotite"], D("18660"))
        self.assertEqual(e["contribuable"]["reduction"], D("5204.50"))

    def test_communal_et_va(self):
        from .independant import bonification_va
        total, _l = bonification_va([D("5000"), 0, 0, D("7000"), 0], D("10000"))
        self.assertEqual(total, D("234.00"))
        e = estimations(self.ca("60000"), self.p(cotisations_payees=D("10000"), taux_communal=D("7")))
        self.assertEqual(e["communal"], (e["contribuable"]["impot"] * D("0.07")).quantize(D("0.01")))
