# -*- coding: utf-8 -*-
"""Italie : bilancio d'esercizio (art. 2424 / 2425 c.c.) et IRES / IRAP estimées."""
from decimal import Decimal as D

from django.test import SimpleTestCase

from .bilan_it import impots_it, presentation_it


def _ca():
    actif = {"frais_etablissement": D("1000"), "mobilier_roulant": D("20000"), "stocks": D("5000"),
             "creances_commerciales": D("8000"), "creances_plus_un_an": D("2000"), "disponible": D("14000")}
    passif = {"capital": D("10000"), "reserves": D("2000"), "resultat_exercice": D("20000"),
              "dettes_commerciales": D("12000"), "dettes_impots": D("2000"), "dettes_plus_un_an": D("4000")}
    resultat = {"chiffre_affaires": D("200000"), "approvisionnements": D("90000"), "services": D("40000"),
                "remunerations": D("30000"), "amortissements": D("5000"), "provisions_rc": D("1000"),
                "charges_financieres": D("1000"), "impots": D("8000")}
    return {"actif": actif, "passif": passif, "resultat": resultat, "totaux_resultat": {"exercice": D("25000")},
            "totaux": {"ecart": D("0")},
            "detail_resultat": {"621000": {"rubrique": "remunerations", "montant": D("7000")},
                                "612400": {"rubrique": "services", "montant": D("6000")}}}


def _val(lignes, libelle):
    return [l for l in lignes if l["libelle"] == libelle][0]["n"]


class ItalieTests(SimpleTestCase):
    def test_presentation(self):
        attivo, passivo, ce = presentation_it(_ca(), _ca(), "COMPLET")
        self.assertEqual(_val(attivo, "Totale attivo"), D("50000"))
        self.assertEqual(_val(passivo, "Totale passivo"), D("50000"))
        self.assertEqual(_val(ce, "Per godimento di beni di terzi"), D("6000"))
        self.assertEqual(_val(ce, "Per servizi"), D("34000"))
        self.assertEqual(_val(ce, "Oneri sociali"), D("7000"))
        self.assertEqual(_val(ce, "Differenza tra valore e costi della produzione (A − B)"), D("34000"))
        self.assertEqual(_val(ce, "Risultato prima delle imposte (A − B ± C)"), D("33000"))

    def test_abbreviato(self):
        attivo, passivo, ce = presentation_it(_ca(), _ca(), "ABREGE")
        self.assertNotIn("Verso clienti", [l["libelle"] for l in attivo])
        self.assertEqual(_val(passivo, "di cui esigibili oltre l'esercizio successivo"), D("4000"))

    def test_ires_irap(self):
        r = impots_it(_ca())
        self.assertEqual(r["ires"], D("7920.00"))     # 24 % de 33 000
        # IRAP : 34 000 + 30 000 + 1 000 − 30 000 = 35 000 × 3,9 %
        self.assertEqual(r["base_irap"], D("35000"))
        self.assertEqual(r["irap"], D("1365.00"))
