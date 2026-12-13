from decimal import Decimal

from django.template.loader import get_template
from django.test import SimpleTestCase
from django.urls import reverse

from .data import JANTES_ORIGINE
from .data._outils import T, analyser_jante, ch_variante, taille_concerne
from .models import DIAMETRES, FAMILLES_MATIERE, MatiereJante, VoitureJante


class AnalyseTests(SimpleTestCase):
    def test_analyser_jante(self):
        self.assertEqual(analyser_jante("6.5Jx16 ET46"), (Decimal("6.5"), "J", Decimal("16"), 46))
        self.assertEqual(analyser_jante("7Jx16"), (Decimal("7"), "J", Decimal("16"), None))
        self.assertEqual(analyser_jante("8JJx18 ET-5")[3], -5)

    def test_puissance_variante(self):
        self.assertEqual(ch_variante("GTI 2.0 TSI 230"), 230)
        t = T("7.5Jx18 ET51", kw=(162,))
        self.assertTrue(taille_concerne(t, "GTI 2.0 TSI 220"))
        self.assertFalse(taille_concerne(t, "1.4 TSI 150"))
        self.assertTrue(taille_concerne(T("6Jx15 ET43"), "n'importe"))
        self.assertTrue(taille_concerne(T("7Jx17", kw=(999,), variantes=r"^GTI"), "GTI 2.0 TSI 207"))


class DonneesTests(SimpleTestCase):
    def test_donnees_coherentes(self):
        diametres = {d for d, _l in DIAMETRES}
        codes = set()
        for g in JANTES_ORIGINE:
            self.assertTrue(g.source.startswith("http"), g)
            self.assertIn(g.fixation.trous, (3, 4, 5, 6, 8))
            for t in g.tailles:
                l, p, d, et = analyser_jante(t.jante)
                self.assertIn(Decimal(f"{d:.1f}"), diametres, t.jante)
                self.assertIn(t.matiere, MatiereJante.values)
                code = (g.marque, g.modele, g.generation, g.libelle, g.variantes, t.jante)
                self.assertNotIn(code, codes)
                codes.add(code)

    def test_familles(self):
        for m in MatiereJante.values:
            self.assertIn(m, FAMILLES_MATIERE)


class AffichageTests(SimpleTestCase):
    def test_fixation_et_dimension(self):
        j = VoitureJante(nombre_fixations=5, entraxe_mm=Decimal("112"), alesage_mm=Decimal("57.1"),
                         filetage="M14 x 1,5", couple_serrage_nm=120, largeur_av=Decimal("7"), profil="J",
                         diametre_av=Decimal("16"), deport_av=None)
        self.assertEqual(j.fixation, "5x112 – Ø 57,1 – M14 x 1,5 – 120 Nm")
        self.assertEqual(j.dimension_av, "7J x 16")

    def test_urls_et_templates(self):
        reverse("voiture_jantes:recherche_modeles")
        for t in ("list", "detail", "form", "lier", "partials/liens_jantes"):
            get_template(f"voiture_jantes/{t}.html")
