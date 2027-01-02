from decimal import Decimal

from django.test import SimpleTestCase

from .models import calcul_cylindree


class CalculCylindreeTests(SimpleTestCase):
    def test_cylindree_depuis_alesage_et_course(self):
        # 4 cylindres, 82,50 × 92,80 mm → 1984,4 cm³ (moteur 2.0 l)
        _, _, cyl = calcul_cylindree(Decimal("82.50"), Decimal("92.80"), None, 4)
        self.assertEqual(cyl, Decimal("1984.3"))

    def test_course_depuis_cylindree(self):
        d, c, _ = calcul_cylindree(Decimal("82.50"), None, Decimal("1984.3"), 4)
        self.assertEqual(c, Decimal("92.80"))

    def test_alesage_depuis_cylindree(self):
        d, c, _ = calcul_cylindree(None, Decimal("92.80"), Decimal("1984.3"), 4)
        self.assertEqual(d, Decimal("82.50"))


class NombrePaliersTests(SimpleTestCase):
    """Manetons / tourillons selon l'architecture."""

    def test_en_ligne_et_a_plat(self):
        from .models import ArchitectureMoteur, nombre_paliers
        self.assertEqual(nombre_paliers(ArchitectureMoteur.EN_LIGNE, 4), (4, 5))
        self.assertEqual(nombre_paliers(ArchitectureMoteur.EN_LIGNE, 6), (6, 7))
        self.assertEqual(nombre_paliers(ArchitectureMoteur.PLAT, 4), (4, 5))
        self.assertEqual(nombre_paliers(ArchitectureMoteur.PLAT, 6), (6, 7))
        self.assertEqual(nombre_paliers(ArchitectureMoteur.VR, 6), (6, 7))

    def test_en_v_et_en_w(self):
        from .models import ArchitectureMoteur, nombre_paliers
        self.assertEqual(nombre_paliers(ArchitectureMoteur.V, 6), (3, 4))
        self.assertEqual(nombre_paliers(ArchitectureMoteur.V, 8), (4, 5))
        self.assertEqual(nombre_paliers(ArchitectureMoteur.V, 12), (6, 7))
        self.assertEqual(nombre_paliers(ArchitectureMoteur.W, 12), (6, 7))
        self.assertEqual(nombre_paliers(ArchitectureMoteur.W, 16), (8, 9))

    def test_cylindres_du_maneton(self):
        from .models import ArchitectureMoteur, cylindres_du_maneton
        self.assertEqual(cylindres_du_maneton(ArchitectureMoteur.EN_LIGNE, 4, 2), "2")
        self.assertEqual(cylindres_du_maneton(ArchitectureMoteur.V, 8, 1), "1 / 5")
        self.assertEqual(cylindres_du_maneton(ArchitectureMoteur.W, 12, 6), "6 / 12")


class TauxCompressionTests(SimpleTestCase):
    def test_taux(self):
        from .models import taux_compression
        # 500 cm³ par cylindre, 50 cm³ de volume mort → 11 : 1
        self.assertEqual(taux_compression(Decimal("500"), Decimal("50")), Decimal("11.00"))
        self.assertIsNone(taux_compression(None, Decimal("50")))
        self.assertIsNone(taux_compression(Decimal("500"), None))


class WankelMetrologieTests(SimpleTestCase):
    """Moteur rotatif : paliers de l'arbre excentrique, cylindrée de la trochoïde, contrôles par rotor."""

    def test_paliers_rotatif(self):
        from .models import ArchitectureMoteur, nombre_paliers
        self.assertEqual(nombre_paliers(ArchitectureMoteur.ROTATIF, 2), (2, 2))
        self.assertEqual(nombre_paliers(ArchitectureMoteur.ROTATIF, 3), (3, 2))

    def test_cylindree_trochoide(self):
        from .models import ArchitectureMoteur, MetrologieMoteur
        m = MetrologieMoteur(architecture=ArchitectureMoteur.ROTATIF, nombre_cylindres=2,
                             wankel_rayon_generateur=Decimal("105"), wankel_excentricite=Decimal("15"),
                             wankel_largeur=Decimal("80"))
        self.assertEqual(m.cylindree_wankel(), Decimal("1309.4"))
        m.calculer_cylindree()
        self.assertEqual(m.cylindree_cm3, Decimal("1309.4"))
        self.assertIsNone(m.alesage_mesure)

    def test_controles_rotor(self):
        from .models import ArchitectureMoteur, MesureRotor, MetrologieMoteur, StatutCote
        m = MetrologieMoteur(architecture=ArchitectureMoteur.ROTATIF, nombre_cylindres=2,
                             tol_jeu_lateral_rotor_min=Decimal("0.12"), tol_jeu_lateral_rotor_max=Decimal("0.18"),
                             tol_apex_hauteur_min=Decimal("7.00"))
        r = MesureRotor(metrologie=m, numero=1, stator_largeur_1=Decimal("80.05"), stator_largeur_2=Decimal("80.02"),
                        rotor_largeur=Decimal("79.85"), apex_1_hauteur=Decimal("7.50"), apex_2_hauteur=Decimal("6.90"))
        self.assertEqual(r.stator_largeur_ecart, Decimal("0.03"))
        self.assertEqual(r.jeu_lateral, Decimal("0.17"))
        self.assertEqual(r.apex_hauteur_min, Decimal("6.90"))
        statuts = {c["libelle"]: c["statut"] for c in r.controles()}
        self.assertEqual(statuts["Jeu latéral rotor / flasques"], StatutCote.OK)
        self.assertEqual(statuts["Segment d'apex : hauteur mini"], StatutCote.HORS)


class PistonChemiseTests(SimpleTestCase):
    """Chemise et piston : 3 hauteurs × 2 axes, jeux par repère et jeu de jupe."""

    def _cylindre(self, chemise, piston, **tol):
        from .models import REPERES, MesureCylindre, MetrologieMoteur
        d = lambda v: None if v is None else Decimal(v)  # noqa: E731
        return MesureCylindre(metrologie=MetrologieMoteur(**{k: Decimal(v) for k, v in tol.items()}), numero=1,
                              **{f"chemise_{r}": d(v) for r, v in zip(REPERES, chemise)},
                              **{f"piston_{r}": d(v) for r, v in zip(REPERES, piston)})

    def test_jeux(self):
        from .models import StatutCote
        c = self._cylindre(["82.52", "82.55", "82.51", "82.53", "82.51", "82.52"],
                           ["82.20", "82.30", None, "82.45", "82.35", "82.47"],
                           tol_jeu_piston_min="0.03", tol_jeu_piston_max="0.07")
        self.assertEqual(c.jeux_mesures, [Decimal("0.32"), Decimal("0.25"), None, Decimal("0.08"), Decimal("0.16"), Decimal("0.05")])
        self.assertEqual((c.jeu_piston_min, c.jeu_piston_max), (Decimal("0.04"), Decimal("0.08")))      # jupe = bas, axe B
        self.assertEqual((c.piston_ovalisation, c.piston_conicite), (Decimal("0.12"), Decimal("0.17")))
        self.assertEqual((c.chemise_ovalisation, c.chemise_conicite), (Decimal("0.03"), Decimal("0.03")))
        hors = [str(x["libelle"]) for x in c.controles() if x["statut"] == StatutCote.HORS]
        self.assertEqual(hors, ["Jeu piston / chemise maxi"])                                            # jeux par hauteur : indicatifs

    def test_jeu_negatif_signale_sans_tolerance(self):
        c = self._cylindre(["82.50"] * 6, [None, None, None, "82.52", None, None])
        self.assertEqual(c.nombre_hors_tolerance, 1)
        self.assertIsNone(c.jeu_piston_min)

    def test_sans_piston(self):
        c = self._cylindre(["82.50"] * 6, [None] * 6)
        self.assertEqual(c.jeux_mesures, [None] * 6)
        self.assertEqual(c.nombre_hors_tolerance, 0)
