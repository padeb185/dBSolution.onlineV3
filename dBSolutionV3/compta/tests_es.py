# -*- coding: utf-8 -*-
"""Espagne : plan comptable PGC, cuentas anuales (modèle PYMES) et Impuesto sobre Sociedades estimé."""
from decimal import Decimal as D

from django.test import SimpleTestCase

from .bilan_es import impuesto_sociedades, impots_es, presentation_es
from .plans_comptables import compte_interne, compte_national


def _ca(**kw):
    actif = {"immo_incorporelles": D("1000"), "mobilier_roulant": D("20000"), "stocks": D("5000"),
             "creances_commerciales": D("8000"), "disponible": D("16000")}
    passif = {"capital": D("3000"), "reserves": D("2000"), "resultat_exercice": D("20000"),
              "dettes_commerciales": D("15000"), "dettes_impots": D("6000"), "dettes_plus_un_an": D("4000")}
    resultat = {"chiffre_affaires": D("200000"), "approvisionnements": D("90000"), "services": D("40000"),
                "remunerations": D("30000"), "amortissements": D("5000"), "charges_financieres": D("1000"),
                "impots": D("6000")}
    resultat.update(kw)
    return {"actif": actif, "passif": passif, "resultat": resultat, "totaux_resultat": {"exercice": D("28000")},
            "detail_resultat": {"621000": {"rubrique": "remunerations", "montant": D("7000")}}}


class EspagneTests(SimpleTestCase):
    def test_plan_pgc(self):
        self.assertEqual(compte_national("400000", "ES"), ("430", "Clientes"))
        self.assertEqual(compte_national("550100", "ES")[0], "5721")
        self.assertEqual(compte_national("570000", "ES")[0], "5700")
        self.assertEqual(compte_interne("5722", "ES"), "550200")
        self.assertEqual(compte_interne("629", "ES"), "610000")
        self.assertEqual(compte_interne("2818", "ES"), "241900")

    def test_presentation_equilibre(self):
        activo, pasivo, pyg = presentation_es(_ca(), _ca(), "COMPLET")
        total_activo = [l for l in activo if l["libelle"].startswith("TOTAL ACTIVO")][0]["n"]
        total_pasivo = [l for l in pasivo if l["libelle"].startswith("TOTAL PATRIMONIO")][0]["n"]
        self.assertEqual(total_activo, D("50000"))
        self.assertEqual(total_pasivo, D("50000"))
        explotacion = [l for l in pyg if l["libelle"] == "RESULTADO DE EXPLOTACIÓN"][0]["n"]
        self.assertEqual(explotacion, D("35000"))
        personal = [l for l in pyg if l["libelle"] == "Cargas sociales"][0]["n"]
        self.assertEqual(personal, D("-7000"))

    def test_impuesto_sociedades(self):
        self.assertEqual(impuesto_sociedades(D("80000"), 2026, D("500000"))[0], D("15800.00"))   # 19 % / 21 %
        self.assertEqual(impuesto_sociedades(D("80000"), 2025, D("500000"))[0], D("17100.00"))   # 21 % / 22 %
        self.assertEqual(impuesto_sociedades(D("80000"), 2026, D("5000000"))[0], D("18400.00"))  # ERD 23 %
        self.assertEqual(impuesto_sociedades(D("80000"), 2030, D("5000000"))[0], D("16000.00"))  # ERD 20 %
        self.assertEqual(impuesto_sociedades(D("80000"), 2026, D("20000000"))[0], D("20000.00"))  # 25 %
        r = impots_es(_ca(), _ca(), 2026)
        self.assertEqual(r["antes_impuestos"], D("34000"))
        self.assertEqual(r["categorie"], "MICRO")
        self.assertEqual(r["cuota"], D("6460.00"))
