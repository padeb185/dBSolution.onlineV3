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
        self.assertEqual(ch_variante("1.2 PureTech 130 EAT8"), 130)
        self.assertEqual(ch_variante("e-208 136"), 136)
        self.assertEqual(ch_variante("e-Traveller 136 75 kWh"), 136)
        self.assertEqual(ch_variante("i3 170 94Ah"), 170)
        self.assertIsNone(ch_variante("e-308 GT"))
        self.assertEqual(ch_variante("600 D 25"), 25)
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
            self.assertIn(g.fixation.trous, (1, 3, 4, 5, 6, 8))
            for t in g.tailles:
                l, p, d, et = analyser_jante(t.jante)
                self.assertIn(Decimal(f"{d:.1f}"), diametres, t.jante)
                self.assertIn(t.matiere, MatiereJante.values)
                code = (g.marque, g.modele, g.generation, g.libelle, g.variantes, t.jante, t.jante_ar)
                self.assertNotIn(code, codes)
                codes.add(code)

    def test_familles(self):
        for m in MatiereJante.values:
            self.assertIn(m, FAMILLES_MATIERE)


    def test_longueurs_champs(self):
        """Aucune valeur du référentiel ne dépasse la longueur des champs texte (sinon erreur PostgreSQL)."""
        from .management.commands.create_jantes_origine import valeurs_jante
        limites = {f.name: f.max_length for f in VoitureJante._meta.fields if getattr(f, "max_length", None)}
        trop_longs = set()
        for g in JANTES_ORIGINE:
            for t in g.tailles:
                for champ, valeur in valeurs_jante(g, t).items():
                    if champ in limites and isinstance(valeur, str) and len(valeur) > limites[champ]:
                        trop_longs.add((g.marque, g.modele, g.generation, champ, valeur))
        self.assertFalse(trop_longs, trop_longs)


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


class TriMarqueTests(SimpleTestCase):
    def test_marque_constructeur_et_modele_sans_marque(self):
        from .models import FabricantJante
        from .views import affichage_marque, cle_tri_jante
        a = VoitureJante(fabricant=FabricantJante.CONSTRUCTEUR_OEM, nom_modele="BMW M M3 E92", diametre_av=Decimal("18"))
        a.marque_oem = "BMW M"
        b = VoitureJante(fabricant=FabricantJante.CONSTRUCTEUR_OEM, nom_modele="Audi A3 8V", diametre_av=Decimal("16"))
        b.marque_oem = "Audi"
        c = VoitureJante(fabricant="BBS", nom_modele="CH-R", diametre_av=Decimal("19"))
        c.marque_oem = "Volkswagen"
        jantes = sorted((affichage_marque(j) for j in (a, b, c)), key=cle_tri_jante)
        self.assertEqual([(j.marque_affichee, j.modele_affiche) for j in jantes],
                         [("Audi", "A3 8V"), ("BBS", "CH-R"), ("BMW M", "M3 E92")])
        self.assertEqual(c.marque_constructeur_nom, "")

