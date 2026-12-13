from decimal import Decimal

from django.template.loader import get_template
from django.test import SimpleTestCase
from django.urls import reverse

from .forms import FORMSETS_ZONES, OperationUsinageForm, ZONES
from .models import OPERATIONS, ZONE_DE_OPERATION, OperationUsinage, UsinageMoteur, ZoneUsinage


class OperationsTests(SimpleTestCase):
    def test_codes_uniques_et_zone(self):
        codes = [c for ops in OPERATIONS.values() for c, _l in ops]
        self.assertEqual(len(codes), len(set(codes)))
        self.assertEqual(ZONE_DE_OPERATION["CU_PLANAGE"], ZoneUsinage.CULASSE)
        self.assertEqual(ZONE_DE_OPERATION["BM_CHEMISAGE"], ZoneUsinage.BAS_MOTEUR)
        self.assertEqual(ZONE_DE_OPERATION["PI_PISTONS"], ZoneUsinage.PISTON)

    def test_choix_limites_a_la_zone(self):
        for zone, _p in ZONES:
            form = FORMSETS_ZONES[zone].form()
            codes = {c for c, _l in form.fields["operation"].choices if c}
            self.assertEqual(codes, {c for c, _l in OPERATIONS[zone]})

    def test_autre_exige_une_precision(self):
        form = type("F", (OperationUsinageForm,), {"ZONE": ZoneUsinage.CULASSE})(data={
            "operation": "CU_AUTRE", "statut": "FAIT", "quantite": 1, "prix": "10", "fabricant": "CHOISIR"})
        self.assertFalse(form.is_valid())
        self.assertIn("precision", form.errors)

    def test_libelle(self):
        o = OperationUsinage(operation="BM_REALESAGE", cylindre=2, cote_mm=Decimal("0.500"), quantite=1, prix=Decimal("40"))
        self.assertIn("cyl. 2", o.libelle)
        self.assertIn("0.5 mm", o.libelle)
        self.assertEqual(o.total, Decimal("40.00"))


class CotesTests(SimpleTestCase):
    def test_cylindrees_et_surcote(self):
        u = UsinageMoteur(nombre_cylindres=4, alesage_origine_mm=Decimal("82.500"),
                          alesage_final_mm=Decimal("83.000"), course_mm=Decimal("92.800"))
        self.assertEqual(u.surcote_alesage_mm, Decimal("0.500"))
        self.assertEqual(u.cylindree_origine, Decimal("1984.3"))
        self.assertGreater(u.cylindree_finale, u.cylindree_origine)

    def test_points_attention_planage(self):
        u = UsinageMoteur(planage_culasse_mm=Decimal("0.15"))
        self.assertEqual(u.planage_total_mm, Decimal("0.15"))
        self.assertTrue(any("joint de culasse" in str(p) for p in u.points_attention))


class IntegrationTests(SimpleTestCase):
    def test_type_maintenance_et_urls(self):
        from agenda.liens import URLS_MAINTENANCE
        self.assertIn("USINAGE_MOTEUR", URLS_MAINTENANCE)
        from maintenance.models import Maintenance
        self.assertEqual(Maintenance.TypeMaintenance.USINAGE_MOTEUR, "USINAGE_MOTEUR")
        self.assertTrue(reverse("usinage_moteur:usinage_detail", kwargs={"usinage_id": 1}))

    def test_templates_compilent(self):
        for t in ("usinage_list", "usinage_form", "usinage_detail", "usinage_detail_pdf", "delete_usinage",
                  "_detail_usinage", "_infos_usinage", "_ligne_operation", "_champ"):
            get_template(f"usinage_moteur/{t}.html")
