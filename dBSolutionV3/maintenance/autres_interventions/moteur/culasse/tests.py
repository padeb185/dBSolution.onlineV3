"""Déphasage d'arbre à cames : catalogue, choix par marque et pistes de diagnostic."""
from decimal import Decimal as D
from types import SimpleNamespace
from unittest import TestCase

from . import dephasage as P


def controle(**kw):
    base = dict(diag_symptomes=[], diag_codes_defaut="", diag_huile="NON_CONTROLE", diag_grille="NON_CONTROLE",
                diag_test_actif="NON_FAIT", diag_calage="NON_CONTROLE", diag_resistance_electrovanne=None,
                diag_angle_admission_consigne=None, diag_angle_admission_mesure=None,
                diag_angle_echappement_consigne=None, diag_angle_echappement_mesure=None, diag_pression_huile=None)
    base.update(kw)
    return SimpleNamespace(**base)


def texte(c):
    return " ".join(str(t) for _n, t in P.analyser(c))


class DephasageTests(TestCase):
    def test_catalogue_coherent(self):
        codes = [s["code"] for s in P.SYSTEMES]
        self.assertEqual(len(codes), len(set(codes)))
        for s in P.SYSTEMES:
            self.assertIn(s["type"], P.TYPES)
            self.assertIn(s["arbres"], P.ARBRES)
            self.assertLessEqual(len(s["code"]), 30)
            for m in s["marques"]:
                self.assertEqual(m, P.normaliser(m))

    def test_systemes_par_marque(self):
        codes = lambda m: [s["code"] for s in P.systemes_de_la_marque(m)]
        self.assertIn("HONDA_VTEC", codes("Honda"))
        self.assertIn("BMW_DOUBLE_VANOS", codes("BMW"))
        self.assertEqual(codes("PORSCHE")[:2], ["PORSCHE_VARIOCAM", "PORSCHE_VARIOCAM_PLUS"])
        self.assertIn("PSA_VTI", codes("Citroën"))
        self.assertIn("VAG_PALETTES", codes("Škoda"))
        self.assertEqual(codes("Tesla"), [])

    def test_choix_tous_presents(self):
        for marque in ("BMW", "Tesla", ""):
            plats = [c for _g, v in P.choix_pour_marque(marque) if isinstance(v, list) for c, _l in v]
            self.assertEqual(sorted(plats), sorted(s["code"] for s in P.SYSTEMES))

    def test_huile_avant_dephaseur(self):
        t = texte(controle(diag_huile="BAS", diag_test_actif="AUCUN"))
        self.assertIn("Corriger d'abord l'huile", t)
        self.assertNotIn("probablement usé", t)

    def test_dephaseur_apres_controles(self):
        t = texte(controle(diag_huile="OK", diag_grille="PROPRE", diag_calage="OK", diag_test_actif="BLOQUE"))
        self.assertIn("probablement usé", t)

    def test_codes(self):
        self.assertIn("chaîne ou la courroie", texte(controle(diag_codes_defaut="P0011, p0016")))
        self.assertIn("connecteur", texte(controle(diag_codes_defaut="P0010/P0020")))
        self.assertIn("pressostat", texte(controle(diag_codes_defaut="P1259")))

    def test_mesures(self):
        self.assertIn("court-circuit", texte(controle(diag_resistance_electrovanne=D("0.2"))))
        self.assertIn("coupée", texte(controle(diag_resistance_electrovanne=D("9999"))))
        t = texte(controle(diag_angle_admission_consigne=D("20"), diag_angle_admission_mesure=D("8.5")))
        self.assertIn("11,5°", t)

    def test_rien_ou_en_ordre(self):
        self.assertEqual(P.analyser(controle()), [])
        self.assertFalse(P.diagnostic_saisi(controle()))
        self.assertEqual([n for n, _t in P.analyser(controle(diag_test_actif="OK"))], ["ok"])
