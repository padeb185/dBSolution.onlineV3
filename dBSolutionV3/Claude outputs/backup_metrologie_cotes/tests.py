from django.test import TestCase

# Create your tests here.


from django.test import SimpleTestCase as _SimpleTestCase

from .architecture import architecture_par_defaut


class ArchitectureParDefautTests(_SimpleTestCase):
    def test_cas_courants(self):
        self.assertEqual(architecture_par_defaut("Volkswagen", "EA888-2.0TSI", 4, "TURBO"), "EN_LIGNE")
        self.assertEqual(architecture_par_defaut("Peugeot", "DV6TED4", 4, "TURBO"), "EN_LIGNE")
        self.assertEqual(architecture_par_defaut("BMW", "N54B30", 6, "TURBO"), "EN_LIGNE")
        self.assertEqual(architecture_par_defaut("Audi", "3.0TDI", 6, "TURBO"), "V")
        self.assertEqual(architecture_par_defaut("Nissan", "VR38DETT", 6, "TURBO"), "V")
        self.assertEqual(architecture_par_defaut("Volkswagen", "VR6-2.8", 6, "ATM"), "VR")
        self.assertEqual(architecture_par_defaut("Bentley", "W12_6.0_TwinTurbo", 12, "TURBO"), "W")
        self.assertEqual(architecture_par_defaut("Subaru", "EJ-20", 4, "ATM"), "PLAT")
        self.assertEqual(architecture_par_defaut("Porsche", "9A2-992S", 6, "TURBO"), "PLAT")
        self.assertEqual(architecture_par_defaut("Porsche", "Panamera-EH", 6, "HYB_TE"), "V")
        self.assertEqual(architecture_par_defaut("Mazda", "RX8-1.3-Rotary", 2, "WANKEL"), "ROTATIF")
        self.assertEqual(architecture_par_defaut("Tesla", "Model3", 0, "ELEC"), "SANS")
        self.assertEqual(architecture_par_defaut("Ford", "5.0_Coyote_V8", 8, "ATM"), "V")


class TolerancesConstructeurTests(_SimpleTestCase):
    """Tolérances constructeur de métrologie : par constructeur et par moteur."""

    def test_champs_identiques_a_la_metrologie_et_au_referentiel(self):
        from maintenance.autres_interventions.moteur.metrologie_moteur.models import MetrologieMoteur
        from .models import ToleranceMoteur
        from .tolerances import CHAMPS, CHAMPS_TOLERANCES
        tol_metrologie = {f.name for f in MetrologieMoteur._meta.fields if f.name.startswith("tol_")}
        self.assertEqual({c for c, _l, _g in CHAMPS_TOLERANCES}, tol_metrologie)
        champs_ref = {f.name for f in ToleranceMoteur._meta.fields}
        self.assertTrue(set(CHAMPS) <= champs_ref)
        self.assertTrue(set(CHAMPS) <= {f.name for f in MetrologieMoteur._meta.fields})

    def test_le_code_moteur_prime_sur_le_constructeur(self):
        from decimal import Decimal as D
        from .tolerances import fusionner
        valeurs, origine = fusionner(
            {"tol_segment_feu_min": D("0.20"), "tol_segment_feu_max": D("0.40"), "tol_jeu_piston_max": None},
            {"tol_segment_feu_max": D("0.50"), "tol_jeu_piston_max": D("0.08")},
        )
        self.assertEqual(valeurs["tol_segment_feu_min"], D("0.20"))
        self.assertEqual(origine["tol_segment_feu_min"], "constructeur")
        self.assertEqual(valeurs["tol_segment_feu_max"], D("0.50"))
        self.assertEqual(origine["tol_segment_feu_max"], "moteur")
        self.assertEqual(valeurs["tol_jeu_piston_max"], D("0.08"))

    def test_normalisation_code_moteur(self):
        from .tolerances import normaliser_code
        self.assertEqual(normaliser_code("EA-888"), normaliser_code("ea 888"))
        self.assertEqual(normaliser_code(""), "")


class CotesExactesTests(_SimpleTestCase):
    """Cotes exactes (COTES) : chaque moteur existe dans le référentiel et la cylindrée calculée correspond."""

    # Cylindrée commerciale ≠ cylindrée réelle (AJ20 vendu « 2.0 », 2 099 cm³)
    EXCEPTIONS = {("Jaguar", "AJ-V6-2.0-157ch"),
                  ("Ferrari", "F163_V6_2.9"), ("Ferrari", "F163_V6_2.9_Speciale"), ("Jaguar", "XK-2.4-113ch"), ("Jaguar", "XK-2.4-122ch")}   # 296 : 2 992 cm³ réels

    def test_cotes_coherentes(self):
        from .data.cotes import COTES, cotes_pour, cylindree_cm3
        from .data.moteurs import MOTEURS
        index = {(m, d["code_moteur"]): d for m, liste in MOTEURS.items() for d in liste}
        for (motoriste, code), valeurs in COTES.items():
            d = index.get((motoriste, code))
            self.assertIsNotNone(d, f"{motoriste} {code} absent de moteurs.py")
            self.assertEqual(cotes_pour(motoriste, code, d["cylindree_l"], d["nombre_cylindres"])[:2], valeurs[:2])
            if (motoriste, code) in self.EXCEPTIONS:
                continue
            calcul = cylindree_cm3(valeurs[0], valeurs[1], d["nombre_cylindres"])
            cible = d["cylindree_l"] * 1000
            self.assertLessEqual(abs(calcul - cible), max(60, cible * 0.025), f"{motoriste} {code}")
