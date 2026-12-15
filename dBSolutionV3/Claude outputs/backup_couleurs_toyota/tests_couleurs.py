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
