from decimal import Decimal, ROUND_HALF_UP
from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.utils.translation import gettext_lazy as _
from maintenance.autres_interventions.moteur.admission.models import TAUX_HORAIRE_CHOICES
from core.pays import pays_tenant_defaut
from maintenance.choices import MarqueAmortisseur, TVAConfig, RouesSerrageEtat
from utils.mixin import TechnicienMixin
from maintenance.models import Maintenance


class MoyenMesureHauteur(models.TextChoices):
    LASER = "LASER", _("Laser")
    JAUGE = "JAUGE", _("Jauge de hauteur")
    REGLE = "REGLE", _("Règle / mètre")
    AUTRE = "AUTRE", _("Autre")


class UnitePincement(models.TextChoices):
    DEGRES = "DEGRES", _("Degrés (°)")
    MINUTES = "MINUTES", _("Minutes d'angle (′)")
    MM = "MM", _("Millimètres (mm)")


class ReferenceClics(models.TextChoices):
    FERME = "FERME", _("Position fermée (dur)")
    OUVERT = "OUVERT", _("Position ouverte (souple)")


class TypeRessort(models.TextChoices):
    LINEAIRE = "LINEAIRE", _("Linéaire")
    PROGRESSIF = "PROGRESSIF", _("Progressif")
    DOUBLE = "DOUBLE", _("Double raideur")


class TypeRessortRappel(models.TextChoices):
    AUCUN = "AUCUN", _("Aucun")
    HELPER = "HELPER", _("Helper (rattrapage de jeu)")
    TENDER = "TENDER", _("Tender (double raideur)")


class DiagonaleCross(models.TextChoices):
    AVG_ARD = "AVG_ARD", _("AVG + ARD (cross classique)")
    AVD_ARG = "AVD_ARG", _("AVD + ARG (wedge circuit ovale)")


COINS = [("avg", _("AVG")), ("avd", _("AVD")), ("arg", _("ARG")), ("ard", _("ARD"))]
COINS_AV = [("avg", _("AVG")), ("avd", _("AVD"))]
G = Decimal("9.80665")
DIAGONALES = {"AVG_ARD": (("avg", "ard"), ("avd", "arg")), "AVD_ARG": (("avd", "arg"), ("avg", "ard"))}


def _q(x, pas="0.1"):
    return Decimal(x).quantize(Decimal(pas), rounding=ROUND_HALF_UP)


def calcul_pesee(v, avec_pilote=False, poids_pilote=None, cross_cible=None, diagonale="AVG_ARD",
                 raideur_av=None, raideur_ar=None, levier_av=None, levier_ar=None):
    """
    Répartition des masses à partir des 4 poids de roue v = {"avg", "avd", "arg", "ard"} (kg) :
    total, % avant / arrière, % gauche / droite, cross (diagonale choisie, en % et en kg), diagonale opposée,
    écart à la cible et masse à faire passer d'une diagonale à l'autre.

    Réglage de précharge estimé (« jacking ») : châssis supposé rigide, barres anti-roulis déconnectées ;
    raideur à la roue = raideur du ressort × rapport de levier² ; monter la précharge d'un coin de δ (à la roue)
    charge ce coin et le coin opposé en diagonale de F = δ × K et décharge les deux autres de F, avec
    1/K = Σ 1/raideur à la roue des 4 coins (quatre ressorts en série). La diagonale gagne donc 2F.
    Réglage au ressort (écrou de précharge) = δ × rapport de levier. Estimation : à vérifier par une nouvelle pesée.
    """
    if any(v.get(c) is None for c, _l in COINS):
        return None
    v = {c: Decimal(v[c]) for c, _l in COINS}
    total = sum(v.values(), Decimal("0"))
    if total <= 0:
        return None

    def pct(x):
        return _q(x * 100 / total)

    diag, opposee = DIAGONALES.get(diagonale or "AVG_ARD", DIAGONALES["AVG_ARD"])
    cross_kg = v[diag[0]] + v[diag[1]]
    oppose_kg = v[opposee[0]] + v[opposee[1]]
    cross = pct(cross_kg)
    res = {
        "coins": v,
        "total": total,
        "avant": v["avg"] + v["avd"], "arriere": v["arg"] + v["ard"],
        "gauche": v["avg"] + v["arg"], "droite": v["avd"] + v["ard"],
        "pct_avant": pct(v["avg"] + v["avd"]), "pct_arriere": pct(v["arg"] + v["ard"]),
        "pct_gauche": pct(v["avg"] + v["arg"]), "pct_droite": pct(v["avd"] + v["ard"]),
        "diagonale": "+".join(c.upper() for c in diag), "diagonale_opposee": "+".join(c.upper() for c in opposee),
        "cross": cross, "cross_oppose": pct(oppose_kg),
        "cross_kg": cross_kg, "cross_oppose_kg": oppose_kg, "ecart_diagonales_kg": cross_kg - oppose_kg,
        "sans_pilote": (total - Decimal(poids_pilote)) if avec_pilote and poids_pilote else None,
        "cible": None, "ecart": None, "transfert_kg": None, "transfert_abs": None, "a_charger": "",
        "a_la_cible": None, "reglage": None,
    }
    if cross_cible is None:
        return res
    cible = Decimal(cross_cible)
    ecart = cross_kg * 100 / total - cible                   # calculé sur les valeurs exactes (pas arrondies)
    transfert = _q(cible * total / 100 - cross_kg)          # > 0 : charger la diagonale du cross
    res.update({"cible": cible, "ecart": _q(ecart), "transfert_kg": transfert, "transfert_abs": abs(transfert),
                "a_la_cible": abs(ecart) < Decimal("0.15"),
                "a_charger": " + ".join(c.upper() for c in (diag if transfert > 0 else opposee))})
    if res["a_la_cible"] or not raideur_av or not raideur_ar:
        return res
    mr_av = Decimal(levier_av or 1)
    mr_ar = Decimal(levier_ar or 1)
    k_roue = {"av": Decimal(raideur_av) * mr_av * mr_av, "ar": Decimal(raideur_ar) * mr_ar * mr_ar}   # N/mm
    if k_roue["av"] <= 0 or k_roue["ar"] <= 0:
        return res
    k = 1 / (2 / k_roue["av"] + 2 / k_roue["ar"])
    force = abs(transfert) * G / 2                           # N à chaque roue
    delta_roue = force / k                                   # mm, mesuré à la roue
    charger = diag if transfert > 0 else opposee             # coins à monter (précharge +)
    alleger = opposee if transfert > 0 else diag             # ou coins à descendre (précharge −)
    res["reglage"] = {
        "k_jacking": _q(k), "delta_roue": _q(delta_roue),
        "ressort_av": _q(delta_roue * mr_av), "ressort_ar": _q(delta_roue * mr_ar),
        "monter": [c.upper() for c in charger], "descendre": [c.upper() for c in alleger],
    }
    return res


class PositionLest(models.TextChoices):
    PASSAGER = "PASSAGER", _("Emplacement passager")
    PLANCHER_AVG = "PLANCHER_AVG", _("Plancher avant gauche")
    PLANCHER_AVD = "PLANCHER_AVD", _("Plancher avant droit")
    PLANCHER_ARG = "PLANCHER_ARG", _("Plancher arrière gauche")
    PLANCHER_ARD = "PLANCHER_ARD", _("Plancher arrière droit")
    CENTRE = "CENTRE", _("Centre / tunnel")
    COFFRE = "COFFRE", _("Coffre / arrière")
    AUTRE = "AUTRE", _("Autre")


class TypeEpreuve(models.TextChoices):
    CIRCUIT = "CIRCUIT", _("Circuit")
    RALLYE = "RALLYE", _("Rallye")
    COTE = "COTE", _("Course de côte")
    AUTRE = "AUTRE", _("Autre")


class EtatPiste(models.TextChoices):
    SEC = "SEC", _("Sec")
    HUMIDE = "HUMIDE", _("Humide")
    PLUIE = "PLUIE", _("Pluie")
    MIXTE = "MIXTE", _("Mixte / séchant")
    NEIGE = "NEIGE", _("Neige / glace")


class DirectionVent(models.TextChoices):
    N = "N", _("Nord")
    NE = "NE", _("Nord-Est")
    E = "E", _("Est")
    SE = "SE", _("Sud-Est")
    S = "S", _("Sud")
    SO = "SO", _("Sud-Ouest")
    O = "O", _("Ouest")
    NO = "NO", _("Nord-Ouest")


def _choix_circuits():
    from .lieux import choix_circuits
    return choix_circuits()


def _choix_rallyes():
    from .lieux import choix_rallyes
    return choix_rallyes()


def _choix_pays_rallyes():
    from .lieux import choix_pays_rallyes
    return choix_pays_rallyes()


class GeometrieCourse(TechnicienMixin, models.Model):
    pays = models.CharField(
        max_length=5,
        choices=TVAConfig.PAYS_CHOICES,
        default=pays_tenant_defaut,
        verbose_name=_("Pays"),
    )

    maintenance = models.ForeignKey(
        Maintenance,
        on_delete=models.CASCADE,
        related_name="geometrie_course",
        verbose_name=_("Maintenance"),
        null=True,
        blank=True
    )

    voiture_exemplaire = models.ForeignKey(
        "voiture_exemplaire.VoitureExemplaire",
        on_delete=models.CASCADE,
        related_name="geometrie_course",
        verbose_name=_("Véhicule"),
        null=True,
        blank=True
    )

    kilometres_chassis = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres chassis")
    )

    kilometrage_geometrie = models.PositiveIntegerField(
        verbose_name=_("Kilométrage au moment du contrôle"),
    )

    kilometres_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        editable=False,
        verbose_name=_("Kilomètres rollback")
    )

    kilometres_boite = models.PositiveIntegerField(default=0, null=True, blank=True)

    kilometres_boite_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres rollback boite")
    )

    kilometres_moteur = models.PositiveIntegerField(default=0, null=True, blank=True)

    kilometres_moteur_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres rollback moteur")
    )

    kilometres_embrayage = models.PositiveIntegerField(default=0, null=True, blank=True)

    kilometres_embrayage_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres rollback embrayage")
    )

    kilometrage_variation = models.PositiveIntegerField(
        default=0,
        editable=False,
        verbose_name=_("Variation du kilométrage"),
    )

    # ======================================================
    # FICHE DE RÉGLAGE COURSE (setup)
    # Coins : AVG / AVD / ARG / ARD — « avant » = avant la géométrie,
    # « cible » = réglage demandé par l'ingénieur, « apres » = après la géométrie
    # ======================================================

    # --- Pilote / conditions de pesée ---
    poids_pilote = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True,
                                       verbose_name=_("Poids du pilote équipé (kg)"))
    pesee_avec_pilote = models.BooleanField(default=True, verbose_name=_("Pesée avec pilote (ou lest équivalent)"))
    carburant_litres = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True,
                                           verbose_name=_("Quantité d'essence pour le réglage (L)"),
                                           help_text=_("Carburant à bord pendant les pesées et le réglage."))
    # --- Lest ---
    lest_kg = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True,
                                  validators=[MinValueValidator(Decimal("0"))], verbose_name=_("Lest (kg)"))
    lest_position = models.CharField(max_length=20, blank=True, default="", choices=PositionLest.choices,
                                     verbose_name=_("Position du lest"))
    lest_position_detail = models.CharField(max_length=120, blank=True, default="",
                                            verbose_name=_("Position du lest – précision"),
                                            help_text=_("Ex. 30 cm en avant de l'axe arrière, fixé au plancher."))
    ingenieur = models.CharField(max_length=120, blank=True, verbose_name=_("Ingénieur / préparateur"))

    # --- Balance : pesée de chaque roue (kg) ---
    poids_avant_avg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Poids AVG avant géométrie (kg)"))
    poids_avant_avd = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Poids AVD avant géométrie (kg)"))
    poids_avant_arg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Poids ARG avant géométrie (kg)"))
    poids_avant_ard = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Poids ARD avant géométrie (kg)"))
    poids_apres_avg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Poids AVG après géométrie (kg)"))
    poids_apres_avd = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Poids AVD après géométrie (kg)"))
    poids_apres_arg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Poids ARG après géométrie (kg)"))
    poids_apres_ard = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Poids ARD après géométrie (kg)"))

    # --- Hauteur de caisse (mm) ---
    moyen_mesure_hauteur = models.CharField(max_length=10, choices=MoyenMesureHauteur.choices,
                                            default=MoyenMesureHauteur.LASER,
                                            verbose_name=_("Mesure de la hauteur de caisse"))
    point_mesure_hauteur = models.CharField(max_length=100, blank=True, verbose_name=_("Point de mesure"),
                                            help_text=_("Ex. : bas de caisse, plancher, axe de roue…"))
    hauteur_avant_avg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur AVG avant géométrie (mm)"))
    hauteur_avant_avd = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur AVD avant géométrie (mm)"))
    hauteur_avant_arg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur ARG avant géométrie (mm)"))
    hauteur_avant_ard = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur ARD avant géométrie (mm)"))
    hauteur_cible_avg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur AVG cible ingénieur (mm)"))
    hauteur_cible_avd = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur AVD cible ingénieur (mm)"))
    hauteur_cible_arg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur ARG cible ingénieur (mm)"))
    hauteur_cible_ard = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur ARD cible ingénieur (mm)"))
    hauteur_apres_avg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur AVG après géométrie (mm)"))
    hauteur_apres_avd = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur AVD après géométrie (mm)"))
    hauteur_apres_arg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur ARG après géométrie (mm)"))
    hauteur_apres_ard = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur ARD après géométrie (mm)"))

    # --- Carrossage (°) ---
    carrossage_avant_avg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage AVG avant géométrie (°)"))
    carrossage_avant_avd = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage AVD avant géométrie (°)"))
    carrossage_avant_arg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage ARG avant géométrie (°)"))
    carrossage_avant_ard = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage ARD avant géométrie (°)"))
    carrossage_cible_avg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage AVG cible ingénieur (°)"))
    carrossage_cible_avd = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage AVD cible ingénieur (°)"))
    carrossage_cible_arg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage ARG cible ingénieur (°)"))
    carrossage_cible_ard = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage ARD cible ingénieur (°)"))
    carrossage_apres_avg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage AVG après géométrie (°)"))
    carrossage_apres_avd = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage AVD après géométrie (°)"))
    carrossage_apres_arg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage ARG après géométrie (°)"))
    carrossage_apres_ard = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage ARD après géométrie (°)"))

    # --- Chasse (°) — train avant ---
    chasse_avant_avg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Chasse AVG avant géométrie (°)"))
    chasse_avant_avd = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Chasse AVD avant géométrie (°)"))
    chasse_cible_avg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Chasse AVG cible ingénieur (°)"))
    chasse_cible_avd = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Chasse AVD cible ingénieur (°)"))
    chasse_apres_avg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Chasse AVG après géométrie (°)"))
    chasse_apres_avd = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Chasse AVD après géométrie (°)"))

    # --- Pincement (+) / ouverture (−) ---
    unite_pincement = models.CharField(max_length=10, choices=UnitePincement.choices, default=UnitePincement.DEGRES,
                                       verbose_name=_("Unité du pincement"))
    pincement_avant_avg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement AVG avant géométrie"))
    pincement_avant_avd = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement AVD avant géométrie"))
    pincement_avant_arg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement ARG avant géométrie"))
    pincement_avant_ard = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement ARD avant géométrie"))
    pincement_cible_avg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement AVG cible ingénieur"))
    pincement_cible_avd = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement AVD cible ingénieur"))
    pincement_cible_arg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement ARG cible ingénieur"))
    pincement_cible_ard = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement ARD cible ingénieur"))
    pincement_apres_avg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement AVG après géométrie"))
    pincement_apres_avd = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement AVD après géométrie"))
    pincement_apres_arg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement ARG après géométrie"))
    pincement_apres_ard = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement ARD après géométrie"))

    # --- Réglages ingénieur : amortisseurs (nombre de clics) ---
    amortisseur_marque = models.CharField(max_length=255, choices=MarqueAmortisseur.choices,
                                          default=MarqueAmortisseur.CHOISIR, verbose_name=_("Marque des amortisseurs"))
    amortisseur_modele = models.CharField(max_length=120, blank=True, verbose_name=_("Modèle des amortisseurs"))
    reference_clics = models.CharField(max_length=10, choices=ReferenceClics.choices, default=ReferenceClics.FERME,
                                       verbose_name=_("Clics comptés depuis"))
    compression_clics_avg = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression AVG (clics)"))
    compression_clics_avd = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression AVD (clics)"))
    compression_clics_arg = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression ARG (clics)"))
    compression_clics_ard = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression ARD (clics)"))
    compression_hv_clics_avg = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression haute vitesse AVG (clics)"))
    compression_hv_clics_avd = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression haute vitesse AVD (clics)"))
    compression_hv_clics_arg = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression haute vitesse ARG (clics)"))
    compression_hv_clics_ard = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression haute vitesse ARD (clics)"))
    detente_clics_avg = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Détente AVG (clics)"))
    detente_clics_avd = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Détente AVD (clics)"))
    detente_clics_arg = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Détente ARG (clics)"))
    detente_clics_ard = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Détente ARD (clics)"))

    # --- Ressorts (par essieu) ---
    ressort_type_av = models.CharField(max_length=12, choices=TypeRessort.choices, default=TypeRessort.LINEAIRE,
                                     verbose_name=_("Type de ressort AV"))
    ressort_marque_av = models.CharField(max_length=80, blank=True, verbose_name=_("Marque / référence ressort AV"))
    ressort_raideur_av = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True,
                                              verbose_name=_("Raideur ressort AV (N/mm)"))
    ressort_longueur_av = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True,
                                               verbose_name=_("Longueur ressort AV (mm)"))
    ressort_rappel_type_av = models.CharField(max_length=10, choices=TypeRessortRappel.choices,
                                            default=TypeRessortRappel.AUCUN,
                                            verbose_name=_("Type de ressort de rappel AV"))
    ressort_rappel_raideur_av = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True,
                                                     verbose_name=_("Raideur ressort de rappel AV (N/mm)"))
    ressort_rappel_longueur_av = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True,
                                                      verbose_name=_("Longueur ressort de rappel AV (mm)"))
    barre_antiroulis_av = models.CharField(max_length=80, blank=True, verbose_name=_("Barre anti-roulis AV"),
                                          help_text=_("Diamètre / position de réglage"))
    ressort_type_ar = models.CharField(max_length=12, choices=TypeRessort.choices, default=TypeRessort.LINEAIRE,
                                     verbose_name=_("Type de ressort AR"))
    ressort_marque_ar = models.CharField(max_length=80, blank=True, verbose_name=_("Marque / référence ressort AR"))
    ressort_raideur_ar = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True,
                                              verbose_name=_("Raideur ressort AR (N/mm)"))
    ressort_longueur_ar = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True,
                                               verbose_name=_("Longueur ressort AR (mm)"))
    ressort_rappel_type_ar = models.CharField(max_length=10, choices=TypeRessortRappel.choices,
                                            default=TypeRessortRappel.AUCUN,
                                            verbose_name=_("Type de ressort de rappel AR"))
    ressort_rappel_raideur_ar = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True,
                                                     verbose_name=_("Raideur ressort de rappel AR (N/mm)"))
    ressort_rappel_longueur_ar = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True,
                                                      verbose_name=_("Longueur ressort de rappel AR (mm)"))
    barre_antiroulis_ar = models.CharField(max_length=80, blank=True, verbose_name=_("Barre anti-roulis AR"),
                                          help_text=_("Diamètre / position de réglage"))

    # --- Pressions des pneus à froid (bar) ---
    pression_froid_avg = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True, verbose_name=_("Pression à froid AVG (bar)"))
    pression_froid_avd = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True, verbose_name=_("Pression à froid AVD (bar)"))
    pression_froid_arg = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True, verbose_name=_("Pression à froid ARG (bar)"))
    pression_froid_ard = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True, verbose_name=_("Pression à froid ARD (bar)"))

    # --- Cross : cible et données pour estimer le réglage de précharge ---
    cross_diagonale = models.CharField(max_length=8, choices=DiagonaleCross.choices, default=DiagonaleCross.AVG_ARD,
                                       verbose_name=_("Diagonale du cross"))
    cross_cible = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True, default=Decimal("50.0"),
                                      verbose_name=_("Cross cible (%)"),
                                      help_text=_("50 % : voiture équilibrée en virage à gauche comme à droite."))
    rapport_levier_av = models.DecimalField(max_digits=4, decimal_places=3, null=True, blank=True,
                                            verbose_name=_("Rapport de levier AV"),
                                            help_text=_("Débattement du ressort / débattement de la roue ; "
                                                        "1 si le ressort agit directement sur la roue."))
    rapport_levier_ar = models.DecimalField(max_digits=4, decimal_places=3, null=True, blank=True,
                                            verbose_name=_("Rapport de levier AR"),
                                            help_text=_("Débattement du ressort / débattement de la roue ; "
                                                        "1 si le ressort agit directement sur la roue."))

    # --- Aileron arrière (course) : trous de fixation et inclinaison ---
    aileron_trou_x = models.PositiveSmallIntegerField(
        null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(99)],
        verbose_name=_("Aileron arrière – trou axe X"),
        help_text=_("Position avant / arrière : numéro du trou, 1 = le plus en avant."))
    aileron_trous_x = models.PositiveSmallIntegerField(
        null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(99)],
        verbose_name=_("Nombre de trous axe X"), help_text=_("Nombre de positions disponibles sur ce support."))
    aileron_trou_y = models.PositiveSmallIntegerField(
        null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(99)],
        verbose_name=_("Aileron arrière – trou axe Y"),
        help_text=_("Hauteur : numéro du trou, 1 = le plus bas."))
    aileron_trous_y = models.PositiveSmallIntegerField(
        null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(99)],
        verbose_name=_("Nombre de trous axe Y"), help_text=_("Nombre de positions disponibles sur ce support."))
    aileron_inclinaison = models.DecimalField(
        max_digits=4, decimal_places=1, null=True, blank=True,
        validators=[MinValueValidator(Decimal("-20")), MaxValueValidator(Decimal("45"))],
        verbose_name=_("Inclinaison de l'aileron arrière (°)"),
        help_text=_("Angle d'incidence du plan : plus d'angle = plus d'appui et plus de traînée."))

    # --- Lieu d'utilisation du réglage ---
    type_epreuve = models.CharField(max_length=10, choices=TypeEpreuve.choices, blank=True, default="",
                                    verbose_name=_("Type d'épreuve"))
    circuit = models.CharField(max_length=40, choices=_choix_circuits, blank=True, default="",
                               verbose_name=_("Circuit"))
    rallye_pays = models.CharField(max_length=2, choices=_choix_pays_rallyes, blank=True, default="",
                                   verbose_name=_("Pays du rallye"))
    rallye = models.CharField(max_length=40, choices=_choix_rallyes, blank=True, default="", verbose_name=_("Rallye"))
    lieu_autre = models.CharField(max_length=120, blank=True, default="", verbose_name=_("Autre lieu / épreuve"),
                                  help_text=_("Circuit, rallye ou course de côte absent de la liste."))
    speciale = models.CharField(max_length=120, blank=True, default="", verbose_name=_("Spéciale / séance"),
                                help_text=_("Ex. ES 4 Stavelot, essais libres 2, qualifications."))
    # --- Conditions météo ---
    etat_piste = models.CharField(max_length=10, choices=EtatPiste.choices, blank=True, default="",
                                  verbose_name=_("État de la piste / route"))
    temperature_air = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True,
                                          verbose_name=_("Température de l'air (°C)"))
    temperature_piste = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True,
                                            verbose_name=_("Température de la piste (°C)"))
    humidite = models.PositiveSmallIntegerField(null=True, blank=True, validators=[MaxValueValidator(100)],
                                                verbose_name=_("Humidité de l'air (%)"))
    vent_vitesse = models.PositiveSmallIntegerField(null=True, blank=True, validators=[MaxValueValidator(200)],
                                                    verbose_name=_("Vent (km/h)"))
    vent_direction = models.CharField(max_length=2, choices=DirectionVent.choices, blank=True, default="",
                                      verbose_name=_("Direction du vent"))

    remarques = models.TextField(blank=True, verbose_name=_("Remarques de l'ingénieur"))

    TAG_CHOICES = [
        ("VERT", _("Vert")),
        ("JAUNE", _("Jaune")),
        ("ROUGE", _("Rouge")),
    ]
    tag = models.CharField(
        max_length=10,
        choices=TAG_CHOICES,
        default="VERT",
        verbose_name=_("État visuel / Tag"),
    )

    serrage_roues = models.CharField(max_length=25, choices=RouesSerrageEtat.choices, default=RouesSerrageEtat.A_FAIRE,
                                     verbose_name=_("Serrage des roues"))

    main_oeuvre = models.ForeignKey(
        "maindoeuvre.MainDoeuvre",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="geometrie_course",
        verbose_name=_("Main d'oeuvre")
    )

    # --- Technicien ---
    tech_technicien = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("Technicien"),
        related_name="geometrie_course"
    )
    tech_nom_technicien = models.CharField(_("Nom du technicien"), max_length=255, blank=True)
    tech_role_technicien = models.CharField(_("Rôle du technicien"), max_length=255, blank=True)
    tech_societe = models.ForeignKey(
        "societe.Societe",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("Société"),
        related_name="geometrie_course"
    )
    taux_horaire = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        choices=TAUX_HORAIRE_CHOICES,
        default=Decimal("50.00"),
        verbose_name=_("Taux horaire"),
    )

    date = models.DateTimeField(auto_now_add=True, verbose_name=_("Date"))

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)

    # ======================================================
    # LISTE DES PIÈCES (source unique pour le rapport)
    # ======================================================
    # Pas de pièces : la géométrie course est une prestation (main-d'œuvre)
    PIECES_DEF = []

    def assign_technicien(self, user):
        self.tech_technicien = user
        self.tech_nom_technicien = f"{user.prenom} {user.nom}"
        self.tech_role_technicien = user.role
        self.tech_societe = user.societe

    @property
    def lieu_affiche(self):
        """« Spa-Francorchamps (Belgique) », « Ypres Rally (Belgique) – ES 4 », « Autre lieu »…"""
        from .lieux import CIRCUIT_PAYS, RALLYE_PAYS, AUTRE, nom_pays
        morceaux = []
        if self.circuit and self.circuit != AUTRE and self.type_epreuve in ("", TypeEpreuve.CIRCUIT):
            morceaux.append(f"{self.get_circuit_display()} ({nom_pays(CIRCUIT_PAYS.get(self.circuit, ''))})")
        elif self.rallye and self.rallye != AUTRE and self.type_epreuve in ("", TypeEpreuve.RALLYE):
            morceaux.append(f"{self.get_rallye_display()} ({nom_pays(RALLYE_PAYS.get(self.rallye, ''))})")
        elif self.lieu_autre:
            pays = nom_pays(self.rallye_pays) if self.type_epreuve == TypeEpreuve.RALLYE and self.rallye_pays else ""
            morceaux.append(f"{self.lieu_autre} ({pays})" if pays else self.lieu_autre)
        if self.speciale:
            morceaux.append(self.speciale)
        return " – ".join(str(m) for m in morceaux)

    @property
    def meteo_affichee(self):
        """« Pluie · air 14 °C · piste 17 °C · 65 % · vent 20 km/h SO »."""
        morceaux = []
        if self.etat_piste:
            morceaux.append(str(self.get_etat_piste_display()))
        if self.temperature_air is not None:
            morceaux.append(f"{_('air')} {self.temperature_air} °C")
        if self.temperature_piste is not None:
            morceaux.append(f"{_('piste')} {self.temperature_piste} °C")
        if self.humidite is not None:
            morceaux.append(f"{self.humidite} %")
        if self.vent_vitesse is not None or self.vent_direction:
            vent = f"{_('vent')}"
            if self.vent_vitesse is not None:
                vent += f" {self.vent_vitesse} km/h"
            if self.vent_direction:
                vent += f" {self.get_vent_direction_display()}"
            morceaux.append(vent)
        return " · ".join(morceaux)

    def clean_lieu(self):
        """Ne garde que le lieu correspondant au type d'épreuve ; le pays du rallye suit le rallye choisi."""
        from .lieux import RALLYE_PAYS
        if self.type_epreuve == TypeEpreuve.CIRCUIT:
            self.rallye = self.rallye_pays = ""
        elif self.type_epreuve == TypeEpreuve.RALLYE:
            self.circuit = ""
            if self.rallye in RALLYE_PAYS:
                self.rallye_pays = RALLYE_PAYS[self.rallye]
        elif self.type_epreuve in (TypeEpreuve.COTE, TypeEpreuve.AUTRE):
            self.circuit = self.rallye = self.rallye_pays = ""

    @property
    def configuration_renseignee(self):
        """Configuration du réglage (essence, lest, aileron) renseignée."""
        return (self.carburant_litres is not None or self.lest_kg is not None or bool(self.lest_position)
                or self.aileron_renseigne)

    @property
    def lest_affiche(self):
        morceaux = []
        if self.lest_kg is not None:
            morceaux.append(f"{self.lest_kg} kg")
        if self.lest_position:
            morceaux.append(str(self.get_lest_position_display()))
        if self.lest_position_detail:
            morceaux.append(self.lest_position_detail)
        return " – ".join(morceaux)

    @property
    def aileron_renseigne(self):
        return any(v is not None for v in (self.aileron_trou_x, self.aileron_trou_y, self.aileron_inclinaison))

    @staticmethod
    def _trou(trou, total):
        if trou is None:
            return "—"
        return f"{trou} / {total}" if total else str(trou)

    @property
    def aileron_x_affiche(self):
        """« 3 / 7 » (trou / nombre de trous), « 3 » sans nombre de trous, « — » vide."""
        return self._trou(self.aileron_trou_x, self.aileron_trous_x)

    @property
    def aileron_y_affiche(self):
        return self._trou(self.aileron_trou_y, self.aileron_trous_y)

    def clean(self):
        super().clean()
        self.clean_lieu()
        erreurs = {}
        for axe in ("x", "y"):
            trou, total = getattr(self, f"aileron_trou_{axe}"), getattr(self, f"aileron_trous_{axe}")
            if trou and total and trou > total:
                erreurs[f"aileron_trou_{axe}"] = _("Le trou %(trou)s dépasse le nombre de trous (%(total)s).") % {
                    "trou": trou, "total": total}
        if erreurs:
            raise ValidationError(erreurs)
        if self.voiture_exemplaire_id and self.kilometrage_geometrie is not None:
            # Création : on compare au véhicule.
            # Modification : au kilométrage figé avant ce contrôle.
            if self.pk:
                minimum = self.kilometres_chassis or 0
            else:
                minimum = self.voiture_exemplaire.kilometres_chassis or 0

            if self.kilometrage_geometrie < minimum:
                raise ValidationError({
                    "kilometrage_geometrie": _(
                        "Le kilométrage du contrôle (%(km_controle)s) ne peut pas "
                        "être inférieur au kilométrage avant intervention (%(km_voiture)s)."
                    ) % {
                        "km_controle": self.kilometrage_geometrie,
                        "km_voiture": minimum,
                    }
                })

    def save(self, *args, **kwargs):

        # =========================
        # TECHNICIEN
        # =========================
        if not self.tech_technicien_id and hasattr(self, "_user"):
            self.assign_technicien(self._user)

        # =========================
        # MAIN D'ŒUVRE
        # =========================
        if self.main_oeuvre_id and self.voiture_exemplaire_id:
            task_name = f"{_('Géométrie course')} {self.voiture_exemplaire}"

            self.main_oeuvre.descriptif = task_name
            self.main_oeuvre.save(update_fields=["descriptif"])

        # =========================
        # MAINTENANCE
        # =========================
        if self.maintenance_id and self.voiture_exemplaire_id:
            self.maintenance.type_maintenance = Maintenance.TypeMaintenance.GEOMETRIE_COURSE
            self.maintenance.voiture_exemplaire = self.voiture_exemplaire
            self.maintenance.save(
                update_fields=["type_maintenance", "voiture_exemplaire"]
            )

        # =========================
        # KILOMÉTRAGE AVANT INTERVENTION
        # (figé uniquement à la création)
        # =========================
        if self.voiture_exemplaire_id and self._state.adding and not self.kilometres_chassis:
            voiture = type(self.voiture_exemplaire).objects.get(
                pk=self.voiture_exemplaire_id
            )
            self.kilometres_chassis = voiture.kilometres_chassis or 0

        # =========================
        # CALCUL VARIATION (jamais négative : champ PositiveInteger)
        # =========================
        if self.kilometrage_geometrie is not None:
            self.kilometrage_variation = max(
                self.kilometrage_geometrie - (self.kilometres_chassis or 0), 0
            )
        else:
            self.kilometrage_variation = 0

        # =========================
        # SAUVEGARDE CONTRÔLE ARBRE DE TRANSMISSION
        # =========================
        super().save(*args, **kwargs)

        # =========================
        # MISE À JOUR DU VÉHICULE
        # =========================
        if self.voiture_exemplaire_id and self.kilometrage_geometrie is not None:
            voiture = type(self.voiture_exemplaire).objects.get(
                pk=self.voiture_exemplaire_id
            )
            if self.kilometrage_geometrie > (voiture.kilometres_chassis or 0):
                voiture.kilometres_chassis = self.kilometrage_geometrie
                voiture.save(update_fields=["kilometres_chassis"])

    def __str__(self):
        if self.voiture_exemplaire:
            return f"Géométrie course - {self.voiture_exemplaire.id}"
        return "Géométrie course - non défini"

    class Meta:
        verbose_name = _("Géométrie course")
        verbose_name_plural = _("Géométries course")

    # ======================================================
    # MAIN-D'ŒUVRE
    # ======================================================

    @property
    def temps_main_oeuvre_display(self):
        if not self.main_oeuvre:
            return "0h00"

        temps_minutes = self.main_oeuvre.temps_minutes or 0
        heures, minutes = divmod(temps_minutes, 60)

        return f"{heures}h{minutes:02d}"

    @property
    def taux_horaire_main_oeuvre(self):
        if self.main_oeuvre and self.main_oeuvre.taux_horaire is not None:
            return self.main_oeuvre.taux_horaire

        return Decimal("0.00")

    @property
    def cout_main_oeuvre(self):
        if not self.main_oeuvre:
            return Decimal("0.00")

        temps_minutes = self.main_oeuvre.temps_minutes or 0
        taux_horaire = self.main_oeuvre.taux_horaire or Decimal("0.00")

        cout = (
                Decimal(str(temps_minutes))
                / Decimal("60")
                * Decimal(str(taux_horaire))
        )

        return cout.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    # ======================================================
    # RAPPORT
    # ======================================================

    def _choice_display(self, base, suffixe):
        """Libellé d'un champ <base>_<suffixe>, ou '' s'il n'existe pas ou vaut sa valeur par défaut."""
        attr = f"{base}_{suffixe}"
        valeur = getattr(self, attr, None)
        if not valeur:
            return ""
        try:
            defaut = self._meta.get_field(attr).default
        except Exception:
            defaut = None
        if valeur == defaut:
            return ""
        return getattr(self, f"get_{attr}_display")()

    def _fabricant_display(self, base):
        return self._choice_display(base, "fabricant")

    def _cote_display(self, base):
        return self._choice_display(base, "cote")

    def pieces_controle(self):
        """Toutes les pièces contrôlées (hors 'Non présent'), pour le détail / PDF."""
        pieces = []
        for label, base in self.PIECES_DEF:
            etat = getattr(self, base, None)
            if not etat or etat == "NON_PRESENT":
                continue
            pieces.append({
                "base": base,
                "label": label,
                "etat": etat,
                "etat_label": getattr(self, f"get_{base}_display")(),
                "cote": self._cote_display(base),
                "fabricant": self._fabricant_display(base),
            })
        return pieces

    def generer_rapport_remplacement(self):
        lignes = []
        total_pieces = Decimal("0.00")

        etats_labels = {
            "NOT_OK": _("À remplacer"),
            "REMPLACE": _("Remplacé"),
        }

        for label, base in self.PIECES_DEF:
            etat = getattr(self, base, None)

            if etat not in etats_labels:
                continue

            prix = Decimal(str(getattr(self, f"{base}_prix", None) or "0.00"))
            quantite = Decimal(str(getattr(self, f"{base}_quantite", None) or "0"))

            if prix <= 0 or quantite <= 0:
                continue

            total_ligne = (prix * quantite).quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            )
            total_pieces += total_ligne

            lignes.append({
                "champ": label,
                "etat": etat,
                "etat_label": etats_labels[etat],
                "fabricant": self._fabricant_display(base),
                "cote": self._cote_display(base),
                "quantite": quantite,
                "prix": prix,
                "total": total_ligne,
            })

        total_pieces = total_pieces.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

        return {
            "lignes": lignes,
            "pieces": lignes,
            "total_pieces": total_pieces,
            "total_general": total_pieces,
        }

    # ======================================================
    # PESÉE : répartitions et cross
    # ======================================================
    def options_cross(self):
        return {"cross_cible": self.cross_cible, "diagonale": self.cross_diagonale,
                "raideur_av": self.ressort_raideur_av, "raideur_ar": self.ressort_raideur_ar,
                "levier_av": self.rapport_levier_av, "levier_ar": self.rapport_levier_ar}

    def pesee(self, etat):
        """
        Répartition des masses pour etat = "avant" ou "apres" (géométrie) : total, % avant, % gauche,
        cross (diagonale choisie), écart à la cible, masse à transférer et précharge estimée.
        """
        v = {c: getattr(self, f"poids_{etat}_{c}") for c, _l in COINS}
        return calcul_pesee(v, self.pesee_avec_pilote, self.poids_pilote, **self.options_cross())

    @property
    def pesee_avant(self):
        return self.pesee("avant")

    @property
    def pesee_apres(self):
        return self.pesee("apres")

    def grille(self, bases, coins=None):
        """Valeurs par coin pour l'affichage : [{"coin", "code", "valeurs": [...]}, ...]."""
        return [
            {"coin": label, "code": c, "valeurs": [getattr(self, f"{b}_{c}") for b in bases]}
            for c, label in (coins or COINS)
        ]

    @property
    def pesees_affichage(self):
        """Toutes les pesées dans l'ordre : avant géométrie, étapes, après géométrie."""
        res = [(_("Avant géométrie"), self.pesee_avant)]
        res += [(e.titre, e.pesee) for e in self.etapes_liste if e.pesee]
        res.append((_("Après géométrie"), self.pesee_apres))
        return res

    @property
    def etapes_liste(self):
        if not self.pk:
            return []
        if not hasattr(self, "_etapes_cache"):
            self._etapes_cache = list(self.etapes.all())
        return self._etapes_cache

    @property
    def sections_fiche(self):
        """Sections de la fiche de réglage (détail et PDF), sans les sections vides."""
        etats = [_("Avant géo"), _("Cible ingénieur"), _("Après géo")]
        sections = [
            (_("Balance : pesée de chaque roue"), "balance-pesee.png", [_("Avant géo"), _("Après géo")], "kg",
             ["poids_avant", "poids_apres"], COINS),
            (_("Hauteur de caisse"), "hauteur-caisse.png", etats, "mm",
             ["hauteur_avant", "hauteur_cible", "hauteur_apres"], COINS),
            (_("Carrossage"), "carrossage.png", etats, "°",
             ["carrossage_avant", "carrossage_cible", "carrossage_apres"], COINS),
            (_("Chasse"), "chasse.png", etats, "°",
             ["chasse_avant", "chasse_cible", "chasse_apres"], COINS_AV),
            (_("Pincement / ouverture"), "pincement.png", etats,
             {"DEGRES": "°", "MINUTES": "′", "MM": "mm"}.get(self.unite_pincement, ""),
             ["pincement_avant", "pincement_cible", "pincement_apres"], COINS),
            (_("Amortisseurs (clics)"), "susp_amortisseur.png",
             [_("Compression"), _("Compression HV"), _("Détente")], "",
             ["compression_clics", "compression_hv_clics", "detente_clics"], COINS),
            (_("Pressions des pneus à froid"), "pneus.png", [_("Pression")], "bar", ["pression_froid"], COINS),
        ]
        res = []
        for titre, icone, entetes, unite, bases, coins in sections:
            lignes = self.grille(bases, coins)
            if any(v is not None for l in lignes for v in l["valeurs"]):
                res.append({"titre": titre, "icone": icone, "entetes": entetes, "unite": unite, "lignes": lignes})
        return res

    @property
    def essieux_fiche(self):
        return [
            {
                "titre": titre,
                "type": getattr(self, f"get_ressort_type_{e}_display")(),
                "marque": getattr(self, f"ressort_marque_{e}"),
                "raideur": getattr(self, f"ressort_raideur_{e}"),
                "longueur": getattr(self, f"ressort_longueur_{e}"),
                "rappel_type": getattr(self, f"get_ressort_rappel_type_{e}_display")(),
                "rappel_actif": getattr(self, f"ressort_rappel_type_{e}") != TypeRessortRappel.AUCUN,
                "rappel_raideur": getattr(self, f"ressort_rappel_raideur_{e}"),
                "rappel_longueur": getattr(self, f"ressort_rappel_longueur_{e}"),
                "barre": getattr(self, f"barre_antiroulis_{e}"),
            }
            for e, titre in (("av", _("Essieu avant")), ("ar", _("Essieu arrière")))
        ]

    @property
    def total_general_avec_main_oeuvre(self):
        rapport = self.generer_rapport_remplacement()
        total_pieces = rapport.get("total_pieces", Decimal("0.00"))
        cout_main_oeuvre = self.cout_main_oeuvre or Decimal("0.00")

        return (total_pieces + cout_main_oeuvre).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )



class EtapeGeometrieCourse(models.Model):
    """
    Étape d'un contrôle de géométrie course : un passage de réglages (hauteur, carrossage, chasse, pincement,
    précharge, amortisseurs) et/ou une pesée. Un contrôle peut compter autant d'étapes que nécessaire
    (ex. pesée 1 → réglage des hauteurs → pesée 2 → correction du cross → pesée 3).
    """
    geometrie = models.ForeignKey(GeometrieCourse, on_delete=models.CASCADE, related_name="etapes",
                                  verbose_name=_("Géométrie course"))
    ordre = models.PositiveSmallIntegerField(default=1, verbose_name=_("Ordre"))
    libelle = models.CharField(max_length=120, blank=True, verbose_name=_("Libellé de l'étape"),
                               help_text=_("Ex. : réglage des hauteurs, correction du cross, pesée de contrôle…"))

    # --- Pesée ---
    poids_avg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Poids AVG (kg)"))
    poids_avd = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Poids AVD (kg)"))
    poids_arg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Poids ARG (kg)"))
    poids_ard = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Poids ARD (kg)"))
    pesee_avec_pilote = models.BooleanField(default=True, verbose_name=_("Pesée avec pilote (ou lest équivalent)"))
    poids_pilote = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True,
                                       verbose_name=_("Poids du pilote équipé (kg)"),
                                       help_text=_("Vide : celui de la fiche."))
    carburant_litres = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True,
                                           verbose_name=_("Carburant à bord (L)"))

    # --- Réglages et mesures après le passage ---
    hauteur_avg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur AVG (mm)"))
    hauteur_avd = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur AVD (mm)"))
    hauteur_arg = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur ARG (mm)"))
    hauteur_ard = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True, verbose_name=_("Hauteur ARD (mm)"))
    carrossage_avg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage AVG (°)"))
    carrossage_avd = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage AVD (°)"))
    carrossage_arg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage ARG (°)"))
    carrossage_ard = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Carrossage ARD (°)"))
    chasse_avg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Chasse AVG (°)"))
    chasse_avd = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Chasse AVD (°)"))
    pincement_avg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement AVG"))
    pincement_avd = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement AVD"))
    pincement_arg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement ARG"))
    pincement_ard = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Pincement ARD"))
    precharge_avg = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, verbose_name=_("Précharge AVG (mm)"))
    precharge_avd = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, verbose_name=_("Précharge AVD (mm)"))
    precharge_arg = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, verbose_name=_("Précharge ARG (mm)"))
    precharge_ard = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, verbose_name=_("Précharge ARD (mm)"))
    compression_clics_avg = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression AVG (clics)"))
    compression_clics_avd = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression AVD (clics)"))
    compression_clics_arg = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression ARG (clics)"))
    compression_clics_ard = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression ARD (clics)"))
    compression_hv_clics_avg = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression haute vitesse AVG (clics)"))
    compression_hv_clics_avd = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression haute vitesse AVD (clics)"))
    compression_hv_clics_arg = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression haute vitesse ARG (clics)"))
    compression_hv_clics_ard = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Compression haute vitesse ARD (clics)"))
    detente_clics_avg = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Détente AVG (clics)"))
    detente_clics_avd = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Détente AVD (clics)"))
    detente_clics_arg = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Détente ARG (clics)"))
    detente_clics_ard = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Détente ARD (clics)"))

    remarques = models.TextField(blank=True, verbose_name=_("Remarques"))
    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)

    class Meta:
        verbose_name = _("Étape de réglage / pesée")
        verbose_name_plural = _("Étapes de réglage / pesée")
        ordering = ["ordre", "id"]

    def __str__(self):
        return self.titre

    @property
    def titre(self):
        base = _("Étape %(n)s") % {"n": self.ordre}
        return f"{base} – {self.libelle}" if self.libelle else base

    @property
    def pesee(self):
        geo = self.geometrie
        v = {c: getattr(self, f"poids_{c}") for c, _l in COINS}
        return calcul_pesee(v, self.pesee_avec_pilote, self.poids_pilote or geo.poids_pilote, **geo.options_cross())

    @property
    def sections(self):
        """Mesures et réglages saisis pour l'étape (sections vides omises)."""
        unite_pincement = {"DEGRES": "°", "MINUTES": "′", "MM": "mm"}.get(self.geometrie.unite_pincement, "")
        definitions = [
            (_("Géométrie"), [_("Hauteur (mm)"), _("Carrossage (°)"), _("Pincement") + (f" ({unite_pincement})" if unite_pincement else "")],
             ["hauteur", "carrossage", "pincement"], COINS),
            (_("Chasse (°)"), [_("Chasse")], ["chasse"], COINS_AV),
            (_("Précharge des ressorts (mm)"), [_("Précharge")], ["precharge"], COINS),
            (_("Amortisseurs (clics)"), [_("Compression"), _("Compression HV"), _("Détente")],
             ["compression_clics", "compression_hv_clics", "detente_clics"], COINS),
        ]
        res = []
        for titre, entetes, bases, coins in definitions:
            lignes = [{"coin": label, "valeurs": [getattr(self, f"{b}_{c}") for b in bases]} for c, label in coins]
            if any(v is not None for l in lignes for v in l["valeurs"]):
                res.append({"titre": titre, "entetes": entetes, "lignes": lignes})
        return res
