# -*- coding: utf-8 -*-
"""Estimations de l'indépendant des pays européens ajoutés en 2027 : exemples publiés et cas recalculés."""
from decimal import Decimal as D

from django.test import SimpleTestCase

from .independant_pays import estimation, module_pays
from .independant_pays.base import bareme_effectif


def res(produits, charges=0):
    return {"produits": D(produits), "charges": D(charges), "benefice": D(produits) - D(charges), "postes": []}


def est(pays, produits, charges=0, options=None, annee=2027):
    return estimation(module_pays(pays), res(produits, charges), options or {}, {}, annee, "€")


class IndependantEuropeTests(SimpleTestCase):
    def test_autriche(self):
        from .independant_pays.at import impot_tarif, svs
        b27 = bareme_effectif(module_pays("AT"), 2027)[0]
        b26 = bareme_effectif(module_pays("AT"), 2026)[0]
        self.assertEqual(impot_tarif(D(40000), b27), D("7253.20"))                  # exemple de finonur.com
        base, _l, total, gfb = svs(D(40000), b26)                                   # exemple 2026 de finonur.com
        self.assertEqual((base, gfb), (D("2894.53"), D("4578.79")))
        self.assertEqual(est("AT", 0)["cotisations"], D("1936.80"))                 # minimum publié : 161,40 € par mois

    def test_irlande(self):
        """Tableau du Budget 2027 (Department of Finance), indépendant seul : impôt, PRSI, USC arrondis à l'euro."""
        from .independant_pays.ie import usc
        b = bareme_effectif(module_pays("IE"), 2027)[0]
        for brut, impot, prsi, charge in ((25000, 750, 1097, 320), (50000, 6450, 2194, 1017), (100000, 26450, 4388, 4015),
                                          (125000, 36450, 5484, 6765), (175000, 56450, 7678, 12265)):
            e = est("IE", brut)
            with self.subTest(brut=brut):
                self.assertEqual(usc(D(brut), b).quantize(D(1)), charge)
                self.assertEqual(e["cotisations"].quantize(D(1)), prsi)
                self.assertEqual((e["impot"] - usc(D(brut), b)).quantize(D(1)), impot)
        self.assertEqual(est("IE", 12000)["cotisations"], D(650))

    def test_portugal(self):
        from .independant_pays.pt import irs
        b = bareme_effectif(module_pays("PT"), 2027)[0]
        self.assertEqual(irs(D(20000), b), D("3203.53"))                            # 20 000 × 23,6 % − 1 516,50 (arrondi)
        self.assertAlmostEqual(irs(D("23256.97"), b), D("3972.16"), delta=D("0.10"))    # 2 000 € × 14, literaciafinanceira.pt
        e = est("PT", 30000, options={"activite": "ART151"})
        self.assertEqual(e["cotisations"], D(4494))                                 # exemple de calculadoracapital.pt
        self.assertEqual(e["base"], D(21006))                                       # 22 500 − (4 494 − 3 000)
        e = est("PT", 40000, options={"activite": "ART151"})                        # 15 % = 6 000 : 1 256,97 € non justifiés
        self.assertEqual(e["base"], D("30000") - (D(5992) - 4000) + D("1256.97"))
        self.assertEqual(est("PT", 200000, options={"activite": "ART151"})["cotisations"], D("17114.90"))    # 1 426,24 € par mois

    def test_danemark(self):
        e = est("DK", 500000, options={"kommuneskat": "23.39"}, annee=2026)         # Copenhague 2026, selvstaendigskat.dk : 168 158 kr.
        self.assertAlmostEqual(e["cotisations"] + e["impot"], D(168158), delta=D(1))
        # 2027 : 40 000 + 12,01 % × 404 300 + 25,07 % × (404 300 − 63 750 − 3 200)
        self.assertEqual(est("DK", 500000)["impot"], D("48556.43") + D("84573.65"))
        # skatteloft : 25,07 + 12,01 + 7,5 = 44,58 %, soit 0,01 % de moins sur la mellemskat
        lignes = {l["libelle"]: l["montant"] for s in est("DK", 800000)["calcul"].sections for l in s["lignes"]}
        self.assertEqual(lignes["Mellemskat (après skatteloft)"], (D(736000 - 659900) * D("0.0749")).quantize(D("0.01")))

    def test_suede(self):
        """Tableau 2026 de norman.finance."""
        for benefice, avgifter, impot in ((200000, 32205, 18568), (300000, 50182, 34328), (400000, 71910, 52094), (500000, 93638, 70283),
                                          (600000, 115365, 88473), (750000, 147956, 122613), (1000000, 202275, 201246)):
            with self.subTest(benefice=benefice):
                e = est("SE", benefice, annee=2026)
                self.assertAlmostEqual(e["cotisations"], D(avgifter), delta=D(1))
                self.assertAlmostEqual(e["impot"], D(impot), delta=D(2))

    def test_finlande(self):
        from .independant_pays.fi import impot_etat, tyotulovahennys
        b = bareme_effectif(module_pays("FI"), 2027)[0]
        self.assertEqual([impot_etat(D(x), b) for x in (22700, 33600, 41400, 53800)],
                         [D("2869.28"), D("4940.28"), D("7299.78"), D("11422.78")])                      # vero.fi
        x = D(44000) * D("0.945")                                                                       # exemple d'arvento.fi : 10 520 €
        self.assertAlmostEqual(impot_etat(x, b) + x * D("0.076"), D(10520), delta=D(1))
        self.assertEqual([tyotulovahennys(D(x), b) for x in (10000, 38000, 48000, 90000)], [D(1800), D(3660), D(3460), D(3255)])
        e = est("FI", 30000, options={"tyotulo": "9758.84"})
        self.assertEqual(e["cotisations"], D("2381.16") + D("108.32"))                                  # YEL : helsinginrevisor.fi
        self.assertEqual(est("FI", 30000, options={"tyotulo": "9758.84", "aloittava": True})["cotisations"], D("1857.30") + D("108.32"))

    def test_pologne(self):
        """Exemples 2027 de madrydochod.pl : impôt + składka zdrowotna."""
        def total(produits, charges, **options):
            e = est("PL", produits, charges, options=options)
            return e["impot"] + e["cotisations"] - D("1904.66") * 12
        self.assertAlmostEqual(total(120000, 12000), D(14280), delta=D(1))
        self.assertAlmostEqual(total(250000, 25000, forme="RYCZALT", taux_ryczalt="12"), D(36626), delta=D(1))
        # liniowy : 200 000 − 22 855,92 = 177 144,08 ; 4,9 % = 8 680,06 ; 19 % de 168 464
        e = est("PL", 200000, options={"forme": "LINIOWY"})
        self.assertEqual((e["cotisations"], e["impot"]), (D("22855.92") + D("8680.06"), D(32008)))
        self.assertEqual(est("PL", 20000, options={"zus": "START"})["cotisations"], D(5346))

    def test_tchequie(self):
        """Tableau 2027 d'osvc.dashboard.cz (forfait de 60 %)."""
        for recettes, impot, cot in ((500000, 0, 63372 + 41856), (1500000, 59160, 96360 + 41856)):
            e = est("CZ", recettes, options={"frais": "60"})
            self.assertEqual((e["impot"], e["cotisations"]), (D(impot), D(cot)))
        self.assertEqual(est("CZ", 100000, options={"secondaire": True})["cotisations"], D(6750))

    def test_slovaquie(self):
        from .independant_pays.sk import nezdanitelna
        b = bareme_effectif(module_pays("SK"), 2027)[0]
        self.assertEqual(nezdanitelna(D(36000), b), D("3233.35"))                                       # bezucto.sk
        e = est("SK", 48000, 10000, options={"forfait": True})                                          # uctujto.sk : 18 739 et 1 881 €
        self.assertAlmostEqual(D(28000) - e["cotisations"], D(18739), delta=D(1))
        self.assertAlmostEqual(e["impot"], D(1881), delta=D(1))
        self.assertEqual(est("SK", 5000)["cotisations"], (D("322.22") + D("129.60")) * 12)              # 972 € × 33,15 %, arrondi en une fois

    def test_hongrie(self):
        e = est("HU", 12000000)                                                                         # kore-tax.hu
        self.assertEqual((e["impot"], e["cotisations"]), (D(677700), D(1107040) + D(777920)))
        self.assertEqual(est("HU", 0, options={"qualifie": False})["cotisations"], D(109305) * 12)      # taxo.hu

    def test_slovenie(self):
        from .independant_pays.si import frais_normirani, olajsava
        e = est("SI", 50000, options={"normiran": True})
        self.assertEqual(e["impot"], D(2000))                                                           # exemple de normiranec.com
        self.assertEqual(e["cotisations"], (D("656.95") + D("39.36")) * 12)                             # minimum prévu : 696,30 € (esimplee.com)
        self.assertEqual([frais_normirani(x, True) for x in (12500, 30000, 50000)], [D(10000), D(17000), D(17000)])
        self.assertEqual(frais_normirani(80000, False), D(48000))
        b = bareme_effectif(module_pays("SI"), 2027)[0]
        self.assertEqual([olajsava(D(x), b) for x in (10000, 20000)], [D("16300.85"), D("5897.54")])
        # 45 000 € : base 2 812,50 €, cotisations (1 130,63 + 39,36) × 12 = 14 039,88 ; imposable 25 062,58
        self.assertEqual((est("SI", 60000, 15000)["cotisations"], est("SI", 60000, 15000)["impot"]), (D("14039.88"), D("5483.61")))

    def test_croatie(self):
        e = est("HR", 60000, 15000)
        self.assertEqual(e["cotisations"], D("6166.68"))                                                # mojobrt.hr
        self.assertEqual(e["impot"], D("6326.66"))                                                      # 20 % de 45 000 − 6 166,68 − 7 200
        for recettes, impot, mois in ((11300, "203.40", "316.24"), (40000, "720", "316.24"), (45000, "1800", "355.77"), (60000, "3240", "395.30")):
            e = est("HR", recettes, options={"pausalni": True})
            self.assertEqual(e["impot"], D(impot))
            self.assertAlmostEqual(e["cotisations"] / 12, D(mois), delta=D("0.02"))
        e = est("HR", 60000, options={"pausalni": True, "secondaire": True})
        self.assertEqual(e["cotisations"], D("1267.11") + D("422.37") + D("1267.11"))                    # mojobrt.hr

    def test_roumanie(self):
        e = est("RO", 100000, 19750)                                                                    # just-ideas.ro
        self.assertEqual((e["cotisations"], e["impot"], e["net"]), (D(12975) + D(8025), D(5925), D(53325)))
        self.assertEqual(est("RO", 100000)["impot"], D("7702.50"))                                      # birouldigital.ro : 77 025 lei imposables
        self.assertEqual(est("RO", 120000)["cotisations"], D(25950) + D(12000))
        self.assertEqual([est("RO", 10000)["cotisations"], est("RO", 10000, options={"salarie": True})["cotisations"]], [D(2595), D(1000)])
        self.assertEqual(est("RO", 5000, 9000)["cotisations"], D(0))

    def test_bulgarie(self):
        self.assertEqual(est("BG", 0)["cotisations"], D("183.48") * 12)                                 # osigurovki.bg
        self.assertEqual(est("BG", 0, options={"ozm": True})["cotisations"], D("206.58") * 12)          # euroready.bg
        e = est("BG", 36000)                                                                            # 27 000 € : 2 250 € × 27,8 %
        self.assertEqual((e["cotisations"], e["impot"]), (D(7506), D("1949.40")))
        self.assertEqual(est("BG", 60000, options={"frais": "ET"})["impot"], D("7799.04"))              # 15 % de 60 000 − 2 400 × 27,8 % × 12

    def test_chypre(self):
        e = est("CY", 40000)
        self.assertEqual(e["cotisations"], D("4442.20") + D(1600) + D("133.80"))                        # 514,62 € par semaine en 2027
        b = bareme_effectif(module_pays("CY"), 2027)[0]
        self.assertEqual([(b.n("base_hebdo") * D(k)).quantize(D("0.01")) for k in ("1.50", "2.20", "4.45")],
                         [D("350.88"), D("514.62"), D("1040.94")])                                     # minimums publiés (dilosi.tax, table SIS)
        # cyprustaxlife.com : 40 000 € assurés → 6 640 € et 1 600 € ; déduction limitée à 8 000 €, impôt sur 32 000 €
        e = est("CY", 40000, options={"revenu_assure": D(40000) / 52})
        self.assertAlmostEqual(e["cotisations"], D(8240) + D(200), delta=D("0.02"))
        self.assertEqual(e["impot"], D(2000))

    def test_malte(self):
        e = est("MT", 40000)
        self.assertEqual((e["impot"], e["cotisations"]), (D(6600), D("4479.28")))                       # fratch.io
        self.assertEqual(est("MT", 20000)["cotisations"], D(3000))
        self.assertEqual(est("MT", 5000)["cotisations"], D("1931.80"))
        self.assertEqual(est("MT", 900)["cotisations"], D(0))
        self.assertEqual([est("MT", x, options={"ta22": True})["impot"] for x in (8000, 15000)], [D(800), D(1200)])
        # montants « subtract » publiés pour 2027 : impôt = revenu × taux − montant
        for t, r, m in (("single", 25, 3400), ("married", 25, 4550), ("parent", 25, 3700), ("married1", 25, 6000), ("married2", 25, 8600),
                        ("parent1", 25, 4850), ("parent2", 25, 6950)):
            self.assertEqual(est("MT", 50000, options={"bareme": t})["impot"], D(50000) * r / 100 - m)
        self.assertEqual(est("MT", 80000)["impot"], D(80000) * 35 / 100 - 9400)

    def test_estonie(self):
        e = est("EE", 40000)                                                                            # companyforbusiness.ee
        self.assertEqual((e["cotisations"], e["impot"], e["net"]), (D("9924.81"), D("4768.54"), D("25306.65")))
        self.assertEqual(est("EE", 13300, options={"sans_minimum": True})["cotisations"], D(3300))      # palgakulu.ee
        self.assertEqual(est("EE", 5000)["cotisations"], D("312.18") * 12)
        self.assertEqual(est("EE", 30000, options={"konto": True, "sammas": "2"})["impot"], D(6600))

    def test_lettonie(self):
        for mois, montant in ((800, "80.00"), (820, "254.77"), (1500, "322.77")):                       # irskaidrs.lv
            self.assertEqual(est("LV", mois * 12)["cotisations"], D(montant) * 12)
        # 2026 pour le même bénéfice : VSAOI 314,35 € par mois, minimum 6 600 € ; écart d'IIN publié : 86,97 €
        iin_2026 = (D(18000) - D("314.35") * 12 - 6600) * D("0.255")
        self.assertAlmostEqual(iin_2026 - est("LV", 18000)["impot"], D("86.97"), delta=D("0.01"))
        self.assertEqual(est("LV", 30000, options={"regime": "mun"})["impot"], D(7500))

    def test_lituanie(self):
        e = est("LT", 30000)                                                                            # grynai.lt
        self.assertEqual((e["impot"], e["cotisations"], e["net"]), (D(1190), D("2366.28") + D("1319.22"), D("25124.50")))
        self.assertEqual(est("LT", 12000)["net"], D("9590.69"))                                         # saskaitos.lt
        from .independant_pays.lt import credit_gpm
        b = bareme_effectif(module_pays("LT"), 2027)[0]
        self.assertEqual([credit_gpm(D(x), b) for x in (20000, 42500, 60000)], [D(3000), D(0), D(0)])

    def test_net(self):
        for pays in ("AT", "IE", "PT", "DK", "SE", "FI", "PL", "CZ", "SK", "HU", "SI", "HR", "RO", "BG", "CY", "MT", "EE", "LV", "LT"):
            e = est(pays, 60000, 15000)
            self.assertEqual(e["net"], D(45000) - e["cotisations"] - e["impot"], pays)
            self.assertTrue(e["sources"] and e["regime"])
