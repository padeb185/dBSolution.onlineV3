"""Tests des outils des rapports PDF visuels (métrologie, géométrie, réglages ingénieur)."""
from decimal import Decimal

from django.template.loader import get_template
from django.test import SimpleTestCase
from django.utils import translation

from maintenance.rapport_pdf import graphique_cotes, nombre, signe, somme, vue_dessus


class RapportPdfTests(SimpleTestCase):
    def test_nombres(self):
        with translation.override("fr"):
            self.assertEqual(nombre(Decimal("2.40"), 1, "bar"), "2,4 bar")
            self.assertEqual(signe(Decimal("0.05")), "+0,05°")
            self.assertEqual(signe(Decimal("-1.2")), "-1,20°")
            self.assertEqual(nombre(None), "—")
        self.assertEqual(somme(Decimal("0.05"), Decimal("0.04")), Decimal("0.09"))
        self.assertIsNone(somme(Decimal("0.05"), None))

    def test_vue_dessus(self):
        v = vue_dessus({"avg": [("Carrossage", "-1,20°", "")], "avd": [], "arg": [], "ard": []}, ["Pincement"], [])
        self.assertEqual(len(v["cartouches"]), 4)
        self.assertEqual(v["cartouches"][0]["lignes"][0]["v"], "-1,20°")

    def test_graphique(self):
        g = graphique_cotes([("Cyl. 1", [Decimal("82.51"), Decimal("82.60")])], Decimal("82.49"), Decimal("82.54"),
                            Decimal("82.50"))
        self.assertEqual([p["c"] for p in g["rangs"][0]["points"]], ["ok", "hors"])
        self.assertIsNotNone(g["zone"])
        self.assertIsNone(graphique_cotes([("Cyl. 1", [None])]))

    def test_gabarits(self):
        for t in ("maintenance/pdf/_style.html", "maintenance/pdf/_entete.html", "maintenance/pdf/_signatures.html",
                  "maintenance/pdf/_vue_dessus.html", "maintenance/pdf/_graphique_cotes.html",
                  "geometrie/geometrie_detail_pdf.html", "metrologie_moteur/metrologie_detail_pdf.html",
                  "geometrie_course/reglages_ingenieur_pdf.html", "geometrie_course/geocourse_detail_pdf.html"):
            get_template(t)
