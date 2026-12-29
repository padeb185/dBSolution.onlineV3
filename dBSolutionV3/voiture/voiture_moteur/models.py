from django.db import models
from django.db.models import Q
import uuid
from django.utils.translation import gettext_lazy as _, pgettext_lazy
from maintenance.choices import HuileEtat
from voiture.voiture_boite.models import VoitureBoite




class TypeMoteur(models.TextChoices):
    TURBO = "TURBO", _("Turbo")
    ATMOSPHERIQUE = "ATM", _("Atmosphérique")
    WANKEL = "WANKEL", _("Wankel")
    HYBRIDE_ESSENCE = "HYB_E", _("Hybride essence")
    HYBRIDE_TURBO_ESSENCE = "HYB_TE", _("Hybride turbo essence")
    ELECTRIQUE = "ELEC", _("Machine électrique")

class TypeCarburant(models.TextChoices):
    ESSENCE = "ESS", _("Essence")
    DIESEL = "DSL", _("Diesel")
    ELECTRICITE = "ELEC", _("Électricité")
    CNG = "CNG", _("Gaz naturel (CNG)")
    LPG = "LPG", _("GPL")
    HYDROGENE = "H2", _("Hydrogène")

class TypeDistribution(models.TextChoices):
    CHAINE = "CHAINE", _("Chaîne")
    COURROIE = "COURROIE", _("Courroie")
    AUCUNE = "AUCUNE", _("Aucune (électrique / rotatif)")
    NC = "NC", _("Non communiquée")

class ArchitectureMoteur(models.TextChoices):
    # Contexte : « En ligne » ne doit pas reprendre la traduction « online »
    EN_LIGNE = "EN_LIGNE", pgettext_lazy("architecture moteur", "En ligne")
    V = "V", pgettext_lazy("architecture moteur", "En V")
    VR = "VR", pgettext_lazy("architecture moteur", "En VR (V étroit)")
    W = "W", pgettext_lazy("architecture moteur", "En W")
    PLAT = "PLAT", pgettext_lazy("architecture moteur", "À plat (boxer)")
    ROTATIF = "ROTATIF", pgettext_lazy("architecture moteur", "Rotatif (Wankel)")
    SANS = "SANS", pgettext_lazy("architecture moteur", "Sans objet (électrique)")


class MoteurVoiture(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    # Relations multiples
    voitures_modeles = models.ManyToManyField(
        "voiture_modele.VoitureModele",
        related_name="moteurs",
        blank=True
    )

    voitures_exemplaires = models.ManyToManyField(
        "voiture_exemplaire.VoitureExemplaire",
        related_name="moteurs",
        blank=True
    )



    # Spécifications moteur
    motoriste = models.CharField(max_length=40)
    code_moteur = models.CharField(max_length=50)
    type_moteur = models.CharField(max_length=40, choices=TypeMoteur.choices)
    carburant = models.CharField(max_length=40, choices=TypeCarburant.choices)
    cylindree_l = models.FloatField(verbose_name="Cylindrée (L)")
    distribution = models.CharField(max_length=40, choices=TypeDistribution.choices)
    nombre_cylindres = models.IntegerField(
        default=1,
        verbose_name="Nombre de cylindres",
        null=True,
        blank=True)
    architecture = models.CharField(
        max_length=10, choices=ArchitectureMoteur.choices, blank=True, default="",
        verbose_name=_("Architecture"),
        help_text=_("Vide : déduite du code moteur et du nombre de cylindres."),
    )
    puissance_ch = models.IntegerField(null=True, blank=True)
    puissance_tr_min = models.IntegerField(verbose_name="Puissance à (tr/min)", null=True, blank=True)
    couple_nm = models.IntegerField(null=True, blank=True)
    couple_tr_min = models.PositiveIntegerField(verbose_name="Couple à (tr/min)", null=True, blank=True)
    # Cotes constructeur (reprises automatiquement dans la métrologie moteur)
    alesage_mm = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True,
                                     verbose_name=_("Alésage (mm)"))
    course_mm = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True,
                                    verbose_name=_("Course (mm)"))
    # Moteur rotatif (Wankel) : pas d'alésage × course mais une trochoïde (data/wankel.py) ;
    # le nombre de cylindres est alors le nombre de rotors. Cylindrée = 3·√3 · e · b · R × rotors.
    rayon_generateur_mm = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True,
                                              verbose_name=_("Wankel : rayon générateur R (mm)"))
    excentricite_mm = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True,
                                          verbose_name=_("Wankel : excentricité e (mm)"))
    largeur_rotor_mm = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True,
                                           verbose_name=_("Wankel : largeur du rotor b (mm)"))
    taux_compression = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True,
                                           verbose_name=_("Taux de compression"),
                                           help_text=_("Exemple : 10,5 pour 10,5:1"))
    qualite_huile = models.CharField(max_length=25, choices=HuileEtat.choices, default=HuileEtat.ZERO_30,verbose_name=_("Qualité d'huile"))
    quantite_huile_l = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    kilometres_chassis = models.PositiveIntegerField(default=0, null=True, blank=True)
    numero_moteur = models.PositiveSmallIntegerField(default=1, null=True, blank=True)
    intervalle_km_entretien = models.PositiveIntegerField(default=15000, null=True, blank=True)
    # Courroie de distribution : préconisation constructeur, le premier des deux termes atteint
    remplacement_courroie_km = models.PositiveIntegerField(
        _("Remplacement courroie (km)"), null=True, blank=True,
        help_text=_("Kilométrage constructeur avant remplacement de la courroie de distribution."))
    remplacement_courroie_ans = models.PositiveSmallIntegerField(
        _("Remplacement courroie (années)"), null=True, blank=True,
        help_text=_("Nombre d'années constructeur avant remplacement (le premier des deux termes atteint)."))
    date_creation = models.DateTimeField(auto_now_add=True)

    boite = models.ForeignKey(VoitureBoite, null=True, blank=True, on_delete=models.SET_NULL, related_name="moteurs")


    remarques = models.TextField(verbose_name=_("Remarques"), blank=True, null=True)

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)



    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(numero_moteur__gte=1) & Q(numero_moteur__lte=10),
                name="numero_moteur_1_10"
            ),
        ]

    def __str__(self):
        return f"Moteur {self.motoriste} - {self.cylindree_l}L - {self.type_moteur} - {self.puissance_ch} ch"

    @property
    def est_rotatif(self):
        return self.architecture == ArchitectureMoteur.ROTATIF or self.type_moteur == "WANKEL"

    @property
    def cylindree_wankel_cm3(self):
        """3·√3 · e · b · R × rotors (convention constructeur), si la trochoïde est renseignée."""
        from .data.wankel import cylindree_wankel_cm3
        return cylindree_wankel_cm3(self.rayon_generateur_mm, self.excentricite_mm, self.largeur_rotor_mm,
                                    self.nombre_cylindres)

    @property
    def a_courroie(self):
        return (self.distribution or "").upper() == "COURROIE"

    def remplacement_courroie(self):
        """(km, ans) du remplacement de la courroie : valeurs saisies, sinon préconisation du référentiel ;
        (None, None) pour un moteur sans courroie."""
        if not self.a_courroie:
            return None, None
        if self.remplacement_courroie_km or self.remplacement_courroie_ans:
            return self.remplacement_courroie_km, self.remplacement_courroie_ans
        from .data.courroies import remplacement_courroie
        return remplacement_courroie(self.motoriste, self.code_moteur, self.distribution)

    def tolerances_constructeur(self):
        """Tolérances de métrologie du constructeur pour ce moteur : (valeurs, sources) – voir tolerances.py."""
        from .tolerances import tolerances_moteur
        return tolerances_moteur(self)

    def prochain_entretien_km(self):
        return self.kilometres_moteur + self.intervalle_km_entretien

    def remplacer_moteur(self):
        if self.numero_moteur < 20:
            self.numero_moteur += 1
            self.save()

    def save(self, *args, **kwargs):

        # On ne copie que si on crée un nouveau moteur
        if not self.pk and self.code_moteur and self.motoriste:
            moteur_existant = MoteurVoiture.objects.filter(
                code_moteur=self.code_moteur,
                motoriste=self.motoriste
            ).first()

            if moteur_existant:
                champs_a_copier = [
                    "type_moteur", "carburant", "cylindree_l",
                    "distribution", "nombre_cylindres", "architecture", "puissance_ch",
                    "puissance_tr_min", "couple_nm", "couple_tr_min",
                    "qualite_huile", "quantite_huile_l", "intervalle_km_entretien",
                    "alesage_mm", "course_mm", "taux_compression",
                    "rayon_generateur_mm", "excentricite_mm", "largeur_rotor_mm",
                    "remplacement_courroie_km", "remplacement_courroie_ans",
                ]

                for champ in champs_a_copier:
                    setattr(self, champ, getattr(moteur_existant, champ))

        if not self.architecture:
            from .architecture import architecture_par_defaut
            self.architecture = architecture_par_defaut(
                self.motoriste, self.code_moteur, self.nombre_cylindres, self.type_moteur)

        super().save(*args, **kwargs)



# =====================================================================
# TOLÉRANCES CONSTRUCTEUR DE MÉTROLOGIE (par constructeur et par moteur)
# =====================================================================
def _cote(verbose_name):
    """Cote en millimètres, au centième (comme la métrologie moteur)."""
    return models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True, verbose_name=verbose_name)


class PreparationMoteur(models.TextChoices):
    """Usage / préparation du moteur : jeux de fonctionnement propres à chaque usage (jeux souvent plus larges
    en compétition). Les champs non renseignés pour une préparation reprennent les jeux standard."""
    STANDARD = "standard", _("Standard (route)")
    SPORT = "sport", _("Sport")
    RALLYE = "rallye", _("Rallye")
    COMPETITION = "competition", _("Compétition (circuit)")


class ToleranceMoteur(models.Model):
    """
    Données constructeur de métrologie : tolérances d'un moteur (motoriste + code moteur) ou règles générales
    d'un constructeur (code moteur vide). Reprises à la création d'une métrologie moteur
    (voiture/voiture_moteur/tolerances.py).
    """
    motoriste = models.CharField(_("Constructeur (motoriste)"), max_length=40)
    code_moteur = models.CharField(
        _("Code moteur"), max_length=50, blank=True, default="",
        help_text=_("Vide : tolérances générales du constructeur, appliquées à tous ses moteurs "
                    "(complétées par celles du code moteur)."),
    )
    source = models.CharField(
        _("Source"), max_length=120, blank=True, default="",
        help_text=_("Ex. manuel de réparation, RTA n°…, Elsa, WIS, métrologie du véhicule…"),
    )
    preparation = models.CharField(
        _("Préparation / usage"), max_length=12, choices=PreparationMoteur.choices, default=PreparationMoteur.STANDARD,
        help_text=_("Jeux du moteur standard, sport, rallye ou compétition. Une valeur vide reprend celle du standard."),
    )

    tol_chemise_diametre_min = _cote(_("Chemise : diamètre mini"))
    tol_chemise_diametre_max = _cote(_("Chemise : diamètre maxi (usure)"))
    tol_chemise_ovalisation_max = _cote(_("Chemise : ovalisation maxi"))
    tol_chemise_conicite_max = _cote(_("Chemise : conicité maxi"))
    tol_jeu_piston_min = _cote(_("Jeu piston / chemise mini"))
    tol_jeu_piston_max = _cote(_("Jeu piston / chemise maxi"))
    tol_segment_feu_min = _cote(_("Segment de feu : jeu à la coupe mini"))
    tol_segment_feu_max = _cote(_("Segment de feu : jeu à la coupe maxi"))
    tol_segment_etancheite_min = _cote(_("Segment d'étanchéité : jeu à la coupe mini"))
    tol_segment_etancheite_max = _cote(_("Segment d'étanchéité : jeu à la coupe maxi"))
    tol_segment_racleur_min = _cote(_("Segment racleur : jeu à la coupe mini"))
    tol_segment_racleur_max = _cote(_("Segment racleur : jeu à la coupe maxi"))
    tol_maneton_diametre_min = _cote(_("Maneton : diamètre mini"))
    tol_maneton_diametre_max = _cote(_("Maneton : diamètre maxi"))
    tol_maneton_ovalisation_max = _cote(_("Maneton : ovalisation maxi"))
    tol_maneton_conicite_max = _cote(_("Maneton : conicité maxi"))
    tol_tourillon_diametre_min = _cote(_("Tourillon : diamètre mini"))
    tol_tourillon_diametre_max = _cote(_("Tourillon : diamètre maxi"))
    tol_tourillon_ovalisation_max = _cote(_("Tourillon : ovalisation maxi"))
    tol_tourillon_conicite_max = _cote(_("Tourillon : conicité maxi"))
    tol_jeu_maneton_min = _cote(_("Jeu coussinets de bielle / maneton mini"))
    tol_jeu_maneton_max = _cote(_("Jeu coussinets de bielle / maneton maxi"))
    tol_jeu_tourillon_min = _cote(_("Jeu coussinets de palier / tourillon mini"))
    tol_jeu_tourillon_max = _cote(_("Jeu coussinets de palier / tourillon maxi"))
    tol_pied_bielle_ovalisation_max = _cote(_("Pied de bielle : ovalisation maxi"))
    tol_jeu_pied_bielle_min = _cote(_("Jeu axe / pied de bielle mini"))
    tol_jeu_pied_bielle_max = _cote(_("Jeu axe / pied de bielle maxi"))
    # Moteur rotatif (Wankel)
    tol_stator_largeur_min = _cote(_("Stator : largeur mini"))
    tol_stator_largeur_max = _cote(_("Stator : largeur maxi"))
    tol_stator_largeur_ecart_max = _cote(_("Stator : écart de largeur maxi"))
    tol_trochoide_usure_max = _cote(_("Trochoïde : usure maxi"))
    tol_flasque_usure_max = _cote(_("Flasques : usure maxi"))
    tol_flasque_planeite_max = _cote(_("Flasques : défaut de planéité maxi"))
    tol_jeu_lateral_rotor_min = _cote(_("Jeu latéral rotor / flasques mini"))
    tol_jeu_lateral_rotor_max = _cote(_("Jeu latéral rotor / flasques maxi"))
    tol_apex_hauteur_min = _cote(_("Segment d'apex : hauteur mini"))
    tol_jeu_apex_gorge_max = _cote(_("Segment d'apex : jeu dans la gorge maxi"))
    tol_jeu_apex_longueur_max = _cote(_("Segment d'apex : jeu en longueur maxi"))
    tol_jeu_segment_lateral_gorge_max = _cote(_("Segment latéral : jeu dans la gorge maxi"))
    tol_jeu_segment_lateral_coin_max = _cote(_("Segment latéral / segment de coin : jeu maxi"))
    tol_jeu_segment_coin_max = _cote(_("Segment de coin : jeu dans son logement maxi"))
    volume_chambre_nominal_cm3 = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True,
                                 verbose_name=_("Volume de la chambre de combustion constructeur (cm³)"))
    volume_complementaire_cm3 = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True,
                                verbose_name=_("Volume joint de culasse + piston (cm³)"))

    remarques = models.TextField(_("Remarques"), blank=True, default="")
    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True)

    class Meta:
        verbose_name = _("Tolérances constructeur (métrologie)")
        verbose_name_plural = _("Tolérances constructeur (métrologie)")
        ordering = ["motoriste", "code_moteur", "preparation"]
        constraints = [
            models.UniqueConstraint(fields=["motoriste", "code_moteur", "preparation"], name="tolerance_moteur_unique"),
        ]

    def __str__(self):
        nom = f"{self.motoriste} {self.code_moteur}".strip() if self.code_moteur else \
            f"{self.motoriste} – " + str(_("tous moteurs"))
        if self.preparation and self.preparation != PreparationMoteur.STANDARD:
            nom += f" ({self.get_preparation_display()})"
        return nom

    @property
    def est_generale(self):
        return not (self.code_moteur or "").strip()

    @property
    def nombre_renseignees(self):
        from .tolerances import CHAMPS
        return sum(1 for c in CHAMPS if getattr(self, c) is not None)

    def moteurs(self):
        """Fiches moteur concernées (même motoriste ; même code moteur sauf pour une référence générale)."""
        from .tolerances import normaliser_code
        qs = MoteurVoiture.objects.filter(motoriste__iexact=self.motoriste)
        if self.est_generale:
            return qs
        code = normaliser_code(self.code_moteur)
        return [m for m in qs if normaliser_code(m.code_moteur) == code]

    def save(self, *args, **kwargs):
        self.motoriste = " ".join((self.motoriste or "").split())
        self.code_moteur = (self.code_moteur or "").strip()
        super().save(*args, **kwargs)


# =====================================================================
# COUPLES DE SERRAGE (données constructeur, par motoriste + code moteur)
# =====================================================================
class OrganeSerrage(models.TextChoices):
    VILEBREQUIN = "VILEBREQUIN", _("Paliers de vilebrequin (chapeaux)")
    BIELLES = "BIELLES", _("Chapeaux de bielles")
    CULASSE = "CULASSE", _("Culasse (vis de culasse)")
    ARBRES_CAMES = "ARBRES_CAMES", _("Chapeaux d'arbres à cames")
    CACHE_SOUPAPES = "CACHE_SOUPAPES", _("Cache-soupapes (couvre-culasse)")
    CARTER_HUILE = "CARTER_HUILE", _("Carter d'huile")
    BOUGIES = "BOUGIES", _("Bougies")
    POULIES_AAC = "POULIES_AAC", _("Poulies / pignons d'arbres à cames")
    GALET_TENDEUR = "GALET_TENDEUR", _("Galet tendeur")
    GALET_ENROULEUR = "GALET_ENROULEUR", _("Galet enrouleur")
    POULIE_DAMPER = "POULIE_DAMPER", _("Poulie damper (vilebrequin)")
    TENDEUR_CHAINE = "TENDEUR_CHAINE", _("Tendeur de chaîne")
    GUIDES_CHAINE = "GUIDES_CHAINE", _("Guides de chaîne")
    AUTRE = "AUTRE", _("Autre")


class UniteCouple(models.TextChoices):
    NM = "NM", "Nm"
    DANM = "DANM", "daN·m"
    KGFM = "KGFM", "kgf·m"
    LBFFT = "LBFFT", "lbf·ft (ft-lb)"
    LBFIN = "LBFIN", "lbf·in (in-lb)"


# Conversion vers le newton-mètre
FACTEURS_NM = {"NM": 1, "DANM": 10, "KGFM": 9.80665, "LBFFT": 1.3558179, "LBFIN": 0.1129848}


class CoupleSerrage(models.Model):
    """
    Couple de serrage constructeur d'un organe du moteur : couple (Nm ou autre unité), serrage angulaire (°),
    ou les deux, éventuellement en plusieurs étapes (ex. culasse : 30 Nm, puis 90°, puis 90°).
    Partagé par toutes les fiches moteur du même motoriste et code moteur.
    """
    motoriste = models.CharField(_("Constructeur (motoriste)"), max_length=40)
    code_moteur = models.CharField(_("Code moteur"), max_length=50)
    organe = models.CharField(_("Organe"), max_length=20, choices=OrganeSerrage.choices)
    precision = models.CharField(_("Précision"), max_length=80, blank=True,
                                 help_text=_("Ex. : vis M10, côté distribution, vis neuves…"))
    etape = models.PositiveSmallIntegerField(_("Étape"), default=1)
    couple = models.DecimalField(_("Couple"), max_digits=7, decimal_places=2, null=True, blank=True)
    unite = models.CharField(_("Unité"), max_length=6, choices=UniteCouple.choices, default=UniteCouple.NM)
    angle_degres = models.PositiveSmallIntegerField(_("Serrage angulaire (°)"), null=True, blank=True)
    remarque = models.CharField(_("Remarque"), max_length=200, blank=True,
                                help_text=_("Ex. : ordre de serrage en spirale, vis à remplacer, filets huilés…"))
    source = models.CharField(_("Source"), max_length=120, blank=True)
    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True)

    class Meta:
        verbose_name = _("Couple de serrage")
        verbose_name_plural = _("Couples de serrage")
        ordering = ["motoriste", "code_moteur", "organe", "precision", "etape"]

    def __str__(self):
        return f"{self.motoriste} {self.code_moteur} – {self.get_organe_display()} – {self.valeur_affichage}"

    @property
    def couple_nm(self):
        if self.couple is None:
            return None
        return round(float(self.couple) * FACTEURS_NM.get(self.unite, 1), 1)

    @property
    def valeur_affichage(self):
        morceaux = []
        if self.couple is not None:
            v = f"{self.couple:f}"
            if "." in v:
                v = v.rstrip("0").rstrip(".")      # 25.00 → 25 ; 6.50 → 6.5 ; 30 reste 30
            txt = f"{v} {self.get_unite_display().split(' ')[0]}"
            if self.unite != UniteCouple.NM:
                txt += f" (≈ {self.couple_nm:g} Nm)"
            morceaux.append(txt)
        if self.angle_degres is not None:
            morceaux.append(f"{'+ ' if morceaux else ''}{self.angle_degres}°")
        return " ".join(morceaux) or "—"

    def save(self, *args, **kwargs):
        self.motoriste = " ".join((self.motoriste or "").split())
        self.code_moteur = (self.code_moteur or "").strip()
        super().save(*args, **kwargs)
