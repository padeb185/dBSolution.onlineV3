# -*- coding: utf-8 -*-
from decimal import Decimal
from types import SimpleNamespace as NS

from django.test import SimpleTestCase

from . import specs


class _Vide:
    def all(self):
        return []


def modele(marque, nom, generation, phase, variante):
    return NS(voiture_marque=NS(nom_marque=marque), nom_modele=nom, generation=generation, phase=phase,
              nom_variante=variante, moteurs=_Vide())


class SpecsConstructeurTests(SimpleTestCase):
    def test_referentiel_coherent(self):
        for s in specs._toutes():
            self.assertTrue(s.source.startswith("https://"), s)
            for cle, _l, _c in specs.ANGLES:
                p = getattr(s, cle)
                if p:
                    self.assertEqual(len(p), 3, (s.modele, cle))
                    self.assertLessEqual(p[0], p[1], (s.modele, cle))
                    self.assertLessEqual(p[1], p[2], (s.modele, cle))

    def test_model3_highland_performance(self):
        perf = specs.chercher(modele("Tesla", "Model 3", "Model 3", "2", "3 Performance 625"))
        self.assertEqual(len(perf), 1)
        self.assertEqual(perf[0].carrossage_av[1], Decimal("-0.90"))
        base = specs.chercher(modele("Tesla", "Model 3", "Model 3", "2", "3 Grande Autonomie 498"))
        self.assertEqual(len(base), 1)
        self.assertEqual(base[0].carrossage_av[1], Decimal("-0.50"))

    def test_phase_et_marque(self):
        self.assertEqual(specs.chercher(modele("Tesla", "Roadster", "Roadster", "1", "Roadster 248")), [])
        propulsion = specs.chercher(modele("Tesla", "Model S", "Model S", "1", "S 85 367"))
        self.assertEqual([s.libelle for s in propulsion], ["suspension pneumatique", "suspension à ressorts, propulsion"])
        integrale = specs.chercher(modele("Tesla", "Model S", "Model S", "2", "S P100D 772"))
        self.assertEqual([s.libelle for s in integrale],
                         ["suspension pneumatique", "suspension à ressorts, transmission intégrale"])
        self.assertEqual(len(specs.chercher(modele("Tesla", "Model S", "Model S", "3", "S Plaid 1020"))), 1)
        self.assertEqual(specs.chercher(modele("BMW", "Model S", "Model S", "3", "")), [])
        self.assertEqual(specs.chercher(None), [])

    def test_cybertruck_suspension(self):
        rwd = specs.chercher(modele("Tesla", "Cybertruck", "Cybertruck", "1", "Long Range RWD 367"))
        awd = specs.chercher(modele("Tesla", "Cybertruck", "Cybertruck", "1", "AWD 608"))
        self.assertEqual([s.libelle for s in rwd], ["suspension à ressorts"])
        self.assertEqual([s.libelle for s in awd], ["suspension pneumatique"])

    def test_kia_et_model_y_juniper(self):
        ev6 = specs.chercher(modele("Kia", "EV6", "CV", "1", "RWD 229"))
        self.assertEqual(len(ev6), 1)
        self.assertEqual(ev6[0].angle_pivot[1], Decimal("13.59"))
        self.assertEqual(specs.chercher(modele("Kia", "EV6", "CV", "2", "RWD 229")), [])
        juniper = specs.chercher(modele("Tesla", "Model Y", "Model Y", "2", "Y Performance 625"))
        self.assertEqual([s.carrossage_ar[1] for s in juniper], [Decimal("-1.32")])

    def test_hyundai(self):
        ix35 = specs.chercher(modele("Hyundai", "ix35", "LM", "2", "1.7 CRDi 116"))
        self.assertEqual(len(ix35), 1)
        self.assertEqual(ix35[0].chasse[1], Decimal("4.02"))
        self.assertEqual(specs.chercher(modele("Hyundai", "i30", "GD", "2", "1.6 CRDi 110")), [])

    def test_porsche(self):
        rs = specs.chercher(modele("Porsche", "911", "993", "1", "Carrera RS 300"))
        self.assertEqual([s.libelle for s in rs], ["Carrera RS (M002 / M003)"])
        self.assertEqual(rs[0].carrossage_av[1], Decimal("-1.000"))
        self.assertEqual(rs[0].chasse, (Decimal("4.833"), Decimal("5.333"), Decimal("5.583")))
        gt3 = specs.chercher(modele("Porsche", "911", "996", "2", "GT3 381"))
        self.assertEqual([s.libelle for s in gt3], ["GT3 (millésime 2004)"])
        self.assertEqual(specs.chercher(modele("Porsche", "911", "992", "1", "Carrera 385")), [])
        for s in specs.chercher(modele("Porsche", "718 Cayman", "982c", "1", "718 Cayman GT4 RS 500")):
            self.assertTrue(s.a_verifier)
        weissach = specs.chercher(modele("Porsche", "718 Boxster", "982", "1", "718 Spyder RS Weissach 500"))
        self.assertEqual([s.libelle for s in weissach], ["GT4 RS / Spyder RS"])
        self.assertEqual([s.libelle for s in specs.chercher(modele("Porsche", "718 Cayman", "982c", "1",
                                                                      "718 Cayman T 300"))],
                         ["châssis PASM Sport −20 mm (de série)"])
        self.assertEqual([s.libelle for s in specs.chercher(modele("Porsche", "718 Boxster", "982", "1",
                                                                      "718 Boxster S 350"))],
                         ["si châssis PASM Sport −20 mm (option)"])

    def test_tableau(self):
        s = specs.chercher(modele("Tesla", "Model Y", "Model Y", "1", "Y Grande Autonomie 514"))[0]
        g = NS(specs_constructeur=specs.en_json(s), carrossage_avant_gauche=Decimal("-0.40"),
               carrossage_avant_droit=Decimal("-1.20"), carrossage_arriere_gauche=None, carrossage_arriere_droit=None,
               chasse_gauche=None, chasse_droite=None, pincement_avant_gauche=None, pincement_avant_droit=None,
               pincement_arriere_gauche=None, pincement_arriere_droit=None, poussee_arriere=None, angle_pivot=None)
        lignes = specs.tableau(g)
        par_champ = {l["champ"]: l for l in lignes if l["champ"]}
        self.assertTrue(par_champ["carrossage_avant_gauche"]["ok"])
        self.assertFalse(par_champ["carrossage_avant_droit"]["ok"])
        self.assertIsNone(par_champ["chasse_gauche"]["ok"])
        ecart = [l for l in lignes if not l["champ"]][0]
        self.assertEqual(ecart["mesure"], Decimal("0.80"))
        self.assertFalse(ecart["ok"])  # 0,80° > 0,60° admis
        self.assertEqual(specs.tableau(NS(specs_constructeur={})), [])


class ReglagesOrigineTests(SimpleTestCase):
    def test_correspond(self):
        s = specs.chercher(modele("Tesla", "Model 3", "Model 3", "2", "3 Performance 625"))[0]
        self.assertTrue(specs.correspond(s, modele("Tesla", "Model 3", "Model 3", "2", "3 Performance 625")))
        self.assertFalse(specs.correspond(s, modele("Tesla", "Model 3", "Model 3", "2", "3 Propulsion 283")))
        self.assertFalse(specs.correspond(s, None))

    def test_rendu_pages(self):
        from unittest import mock
        from django.template.loader import render_to_string
        from django.test import RequestFactory
        from . import vues_specs
        fiches = specs._toutes()
        requete = RequestFactory().get("/")
        requete.user = mock.Mock()
        lignes = [{"index": 0, "spec": fiches[0], "variantes": ["A", "B", "C", "D"], "nb_atelier": 1,
                   "source": vues_specs._type_source(fiches[0])}]
        with mock.patch("django.template.defaulttags.URLNode.render", return_value="/x/"):
            html = render_to_string("geometrie/reglages_origine_liste.html", {
                "lignes": lignes, "marques": ["Tesla"], "marque": "", "q": "", "atelier_seul": False,
                "total": len(fiches), "request": requete})
            self.assertIn(fiches[0].modele, html)
            donnees = specs.en_json(fiches[0])
            angles = [{"libelle": lib, "min": None, "nominal": None, "max": None, "ecart": None}
                      for _c, lib, _ch in specs.ANGLES]
            html = render_to_string("geometrie/reglages_origine_detail.html", {
                "index": 0, "spec": fiches[0], "angles": angles, "variantes": [], "atelier": [],
                "autres": [(1, fiches[1])], "source": "constructeur", "request": requete})
            self.assertIn(fiches[0].source, html)
            self.assertTrue(donnees)
