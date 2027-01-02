"""
Métrologie moteur : relevé des cotes du moteur en centièmes de millimètre.

- Chemises : diamètre en haut / milieu / bas, sur deux axes (A = axe du vilebrequin,
  B = perpendiculaire) → ovalisation, conicité, usure.
- Pistons : mêmes 3 hauteurs × 2 axes → ovalisation, conicité ; jeu par hauteur et par axe (indicatif) et jeu de jupe
  = chemise mini / maxi − Ø du bas du piston sur l'axe B, seul comparé à la tolérance constructeur.
- Segments : jeu à la coupe (feu, étanchéité, racleur).
- Vilebrequin : manetons et tourillons, deux sections × deux axes → ovalisation, conicité ;
  alésage des coussinets montés → jeu de fonctionnement. Leur nombre dépend de l'architecture
  (en ligne, en V, à plat, en W) : voir nombre_paliers().
- Pied de bielle : alésage sur deux axes + diamètre de l'axe de piston → jeu.
- Alésage / course / cylindrée : calcul dans les deux sens.
- Moteur rotatif (Wankel, architecture « Rotatif ») : pas de chemise ni de piston. Par rotor : largeur du stator
  (4 points), usure de la trochoïde, usure et planéité des flasques, largeur du rotor → jeu latéral, hauteur des
  3 segments d'apex et jeux des segments (apex, latéraux, de coin). L'arbre excentrique réutilise les paliers :
  « manetons » = portées de rotor (une par rotor, coussinet de rotor), « tourillons » = paliers principaux (2).
  Cylindrée = 3·√3 · e · b · (R + a) × rotors (R rayon générateur, e excentricité, b largeur, a équidistante).
- Chambres de combustion : volume par cylindre (cm³) → écart entre cylindres et taux de compression
  ε = (cylindrée unitaire + volume chambre + volume joint / piston) / (volume chambre + volume joint / piston).

Toutes les cotes sont saisies en millimètres avec deux décimales (centièmes).
Les tolérances constructeur saisies sur l'intervention permettent de signaler
automatiquement les cotes hors tolérance.
"""
from decimal import Decimal, ROUND_HALF_UP

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _, pgettext_lazy

from core.pays import pays_tenant_defaut
from maintenance.choices import TAUX_HORAIRE_CHOICES, TVAConfig
from maintenance.models import Maintenance
from utils.mixin import TechnicienMixin

PI = Decimal("3.14159265358979323846")
CENTIEME = Decimal("0.01")
DIXIEME_CM3 = Decimal("0.1")


def volume_cm3(verbose_name, help_text=""):
    """Volume en cm³, au centième (mesure à la burette)."""
    return models.DecimalField(
        max_digits=7, decimal_places=2, null=True, blank=True,
        verbose_name=verbose_name, help_text=help_text,
    )


def taux_compression(cylindree_unitaire, volume_mort):
    """ε = (Vu + Vc) / Vc, arrondi au centième."""
    if not cylindree_unitaire or not volume_mort:
        return None
    vu, vc = Decimal(str(cylindree_unitaire)), Decimal(str(volume_mort))
    return ((vu + vc) / vc).quantize(CENTIEME, rounding=ROUND_HALF_UP)


def cote(verbose_name, help_text=""):
    """Cote en millimètres, au centième."""
    return models.DecimalField(
        max_digits=7, decimal_places=2, null=True, blank=True,
        verbose_name=verbose_name, help_text=help_text,
    )


def _d(v):
    return None if v in (None, "") else Decimal(str(v))


def _valeurs(*vals):
    return [Decimal(str(v)) for v in vals if v is not None]


def _ecart(*vals):
    v = _valeurs(*vals)
    return (max(v) - min(v)) if len(v) >= 2 else None


# Chemises et pistons : mêmes repères de mesure (3 hauteurs × 2 axes)
REPERES = ("haut_a", "haut_b", "milieu_a", "milieu_b", "bas_a", "bas_b")
REPERES_LIBELLES = (_("haut, axe A"), _("haut, axe B"), _("milieu, axe A"), _("milieu, axe B"), _("bas, axe A"), _("bas, axe B"))


def _plus_grand(*ecarts):
    e = [x for x in ecarts if x is not None]
    return max(e) if e else None


def _ovalisation(mesures):
    """Plus grand écart A / B sur une même hauteur (mesures dans l'ordre de REPERES)."""
    ha, hb, ma, mb, ba, bb = mesures
    return _plus_grand(_ecart(ha, hb), _ecart(ma, mb), _ecart(ba, bb))


def _conicite(mesures):
    """Plus grand écart entre hauteurs sur un même axe (mesures dans l'ordre de REPERES)."""
    ha, hb, ma, mb, ba, bb = mesures
    return _plus_grand(_ecart(ha, ma, ba), _ecart(hb, mb, bb))


def _verifier(valeur, mini=None, maxi=None):
    """OK / HORS / None (pas de valeur ou pas de tolérance)."""
    if valeur is None or (mini is None and maxi is None):
        return None
    if mini is not None and valeur < mini:
        return StatutCote.HORS
    if maxi is not None and valeur > maxi:
        return StatutCote.HORS
    return StatutCote.OK


def calcul_cylindree(alesage, course, cylindree, nombre_cylindres):
    """
    Cylindrée (cm³) = π/4 × alésage² × course × nombre de cylindres / 1000 (cotes en mm).
    - alésage + course connus  → cylindrée
    - cylindrée + alésage      → course
    - cylindrée + course       → alésage
    Retourne (alésage, course, cylindrée).
    """
    d, c, v = _d(alesage), _d(course), _d(cylindree)
    n = Decimal(nombre_cylindres or 0)
    if not n:
        return d, c, v
    k = PI / Decimal(4) * n / Decimal(1000)
    if d and c:
        v = (k * d * d * c).quantize(DIXIEME_CM3, rounding=ROUND_HALF_UP)
    elif v and d:
        c = (v / (k * d * d)).quantize(CENTIEME, rounding=ROUND_HALF_UP)
    elif v and c:
        d = (v / (k * c)).sqrt().quantize(CENTIEME, rounding=ROUND_HALF_UP)
    return d, c, v


class ArchitectureMoteur(models.TextChoices):
    # Contexte : « En ligne » ne doit pas reprendre la traduction « online »
    EN_LIGNE = "EN_LIGNE", pgettext_lazy("architecture moteur", "En ligne")
    V = "V", pgettext_lazy("architecture moteur", "En V")
    VR = "VR", pgettext_lazy("architecture moteur", "En VR (V étroit)")
    PLAT = "PLAT", pgettext_lazy("architecture moteur", "À plat (boxer)")
    W = "W", pgettext_lazy("architecture moteur", "En W")
    ROTATIF = "ROTATIF", pgettext_lazy("architecture moteur", "Rotatif (Wankel)")


def nombre_paliers(architecture, nombre_cylindres):
    """
    Nombre habituel de manetons et de tourillons (modifiable sur l'intervention) :
    - en ligne : un maneton par cylindre, n + 1 tourillons (4 cyl. : 4 / 5) ;
    - en VR (V étroit à une culasse, VR6 Volkswagen, V4 Lancia) : manetons décalés, comme en ligne (VR6 : 6 / 7) ;
    - à plat (boxer) : un maneton par cylindre, n + 1 tourillons (Subaru 4 cyl. : 4 / 5, Porsche 6 cyl. : 6 / 7) ;
    - en V : deux bielles par maneton, n / 2 manetons et n / 2 + 1 tourillons (V8 : 4 / 5) ;
    - en W : deux bielles par maneton, n / 2 manetons et n / 2 + 1 tourillons (W12 : 6 / 7, W16 : 8 / 9) ;
    - rotatif (Wankel, n = nombre de rotors) : une portée de rotor par rotor, 2 paliers principaux
      sur l'arbre excentrique (13B : 2 / 2) — modifiable pour un moteur à palier central.
    Retourne (manetons, tourillons).
    """
    n = int(nombre_cylindres or 0)
    if n <= 0:
        return 0, 0
    if architecture == ArchitectureMoteur.ROTATIF:
        return n, 2
    if architecture in (ArchitectureMoteur.V, ArchitectureMoteur.W):
        m = (n + 1) // 2
        return m, m + 1
    return n, n + 1


def cylindres_du_maneton(architecture, nombre_cylindres, numero):
    """Cylindres d'un maneton (proposition, modifiable) : « 1 » en ligne ou à plat ;
    en V ou en W, le cylindre de chaque banc (numérotation banc A puis banc B : maneton 1 → « 1 / 5 » sur un V8)."""
    n = int(nombre_cylindres or 0)
    if architecture in (ArchitectureMoteur.V, ArchitectureMoteur.W) and n >= 2:
        moitie = (n + 1) // 2
        autre = numero + moitie
        return f"{numero} / {autre}" if autre <= n else str(numero)
    return str(numero)


class StatutCote(models.TextChoices):
    OK = "OK", _("Dans la tolérance")
    HORS = "HORS", _("Hors tolérance")


class MetrologieMoteur(TechnicienMixin, models.Model):

    pays = models.CharField(
        max_length=5,
        choices=TVAConfig.PAYS_CHOICES,
        default=pays_tenant_defaut,
        verbose_name=_("Pays"),
    )

    # -------------------------
    # RELATIONS
    # -------------------------
    maintenance = models.ForeignKey(
        Maintenance, on_delete=models.CASCADE, related_name="metrologie_moteur", null=True, blank=True
    )
    # Moteur monté sur le véhicule au moment de l'intervention (l'historique suit le moteur)
    moteur_lie = models.ForeignKey(
        "voiture_moteur.MoteurVoiture",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="interventions_%(app_label)s",
        verbose_name=_("Moteur"),
    )

    voiture_exemplaire = models.ForeignKey(
        "voiture_exemplaire.VoitureExemplaire", on_delete=models.CASCADE,
        related_name="metrologie_moteur", null=True, blank=True
    )
    # Préparation du moteur : jeux de référence standard, sport, rallye ou compétition
    preparation = models.CharField(
        _("Préparation du moteur"), max_length=12, default="standard",
        choices=[("standard", _("Standard (route)")), ("sport", _("Sport")), ("rallye", _("Rallye")),
                 ("competition", _("Compétition (circuit)"))],
        help_text=_("Les tolérances constructeur reprises sont celles de cette préparation (standard pour les "
                    "valeurs non renseignées)."))

    # -------------------------
    # KILOMÉTRAGES
    # -------------------------
    kilometres_chassis = models.PositiveIntegerField(default=0, null=True, blank=True, verbose_name=_("Kilomètres chassis"))
    kilometres_rollback = models.PositiveIntegerField(default=0, null=True, blank=True, editable=False, verbose_name=_("Kilomètres rollback"))
    kilometres_boite = models.PositiveIntegerField(default=0, null=True, blank=True)
    kilometres_boite_rollback = models.PositiveIntegerField(default=0, null=True, blank=True, verbose_name=_("Kilomètres rollback boite"))
    kilometres_moteur = models.PositiveIntegerField(default=0, null=True, blank=True)
    kilometres_moteur_rollback = models.PositiveIntegerField(default=0, null=True, blank=True, verbose_name=_("Kilomètres rollback moteur"))
    kilometres_embrayage = models.PositiveIntegerField(default=0, null=True, blank=True)
    kilometres_embrayage_rollback = models.PositiveIntegerField(default=0, null=True, blank=True, verbose_name=_("Kilomètres rollback embrayage"))

    kilometrage_metrologie = models.PositiveIntegerField(verbose_name=_("Kilométrage de l'intervention"))
    kilometrage_variation = models.PositiveIntegerField(default=0, editable=False, verbose_name=_("Variation du kilométrage"))

    # -------------------------
    # MOTEUR : ALÉSAGE / COURSE / CYLINDRÉE
    # -------------------------
    nombre_cylindres = models.PositiveSmallIntegerField(
        default=4, validators=[MinValueValidator(1), MaxValueValidator(16)],
        verbose_name=_("Nombre de cylindres"),
    )
    architecture = models.CharField(
        max_length=10, choices=ArchitectureMoteur.choices, default=ArchitectureMoteur.EN_LIGNE,
        verbose_name=_("Architecture"),
        help_text=_("Un flat 12 à manetons communs (Ferrari « BB ») est un V à 180° : choisissez « En V »."),
    )
    nombre_manetons = models.PositiveSmallIntegerField(
        null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(16)],
        verbose_name=_("Nombre de manetons"), help_text=_("Vide : selon l'architecture."),
    )
    nombre_tourillons = models.PositiveSmallIntegerField(
        null=True, blank=True, validators=[MinValueValidator(1), MaxValueValidator(17)],
        verbose_name=_("Nombre de tourillons"), help_text=_("Vide : selon l'architecture."),
    )
    alesage_nominal = cote(_("Alésage constructeur (mm)"))
    course_nominale = cote(_("Course constructeur (mm)"))
    cylindree_constructeur_cm3 = models.DecimalField(
        max_digits=8, decimal_places=1, null=True, blank=True, verbose_name=_("Cylindrée constructeur (cm³)")
    )
    # Moteur rotatif (Wankel) : trochoïde constructeur
    wankel_rayon_generateur = cote(_("Wankel : rayon générateur R (mm)"))
    wankel_excentricite = cote(_("Wankel : excentricité e (mm)"))
    wankel_largeur = cote(_("Wankel : largeur du rotor / stator b (mm)"))
    wankel_equidistante = cote(_("Wankel : équidistante a (mm)"),
                               _("Écart entre trochoïde théorique et piste (NSU : 2 mm). Vide : 0 (convention Mazda)."))
    alesage_mesure = cote(_("Alésage mesuré (mm)"), _("Vide : moyenne des chemises mesurées."))
    course_mesuree = cote(_("Course mesurée (mm)"))
    cylindree_cm3 = models.DecimalField(
        max_digits=8, decimal_places=1, null=True, blank=True, verbose_name=_("Cylindrée (cm³)"),
        help_text=_("Calculée à partir de l'alésage et de la course ; saisie, elle permet de calculer la cote manquante."),
    )

    # -------------------------
    # CHAMBRES DE COMBUSTION
    # -------------------------
    volume_chambre_nominal_cm3 = volume_cm3(_("Volume de la chambre de combustion constructeur (cm³)"))
    volume_complementaire_cm3 = volume_cm3(
        _("Volume joint de culasse + piston (cm³)"),
        _("Ajouté au volume de la chambre pour le taux de compression (épaisseur du joint, creux ou dôme "
          "du piston, dépassement). Vide : 0."),
    )
    taux_compression_constructeur = models.DecimalField(
        max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Taux de compression constructeur"),
    )

    # -------------------------
    # TOLÉRANCES CONSTRUCTEUR
    # -------------------------
    tol_chemise_diametre_min = cote(_("Chemise : diamètre mini"))
    tol_chemise_diametre_max = cote(_("Chemise : diamètre maxi (usure)"))
    tol_chemise_ovalisation_max = cote(_("Chemise : ovalisation maxi"))
    tol_chemise_conicite_max = cote(_("Chemise : conicité maxi"))
    tol_jeu_piston_min = cote(_("Jeu piston / chemise mini"))
    tol_jeu_piston_max = cote(_("Jeu piston / chemise maxi"))
    tol_segment_feu_min = cote(_("Segment de feu : jeu à la coupe mini"))
    tol_segment_feu_max = cote(_("Segment de feu : jeu à la coupe maxi"))
    tol_segment_etancheite_min = cote(_("Segment d'étanchéité : jeu à la coupe mini"))
    tol_segment_etancheite_max = cote(_("Segment d'étanchéité : jeu à la coupe maxi"))
    tol_segment_racleur_min = cote(_("Segment racleur : jeu à la coupe mini"))
    tol_segment_racleur_max = cote(_("Segment racleur : jeu à la coupe maxi"))
    tol_maneton_diametre_min = cote(_("Maneton : diamètre mini"))
    tol_maneton_diametre_max = cote(_("Maneton : diamètre maxi"))
    tol_maneton_ovalisation_max = cote(_("Maneton : ovalisation maxi"))
    tol_maneton_conicite_max = cote(_("Maneton : conicité maxi"))
    tol_tourillon_diametre_min = cote(_("Tourillon : diamètre mini"))
    tol_tourillon_diametre_max = cote(_("Tourillon : diamètre maxi"))
    tol_tourillon_ovalisation_max = cote(_("Tourillon : ovalisation maxi"))
    tol_tourillon_conicite_max = cote(_("Tourillon : conicité maxi"))
    tol_jeu_maneton_min = cote(_("Jeu coussinets de bielle / maneton mini"))
    tol_jeu_maneton_max = cote(_("Jeu coussinets de bielle / maneton maxi"))
    tol_jeu_tourillon_min = cote(_("Jeu coussinets de palier / tourillon mini"))
    tol_jeu_tourillon_max = cote(_("Jeu coussinets de palier / tourillon maxi"))
    tol_pied_bielle_ovalisation_max = cote(_("Pied de bielle : ovalisation maxi"))
    tol_jeu_pied_bielle_min = cote(_("Jeu axe / pied de bielle mini"))
    tol_jeu_pied_bielle_max = cote(_("Jeu axe / pied de bielle maxi"))
    # Moteur rotatif (Wankel)
    tol_stator_largeur_min = cote(_("Stator : largeur mini"))
    tol_stator_largeur_max = cote(_("Stator : largeur maxi"))
    tol_stator_largeur_ecart_max = cote(_("Stator : écart de largeur maxi"))
    tol_trochoide_usure_max = cote(_("Trochoïde : usure maxi"))
    tol_flasque_usure_max = cote(_("Flasques : usure maxi"))
    tol_flasque_planeite_max = cote(_("Flasques : défaut de planéité maxi"))
    tol_jeu_lateral_rotor_min = cote(_("Jeu latéral rotor / flasques mini"))
    tol_jeu_lateral_rotor_max = cote(_("Jeu latéral rotor / flasques maxi"))
    tol_apex_hauteur_min = cote(_("Segment d'apex : hauteur mini"))
    tol_jeu_apex_gorge_max = cote(_("Segment d'apex : jeu dans la gorge maxi"))
    tol_jeu_apex_longueur_max = cote(_("Segment d'apex : jeu en longueur maxi"))
    tol_jeu_segment_lateral_gorge_max = cote(_("Segment latéral : jeu dans la gorge maxi"))
    tol_jeu_segment_lateral_coin_max = cote(_("Segment latéral / segment de coin : jeu maxi"))
    tol_jeu_segment_coin_max = cote(_("Segment de coin : jeu dans son logement maxi"))

    # -------------------------
    # DIVERS
    # -------------------------
    remarques = models.TextField(verbose_name=_("Remarques"), blank=True, null=True)

    TAG_CHOICES = [
        ("VERT", _("Vert")),
        ("JAUNE", _("Jaune")),
        ("ROUGE", _("Rouge")),
    ]
    tag = models.CharField(max_length=10, choices=TAG_CHOICES, default="JAUNE", verbose_name=_("État visuel / Tag"))

    tech_technicien = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name=_("Technicien"), related_name="metrologie_moteur"
    )
    tech_nom_technicien = models.CharField(_("Nom du technicien"), max_length=255, blank=True)
    tech_role_technicien = models.CharField(_("Rôle du technicien"), max_length=255, blank=True)
    tech_societe = models.ForeignKey(
        "societe.Societe", on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name=_("Société"), related_name="metrologie_moteur"
    )

    taux_horaire = models.DecimalField(
        max_digits=10, decimal_places=2, choices=TAUX_HORAIRE_CHOICES,
        default=Decimal("50.00"), verbose_name=_("Taux horaire"),
    )
    main_oeuvre = models.ForeignKey(
        "maindoeuvre.MainDoeuvre", on_delete=models.SET_NULL, null=True, blank=True,
        related_name="metrologie_moteur", verbose_name=_("Main d'oeuvre")
    )

    date = models.DateTimeField(auto_now_add=True, verbose_name=_("Date"))
    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)

    class Meta:
        verbose_name = _("Métrologie moteur")
        verbose_name_plural = _("Métrologies moteur")

    def __str__(self):
        return f"Métrologie moteur - {self.voiture_exemplaire}"

    def assign_technicien(self, user):
        self.tech_technicien = user
        self.tech_nom_technicien = f"{user.prenom} {user.nom}"
        self.tech_role_technicien = user.role
        self.tech_societe = user.societe

    def clean(self):
        super().clean()
        if self.voiture_exemplaire and self.kilometrage_metrologie is not None:
            if self.kilometrage_metrologie < (self.voiture_exemplaire.kilometres_chassis or 0):
                raise ValidationError({
                    "kilometrage_metrologie": _("Le kilométrage ne peut pas être inférieur au kilométrage du véhicule.")
                })

    # -------------------------
    # CALCULS
    # -------------------------
    @property
    def alesage_moyen_chemises(self):
        if not self.pk:
            return None
        valeurs = [v for c in self.cylindres.all() for v in c.chemise_valeurs]
        if not valeurs:
            return None
        return (sum(valeurs) / len(valeurs)).quantize(CENTIEME, rounding=ROUND_HALF_UP)

    @property
    def est_rotatif(self):
        return self.architecture == ArchitectureMoteur.ROTATIF

    @property
    def largeur_stator_moyenne(self):
        """Moyenne des largeurs de stator mesurées (tous rotors)."""
        if not self.pk:
            return None
        v = [x for r in self.rotors.all() for x in r.stator_valeurs]
        return (sum(v) / len(v)).quantize(CENTIEME, rounding=ROUND_HALF_UP) if v else None

    def cylindree_wankel(self, largeur=None):
        """3·√3 · e · b · (R + a) × rotors, au dixième de cm³ (b mesurée si fournie, sinon constructeur)."""
        r, e = self.wankel_rayon_generateur, self.wankel_excentricite
        b = largeur or self.wankel_largeur
        if not (r and e and b and self.nombre_cylindres):
            return None
        a = self.wankel_equidistante or 0
        v = Decimal(3) * Decimal(3).sqrt() * Decimal(str(e)) * Decimal(str(b)) * (Decimal(str(r)) + Decimal(str(a))) \
            * self.nombre_cylindres / 1000
        return v.quantize(DIXIEME_CM3, rounding=ROUND_HALF_UP)

    @property
    def cylindree_wankel_constructeur(self):
        return self.cylindree_wankel()

    def paliers_par_defaut(self):
        """(manetons, tourillons) selon l'architecture et le nombre de cylindres."""
        return nombre_paliers(self.architecture, self.nombre_cylindres)

    def calculer_cylindree(self):
        if self.est_rotatif:
            # pas d'alésage × course : cylindrée de la trochoïde (largeur de stator mesurée, sinon constructeur)
            v = self.cylindree_wankel(self.largeur_stator_moyenne)
            if v is not None:
                self.cylindree_cm3 = v
            return
        d, c, v = calcul_cylindree(self.alesage_mesure, self.course_mesuree, self.cylindree_cm3, self.nombre_cylindres)
        self.alesage_mesure, self.course_mesuree, self.cylindree_cm3 = d, c, v

    def finaliser(self):
        """Après l'enregistrement des lignes : alésage moyen des chemises si vide, puis cylindrée."""
        if self.alesage_mesure is None and not self.est_rotatif:
            self.alesage_mesure = self.alesage_moyen_chemises
        self.calculer_cylindree()
        type(self).objects.filter(pk=self.pk).update(
            alesage_mesure=self.alesage_mesure,
            course_mesuree=self.course_mesuree,
            cylindree_cm3=self.cylindree_cm3,
        )

    @property
    def cylindree_unitaire_cm3(self):
        if self.cylindree_cm3 and self.nombre_cylindres:
            return (self.cylindree_cm3 / self.nombre_cylindres).quantize(DIXIEME_CM3, rounding=ROUND_HALF_UP)
        return None

    # ---- chambres de combustion
    @property
    def cylindree_unitaire_reference(self):
        """Cylindrée unitaire mesurée, sinon constructeur."""
        if self.cylindree_unitaire_cm3:
            return self.cylindree_unitaire_cm3
        if self.cylindree_constructeur_cm3 and self.nombre_cylindres:
            return self.cylindree_constructeur_cm3 / self.nombre_cylindres
        return None

    def taux_compression_pour(self, volume_chambre):
        if volume_chambre is None:
            return None
        return taux_compression(self.cylindree_unitaire_reference,
                                Decimal(str(volume_chambre)) + (self.volume_complementaire_cm3 or 0))

    @property
    def taux_compression_nominal_calcule(self):
        return self.taux_compression_pour(self.volume_chambre_nominal_cm3)

    def _volumes_chambres(self):
        if not self.pk:
            return []
        return [c.chambre_combustion_cm3 for c in self.cylindres.all() if c.chambre_combustion_cm3 is not None]

    @property
    def volume_chambre_moyen_cm3(self):
        v = self._volumes_chambres()
        return (sum(v) / len(v)).quantize(CENTIEME, rounding=ROUND_HALF_UP) if v else None

    @property
    def ecart_chambres_cm3(self):
        """Écart entre la plus grande et la plus petite chambre (à égaliser sur un moteur préparé)."""
        return _ecart(*self._volumes_chambres())

    @property
    def taux_compression_moyen(self):
        return self.taux_compression_pour(self.volume_chambre_moyen_cm3)

    @property
    def rapport_course_alesage(self):
        if self.alesage_mesure and self.course_mesuree:
            return (self.course_mesuree / self.alesage_mesure).quantize(CENTIEME, rounding=ROUND_HALF_UP)
        return None

    @property
    def type_moteur_geometrie(self):
        r = self.rapport_course_alesage
        if r is None:
            return ""
        if r < Decimal("0.98"):
            return _("Super-carré")
        if r > Decimal("1.02"):
            return _("Longue course")
        return _("Carré")

    @property
    def ecart_cylindree_pct(self):
        if self.cylindree_cm3 and self.cylindree_constructeur_cm3:
            return ((self.cylindree_cm3 - self.cylindree_constructeur_cm3) / self.cylindree_constructeur_cm3
                    * 100).quantize(CENTIEME, rounding=ROUND_HALF_UP)
        return None

    def tolerances_dict(self):
        return {f.name[4:]: getattr(self, f.name) for f in self._meta.fields if f.name.startswith("tol_")}

    def synthese(self):
        """Toutes les cotes contrôlées hors tolérance : [{element, libelle, valeur, mini, maxi}]."""
        hors = []
        for c in self.cylindres.all():
            for ctl in c.controles():
                if ctl["statut"] == StatutCote.HORS:
                    hors.append({"element": _("Cylindre %(n)s") % {"n": c.numero}, **ctl})
        rotatif = self.est_rotatif
        for r in (self.rotors.all() if self.pk else []):
            for ctl in r.controles():
                if ctl["statut"] == StatutCote.HORS:
                    hors.append({"element": _("Rotor %(n)s") % {"n": r.numero}, **ctl})
        for mt in self.manetons.all():
            for ctl in mt.controles():
                if ctl["statut"] == StatutCote.HORS:
                    lib = _("Portée de rotor %(n)s") if rotatif else _("Maneton %(n)s")
                    hors.append({"element": lib % {"n": mt.numero}, **ctl})
        for t in self.tourillons.all():
            for ctl in t.controles():
                if ctl["statut"] == StatutCote.HORS:
                    lib = _("Palier principal %(n)s") if rotatif else _("Tourillon %(n)s")
                    hors.append({"element": lib % {"n": t.numero}, **ctl})
        return hors

    @property
    def nombre_hors_tolerance(self):
        return len(self.synthese())

    # -------------------------
    # RAPPORT (gabarit commun des interventions : aucune pièce facturée)
    # -------------------------
    def generer_rapport_remplacement(self):
        return {"lignes": [], "total_general": Decimal("0.00")}

    # -------------------------
    # SAVE
    # -------------------------
    def save(self, *args, **kwargs):
        self.calculer_cylindree()
        manetons, tourillons = self.paliers_par_defaut()
        if not self.nombre_manetons and manetons:
            self.nombre_manetons = manetons
        if not self.nombre_tourillons and tourillons:
            self.nombre_tourillons = tourillons

        if not self.tech_technicien_id and hasattr(self, "_user"):
            self.assign_technicien(self._user)

        voiture = None
        if self.voiture_exemplaire_id:
            voiture = type(self.voiture_exemplaire).objects.get(pk=self.voiture_exemplaire_id)

        # kilometres_chassis = kilométrage du véhicule AVANT l'intervention (renseigné par la vue)
        if self.kilometrage_metrologie is not None:
            self.kilometrage_variation = max(self.kilometrage_metrologie - (self.kilometres_chassis or 0), 0)
        else:
            self.kilometrage_variation = 0

        if self.main_oeuvre_id and self.voiture_exemplaire_id:
            self.main_oeuvre.descriptif = _("Métrologie moteur") + " " + str(self.voiture_exemplaire)
            self.main_oeuvre.save(update_fields=["descriptif"])

        if self.maintenance_id and self.voiture_exemplaire_id:
            self.maintenance.type_maintenance = Maintenance.TypeMaintenance.METROLOGIE_MOTEUR
            self.maintenance.voiture_exemplaire = self.voiture_exemplaire
            if self.kilometrage_metrologie is not None:
                self.maintenance.kilometres_chassis = self.kilometrage_metrologie
            self.maintenance.save(update_fields=["type_maintenance", "voiture_exemplaire", "kilometres_chassis"])

        super().save(*args, **kwargs)

        # Ne jamais faire redescendre le kilométrage général du véhicule
        if voiture is not None and self.kilometrage_metrologie is not None:
            if int(self.kilometrage_metrologie) >= int(voiture.kilometres_chassis or 0):
                voiture.kilometres_chassis = int(self.kilometrage_metrologie)
                voiture.save(update_fields=["kilometres_chassis"])

    # -------------------------
    # MAIN-D'ŒUVRE
    # -------------------------
    @property
    def temps_main_oeuvre_display(self):
        if not self.main_oeuvre:
            return "0h00"
        heures, minutes = divmod(self.main_oeuvre.temps_minutes or 0, 60)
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
        cout = (Decimal(str(self.main_oeuvre.temps_minutes or 0)) / Decimal("60")
                * Decimal(str(self.main_oeuvre.taux_horaire or 0)))
        return cout.quantize(CENTIEME, rounding=ROUND_HALF_UP)

    @property
    def total_general_avec_main_oeuvre(self):
        return (self.generer_rapport_remplacement()["total_general"] + self.cout_main_oeuvre).quantize(
            CENTIEME, rounding=ROUND_HALF_UP)


# =====================================================================
# MESURES PAR CYLINDRE
# =====================================================================
class MesureCylindre(models.Model):
    metrologie = models.ForeignKey(MetrologieMoteur, on_delete=models.CASCADE, related_name="cylindres",
                                   verbose_name=_("Métrologie"))
    numero = models.PositiveSmallIntegerField(verbose_name=_("Cylindre n°"))

    # Chemise : 3 hauteurs × 2 axes (A = axe du vilebrequin, B = perpendiculaire)
    chemise_haut_a = cote(_("Chemise haut – axe A"))
    chemise_haut_b = cote(_("Chemise haut – axe B"))
    chemise_milieu_a = cote(_("Chemise milieu – axe A"))
    chemise_milieu_b = cote(_("Chemise milieu – axe B"))
    chemise_bas_a = cote(_("Chemise bas – axe A"))
    chemise_bas_b = cote(_("Chemise bas – axe B"))

    # Piston : mêmes repères (A = axe de piston, parallèle au vilebrequin ; B = sens de poussée)
    piston_haut_a = cote(_("Piston haut – axe A"))
    piston_haut_b = cote(_("Piston haut – axe B"))
    piston_milieu_a = cote(_("Piston milieu – axe A"))
    piston_milieu_b = cote(_("Piston milieu – axe B"))
    piston_bas_a = cote(_("Piston bas (jupe) – axe A"))
    piston_bas_b = cote(_("Piston bas (jupe) – axe B"))

    segment_feu_jeu = cote(_("Segment de feu : jeu à la coupe"))
    segment_etancheite_jeu = cote(_("Segment d'étanchéité : jeu à la coupe"))
    segment_racleur_jeu = cote(_("Segment racleur : jeu à la coupe"))

    # Pied de bielle
    pied_bielle_a = cote(_("Pied de bielle – axe A"))
    pied_bielle_b = cote(_("Pied de bielle – axe B"))
    axe_piston_diametre = cote(_("Axe de piston : diamètre"))

    chambre_combustion_cm3 = volume_cm3(_("Volume de la chambre de combustion (cm³)"))

    remarque = models.CharField(max_length=200, blank=True, verbose_name=_("Remarque"))

    class Meta:
        ordering = ["numero", "id"]
        verbose_name = _("Mesure cylindre")
        verbose_name_plural = _("Mesures cylindres")

    def __str__(self):
        return f"Cylindre {self.numero}"

    # ---- chemise
    @property
    def chemise_mesures(self):
        """Six mesures dans l'ordre de REPERES (None si non mesurée)."""
        return [getattr(self, f"chemise_{r}") for r in REPERES]

    @property
    def chemise_valeurs(self):
        return _valeurs(*self.chemise_mesures)

    @property
    def chemise_min(self):
        v = self.chemise_valeurs
        return min(v) if v else None

    @property
    def chemise_max(self):
        v = self.chemise_valeurs
        return max(v) if v else None

    @property
    def chemise_ovalisation(self):
        """Plus grand écart A / B sur une même hauteur."""
        return _ovalisation(self.chemise_mesures)

    @property
    def chemise_conicite(self):
        """Plus grand écart haut / bas sur un même axe."""
        return _conicite(self.chemise_mesures)

    # ---- chambre de combustion
    @property
    def taux_compression(self):
        return self.metrologie.taux_compression_pour(self.chambre_combustion_cm3)

    # ---- piston
    @property
    def piston_mesures(self):
        """Six mesures dans l'ordre de REPERES (None si non mesurée)."""
        return [getattr(self, f"piston_{r}") for r in REPERES]

    @property
    def piston_ovalisation(self):
        """Plus grand écart A / B sur une même hauteur (ovalité de construction + usure)."""
        return _ovalisation(self.piston_mesures)

    @property
    def piston_conicite(self):
        """Plus grand écart haut / bas sur un même axe (conicité de construction + usure)."""
        return _conicite(self.piston_mesures)

    @property
    def jeux_mesures(self):
        """Jeu = Ø chemise − Ø piston au même repère, dans l'ordre de REPERES (None s'il manque une mesure)."""
        return [None if c is None or p is None else Decimal(str(c)) - Decimal(str(p))
                for c, p in zip(self.chemise_mesures, self.piston_mesures)]

    @property
    def jeu_piston_min(self):
        """Jeu de jupe mini : chemise la plus étroite − Ø de jupe (bas du piston, axe B)."""
        if self.piston_bas_b is None or self.chemise_min is None:
            return None
        return self.chemise_min - self.piston_bas_b

    @property
    def jeu_piston_max(self):
        """Jeu de jupe maxi : chemise la plus large − Ø de jupe (bas du piston, axe B)."""
        if self.piston_bas_b is None or self.chemise_max is None:
            return None
        return self.chemise_max - self.piston_bas_b

    # ---- pied de bielle
    @property
    def pied_bielle_ovalisation(self):
        return _ecart(self.pied_bielle_a, self.pied_bielle_b)

    @property
    def jeu_pied_bielle_min(self):
        v = _valeurs(self.pied_bielle_a, self.pied_bielle_b)
        if not v or self.axe_piston_diametre is None:
            return None
        return min(v) - self.axe_piston_diametre

    @property
    def jeu_pied_bielle_max(self):
        v = _valeurs(self.pied_bielle_a, self.pied_bielle_b)
        if not v or self.axe_piston_diametre is None:
            return None
        return max(v) - self.axe_piston_diametre

    def controles(self):
        """Liste des grandeurs contrôlées avec leur statut par rapport aux tolérances."""
        t = self.metrologie.tolerances_dict()
        lignes = [
            (_("Chemise : diamètre mini"), self.chemise_min, t["chemise_diametre_min"], t["chemise_diametre_max"]),
            (_("Chemise : diamètre maxi"), self.chemise_max, t["chemise_diametre_min"], t["chemise_diametre_max"]),
            (_("Chemise : ovalisation"), self.chemise_ovalisation, None, t["chemise_ovalisation_max"]),
            (_("Chemise : conicité"), self.chemise_conicite, None, t["chemise_conicite_max"]),
            (_("Jeu piston / chemise mini"), self.jeu_piston_min, t["jeu_piston_min"], t["jeu_piston_max"]),
            (_("Jeu piston / chemise maxi"), self.jeu_piston_max, t["jeu_piston_min"], t["jeu_piston_max"]),
            (_("Segment de feu : jeu à la coupe"), self.segment_feu_jeu, t["segment_feu_min"], t["segment_feu_max"]),
            (_("Segment d'étanchéité : jeu à la coupe"), self.segment_etancheite_jeu, t["segment_etancheite_min"], t["segment_etancheite_max"]),
            (_("Segment racleur : jeu à la coupe"), self.segment_racleur_jeu, t["segment_racleur_min"], t["segment_racleur_max"]),
            (_("Pied de bielle : ovalisation"), self.pied_bielle_ovalisation, None, t["pied_bielle_ovalisation_max"]),
            (_("Jeu axe / pied de bielle mini"), self.jeu_pied_bielle_min, t["jeu_pied_bielle_min"], t["jeu_pied_bielle_max"]),
            (_("Jeu axe / pied de bielle maxi"), self.jeu_pied_bielle_max, t["jeu_pied_bielle_min"], t["jeu_pied_bielle_max"]),
        ]
        # Piston plus gros que la chemise au même repère : montage impossible ou erreur de mesure
        lignes += [(_("Jeu piston / chemise négatif : %(repere)s") % {"repere": lib}, j, Decimal("0"), None)
                   for lib, j in zip(REPERES_LIBELLES, self.jeux_mesures) if j is not None and j < 0]
        return [
            {"libelle": lib, "valeur": val, "mini": mini, "maxi": maxi, "statut": _verifier(val, mini, maxi)}
            for lib, val, mini, maxi in lignes if val is not None
        ]

    @property
    def nombre_hors_tolerance(self):
        return sum(1 for c in self.controles() if c["statut"] == StatutCote.HORS)


# =====================================================================
# PALIERS DU VILEBREQUIN : MANETONS (têtes de bielle) ET TOURILLONS
# =====================================================================
class _PalierMixin:
    """Calculs communs : diamètre (2 sections × 2 axes), ovalisation, conicité,
    jeu de fonctionnement = alésage des coussinets montés (serrés au couple) − diamètre."""
    cle_tolerance = ""      # "maneton" / "tourillon"

    def libelles(self):
        """Libellés des contrôles : diamètre mini, maxi, ovalisation, conicité, jeu mini, jeu maxi."""
        raise NotImplementedError

    @property
    def valeurs(self):
        return _valeurs(self.section_1_a, self.section_1_b, self.section_2_a, self.section_2_b)

    @property
    def diametre_min(self):
        v = self.valeurs
        return min(v) if v else None

    @property
    def diametre_max(self):
        v = self.valeurs
        return max(v) if v else None

    @property
    def ovalisation(self):
        e = [x for x in (_ecart(self.section_1_a, self.section_1_b), _ecart(self.section_2_a, self.section_2_b))
             if x is not None]
        return max(e) if e else None

    @property
    def conicite(self):
        e = [x for x in (_ecart(self.section_1_a, self.section_2_a), _ecart(self.section_1_b, self.section_2_b))
             if x is not None]
        return max(e) if e else None

    @property
    def coussinet_valeurs(self):
        return _valeurs(self.coussinet_a, self.coussinet_b)

    @property
    def coussinet_ovalisation(self):
        return _ecart(self.coussinet_a, self.coussinet_b)

    @property
    def jeu_min(self):
        """Jeu le plus faible : plus petit alésage de coussinet − plus grand diamètre."""
        c = self.coussinet_valeurs
        if not c or self.diametre_max is None:
            return None
        return min(c) - self.diametre_max

    @property
    def jeu_max(self):
        c = self.coussinet_valeurs
        if not c or self.diametre_min is None:
            return None
        return max(c) - self.diametre_min

    def controles(self):
        t = self.metrologie.tolerances_dict()
        k = self.cle_tolerance
        d_min, d_max, oval, coni, j_min, j_max = self.libelles()
        lignes = [
            (d_min, self.diametre_min, t[f"{k}_diametre_min"], t[f"{k}_diametre_max"]),
            (d_max, self.diametre_max, t[f"{k}_diametre_min"], t[f"{k}_diametre_max"]),
            (oval, self.ovalisation, None, t[f"{k}_ovalisation_max"]),
            (coni, self.conicite, None, t[f"{k}_conicite_max"]),
            (j_min, self.jeu_min, t[f"jeu_{k}_min"], t[f"jeu_{k}_max"]),
            (j_max, self.jeu_max, t[f"jeu_{k}_min"], t[f"jeu_{k}_max"]),
        ]
        return [
            {"libelle": l, "valeur": val, "mini": mini, "maxi": maxi, "statut": _verifier(val, mini, maxi)}
            for l, val, mini, maxi in lignes if val is not None
        ]

    @property
    def nombre_hors_tolerance(self):
        return sum(1 for c in self.controles() if c["statut"] == StatutCote.HORS)


class MesureManeton(_PalierMixin, models.Model):
    """Maneton (tête de bielle) : un par cylindre en ligne / à plat, un pour deux cylindres en V / en W."""
    cle_tolerance = "maneton"

    def libelles(self):
        if self.metrologie.est_rotatif:
            return (_("Portée de rotor : diamètre mini"), _("Portée de rotor : diamètre maxi"),
                    _("Portée de rotor : ovalisation"), _("Portée de rotor : conicité"),
                    _("Jeu coussinet de rotor / portée mini"), _("Jeu coussinet de rotor / portée maxi"))
        return (_("Maneton : diamètre mini"), _("Maneton : diamètre maxi"), _("Maneton : ovalisation"),
                _("Maneton : conicité"), _("Jeu coussinets de bielle / maneton mini"),
                _("Jeu coussinets de bielle / maneton maxi"))

    metrologie = models.ForeignKey(MetrologieMoteur, on_delete=models.CASCADE, related_name="manetons",
                                   verbose_name=_("Métrologie"))
    numero = models.PositiveSmallIntegerField(verbose_name=_("Maneton n°"))
    cylindres = models.CharField(max_length=20, blank=True, verbose_name=_("Cylindres"),
                                 help_text=_("Ex. « 1 / 5 » : bielles des cylindres 1 et 5 sur ce maneton."))

    section_1_a = cote(_("Maneton section 1 – axe A"))
    section_1_b = cote(_("Maneton section 1 – axe B"))
    section_2_a = cote(_("Maneton section 2 – axe A"))
    section_2_b = cote(_("Maneton section 2 – axe B"))
    coussinet_a = cote(_("Coussinets de bielle montés – Ø axe A"))
    coussinet_b = cote(_("Coussinets de bielle montés – Ø axe B"))

    remarque = models.CharField(max_length=200, blank=True, verbose_name=_("Remarque"))

    class Meta:
        ordering = ["numero", "id"]
        verbose_name = _("Mesure maneton")
        verbose_name_plural = _("Mesures manetons")

    def __str__(self):
        return f"Maneton {self.numero}"


class MesureTourillon(_PalierMixin, models.Model):
    """Tourillon (palier de vilebrequin)."""
    cle_tolerance = "tourillon"

    def libelles(self):
        if self.metrologie.est_rotatif:
            return (_("Palier principal : diamètre mini"), _("Palier principal : diamètre maxi"),
                    _("Palier principal : ovalisation"), _("Palier principal : conicité"),
                    _("Jeu coussinet principal / palier mini"), _("Jeu coussinet principal / palier maxi"))
        return (_("Tourillon : diamètre mini"), _("Tourillon : diamètre maxi"), _("Tourillon : ovalisation"),
                _("Tourillon : conicité"), _("Jeu coussinets de palier / tourillon mini"),
                _("Jeu coussinets de palier / tourillon maxi"))

    metrologie = models.ForeignKey(MetrologieMoteur, on_delete=models.CASCADE, related_name="tourillons",
                                   verbose_name=_("Métrologie"))
    numero = models.PositiveSmallIntegerField(verbose_name=_("Tourillon n°"))

    section_1_a = cote(_("Tourillon section 1 – axe A"))
    section_1_b = cote(_("Tourillon section 1 – axe B"))
    section_2_a = cote(_("Tourillon section 2 – axe A"))
    section_2_b = cote(_("Tourillon section 2 – axe B"))
    coussinet_a = cote(_("Coussinets de palier montés – Ø axe A"))
    coussinet_b = cote(_("Coussinets de palier montés – Ø axe B"))

    remarque = models.CharField(max_length=200, blank=True, verbose_name=_("Remarque"))

    class Meta:
        ordering = ["numero", "id"]
        verbose_name = _("Mesure tourillon")
        verbose_name_plural = _("Mesures tourillons")

    def __str__(self):
        return f"Tourillon {self.numero}"


# =====================================================================
# MOTEUR ROTATIF (WANKEL) : MESURES PAR ROTOR
# =====================================================================
class MesureRotor(models.Model):
    """
    Un rotor et son stator (carter trochoïde) avec les flasques qui l'encadrent.
    - Stator : largeur en 4 points (près de la piste) → largeur mini / maxi et écart ; usure de la trochoïde
      (profondeur maxi, petit axe / zone d'échappement).
    - Flasques (avant / intermédiaire / arrière) : usure (marche des segments latéraux) et planéité.
    - Rotor : largeur → jeu latéral = largeur mini du stator − largeur du rotor.
    - Segments d'apex (3) : hauteur, jeu dans la gorge, jeu en longueur (largeur du stator − longueur du segment).
    - Segments latéraux et de coin : jeux.
    Les portées de rotor et paliers principaux de l'arbre excentrique sont saisis comme manetons / tourillons.
    """
    metrologie = models.ForeignKey(MetrologieMoteur, on_delete=models.CASCADE, related_name="rotors",
                                   verbose_name=_("Métrologie"))
    numero = models.PositiveSmallIntegerField(verbose_name=_("Rotor n°"))

    stator_largeur_1 = cote(_("Stator : largeur point 1"))
    stator_largeur_2 = cote(_("Stator : largeur point 2"))
    stator_largeur_3 = cote(_("Stator : largeur point 3"))
    stator_largeur_4 = cote(_("Stator : largeur point 4"))
    trochoide_usure = cote(_("Trochoïde : usure maxi mesurée"))
    flasque_avant_usure = cote(_("Flasque avant : usure"))
    flasque_arriere_usure = cote(_("Flasque arrière : usure"))
    flasque_planeite = cote(_("Flasques : défaut de planéité"))
    rotor_largeur = cote(_("Rotor : largeur"))
    apex_1_hauteur = cote(_("Segment d'apex 1 : hauteur"))
    apex_2_hauteur = cote(_("Segment d'apex 2 : hauteur"))
    apex_3_hauteur = cote(_("Segment d'apex 3 : hauteur"))
    apex_gorge_jeu = cote(_("Segments d'apex : jeu dans la gorge (maxi)"))
    apex_longueur_jeu = cote(_("Segments d'apex : jeu en longueur (maxi)"))
    segment_lateral_gorge_jeu = cote(_("Segments latéraux : jeu dans la gorge (maxi)"))
    segment_lateral_coin_jeu = cote(_("Segment latéral / segment de coin : jeu (maxi)"))
    segment_coin_jeu = cote(_("Segments de coin : jeu dans le logement (maxi)"))

    remarque = models.CharField(max_length=200, blank=True, verbose_name=_("Remarque"))

    class Meta:
        ordering = ["numero", "id"]
        verbose_name = _("Mesure rotor (Wankel)")
        verbose_name_plural = _("Mesures rotors (Wankel)")

    def __str__(self):
        return f"Rotor {self.numero}"

    @property
    def stator_valeurs(self):
        return _valeurs(self.stator_largeur_1, self.stator_largeur_2, self.stator_largeur_3, self.stator_largeur_4)

    @property
    def stator_largeur_min(self):
        v = self.stator_valeurs
        return min(v) if v else None

    @property
    def stator_largeur_max(self):
        v = self.stator_valeurs
        return max(v) if v else None

    @property
    def stator_largeur_ecart(self):
        return _ecart(*self.stator_valeurs)

    @property
    def flasque_usure_max(self):
        v = _valeurs(self.flasque_avant_usure, self.flasque_arriere_usure)
        return max(v) if v else None

    @property
    def jeu_lateral(self):
        """Largeur mini du stator − largeur du rotor (manuel Mazda : largeur du stator − largeur maxi du rotor)."""
        if self.rotor_largeur is None or self.stator_largeur_min is None:
            return None
        return self.stator_largeur_min - self.rotor_largeur

    @property
    def apex_hauteur_min(self):
        v = _valeurs(self.apex_1_hauteur, self.apex_2_hauteur, self.apex_3_hauteur)
        return min(v) if v else None

    def controles(self):
        t = self.metrologie.tolerances_dict()
        lignes = [
            (_("Stator : largeur mini"), self.stator_largeur_min, t["stator_largeur_min"], t["stator_largeur_max"]),
            (_("Stator : largeur maxi"), self.stator_largeur_max, t["stator_largeur_min"], t["stator_largeur_max"]),
            (_("Stator : écart de largeur"), self.stator_largeur_ecart, None, t["stator_largeur_ecart_max"]),
            (_("Trochoïde : usure"), self.trochoide_usure, None, t["trochoide_usure_max"]),
            (_("Flasques : usure"), self.flasque_usure_max, None, t["flasque_usure_max"]),
            (_("Flasques : planéité"), self.flasque_planeite, None, t["flasque_planeite_max"]),
            (_("Jeu latéral rotor / flasques"), self.jeu_lateral, t["jeu_lateral_rotor_min"], t["jeu_lateral_rotor_max"]),
            (_("Segment d'apex : hauteur mini"), self.apex_hauteur_min, t["apex_hauteur_min"], None),
            (_("Segment d'apex : jeu dans la gorge"), self.apex_gorge_jeu, None, t["jeu_apex_gorge_max"]),
            (_("Segment d'apex : jeu en longueur"), self.apex_longueur_jeu, None, t["jeu_apex_longueur_max"]),
            (_("Segment latéral : jeu dans la gorge"), self.segment_lateral_gorge_jeu, None,
             t["jeu_segment_lateral_gorge_max"]),
            (_("Segment latéral / segment de coin : jeu"), self.segment_lateral_coin_jeu, None,
             t["jeu_segment_lateral_coin_max"]),
            (_("Segment de coin : jeu dans le logement"), self.segment_coin_jeu, None, t["jeu_segment_coin_max"]),
        ]
        return [
            {"libelle": lib, "valeur": val, "mini": mini, "maxi": maxi, "statut": _verifier(val, mini, maxi)}
            for lib, val, mini, maxi in lignes if val is not None
        ]

    @property
    def nombre_hors_tolerance(self):
        return sum(1 for c in self.controles() if c["statut"] == StatutCote.HORS)
