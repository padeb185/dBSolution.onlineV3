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
            cle = (c.marque, c.code, tuple((t.modele, t.generation, t.phase) for t in c.cibles))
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
