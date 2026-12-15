# -*- coding: utf-8 -*-
"""Estimations de l'indépendant hors Belgique : cas chiffrés recalculés à la main à partir des barèmes sourcés."""
from decimal import Decimal as D

from django.test import SimpleTestCase

from .independant_pays import PAYS, estimation, module_pays
from .independant_pays.base import bareme_effectif

RES = {"produits": D("60000"), "charges": D("15000"), "benefice": D("45000"), "postes": []}


def est(pays, options=None, surcharges=None, annee=2026):
    return estimation(module_pays(pays), RES, options or {}, surcharges or {}, annee, "€")


class IndependantPaysTests(SimpleTestCase):
    def test_tous_les_pays(self):
        for p in PAYS:
            e = est(p)
            self.assertEqual(e["net"], RES["produits"] - RES["charges"] - e["cotisations"] - e["impot"]
                             if p in ("FR", "IT") else RES["benefice"] - e["cotisations"] - e["impot"], p)

    def test_france_micro_bic(self):
        e = est("FR")
        self.assertEqual(e["cotisations"], D("12780.00"))      # 21,2 % + CFP 0,1 % de 60 000
        self.assertEqual(e["impot"], D("2103.99"))             # 1 977,69 + 30 % de 421 (exemple service-public)

    def test_allemagne_tarif(self):
        from .independant_pays.de import est_grundtarif
        b, _a, _m = bareme_effectif(module_pays("DE"), 2026)
        self.assertEqual(est_grundtarif(12348, b), 0)
        self.assertEqual(est_grundtarif(30000, b), D("4217"))
        self.assertEqual(est_grundtarif(100000, b), D("30864"))
        self.assertEqual(est("DE")["cotisations"], D("9495.00"))   # 17,5 % + 3,6 % de 45 000

    def test_royaume_uni(self):
        e = est("GB")
        self.assertEqual(e["cotisations"], D("1945.80"))
        self.assertEqual(e["impot"], D("6486.00"))

    def test_etats_unis(self):
        e = est("US")
        self.assertEqual(e["cotisations"], D("6358.30"))
        self.assertEqual(e["impot"], D("2221.20"))

    def test_etats_unis_complet(self):
        # SEP-IRA : 20 % × (45 000 − 3 179,15) = 8 364,17 ; AGI 33 456,68 ; taxable 13 885,34 → 1 240 + 12 % × 1 485,34
        e = est("US", options={"retraite": "SEP", "retraite_montant": "100000"})
        self.assertEqual(e["impot"], D("1418.24"))
        self.assertEqual(est("US", options={"etat": "TX"})["impot"], D("2221.20"))
        # Illinois : 4,95 % × (41 820,85 − 2 925)
        self.assertEqual(est("US", options={"etat": "IL"})["impot"], D("4146.54"))
        # deux enfants : 2 221,20 imputés, 2 178,80 remboursables (sous 2 × 1 700 et 15 % des revenus d'activité)
        # impôt fédéral annulé et 2 178,80 $ remboursés (impôt négatif)
        self.assertEqual(est("US", options={"enfants": 2})["impot"], D("-2178.80"))

    def test_suisse(self):
        e = est("CH")
        self.assertEqual(e["cotisations"], D("3249.90"))       # 7,222 % (barème dégressif)
        self.assertEqual(e["impot"], D("213.40"))              # IFD personne seule

    def test_grece(self):
        e = est("GR")
        self.assertEqual(e["cotisations"], D("3009.24"))
        self.assertEqual(e["impot"], D("9676.40"))

    def test_italie(self):
        e = est("IT")
        self.assertEqual(e["cotisations"], D("9848.40"))
        self.assertEqual(e["impot"], D("4552.74"))

    def test_grece_tekmarto(self):
        e = est("GR", options={"tekmarto": "50000"})
        # barème sur 50 000 : 900 + 2 000 + 2 600 + 3 400 + 3 900
        self.assertEqual(e["impot"], D("12800.00"))
        self.assertEqual(est("GR", options={"tekmarto": "50000", "debut": True})["impot"], D("9676.40"))

    def test_allemagne_kinder(self):
        # zvE 35 505 € : la réduction d'impôt des Freibeträge (2 × 4 878 €) reste inférieure au Kindergeld
        # (2 × 259 € × 12 = 6 216 €) : impôt inchangé
        self.assertEqual(est("DE", options={"kinder": 2})["impot"], est("DE")["impot"])
        # couple à hauts revenus : les Freibeträge l'emportent, l'impôt baisse
        riche = {"zusammen": True, "partner_zve": "200000", "kinder": 2}
        sans = dict(riche, kinder=0)
        self.assertLess(est("DE", options=riche)["impot"], est("DE", options=sans)["impot"])

    def test_italie_semplificato(self):
        e = est("IT", options={"regime": "SEMPLIFICATO"})
        # INPS commerçants : 24,48 % de 45 000 + maternité 7,44
        self.assertEqual(e["cotisations"], D("11023.44"))
        # imponible 33 976,56 : IRPEF lorda 6 440 + 33 % × 5 976,56 = 8 412,26 ; détraction 500 × 5 000 / 22 000
        # = 113,64 ; addizionali 1,23 % (417,91) et 0,8 % (271,81)
        self.assertEqual(e["impot"], D("8988.34"))
        self.assertEqual(e["seuil"], D("500000"))

    def test_espagne(self):
        e = est("ES")
        # RETA : 45 000 × 93 % / 12 = 3 487,50 €/mois → tramo 12 (base mínima 1 519,61) × 31,5 % × 12
        self.assertEqual(e["cotisations"], D("5744.13"))
        # rendement net : 45 000 − 5 744,13 − 3 000 (10 % plafonné) = 36 255,87 ;
        # escala estatal 4 558,09 − 527,25 (mínimo 5 550) = 4 030,84, même montant pour l'autonómica
        self.assertEqual(e["impot"], D("8061.68"))
        e = est("ES", options={"tarifa_plana": True})
        self.assertEqual(e["cotisations"], D("960.00"))

    def test_luxembourg_et_pays_bas(self):
        self.assertEqual(est("LU")["cotisations"], D("11202.29"))
        self.assertEqual(est("NL")["cotisations"], D("1854.51"))

    def test_bareme_parametrable(self):
        e = est("GB", surcharges={"c4_main": "8"})
        self.assertEqual(e["cotisations"], D("2594.40"))       # 8 % au lieu de 6 %
        self.assertEqual(e["modifiees"], ["c4_main"])

    def test_annee_sans_bareme(self):
        e = est("FR", annee=2027)
        self.assertEqual(e["annee_bareme"], 2026)

    def test_seuil(self):
        e = est("IT", options={"coefficiente": "78"})
        self.assertEqual(e["seuil"], D("85000"))
        self.assertFalse(e["seuil_depasse"])
