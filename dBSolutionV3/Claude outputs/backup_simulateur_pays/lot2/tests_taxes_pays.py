"""Taxes automobiles hors Belgique : exemples publiés et cas limites (règles de janvier 2027)."""
from datetime import date
from decimal import Decimal as D

from django.test import SimpleTestCase

from particulier.simulateur import simuler
from particulier.taxes_pays import CALCULS, REGION_DEFAUT, REGIONS, cv_fiscaux_fr, malus_co2_fr, malus_poids_fr, region_valide, taxes

JOUR = date(2027, 1, 2)


def _t(pays, region="", prix=0, jour=JOUR, **p):
    return taxes({"energie": "essence", **p}, pays, region, prix, jour)


def _l(res, code):
    return next((l["montant"] for l in res["lignes"] if l["code"] == code), None)


class TaxesPaysTests(SimpleTestCase):
    def test_france_malus_2027(self):
        bareme = {102: 0, 103: 50, 108: 170, 110: 210, 120: 540, 130: 1504, 140: 3119, 150: 5715, 160: 14325, 170: 32935,
                  180: 61245, 189: 89244, 190: 90000, 250: 90000}
        self.assertEqual({g: int(malus_co2_fr(g)) for g in bareme}, bareme)
        self.assertEqual(malus_poids_fr(1950, "essence"), D(6775))
        self.assertEqual(malus_poids_fr(1590, "hybride", 120), D(0))               # 100 kg d'abattement
        self.assertGreater(malus_poids_fr(1590, "hybride", 130), D(0))             # perdu dès 125 g/km
        self.assertEqual(malus_poids_fr(2500, "electrique"), D(0))

    def test_france_carte_grise(self):
        self.assertEqual(cv_fiscaux_fr(100), 7)                                    # exemple d'impots.gouv.fr
        r = _t("FR", "IDF", cv_fiscaux=5)
        self.assertEqual(_l(r, "carte_grise"), D("373.51"))
        self.assertEqual(_l(_t("FR", "ARA", cv_fiscaux=5, age=3), "carte_grise"), D("228.76"))
        self.assertEqual(_l(_t("FR", "HDF", energie="electrique", cv_fiscaux=5), "carte_grise"), D("121.26"))
        self.assertIsNone(_l(_t("FR", co2=180, kw=100, age=3), "malus"))           # occasion française : pas de malus
        self.assertEqual(_l(_t("FR", co2=180, kw=100, age=3, importe=True), "malus"), D(61245))

    def test_allemagne(self):
        self.assertEqual(_t("DE", co2=145, cylindree=1998)["annuelle"], D(149))    # exemple de smart-rechnr.de
        self.assertEqual(_t("DE", co2=145, cylindree=1998, age=10)["annuelle"], D(140))
        self.assertEqual(_t("DE", co2=145, cylindree=1998, age=16.5)["annuelle"], D(90))
        self.assertEqual(_t("DE", energie="electrique")["annuelle"], D(0))

    def test_luxembourg(self):
        self.assertEqual(_t("LU", co2=130)["annuelle"], D("70.20"))                # 70 € publiés
        self.assertEqual(_t("LU", co2=130, energie="diesel")["annuelle"], D("105.30"))
        self.assertEqual(_t("LU", co2=80)["annuelle"], D("30.00"))
        self.assertEqual(_t("LU", energie="electrique")["annuelle"], D(30))

    def test_pays_bas(self):
        bpm = [_l(_t("NL", co2=co2, energie=e), "bpm") for co2, e in ((120, "essence"), (120, "diesel"), (30, "phev"), (0, "electrique"))]
        self.assertEqual([round(x) for x in bpm], [6885, 13102, 765, 705])         # exemples de bpmportaal.nl
        trimestre = lambda region, e: round(_t("NL", region, energie=e, masse=1400)["annuelle"] / 4)  # noqa: E731
        self.assertEqual([trimestre("NL-NH", e) for e in ("essence", "diesel", "electrique")], [203, 428, 142])
        self.assertEqual([trimestre("NL-ZH", e) for e in ("essence", "diesel", "electrique")], [223, 448, 156])   # publié : 222, 447, 155
        self.assertIsNone(_l(_t("NL", co2=120, age=3), "bpm"))

    def test_autriche(self):
        r = _t("AT", prix=40000, co2=130, kw=140)
        self.assertEqual(_l(r, "nova"), D("2850.00"))                              # 8 %
        self.assertEqual(r["annuelle"], D("1019.52"))                              # (82 + 36) × 0,72 × 12
        self.assertEqual(_l(_t("AT", prix=40000, co2=165), "nova"), D("6450.00"))  # 15 % + 800 − 350
        ev = _t("AT", energie="electrique", prix=40000, kw=140, masse=1600)
        self.assertEqual((_l(ev, "nova"), ev["annuelle"]), (D("0.00"), D("561.00")))    # exemple d'icon.at

    def test_espagne(self):
        taux = lambda region, co2: _l(_t("ES", region, 10000, co2=co2), "matriculacion")  # noqa: E731
        self.assertEqual([taux("ES-MD", g) for g in (120, 121, 159, 160, 200)], [D(0), D(475), D(475), D(975), D(1475)])
        self.assertEqual((taux("ES-CT", 210), taux("ES-CN", 210), taux("ES-CE", 210)), (D(1600), D(1375), D(0)))
        self.assertEqual(_t("ES", cylindree=1598)["annuelle"], D("34.08"))

    def test_italie(self):
        self.assertEqual(_t("IT", "IT-LOM", kw=110)["annuelle"], D("296.70"))      # exemple publié
        self.assertEqual(_t("IT", "IT-LOM", kw=205)["annuelle"], D("1064.35"))     # superbollo 20 × 20 €
        self.assertEqual(_t("IT", "IT-CAM", kw=96)["annuelle"], D("299.52"))
        self.assertEqual(_t("IT", "IT-LOM", kw=110, energie="hybride")["annuelle"], D("283.80"))
        self.assertEqual(_t("IT", "IT-LAZ", kw=100, energie="electrique", age=6)["annuelle"], D("71.00"))
        self.assertEqual(_t("IT", "IT-LOM", kw=100, energie="electrique", age=6)["annuelle"], D(0))

    def test_royaume_uni(self):
        neuve = _t("GB", prix=30000, co2=120)
        self.assertEqual((_l(neuve, "ved"), neuve["annuelle"], neuve["annees_couvertes"]), (D(455), D(200), 1))
        self.assertEqual(_t("GB", prix=45000, co2=120)["annuelle"], D(640))
        self.assertEqual(_t("GB", prix=45000, energie="electrique")["annuelle"], D(200))
        self.assertEqual(_t("GB", prix=45000, co2=120, jour=date(2027, 5, 1))["annuelle"], D(670))
        self.assertEqual(_t("GB", co2=145, age=12)["annuelle"], D(225))

    def test_regions(self):
        for pays, regions in REGIONS.items():
            self.assertIn(REGION_DEFAUT[pays], regions)
            for code in regions:
                self.assertGreaterEqual(_t(pays, code, 20000, co2=130, kw=90, cylindree=1500, masse=1400)["annuelle"], 0, code)
        self.assertEqual([region_valide("FR", "wallonie"), region_valide("BE", "IDF"), region_valide("DE", "IDF")], ["IDF", "wallonie", ""])

    def test_simulateur_complet(self):
        for pays in CALCULS:
            r = simuler({"pays": pays, "energie": "essence", "prix": 30000, "co2": 130, "kw": 96, "cylindree": 1498, "masse": 1400,
                         "annees_detention": 5})
            self.assertEqual(sum(l["montant"] for l in r["taxes_achat"]["lignes"]), r["taxes_achat"]["total"], pays)
        gb = simuler({"pays": "GB", "prix": 30000, "co2": 120, "annees_detention": 5})
        self.assertEqual(next(x["montant"] for x in gb["rapport"]["postes"] if x["code"] == "taxe_annuelle"), D(800) if date.today() < date(2027, 4, 1) else D(840))
        self.assertIsNone(simuler({"pays": "JP", "prix": 1})["taxes_pays"])
