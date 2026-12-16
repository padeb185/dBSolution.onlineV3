# -*- coding: utf-8 -*-
from types import SimpleNamespace as NS

from django.test import SimpleTestCase

from . import couleurs


def modele(marque, nom, generation, phase, variante="", debut=None, fin=None):
    return NS(voiture_marque=NS(nom_marque=marque), nom_modele=nom, generation=generation, phase=phase,
              nom_variante=variante, annee_debut=debut, annee_fin=fin)


class CouleursOrigineTests(SimpleTestCase):
    def test_referentiel_coherent(self):
        vus = set()
        for c in couleurs._toutes():
            self.assertIn(c.teinte, couleurs.TEINTES, c.code)
            self.assertIn(c.finition, couleurs.FINITIONS, c.code)
            self.assertTrue(c.source.startswith("https://"), c.code)
            self.assertTrue(c.cibles, c.code)
            cle = (c.marque, c.code or c.nom, tuple((t.modele, t.generation, t.phase, t.variantes, t.exclure) for t in c.cibles))
            self.assertNotIn(cle, vus, "doublon")
            vus.add(cle)

    def test_model_3_highland(self):
        codes = [c.code for c in couleurs.chercher(modele("Tesla", "Model 3", "Model 3", "2", "3 Performance 625"))]
        self.assertIn("PB02", codes)
        self.assertNotIn("PMNG", codes)
        self.assertEqual(len(codes), 9)

    def test_annees(self):
        ancien = couleurs.chercher(modele("Tesla", "Model S", "Model S", "1", "S 85 367", 2013, 2016))
        recent = couleurs.chercher(modele("Tesla", "Model S", "Model S", "2", "S 100D 422", 2017, 2021))
        self.assertIn("PMSG", [c.code for c in ancien])
        self.assertNotIn("PMSG", [c.code for c in recent])

    def test_tri_et_json(self):
        res = couleurs.chercher(modele("Tesla", "Model Y", "Model Y", "1", "Y Performance 534"))
        ordre = list(couleurs.TEINTES)
        self.assertEqual([c.teinte for c in res], sorted((c.teinte for c in res), key=ordre.index))
        j = couleurs.en_json(res[0])
        self.assertEqual(set(j) >= {"code", "nom", "teinte", "apercu", "finition_libelle"}, True)
        self.assertEqual(couleurs.chercher(modele("Tesla", "Cybertruck", "Cybertruck", "1", "AWD 608")), [])


class CouleursSubaruTests(SimpleTestCase):
    def test_generations_par_annees(self):
        sk = [c.code for c in couleurs.chercher(modele("Subaru", "Forester", "SK", "1", "2.0 e-Boxer 150", 2018, 2024))]
        sl = couleurs.chercher(modele("Subaru", "Forester", "SL", "1", "2.0 e-Boxer 136", 2025, None))
        sh = couleurs.chercher(modele("Subaru", "Forester", "SH", "1", "2.0 150", 2008, 2012))
        self.assertIn("P8Y", sk)
        self.assertIn("WCH", sk)
        self.assertIn("YFA", [c.code for c in sl])
        self.assertNotIn("YFA", sk)
        self.assertEqual(sh, [])
        bs = [c.code for c in couleurs.chercher(modele("Subaru", "Outback", "BS", "1", "2.5i 175", 2015, 2020))]
        self.assertIn("C1S", bs)
        self.assertNotIn("XAU", bs)

    def test_millesimes_anciens(self):
        gj = [c.code for c in couleurs.chercher(modele("Subaru", "Impreza", "GJ", "1", "1.6i 114", 2012, 2016))]
        self.assertIn("37J", gj)
        tribeca = [c.code for c in couleurs.chercher(modele("Subaru", "Tribeca", "WX", "1", "3.6 258", 2006, 2014))]
        self.assertEqual(sorted(tribeca), sorted(["JV9", "EH3", "EH6", "GE2", "GE8", "H2Q"]))


class CouleursPorscheTests(SimpleTestCase):
    def test_996_carrera_et_turbo(self):
        carrera = {c.code: c for c in couleurs.chercher(modele("Porsche", "911", "996", "1", "Carrera 300", 1997, 2001))}
        turbo = {c.code: c for c in couleurs.chercher(modele("Porsche", "911", "996", "2", "Turbo 420", 2001, 2005))}
        self.assertEqual(carrera["84A"].nom, "Indischrot")
        self.assertEqual(carrera["92U"].nom, "Arktissilber-Metallic")
        self.assertEqual(carrera["92U"].teinte, "argent")
        self.assertEqual(carrera["3C5"].finition, "speciale")
        self.assertIn("3AU", carrera)            # Firnweiß : Carrera 1998-1999 seulement
        self.assertNotIn("3AU", turbo)
        self.assertEqual(turbo["C9Z"].annees, (2002, 2004))
        self.assertEqual(carrera["1A8"].annees, (1999, 2003))

    def test_generations(self):
        b986 = [c.code for c in couleurs.chercher(modele("Porsche", "Boxster", "986", "1", "2.5 204", 1996, 1999))]
        self.assertIn("3AS", b986)               # Blautürkis
        p993 = {c.code: c for c in couleurs.chercher(modele("Porsche", "911", "993", "1", "Carrera 272", 1993, 1995))}
        self.assertEqual(p993["84A"].nom, "Indischrot")   # coquille « inidischrot » corrigée
        self.assertEqual(p993["39R"].finition, "nacree")
        p964 = [c.code for c in couleurs.chercher(modele("Porsche", "911", "964", "1", "Carrera 4 250", 1988, 1994))]
        self.assertIn("80K", p964)
        p997 = couleurs.chercher(modele("Porsche", "911", "997", "1", "Carrera 325", 2004, 2008))
        self.assertTrue(p997 and all(c.code == "" for c in p997))   # catalogues 997 : désignations sans code

    def test_tableaux_anciens(self):
        g = {c.code: c for c in couleurs.chercher(modele("Porsche", "911", "G", "1", "Carrera 3.2 231", 1983, 1989))}
        f = {c.code: c for c in couleurs.chercher(modele("Porsche", "911", "901", "2", "2.4 S 190", 1971, 1973))}
        self.assertEqual(g["027"].nom, "Indischrot")
        self.assertEqual(g["027"].annees, (1974, 1986))
        g2 = {c.code: c for c in couleurs.chercher(modele("Porsche", "911", "G", "2", "SC 204", 1977, 1983))}
        self.assertEqual(g2["451"].autres_noms, "Moccaschwarz")
        self.assertNotIn("451", g)               # 1978-1982 : hors 1983-1989
        self.assertIn("019", f)                  # Gulforange 1972-1973
        self.assertNotIn("019", g)
        self.assertEqual(f["700"].annees, (1972, 1973))
        p924 = {c.code: c for c in couleurs.chercher(modele("Porsche", "924", "924", "1", "2.0 125", 1976, 1985))}
        self.assertEqual(p924["L98Y"].autres_noms, "Atlantic-Metallic")
        self.assertEqual(p924["LY8V"].nom, "Zobel-Metallic")
        p944 = {c.code: c for c in couleurs.chercher(modele("Porsche", "944", "944", "1", "2.5 163", 1982, 1991))}
        self.assertTrue(p944["LO41"].a_verifier)
        self.assertNotIn("92M", p944)

    def test_356(self):
        c = {x.code: x for x in couleurs.chercher(modele("Porsche", "356", "356 C", "1", "1600 C 75", 1963, 1965))}
        self.assertEqual(c["6406"].nom, "Irischgrün")
        self.assertEqual(c["6406"].autres_noms, "Irishgreen")
        self.assertEqual(len(c), 11)
        b = [x.code for x in couleurs.chercher(modele("Porsche", "356 Roadster", "356 B Roadster", "1", "1600 S 90", 1959, 1962))]
        self.assertIn("6003", b)                 # Ätnablau (nuancier 60xx, Roadster inclus)
        self.assertNotIn("6203", b)              # 62xx : Coupé, Hardtop, Cabriolet seulement
        a = {x.code: x for x in couleurs.chercher(modele("Porsche", "356", "356 A", "1", "1600 60", 1955, 1959))}
        self.assertEqual(a["5706"].finition, "metallisee")
        self.assertTrue(a["5706"].a_verifier)

    def test_brochures_sans_code(self):
        p997 = {c.nom: c for c in couleurs.chercher(modele("Porsche", "911", "997", "2", "Carrera S 385", 2008, 2012))}
        self.assertEqual(p997["Aqua Blue Metallic"].code, "")
        self.assertEqual(p997["Aqua Blue Metallic"].annees, (2009, 2011))
        self.assertIn("Arctic Silver Metallic", p997)
        cay = [c.nom for c in couleurs.chercher(modele("Porsche", "Cayenne", "9PA", "2", "S 385", 2007, 2010))]
        gts = [c.nom for c in couleurs.chercher(modele("Porsche", "Cayenne", "9PA", "2", "GTS 405", 2007, 2010))]
        self.assertNotIn("GTS Red", cay)
        self.assertIn("GTS Red", gts)
        gt = {c.nom: c for c in couleurs.chercher(modele("Porsche", "Carrera GT", "980", "1", "5.7 V10 612", 2003, 2006))}
        self.assertEqual(len(gt), 6)
        self.assertEqual(gt["Sealgraumetallic"].teinte, "gris_anthracite")

    def test_914_959(self):
        p914 = {c.code: c for c in couleurs.chercher(modele("Porsche", "914", "914", "1", "1.7 80", 1969, 1976))}
        self.assertEqual(p914["L80E"].nom, "Hellelfenbein")
        self.assertEqual(p914["L80E"].annees, (1972, 1973))
        self.assertTrue(p914["L80E"].a_verifier)
        self.assertEqual(len(p914), 20)
        p959 = {c.code: c for c in couleurs.chercher(modele("Porsche", "959", "959", "1", "2.85 450", 1986, 1988))}
        self.assertEqual(sorted(p959), ["691", "810", "936", "947"])

    def test_718_configurateur(self):
        gts = {c.code: c for c in couleurs.chercher(modele("Porsche", "718 Cayman", "982c", "1", "718 Cayman GTS 4.0 400", 2020, 2025))}
        rs = {c.code: c for c in couleurs.chercher(modele("Porsche", "718 Cayman", "982c", "1", "718 Cayman GT4 RS 500", 2021, 2025))}
        spy = {c.code: c for c in couleurs.chercher(modele("Porsche", "718 Boxster", "982", "1", "718 Spyder RS Weissach 500", 2023, 2025))}
        self.assertEqual(len(gts), 16)
        self.assertEqual(gts["0Q"].nom, "White")
        self.assertEqual(len(rs), 9)
        self.assertNotIn("3H", rs)               # Crayon : pas sur la GT4 RS
        self.assertEqual(len(spy), 10)
        self.assertIn("1H", spy)
        gt4 = couleurs.chercher(modele("Porsche", "718 Cayman", "982c", "1", "718 Cayman GT4 420", 2019, 2023))
        self.assertEqual([c for c in gt4 if c.source.startswith("https://configurator")], [])

    def test_991(self):
        ph1 = {c.nom: c for c in couleurs.chercher(modele("Porsche", "911", "991", "1", "Carrera S 400", 2011, 2015))}
        self.assertIn("Lime Gold Metallic", ph1)
        self.assertEqual(len(ph1), 14)
        t = [c.nom for c in couleurs.chercher(modele("Porsche", "911", "991", "2", "Carrera T 370", 2015, 2019))]
        turbo = {c.nom: c for c in couleurs.chercher(modele("Porsche", "911", "991", "2", "Turbo S 580", 2015, 2019))}
        self.assertIn("Miami Blue", t)
        self.assertIn("Crayon", t)
        self.assertNotIn("Miami Blue", turbo)
        self.assertEqual(turbo["Saffron Yellow Metallic"].finition, "quadricouche")

    def test_718_toutes_variantes(self):
        noms = {"718 Cayman": ["718 Cayman 300", "718 Cayman S 350", "718 Cayman GTS 365", "718 Cayman T 300",
                               "718 Cayman GTS 4.0 400", "718 Cayman GT4 420", "718 Cayman GT4 RS 500",
                               "718 Cayman GT4 RS Weissach 500"],
                "718 Boxster": ["718 Boxster 300", "718 Boxster S 350", "718 Boxster GTS 365", "718 Boxster T 300",
                                "718 Boxster GTS 4.0 400", "718 Spyder 420", "718 Spyder RS 500",
                                "718 Spyder RS Weissach 500"]}
        for mod, variantes in noms.items():
            gen = "982c" if mod == "718 Cayman" else "982"
            for v in variantes:
                with self.subTest(v=v):
                    self.assertTrue(couleurs.chercher(modele("Porsche", mod, gen, "1", v, 2016, 2025)), v)
        spy = [c.nom for c in couleurs.chercher(modele("Porsche", "718 Boxster", "982", "1", "718 Spyder 420", 2019, 2023))]
        self.assertEqual(spy, ["Python Green"])

    def test_992_2(self):
        gts = {c.code: c for c in couleurs.chercher(modele("Porsche", "911", "992", "2", "Carrera GTS T-Hybrid 541", 2024, None))}
        t = {c.code for c in couleurs.chercher(modele("Porsche", "911", "992", "2", "Carrera T 394", 2024, None))}
        gt3 = {c.code for c in couleurs.chercher(modele("Porsche", "911", "992", "2", "GT3 510", 2024, None))}
        base = {c.code: c for c in couleurs.chercher(modele("Porsche", "911", "992", "2", "Carrera S 480", 2024, None))}
        self.assertEqual(len(gts), 17)
        self.assertEqual(gts["6M"].nom, "Provence")
        self.assertNotIn("0L", t)
        self.assertEqual(len(gt3), 12)
        self.assertTrue(base["0Q"].a_verifier)
        rs = {c.code for c in couleurs.chercher(modele("Porsche", "911", "992", "1", "GT3 RS 525", 2019, 2024))}
        self.assertEqual(rs, {"0Q", "A1", "G1", "U2", "G7", "U0"})


class CouleursToyotaTests(SimpleTestCase):
    def test_rav4_xa50(self):
        res = {c.code: c for c in couleurs.chercher(modele("Toyota", "RAV4", "XA50", "1", "2.5 Hybrid 218", 2019, 2025))}
        self.assertEqual(res["040"].nom, "Ice Cap")
        self.assertIn("Super White", res["040"].autres_noms)
        self.assertEqual(res["040"].annees, (2020, 2025))
        self.assertEqual(res["3T3"].finition, "nacree")
        self.assertEqual(res["2QU"].teinte, "autre")
        self.assertEqual(res["6V7"].annees, (2024, 2024))
        self.assertEqual(couleurs.chercher(modele("Toyota", "RAV4", "XA40", "2", "2.5 Hybrid 197", 2016, 2018)), [])

    def test_camry_par_generation(self):
        xv70 = [c.code for c in couleurs.chercher(modele("Toyota", "Camry", "XV70", "1", "2.5 Hybrid 218", 2019, 2024))]
        xv80 = [c.code for c in couleurs.chercher(modele("Toyota", "Camry", "XV80", "1", "2.5 Hybrid 230", 2025, None))]
        self.assertIn("221", xv70)
        self.assertNotIn("795", xv70)
        self.assertIn("795", xv80)
        self.assertEqual(couleurs.chercher(modele("Toyota", "Prius", "XW60", "1", "2.0 PHEV 223", 2023, None))[0].finition
                         in couleurs.FINITIONS, True)


class CouleursHondaLexusCoreennesTests(SimpleTestCase):
    def test_honda(self):
        civic = {c.code: c for c in couleurs.chercher(modele("Honda", "Civic", "EP", "1", "1.6 110", 2001, 2005))}
        self.assertEqual(civic["B92P"].nom, "Nighthawk Black Pearl")
        self.assertEqual(civic["B92P"].annees, (2002, 2004))
        self.assertEqual(civic["NH675M"].annees, (2004, 2004))
        self.assertTrue(civic["B92P"].a_verifier)
        self.assertEqual(couleurs.chercher(modele("Honda", "Civic", "FK7", "1", "1.0 126", 2017, 2022)), [])
        s2000 = [c.code for c in couleurs.chercher(modele("Honda", "S2000", "AP2", "1", "2.2 241", 2004, 2009))]
        self.assertIn("Y65P", s2000)

    def test_lexus_et_partiels(self):
        rx = [c.code for c in couleurs.chercher(modele("Lexus", "RX", "XU10", "1", "RX 300 204", 1998, 2003))]
        self.assertIn("4P3", rx)
        tucson = [c.code for c in couleurs.chercher(modele("Hyundai", "Tucson", "TL", "2", "1.6 T-GDi 177", 2018, 2020))]
        self.assertEqual(sorted(tucson), ["PDW", "WW2"])
        hev = [c.code for c in couleurs.chercher(modele("Hyundai", "Santa Fe", "TM", "2", "1.6 T-GDi Hybrid 230", 2020, 2023))]
        essence = [c.code for c in couleurs.chercher(modele("Hyundai", "Santa Fe", "TM", "2", "2.2 CRDi 202", 2020, 2023))]
        self.assertEqual(hev, ["WW2"])
        self.assertEqual(essence, [])
        self.assertEqual([c.code for c in couleurs.chercher(modele("Mazda", "Mazda CX-5", "KF", "1", "2.0 165", 2017, 2025))], ["46V"])


class CouleursFordTests(SimpleTestCase):
    def test_mustang_et_bronco(self):
        s650 = {c.code: c for c in couleurs.chercher(modele("Ford", "Mustang", "S650", "1", "5.0 V8 GT 446", 2024, None))}
        s550 = [c.code for c in couleurs.chercher(modele("Ford", "Mustang", "S550", "2", "5.0 V8 GT 450", 2018, 2023))]
        self.assertEqual(s650["YZ"].nom, "Oxford White")
        self.assertEqual(s650["YZ"].annees, (2024, 2026))
        self.assertEqual(s650["NL"].finition, "tricouche")
        self.assertIn("AJ", s550)
        self.assertNotIn("AJ", s650)
        bronco = {c.code: c for c in couleurs.chercher(modele("Ford", "Bronco", "U725", "1", "2.7 EcoBoost 335", 2024, None))}
        self.assertEqual(bronco["CW"].annees, (2024, 2025))
        self.assertTrue(couleurs.chercher(modele("Ford", "Escape", "C482", "1", "2.5 PHEV 213", 2019, 2025)))


class CouleursCorvetteJeepTests(SimpleTestCase):
    def test_corvette_et_wrangler(self):
        c8 = {c.code: c for c in couleurs.chercher(modele("Chevrolet Corvette", "Corvette", "C8", "1", "Stingray 6.2 V8 502", 2020, None))}
        c7 = [c.code for c in couleurs.chercher(modele("Chevrolet Corvette", "Corvette", "C7", "1", "Stingray 6.2 V8 466", 2014, 2019))]
        self.assertEqual(c8["GKZ"].annees, (2023, 2027))
        self.assertEqual(c8["G1W"].finition, "tricouche")
        self.assertIn("GXH", c7)
        self.assertNotIn("G1W", c7)
        jl = {c.code: c for c in couleurs.chercher(modele("Jeep", "Wrangler", "JL", "2", "2.0 4xe 380", 2024, None))}
        self.assertEqual(jl["PW7"].nom, "Bright White Clear Coat")
        self.assertEqual(jl["PHT"].annees, (2026, 2026))


class CouleursCamaroChargerTests(SimpleTestCase):
    def test_camaro_et_charger(self):
        camaro = {c.code: c for c in couleurs.chercher(modele("Chevrolet", "Camaro", "6e gén.", "1", "6.2 V8 SS 453", 2016, 2023))}
        self.assertEqual(camaro["GAZ"].annees, (2018, 2021))
        self.assertEqual(camaro["GPA"].annees, (2018, 2018))
        self.assertEqual(camaro["GSK"].finition, "metallisee")
        charger = [c.code for c in couleurs.chercher(modele("Dodge", "Charger", "LB", "1", "3.0 SixPack 420", 2024, None))]
        self.assertEqual(sorted(charger), sorted(["PXJ", "PBJ", "PFP", "PR6", "PB5", "PW7"]))
        self.assertEqual(couleurs.chercher(modele("Dodge", "Charger", "LD", "1", "5.7 V8 370", 2011, 2023)), [])


class CouleursJeepGladiatorGCTests(SimpleTestCase):
    def test_gladiator_et_grand_cherokee(self):
        jt = {c.code: c for c in couleurs.chercher(modele("Jeep", "Gladiator", "JT", "1", "3.6 V6 285", 2019, None))}
        self.assertEqual(jt["PW7"].annees, (2020, 2024))
        self.assertEqual(jt["PRV"].nom, "Snazzberry Pearl Coat")
        wk2 = {c.code: c for c in couleurs.chercher(modele("Jeep", "Grand Cherokee", "WK2", "2", "3.0 CRD 250", 2014, 2021))}
        self.assertEqual(wk2["PRV"].nom, "Velvet Red Pearl Coat")
        self.assertEqual(wk2["PUW"].finition, "metallisee")


class CouleursBrochuresUSTests(SimpleTestCase):
    def test_noms_sans_code(self):
        dt2 = couleurs.chercher(modele("Ram", "1500", "DT", "2", "3.0 Hurricane 426", 2025, None))
        self.assertIn("Forged Blue Metallic", [c.nom for c in dt2])
        self.assertTrue(all(c.code == "" for c in dt2))
        dt1 = [c.nom for c in couleurs.chercher(modele("Ram", "1500", "DT", "1", "5.7 V8 395", 2019, 2024))]
        self.assertIn("Patriot Blue Pearl", dt1)
        esc = {c.nom: c for c in couleurs.chercher(modele("Cadillac", "Escalade", "T1XX", "1", "6.2 V8 426", 2021, None))}
        self.assertEqual(esc["Crystal White Tricoat"].finition, "tricouche")


class CouleursBMWTests(SimpleTestCase):
    def test_listes_de_prix(self):
        f70 = {c.code: c for c in couleurs.chercher(modele("BMW", "Série 1", "F70", "1", "120 170", 2024, None))}
        self.assertEqual(f70["300"].finition, "unie")
        self.assertEqual(f70["475"].nom, "Saphirschwarz metallic")
        self.assertNotIn("490", f70)
        i5 = [c.code for c in couleurs.chercher(modele("BMW", "i5", "G60", "1", "eDrive40 340", 2023, None))]
        self.assertIn("C1M", i5)
        self.assertEqual(couleurs.chercher(modele("BMW", "X5", "G05", "2", "xDrive40d 352", 2023, 2026)), [])


class CouleursBMW2Tests(SimpleTestCase):
    def test_serie_2_par_generation(self):
        coupe = [c.code for c in couleurs.chercher(modele("BMW", "Série 2", "G42", "1", "M240i 374", 2021, None))]
        at = [c.code for c in couleurs.chercher(modele("BMW", "Série 2", "U06", "1", "220i 170", 2022, None))]
        self.assertIn("C6E", coupe)
        self.assertNotIn("C6E", at)
        self.assertIn("C4E", at)
        g22 = {c.code: c for c in couleurs.chercher(modele("BMW", "Série 4", "G22", "1", "420i 184", 2020, None))}
        self.assertTrue(g22["X1E"].a_verifier)


class CouleursBMW3Tests(SimpleTestCase):
    def test_listes_regroupees_et_annees(self):
        g22 = [c for c in couleurs.chercher(modele("BMW", "Série 4", "G22", "1", "420i 184", 2020, None))
               if c.code == "C4H"]
        self.assertEqual(len(g22), 1)
        self.assertIn("Cabrio", g22[0].remarques)
        x4 = {c.code: c for c in couleurs.chercher(modele("BMW", "X4", "G02", "2", "xDrive20i 184", 2021, 2025))}
        self.assertIn("C1M", x4)
        self.assertEqual(x4["C1M"].annees, (2025, None))
        z4 = [c.code for c in couleurs.chercher(modele("BMW", "Z4", "G29", "1", "M40i 340", 2018, 2026))]
        self.assertIn("C7L", z4)


class CouleursBMW4Tests(SimpleTestCase):
    def test_serie_7_bicolores_et_ix_phase_1(self):
        g70 = {c.code: c for c in couleurs.chercher(modele("BMW", "i7", "G70", "1", "xDrive60 544", 2022, None))}
        self.assertEqual(g70["SXK"].finition, "speciale")
        self.assertEqual(g70["SXK"].teinte, "autre")
        ix = {c.code: c for c in couleurs.chercher(modele("BMW", "iX", "I20", "1", "xDrive40 326", 2021, 2025))}
        self.assertEqual(ix["C1M"].annees, (2022, None))
        self.assertTrue(ix["C1M"].a_verifier)


class CouleursMiniTests(SimpleTestCase):
    def test_noms_sans_code(self):
        u25 = {c.nom: c for c in couleurs.chercher(modele("Mini", "Countryman", "U25", "1", "C 170", 2024, None))}
        self.assertIn("Smokey Green", u25)
        self.assertEqual(u25["Smokey Green"].code, "")
        j01 = [c.nom for c in couleurs.chercher(modele("Mini", "Cooper", "J01", "1", "SE 218", 2024, None))]
        f66 = [c.nom for c in couleurs.chercher(modele("Mini", "Cooper", "F66", "1", "C 156", 2024, None))]
        self.assertIn("Ocean Wave Green", j01)
        self.assertEqual(f66, [])


class CouleursVolkswagenTests(SimpleTestCase):
    def test_listini_italiens(self):
        polo = {c.code: c for c in couleurs.chercher(modele("Volkswagen", "Polo", "AW", "2", "1.0 TSI 95", 2021, None))}
        self.assertEqual(polo["2T2T"].finition, "nacree")
        self.assertIn("6UA1", polo["6U6U"].remarques)
        troc = {c.code: c for c in couleurs.chercher(modele("Volkswagen", "T-Roc", "A1", "2", "1.5 TSI 150", 2022, 2025))}
        self.assertEqual(troc["9709"].finition, "mate")
        self.assertTrue(troc["9709"].a_verifier)
        a2 = couleurs.chercher(modele("Volkswagen", "T-Roc", "A2", "1", "1.5 eTSI 150", 2025, None))
        self.assertFalse([c for c in a2 if c.code == "9709"])


class TraductionNomCouleurTests(SimpleTestCase):
    def test_traduction(self):
        from .couleurs.traduction import traduire, traduction_utile
        self.assertEqual(traduire("Nero Daytona", "fr"), "Noir Daytona")
        self.assertEqual(traduire("Nero Daytona", "en"), "Daytona Black")
        self.assertEqual(traduire("Saphirschwarz metallic", "fr"), "Noir Saphir métallisé")
        self.assertEqual(traduire("Dark Blue Mica Pearl Metallic", "it"), "Blu scuro perlato metallizzato")
        # nom déjà dans la langue choisie : pas de seconde version
        self.assertEqual(traduction_utile("Black Opal Pearl", "en"), "")
        self.assertEqual(traduction_utile("Rosso Corsa", "it"), "")
        self.assertEqual(traduction_utile("Mythosschwarz Metallic", "de"), "")
        # sans mot de couleur reconnu, le nom officiel est gardé
        self.assertEqual(traduire("Champagne", "fr"), "Champagne")
        self.assertIn("nom_traduit", couleurs.en_json(couleurs._toutes()[0], "fr"))
