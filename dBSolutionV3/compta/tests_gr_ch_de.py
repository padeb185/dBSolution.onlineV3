# -*- coding: utf-8 -*-
"""Grèce (ΕΛΠ), Suisse (CO 959a / 959b) et Allemagne (impôts HGB) : présentation et impôts estimés."""
from decimal import Decimal as D

from django.test import SimpleTestCase

from .bilan_ch import impots_ch, presentation_ch
from .bilan_gr import impots_gr, presentation_gr
from .bilan_hgb import impots_hgb
from .tests_it import _ca


def _val(lignes, libelle):
    return [l for l in lignes if l["libelle"] == libelle][0]["n"]


class GreceSuisseAllemagneTests(SimpleTestCase):
    def test_grece(self):
        actif, passif, ka = presentation_gr(_ca(), _ca(), "COMPLET")
        self.assertEqual(_val(actif, "Σύνολο ενεργητικού"), D("50000"))
        self.assertEqual(_val(passif, "Σύνολο καθαρής θέσης, προβλέψεων και υποχρεώσεων"), D("50000"))
        self.assertEqual(_val(ka, "Αποτέλεσμα προ φόρων"), D("33000"))
        r = impots_gr(_ca())
        self.assertEqual(r["impot"], D("7260.00"))        # 22 % de 33 000
        self.assertEqual(r["prokatavoli"], D("5808.00"))  # 80 %

    def test_suisse(self):
        actif, passif, cr = presentation_ch(_ca(), _ca(), "COMPLET")
        self.assertEqual(_val(actif, "Total de l'actif"), D("50000"))
        self.assertEqual(_val(passif, "Total du passif"), D("50000"))
        self.assertEqual(_val(cr, "Résultat avant impôts"), D("33000"))
        r = impots_ch(_ca())
        self.assertEqual(r["ifd"], D("2585.25"))          # 33 000 × 8,5 / 108,5
        self.assertIsNone(r["cantonal"])
        r = impots_ch(_ca(), D("10"))
        self.assertEqual(r["cantonal"], D("3300.00"))
        self.assertEqual(r["ifd"], D("2326.73"))          # (33 000 − 3 300) × 8,5 / 108,5

    def test_allemagne(self):
        r = impots_hgb(_ca(), 400)
        self.assertEqual(r["kst"], D("4950.00"))          # 15 % de 33 000
        self.assertEqual(r["soli"], D("272.25"))
        self.assertEqual(r["gewst"], D("4620.00"))        # 33 000 × 3,5 % × 400 %
        self.assertTrue(impots_hgb(_ca())["hebesatz_defaut"])
