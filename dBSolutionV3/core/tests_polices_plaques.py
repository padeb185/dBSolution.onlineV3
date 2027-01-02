from pathlib import Path

from django.conf import settings
from django.template.loader import render_to_string
from django.test import SimpleTestCase

from core.polices_plaques import POLICES, numero_svg, police_plaque
from particulier.plaque import STYLES, plaque_svg
from voiture.voiture_exemplaire.models import NomPays


class PolicesPlaquesTests(SimpleTestCase):
    def test_tous_les_pays_ont_une_police(self):
        for code in [*STYLES, "MC", "US", "CA", "MX"]:
            self.assertTrue(police_plaque(code), code)
        for pays in NomPays:
            if pays.name in POLICES:
                self.assertEqual(police_plaque(pays.value), police_plaque(pays.name), pays.value)
        self.assertEqual(police_plaque("Japon"), "")

    def test_fichiers_et_css(self):
        dossier = Path(settings.BASE_DIR) / "theme" / "static"
        css = (dossier / "styles_suite.css").read_text(encoding="utf-8")
        for police in set(POLICES.values()):
            self.assertTrue((dossier / "plaques" / f"plaque-{police}.woff2").exists(), police)
            self.assertIn(f".plaque-police-{police} ", css)

    def test_gabarit(self):
        for pays, police in (("Allemagne", "fe"), ("Belgique", "din"), ("Monaco", "din"), ("Canada", "amerique")):
            html = render_to_string("maintenance/partials/plaque.html", {"pays_plaque": pays, "immat_plaque": "AB 123"})
            self.assertIn(f"plaque-police-{police}", html)

    def test_svg(self):
        svg = plaque_svg("1-ABC-234", "BE")
        self.assertIn("<path transform", svg)
        self.assertIn(">1-ABC-234</text>", svg)          # texte transparent : recherche dans le PDF
        self.assertIsNone(numero_svg("АБ 1", "BE", 0, 0, 10, "#000"))   # caractère absent : texte Arial

    def test_sceau_div_belge(self):
        def html(pays, numero):
            return render_to_string("maintenance/partials/plaque.html", {"pays_plaque": pays, "immat_plaque": numero})
        for numero in ("1-ABC-234", "Z-ABC-123"):
            self.assertIn('viewBox="0 0 24 36"', html("Belgique", numero))
            self.assertIn("<ellipse", plaque_svg(numero, "BE"))
        for pays, code, numero in (("Belgique", "BE", "ABC-123"), ("France", "FR", "W-123-AB")):
            self.assertNotIn('viewBox="0 0 24 36"', html(pays, numero))
            self.assertNotIn("<ellipse", plaque_svg(numero, code))

    def test_macarons_allemands(self):
        def html(numero, pays="Allemagne"):
            return render_to_string("maintenance/partials/plaque.html", {"pays_plaque": pays, "immat_plaque": numero})
        for numero, cercles in (("HH AB 1234", 3), ("M-X 6", 3), ("WÜ-06131", 1)):   # vignette (2 cercles) + sceau
            self.assertEqual(html(numero).count("<circle cx=\"23\""), cercles, numero)
            self.assertEqual(plaque_svg(numero, "DE").count("<circle cx=\"23\""), cercles, numero)
        self.assertNotIn('viewBox="0 0 46 86"', html("HHAB1234"))
        self.assertNotIn('viewBox="0 0 46 86"', html("HH AB 1234", "Autriche"))
        self.assertIn("plaque-police-fe-eng", html("HSK AB 1234"))
        self.assertNotIn("plaque-police-fe-eng", html("HH AB 1234"))
