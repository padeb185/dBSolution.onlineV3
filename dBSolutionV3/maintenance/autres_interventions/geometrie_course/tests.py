from decimal import Decimal

from django.test import SimpleTestCase
from django.urls import reverse

from .models import GeometrieCourse
from .reglages import tableau_reglages, valeur_affichee


class ReglagesIngenieurTests(SimpleTestCase):
    """Page « Réglages ingénieur » : comparaison des fiches (sans base de données)."""

    def _geo(self, **valeurs):
        return GeometrieCourse(**valeurs)

    def test_valeur_vide_et_choisir(self):
        geo = self._geo(amortisseur_marque="CHOISIR", ingenieur="")
        self.assertEqual(valeur_affichee(geo, "amortisseur_marque"), "")
        self.assertEqual(valeur_affichee(geo, "ingenieur"), "")

    def test_changement_signale(self):
        g1 = self._geo(carrossage_cible_avg=Decimal("-3.00"), cross_cible=Decimal("50"))
        g2 = self._geo(carrossage_cible_avg=Decimal("-3.50"), cross_cible=Decimal("50"))
        sections = tableau_reglages([g1, g2])
        lignes = {l["champ"]: l for s in sections for l in s["lignes"]}
        self.assertTrue(lignes["carrossage_cible_avg"]["cellules"][1]["change"])
        self.assertFalse(lignes["carrossage_cible_avg"]["cellules"][0]["change"])
        self.assertFalse(lignes["cross_cible"]["cellules"][1]["change"])
        # Les lignes vides partout sont omises
        self.assertNotIn("carrossage_cible_ard", lignes)

    def test_url(self):
        url = reverse("geometrie_course:reglages_ingenieur",
                      kwargs={"exemplaire_id": "12345678-1234-5678-1234-567812345678"})
        self.assertIn("reglages-ingenieur", url)


class ConfigurationReglageTests(SimpleTestCase):
    """Essence, lest et aileron : en premier dans la fiche et dans la comparaison des réglages."""

    def test_section_en_premier(self):
        from .reglages import SECTIONS
        titre, champs = SECTIONS[0]
        self.assertEqual(champs[:4], ["carburant_litres", "lest_kg", "lest_position", "lest_position_detail"])
        self.assertIn("aileron_inclinaison", champs)
        tous = [c for _t, cs in SECTIONS for c in cs]
        self.assertEqual(len(tous), len(set(tous)))          # aucun champ en double

    def test_lest_affiche(self):
        from decimal import Decimal
        from .models import GeometrieCourse
        g = GeometrieCourse(lest_kg=Decimal("25.0"), lest_position="PASSAGER", lest_position_detail="fixé au plancher")
        self.assertEqual(g.lest_affiche, "25.0 kg – Emplacement passager – fixé au plancher")
        self.assertTrue(g.configuration_renseignee)
        self.assertFalse(GeometrieCourse().configuration_renseignee)
