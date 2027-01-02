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


def _ch(canton, mma, kw=0, cc=0, co2=0, e="essence", annee=2021, etiquette="", vide=0, norme="WLTP"):
    """Taxe suisse d'un véhicule mis en circulation au milieu de l'année donnée."""
    age = 0 if annee == 2027 else 2027 - annee - 0.5
    return _t("CH", "CH-" + canton, mma=mma, kw=kw, cylindree=cc, co2=co2, co2_norme=norme, energie=e, age=age, etiquette=etiquette,
              masse=vide)["annuelle"]


class TaxesSuisseTests(SimpleTestCase):
    def test_exemples_publies(self):
        """Exemples de swisscarinfo.ch."""
        e, p, d = "electrique", "phev", "diesel"
        for attendu, args in (
            (291, ("AG", 2120, 110)), (263, ("AG", 2211, 160, 0, 0, e)), (350, ("AI", 1500)), (503, ("AI", 2005)),
            ("284.50", ("AR", 1000)), (427, ("AR", 1500)), ("594.50", ("AR", 2000)),
            ("399.70", ("BE", 2300, 0, 0, 0, "essence", 2024, "B")), ("96.75", ("BE", 2211, 0, 0, 0, e, 2024, "A")),
            ("293.40", ("BE", 2240, 0, 0, 0, p, 2025, "A")), (389, ("BL", 1860, 0, 0, 130, "essence", 2024)),
            (381, ("BL", 2350, 0, 0, 0, e, 2024)), (532, ("FR", 0, 110)), (483, ("FR", 0, 160, 0, 0, e)),
            (276, ("FR", 0, 160, 0, 0, e, 2024, "A")), (780, ("FR", 0, 195, 0, 0, d)), ("297.50", ("GE", 0, 0, 0, 142)),
            (346, ("GL", 1860, 110)), (258, ("GL", 2350, 150, 0, 0, e)), (388, ("GL", 2415, 130, 0, 0, p)),
            (514, ("GR", 1900, 110)), (224, ("GR", 2300, 208, 0, 0, e)), (866, ("GR", 2750, 210, 0, 0, d)),
            ("198.35", ("JU", 1385, 59, 0, 111)), (388, ("LU", 2050, 110, 0, 142)), (74, ("LU", 2240, 72, 0, 38, p, 2025, "A")),
            (76, ("LU", 2211, 160, 0, 0, e, 2024, "A")), (722, ("LU", 2900, 195, 0, 205, d, 2019)),
            (413, ("NE", 0, 0, 0, 142)), (409, ("NE", 0, 0, 0, 148, "essence", 2013)), (727, ("NE", 0, 0, 0, 205, d, 2019)),
            (488, ("NE", 0, 0, 0, 142, "essence", 2027)), (250, ("NE", 0, 0, 0, 0, e)), (462, ("SG", 2050, 110)),
            (416, ("SG", 1910, 90)), (272, ("SG", 2211, 160, 0, 0, e, 2024, "A")), (449, ("SG", 2240, 72, 0, 0, p, 2025, "C")),
            (873, ("SG", 2900, 195, 0, 0, d, 2019, "G")), (144, ("SH", 0, 0, 999)), (264, ("SH", 0, 0, 1984)), (768, ("SH", 0, 0, 6166)),
            (162, ("SH", 0, 100, 0, 0, e)), (324, ("SH", 0, 366, 0, 0, e)), ("312.50", ("SO", 1860, 110)), ("382.55", ("SO", 2135, 147)),
            ("245.60", ("SO", 2456, 220, 0, 0, e)), (335, ("SZ", 2050, 110)), (280, ("SZ", 1910, 90)), (467, ("SZ", 2211, 160, 0, 0, e)),
            (550, ("SZ", 2900, 195)), (160, ("SZ", 1200, 45)), (168, ("TG", 0, 0, 999)), (288, ("TG", 0, 0, 1998)),
            (648, ("TG", 0, 0, 4951)), (48, ("TG", 0, 0, 0, 0, e, 2026, "A")), (144, ("TG", 0, 0, 0, 0, e, 2026, "G")),
            (267, ("UR", 1480)), (382, ("UR", 1910)), (451, ("UR", 2050)), (638, ("UR", 2900)), (50, ("UR", 270)),
            (203, ("VD", 2050, 110, 0, 142)), ("430.50", ("VD", 1910, 90, 0, 148, "essence", 2013)), ("112.80", ("VD", 2240, 72, 0, 38, p)),
            ("64.90", ("VD", 2211, 160, 0, 0, e, 2024)), (1449, ("VD", 2900, 195, 0, 205, d, 2019)), (286, ("ZG", 1860, 110)),
            (282, ("ZG", 2350, 150, 0, 0, e)), (313, ("ZG", 2415, 130, 0, 0, p)), (40, ("ZG", 2350, 150, 0, 0, e, 2027, "A")),
            (338, ("ZH", 2050, 110, 1998, 142)), ("83.60", ("ZH", 2240, 72, 1498, 38, p, 2025, "A")), (0, ("ZH", 2211, 160, 0, 0, e)),
        ):
            with self.subTest(args=args):
                self.assertEqual(_ch(*args), D(attendu))
        self.assertEqual(_ch("BS", 0, co2=142, vide=1520), D("417.20"))
        self.assertEqual(_ch("BS", 0, co2=38, vide=1880, e="phev"), D("295.80"))
        self.assertEqual([_ch("GE", 0, e=e, vide=kg) for kg in (1401, 2601)], [D(170), D(1520)])
        self.assertEqual([_ch("TI", 0, 100, e=x, vide=1500) for x in ("essence", "hybride", e, d)], [D(390), D(290), D(170), D(400)])

    def test_tous_les_cantons(self):
        self.assertEqual(len(REGIONS["CH"]), 26)
        for canton in REGIONS["CH"]:
            for e in ("essence", "diesel", "hybride", "phev", "electrique", "gpl", "gnc"):
                with self.subTest(canton=canton, e=e):
                    self.assertGreaterEqual(_t("CH", canton, energie=e)["annuelle"], 0)                        # données manquantes
                    self.assertGreaterEqual(_t("CH", canton, energie=e, kw=110, cylindree=1998, masse=1500, co2=140, age=8)["annuelle"], 0)


class TaxesEuropeTests(SimpleTestCase):
    def test_portugal(self):
        r = _t("PT", co2=128, cylindree=1498)
        self.assertEqual((_l(r, "isv"), r["annuelle"]), (D("2264.29"), D("148.22")))
        self.assertEqual(_t("PT", co2=110, cylindree=1199)["annuelle"], D("111.46"))
        self.assertEqual(_t("PT", energie="diesel", co2=118, cylindree=1598)["annuelle"], D("158.29"))
        self.assertEqual(_l(_t("PT", co2=128, cylindree=1498, age=4.5, importe=True), "isv"), D("1290.65"))   # − 43 %
        self.assertEqual(_l(_t("PT", co2=90, cylindree=998), "isv"), D("235.37"))

    def test_irlande(self):
        self.assertEqual(_l(_t("IE", prix=30000, co2=119), "vrt"), D(5100))
        self.assertEqual([_l(_t("IE", prix=p, energie="electrique"), "vrt") for p in (40000, 45000, 50000)], [D(0), D(650), D(3500)])
        self.assertEqual([_t("IE", co2=c)["annuelle"] for c in (119, 145, 230)], [D(190), D(270), D(2400)])
        self.assertEqual(_t("IE", co2=145, co2_norme="NEDC", age=10)["annuelle"], D(400))

    def test_danemark(self):
        self.assertEqual(_l(_t("DK", prix=300000, co2=120), "registreringsafgift"), D(258248))
        self.assertEqual(_l(_t("DK", prix=500000, energie="electrique"), "registreringsafgift"), D(48412))
        self.assertEqual([_t("DK", co2=120, energie=e)["annuelle"] for e in ("essence", "diesel")], [D(1520), D(3620)])

    def test_suede(self):
        r = _t("SE", co2=90)
        self.assertEqual((r["annuelle"], r["annuelle_ensuite"], r["annees_avant"]), (D(1965), D(360), 3))
        self.assertEqual(_t("SE", co2=50, energie="diesel")["annuelle"], D(1286))
        s = simuler({"pays": "SE", "prix": 300000, "co2": 90, "annees_detention": 5})
        self.assertEqual(next(p["montant"] for p in s["rapport"]["postes"] if p["code"] == "taxe_annuelle"), D(1965 * 3 + 360 * 2))

    def test_finlande(self):
        self.assertEqual(_l(_t("FI", prix=35000, co2=145), "autovero"), D(5355))
        self.assertEqual(_t("FI", energie="electrique", mma=2000)["annuelle"], D("309.88"))
        self.assertEqual(_t("FI", energie="diesel", co2=120, mma=2000)["annuelle"], D("522.31"))

    def test_norvege(self):
        self.assertEqual(_l(_t("NO", masse=1675, co2=120), "engangsavgift"), D(236215))
        self.assertEqual(_l(_t("NO", masse=2075, energie="electrique"), "engangsavgift"), D(19575))
        self.assertEqual(_l(_t("NO", masse=1675, co2=120, age=5, importe=True), "engangsavgift"), D("118107.50"))
        self.assertEqual(_t("NO", co2=120)["annuelle"], D("2445.50"))


class TaxesEuropeEstTests(SimpleTestCase):
    """Exemples publiés (sources dans taxes_europe_est.py)."""
    def test_pologne_tchequie_slovaquie(self):
        akcyza = lambda e, cc, prix=100000: _l(_t("PL", energie=e, cylindree=cc, prix=prix), "akcyza")  # noqa: E731
        self.assertEqual([akcyza("essence", 1998), akcyza("diesel", 2200), akcyza("hybride", 1798, 80000), akcyza("phev", 1998),
                          akcyza("phev", 2487), akcyza("electrique", 0)], [D(3100), D(18600), D(1240), D(0), D(9300), D(0)])
        self.assertEqual([_l(_t("CZ", euro=e), "emise") for e in (0, 1, 2, 3)], [D(10000), D(5000), D(3000), None])
        sk = lambda kw, e="essence", **p: _l(_t("SK", kw=kw, energie=e, **p), "registracia")  # noqa: E731
        self.assertEqual([sk(150), sk(150, "phev"), sk(150, "electrique"), sk(150, euro=5), sk(150, euro=3), sk(110, age=8, euro=6), sk(85)],
                         [D(200), D(100), D(33), D(250), D(350), D(54), D(33)])

    def test_hongrie_slovenie(self):
        hu = lambda kw, annee: _t("HU", kw=kw, age=2027 - annee - 0.5)["annuelle"]  # noqa: E731
        self.assertEqual([hu(110, 2025), hu(85, 2020), hu(85, 2017), hu(66, 2013), hu(55, 2009)],
                         [D(41800), D(28050), D(21675), D(13530), D(8250)])
        self.assertEqual(_l(_t("SI", co2=130), "dmv"), D(71))
        self.assertEqual(_l(_t("SI", co2=150, co2_norme="NEDC", euro=5, age=9.5, importe=True), "dmv"), D("156.94"))
        self.assertEqual(_t("SI", cylindree=1598)["annuelle"], D(96))

    def test_roumanie_bulgarie(self):
        ro = lambda cc, **p: _t("RO", cylindree=cc, **p)["annuelle"]  # noqa: E731
        self.assertEqual([ro(1598), ro(1968, euro=5), ro(2143, euro=4), ro(999, energie="hybride")], [D(132), D(267), D("974.60"), D(81)])
        bg = lambda kw, annee, euro: _t("BG", kw=kw, euro=euro, age=2027 - annee - 0.5)["annuelle"]  # noqa: E731
        self.assertEqual([bg(81, 2016, 6), bg(66, 2008, 4), bg(140, 2023, 6)], [D("26.11"), D("18.48"), D("94.02")])

    def test_grece_chypre(self):
        gr = lambda co2, **p: _t("GR", co2=co2, **p)["annuelle"]  # noqa: E731
        self.assertEqual([gr(122), gr(130), gr(132), gr(150), gr(215), gr(150, age=10, co2_norme="NEDC")],
                         [D(0), D("83.20"), D("84.48"), D(105), D("402.05"), D("277.50")])
        self.assertEqual(_t("GR", cylindree=1600, age=18)["annuelle"], D(280))
        self.assertEqual([_t("CY", co2=c)["annuelle"] for c in (120, 170, 200)], [D(60), D(250), D(500)])

    def test_estonie(self):
        r = _t("EE", energie="diesel", co2=145, mma=2150, age=5.5, importe=True)
        self.assertEqual((_l(r, "registreerimistasu"), r["annuelle"]), (D("709.20"), D("182.48")))
        r = _t("EE", co2=140, co2_norme="NEDC", mma=1900, age=10.6, importe=True)
        self.assertEqual((_l(r, "registreerimistasu"), r["annuelle"]), (D("476.70"), D("134.41")))
        self.assertEqual(_t("EE", energie="electrique", mma=2600, age=3.8)["annuelle"], D(130))
        self.assertEqual(_t("EE", co2=185, mma=2350)["annuelle"], D("411.50"))

    def test_lettonie_lituanie_monaco(self):
        self.assertEqual([_t("LV", co2=c)["annuelle"] for c in (50, 140, 420)], [D(0), D(99), D(834)])
        lt = lambda co2, e="essence": _l(_t("LT", co2=co2, energie=e), "registracija")  # noqa: E731
        self.assertEqual([lt(130), lt(135), lt(145, "diesel"), lt(205), lt(320), lt(320, "diesel"), lt(320, "gpl")],
                         [D(0), D("21.63"), D("86.52"), D("173.04"), D("389.34"), D("778.68"), D("350.41")])
        self.assertEqual([_t("MC", energie=e)["annuelle"] for e in ("essence", "electrique")], [D(53), D(0)])

    def test_etats_unis(self):
        from particulier.taxes_ameriques import ACHAT, ETATS, TITRE, _base_nebraska, immatriculation
        self.assertEqual((len(ETATS), len(ACHAT), len(TITRE)), (51, 51, 51))
        an = lambda e, n=1, prix=35000, lb=3400, **k: immatriculation(e, n, prix, D(lb), **k)[0].quantize(D("0.01"))  # noqa: E731
        # totaux publiés (calk-usa.com), 35 000 $ et 3 400 lb : première et cinquième année
        for etat, a, b in (("AZ", "597.50", "308.08"), ("ME", "875", "262.50"), ("MA", "817.50", "117.50"), ("WY", "660", "240"), ("MD", "120.50", "120.50"),
                           ("ND", "93", "93"), ("OK", "96", "86"), ("NJ", "59", "46.50"), ("FL", "35.60", "35.60"), ("VT", "91", "91")):
            self.assertEqual((an(etat), an(etat, 5)), (D(a), D(b)), etat)
        for etat, a, b, ecart in (("IA", 364, 364, "0.5"), ("MI", 216, 159, "1")):
            self.assertAlmostEqual(an(etat), D(a), delta=D(ecart))
            self.assertAlmostEqual(an(etat, 5), D(b), delta=D(ecart))
        # mêmes totaux, droits locaux compris : l'écart est le même la première et la cinquième année
        self.assertEqual(D("695.13") - an("CO"), D("204.26") - an("CO", 5))                       # Denver
        self.assertEqual(D("670.50") - an("NE"), D("438.50") - an("NE", 5))                       # Omaha : 50 $
        self.assertEqual(an("CA", prix=30000), D(447))                                            # ridecheckpro.com, 2027
        self.assertEqual(an("MN", prix=40000), D(524))                                            # usvehicletaxcalculator.com, 2027
        self.assertEqual([int(_base_nebraska(x)) for x in (3999, 9000, 10000, 35000, 36000, 250000)], [25, 60, 100, 580, 620, 1900])
        for etat, taxe in (("TX", "2187.50"), ("MN", "2406.25"), ("MD", "2275"), ("IA", "1760"), ("SD", "1400"), ("SC", "500"), ("OR", "175")):
            self.assertEqual(_l(_t("US", f"US-{etat}", 35000), "taxe_vente"), D(taxe))
        self.assertIsNone(_l(_t("US", "US-NH", 35000), "taxe_vente"))
        self.assertEqual(_l(_t("US", "US-CT", 60000), "taxe_vente"), D(4650))
        r = _t("US", "US-CA", 40000, energie="electrique", masse=1800)
        self.assertEqual(r["calendrier"][0], D("582.00"))                                         # 114 + 260 + 208, supplément dès la 2e année
        self.assertEqual(r["calendrier"][1], D(114) + D(234) + D(208) + D(127))
        self.assertEqual(_t("US", "US-TN", 40000, energie="electrique")["annuelle"], D(303))
        s = simuler({"pays": "US", "region": "US-WY", "prix": 35000, "annees_detention": 5, "masse": 1542})
        self.assertEqual(next(x["montant"] for x in s["rapport"]["postes"] if x["code"] == "taxe_annuelle"), D(30 * 5) + D(35000) * D("0.03") * 2)
        for region in ETATS:
            for e in ("essence", "phev", "electrique", "hybride"):
                for age in (0, 3, 12, 30):
                    r = _t("US", region, 20000, energie=e, age=age, masse=1500)
                    self.assertTrue(r["annuelle"] > 0 and len(r["calendrier"]) == 20)

    def test_canada(self):
        from particulier.taxes_canada import PROVINCES, taxe_luxe, tvp_bc
        self.assertEqual(len(PROVINCES), 13)
        tot = lambda prov, prix, **p: sum(l["montant"] for l in _t("CA", "CA-" + prov, prix, **p)["lignes"] if l["code"].startswith("taxe_"))  # noqa: E731
        for prov, total in (("AB", 2000), ("ON", 5200), ("NS", 5600), ("NB", 6000), ("QC", 5990), ("SK", 4400), ("MB", 4800), ("BC", 4800), ("YT", 2000)):
            self.assertEqual(tot(prov, 40000), D(total), prov)                                     # 40 000 $ chez un commerçant (wealthnorth.ca, roadtaxguru.com)
        prive = dict(age=4, vendeur_particulier=True)
        for prov, total in (("AB", 0), ("ON", 2600), ("NS", 2800), ("QC", 1995), ("SK", 1200), ("MB", 1400), ("BC", 2400)):
            self.assertEqual(tot(prov, 20000, **prive), D(total), prov)
        self.assertEqual(tot("SK", 5000, **prive), D(0))
        self.assertEqual([taxe_luxe(x) for x in (100000, 130000, 150000, 200000, 500000)], [D(0), D(6000), D(10000), D(20000), D(50000)])   # legal500.com
        self.assertEqual([int(tvp_bc(x, False, False, JOUR)) for x in (54999, 55000, 56000, 57000, 124999, 125000, 150000)], [7, 8, 9, 10, 10, 15, 20])
        self.assertEqual([int(tvp_bc(x, True, False, JOUR)) for x in (74999, 75000, 76000, 77000)], [7, 8, 9, 10])
        self.assertEqual(int(tvp_bc(60000, True, False, date(2027, 3, 1))), 10)
        self.assertEqual([int(tvp_bc(x, False, True, JOUR)) for x in (60000, 130000, 160000)], [12, 15, 20])
        qc = lambda prix=30000, **p: _t("CA", "CA-QC", prix, **p)["annuelle"]  # noqa: E731
        self.assertEqual([qc(), qc(70000), qc(100000), qc(70000, age=8), qc(energie="electrique"), qc(70000, energie="electrique"), qc(energie="phev")],
                         [D("224.01"), D("299.01"), D("599.01"), D("224.01"), D("349.01"), D("424.01"), D("286.51")])     # annuelauto.ca : 75 $ et 375 $ de luxe
        r = _t("CA", "CA-QC", cylindree=5700)                                                       # autoreco.ca : 282 $ par an pour 5,7 L
        self.assertAlmostEqual(r["annuelle"] - D("224.01"), D(282), delta=D(9))
        self.assertEqual(_l(r, "acquisition"), D(120))
        self.assertEqual([_t("CA", "CA-NB", masse=m)["annuelle"] for m in (1450, 1900, 2500)], [D(117), D(153), D(204)])
        self.assertEqual([_t("CA", "CA-NS", masse=1450, energie=e)["annuelle"] for e in ("essence", "electrique")], [D("88.45"), D("338.45")])

    def test_mexique(self):
        from particulier.taxes_mexique import ENTITES, PLAQUES, decomposer, isan, tenencia
        self.assertEqual((len(ENTITES), len(PLAQUES)), (32, 30))
        self.assertEqual([isan(x) for x in ("370747.40", 400000, 469613, 480000, 600000, 800000)],
                         [D(0), D("4024.86"), D("5765.18"), D("12149.61"), D("26265.90"), D("57925.69")])          # tarif 2027, moitié jusqu'à 469 613,39 $
        self.assertEqual(isan(1200000), D("118921.98"))                                                          # réduction de 7 % au-delà de 1 099 947,05 $
        self.assertEqual(isan(900000, "electrique"), D(0))
        ht, impot, iva = decomposer(600000)
        self.assertAlmostEqual(ht + impot + iva, D(600000), delta=D("0.02"))
        self.assertAlmostEqual(isan(ht), impot, delta=D("0.02"))
        neuve = D(900000) * D("1.16")                                                                            # voiture neuve de 900 000 $ hors IVA (todosobreautos.com)
        for etat, montant in (("CMX", "27000"), ("MEX", "27000"), ("HID", "18900"), ("GUA", "13500"), ("TLA", "10500"), ("BCN", "48280.50"), ("PUE", "0")):
            self.assertAlmostEqual(tenencia(etat, 1, neuve), D(montant), delta=D("0.01"), msg=etat)
        self.assertAlmostEqual(tenencia("HID", 6, D(350000) * D("1.16")), D(2025), delta=D("0.01"))              # berline de 2021 en 2026
        self.assertEqual([tenencia(e, 1, 600000) for e in ("CMX", "MEX", "GUA")][:2], [D(0), D(0)])
        r = _t("MX", "MX-JAL", 400000)
        self.assertEqual((_l(r, "plaques"), r["calendrier"][:2]), (D(2502), [D(0), D(1135)]))
        r = _t("MX", "MX-NLE", 300000, age=3, vendeur_particulier=True)
        self.assertEqual((_l(r, "occasion"), r["annuelle"]), (D(5400), D("4105.85")))                            # rutainteligente.net ; 35 UMA
        self.assertEqual(_l(_t("MX", "MX-QUE", 50000, age=9, vendeur_particulier=True), "occasion"), D(1056))

    def test_donnees_manquantes(self):
        for pays in CALCULS:
            for e in ("essence", "diesel", "hybride", "phev", "electrique", "gpl", "gnc"):
                for age in (0, 3, 8, 15, 25, 45):
                    with self.subTest(pays=pays, e=e, age=age):
                        r = _t(pays, energie=e, age=age, importe=True)
                        self.assertTrue(r["annuelle"] >= 0 and all(l["montant"] >= 0 for l in r["lignes"]))
