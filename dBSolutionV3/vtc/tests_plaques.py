"""Mise en forme des plaques dans le module VTC."""
import uuid
from types import SimpleNamespace

from django.template.loader import get_template, render_to_string
from django.test import SimpleTestCase

from vtc.templatetags.vtc_plaques import code_pays_plaque, plaque_pdf


def _vehicule(immat="1-ABC-234", pays="Belgique"):
    ex = SimpleNamespace(immatriculation=immat, pays=pays, region_plaque="", etat_us="", comte_us="",
                         voiture_marque="Toyota", voiture_modele=SimpleNamespace(nom_modele="Corolla"))
    return SimpleNamespace(pk=uuid.uuid4(), voiture_exemplaire=ex, __str__=lambda s: immat)


class PlaquesVTC(SimpleTestCase):
    def test_code_pays(self):
        self.assertEqual(code_pays_plaque("Belgique"), "BE")
        self.assertEqual(code_pays_plaque("Royaume-Uni"), "GB")
        self.assertEqual(code_pays_plaque(""), "")

    def test_plaque_pdf_svg(self):
        svg = plaque_pdf(_vehicule())
        self.assertIn("<svg", svg)
        self.assertIn("1-ABC-234", svg)
        self.assertIn("#8B0000", svg)            # bordure rouge belge

    def test_plaque_pdf_sans_immat(self):
        self.assertEqual(plaque_pdf(_vehicule(immat="")), "")

    def test_partiel_html(self):
        html = render_to_string("vtc/_vehicule.html", {"vv": _vehicule(), "lien": True})
        self.assertIn("1-ABC-234", html)
        self.assertIn("text-[#8B0000]", html)    # plaque belge
        self.assertIn("Corolla", html)
        self.assertIn('href="/', html)
        self.assertEqual(render_to_string("vtc/_vehicule.html", {"vv": None}).strip(), "—")

    def test_gabarits_compilent(self):
        for nom in ("releves", "_chauffeur_corps", "chauffeurs", "_documents_table", "_fiscalite", "rapport",
                    "accueil", "_manquants", "_mois_table", "_groupes_pdf", "rapport_pdf"):
            get_template(f"vtc/{nom}.html")
