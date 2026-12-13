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
                  ("Ferrari", "F163_V6_2.9"), ("Ferrari", "F163_V6_2.9_Speciale"), ("Jaguar", "XK-2.4-113ch"), ("Jaguar", "XK-2.4-122ch"),   # 296 : 2 992 cm³ réels
                  ("Volvo", "B5252S-144ch"), ("Volvo", "B5252S-170ch"),
                  ("Mazda", "MZR-1.4-80ch"), ("Mazda", "MZR-1.4-84ch"),
                  ("Aston Martin", "AM-L6-3.0-COURSE-255ch"),
                  ("Alfa Romeo", "ALFA-20HP-4.2-49ch"),   # 24 HP / 20-30 HP : 4 084 cm³ réels, référentiel « 4.2 »
                  ("Alfa Romeo", "AR-RL-L6-3.0-56ch")}    # RL Normale « 3 litres » : 2 916 cm³ réels   # DBR1 « 3 litres », 2 922 cm³ réels   # MZR ZJ vendu « 1.4 », 1 348 cm³ réels   # vendu « 2.5 », 2 435 cm³ réels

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


class Lot7CotesTests(_SimpleTestCase):
    """Lot 7 : chaque cote sourcée redonne la cylindrée du référentiel (± 3 %, cylindrées nominales arrondies)."""
    CAS = [
        ("Renault", "RENAULT-F3R-2.0-145ch", 2.0, 4), ("Nissan", "KR15DDT-163ch", 1.5, 3),
        ("Nissan", "KR20DDET-272ch", 2.0, 4), ("Volvo", "B5252S-144ch", 2.435, 5),
        ("Opel", "D15DT-1.5D-105ch", 1.5, 3), ("Alfa Romeo", "MPI-1.8-140ch", 1.8, 4),
        ("Citroën", "I3_1.2L_Turbo", 1.2, 3), ("Honda", "K23-T-243ch", 2.3, 4),
        ("Chrysler", "I6_3.7L_OHV", 3.7, 6), ("Ford", "FF-DURATEC-1.6-155ch", 1.6, 4),
        ("Hyundai", "SIRIUS-1.6-114ch", 1.6, 4),
        # Lot 8
        ("Renault", "RENAULT-16-1.5-79ch", 1.5, 4), ("Opel", "B15XFT-1.5T-140ch", 1.5, 4),
        ("Opel", "Y26SE-2.6V6-195ch", 2.6, 6), ("Mazda", "MZR-1.4-80ch", 1.35, 4), ("Nissan", "BR10-71ch", 1.0, 3),
        ("Nissan", "VR35DDTT-456ch", 3.5, 6), ("Nissan", "ePower-1.5-190ch", 1.5, 3), ("Honda", "LFAE", 2.0, 4),
        ("Honda", "ISUZU-1.7TD-100ch", 1.7, 4), ("Ford", "D-1.8-60ch", 1.8, 4),
        # Lot 9
        ("SsangYong", "D22DTR-2.2-178ch", 2.2, 4), ("SsangYong", "G15GDI-1.5T-163ch", 1.5, 4),
        ("Tata", "REVOTORQ-1.05D-70ch", 1.05, 3), ("Daewoo", "S-TEC_1.0", 1.0, 4),
        ("Isuzu", "G161W-90ch", 1.6, 4),
    ]

    def test_cylindrees(self):
        from .data.cotes import cotes_pour, cylindree_cm3
        for marque, code, litres, cyl in self.CAS:
            d, c, _t, famille = cotes_pour(marque, code, litres, cyl)
            self.assertEqual(famille, "fiche", code)
            self.assertLess(abs(cylindree_cm3(d, c, cyl) - litres * 1000) / (litres * 1000), 0.03, code)


class ToleranceLivreeTests(_SimpleTestCase):
    def test_arrondi_vers_l_interieur(self):
        from .data.tolerances_ref import reference_livree
        ref = reference_livree("Ford", "DV4-1.4-68ch")
        self.assertEqual(str(ref.valeurs["tol_jeu_piston_min"]), "0.17")   # 0,164 publié
        self.assertEqual(str(ref.valeurs["tol_jeu_piston_max"]), "0.19")   # 0,196 publié
        self.assertEqual(str(ref.valeurs["tol_tourillon_diametre_min"]), "49.97")
        self.assertEqual(str(ref.valeurs["tol_chemise_diametre_max"]), "73.71")

    def test_correspondance(self):
        from .data.tolerances_ref import reference_livree
        self.assertEqual(reference_livree("ford", "SIGMA-1.6-100ch").famille, "Duratec-16V (Sigma) 1.6")
        self.assertIsNone(reference_livree("Ford", "SIGMA-1.6-TI-115ch"))      # Ti-VCT : non couvert
        self.assertIsNone(reference_livree("Ford", "R-FORD-SIGMA-1.6-R2-180ch"))
        self.assertIsNone(reference_livree("Renault", "RENAULT-F7R-2.0-KIT-260ch"))  # kit course
        self.assertEqual(reference_livree("Renault", "F7R-150ch").famille, "Renault F7R 2.0 16V")
        self.assertIsNone(reference_livree("Peugeot", "DV6TED4"))
        self.assertEqual(reference_livree("Ford", "ZETEC-2.0-136ch").famille, "Zetec-E 2.0")
        self.assertIsNone(reference_livree("Ford", "ZETEC-2.0-215ch"))
        self.assertEqual(reference_livree("Renault", "K7M-90ch").famille, "Renault K7M 1.6 8V")

    def test_valeurs_coherentes(self):
        from .data.tolerances_ref import REFERENCES, ToleranceLivree
        from .tolerances import CHAMPS
        for _m, _motif, famille, source, valeurs in REFERENCES:
            ref = ToleranceLivree(famille, source, valeurs)
            for champ, v in ref.valeurs.items():
                self.assertIn(champ, CHAMPS, famille)
                if champ.endswith("_min"):
                    self.assertLessEqual(v, ref.valeurs.get(champ[:-4] + "_max", v), f"{famille} {champ}")


class HorsPerimetreTests(_SimpleTestCase):
    """Exclusion du décompte : compétition, préparateurs, rotatifs, moteurs anciens — jamais de valeur inventée."""

    def test_classement(self):
        from .data.cotes import hors_perimetre
        self.assertEqual(hors_perimetre("Ferrari", "F1-FERRARI-V10-3.0-850ch", 3.0, 10, "ESS", 850), "course")
        self.assertEqual(hors_perimetre("Skoda", "R-SKODA-1.6-KIT-175ch", 1.6, 4, "ESS", 175), "course")
        # rotatif sans trochoïde de référence : hors périmètre ; avec (data/wankel.py) : couvert
        self.assertEqual(hors_perimetre("Mazda", "R-13A-126ch", 1.3, 2, "ESS", 126), "rotatif")
        self.assertIsNone(hors_perimetre("Mazda", "R-13B-150ch", 1.3, 2, "ESS", 150))
        self.assertEqual(hors_perimetre("RUF", "RUF-3.6TT-527ch", 3.6, 6, "ESS", 527), "preparateur")
        self.assertEqual(hors_perimetre("Benz", "BENZ-1C-1.7-3ch", 1.7, 1, "ESS", 3), "ancien")

    def test_moteurs_de_serie_non_exclus(self):
        from .data.cotes import hors_perimetre
        self.assertIsNone(hors_perimetre("Maybach", "S560-Maybach-4.0-V8-TT", 4.0, 8, "ESS", 469))
        self.assertIsNone(hors_perimetre("Renault", "K9K", 1.5, 4, "DSL", 110))
        self.assertIsNone(hors_perimetre("Tata", "TATA-DICOR-1.4-70ch", 1.4, 4, "DSL", 70))
        self.assertIsNone(hors_perimetre("Lancia", "Lancia-Appia-1.1", 1.1, 4, "ESS", 48))
        # « 8C » de l'Alfa Romeo (8 cylindres) : pas un rotatif Mazda 8C
        self.assertNotEqual(hors_perimetre("Alfa Romeo", "AR-8C-2.9C-180ch", 2.9, 8, "ESS", 180), "rotatif")


class WankelTests(_SimpleTestCase):
    """Moteurs rotatifs : trochoïde R / e / b sourcée, contrôlée par la cylindrée du référentiel."""

    def test_cylindree_13b(self):
        from .data.wankel import cylindree_wankel_cm3, volume_chambre_cm3
        self.assertAlmostEqual(volume_chambre_cm3(105, 15, 80), 654.7, places=1)
        self.assertAlmostEqual(cylindree_wankel_cm3(105, 15, 80, 2), 1309.4, places=1)
        # NSU KKM 502 : équidistante a = 2 mm → 497,1 cm³ (497,5 annoncés)
        self.assertAlmostEqual(volume_chambre_cm3(100, 14, 67, 2), 497.1, places=1)

    def test_referentiel_coherent(self):
        from .data.moteurs import MOTEURS
        from .data.wankel import cylindree_wankel_cm3, wankel_pour
        trouves = 0
        for motoriste, liste in MOTEURS.items():
            for d in liste:
                r = wankel_pour(motoriste, d["code_moteur"])
                if not r:
                    continue
                trouves += 1
                v = cylindree_wankel_cm3(r[0], r[1], r[2], r[4], r[3])
                cible = d["cylindree_l"] * 1000
                self.assertLessEqual(abs(v - cible), max(60, cible * 0.025), f"{motoriste} {d['code_moteur']}")
        self.assertGreaterEqual(trouves, 15)

    def test_wankel_pour(self):
        from .data.wankel import wankel_pour
        self.assertEqual(wankel_pour("Mazda", "R-RENESIS-231ch")[:5], (105, 15, 80, 0, 2))
        self.assertEqual(wankel_pour("Mazda", "R-8C-REV-170ch")[:3], (120, 17.5, 76))
        self.assertIsNone(wankel_pour("Alfa Romeo", "AR-8C-2.9C-180ch"))
