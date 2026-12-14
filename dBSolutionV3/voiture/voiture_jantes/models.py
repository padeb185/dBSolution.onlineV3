import uuid
from decimal import Decimal

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _


class FabricantJante(models.TextChoices):
    CONSTRUCTEUR_OEM = "CONSTRUCTEUR_OEM", _("Constructeur (origine)")
    ADVAN = "ADVAN", "Advan (Yokohama)"
    AEZ = "AEZ", "AEZ"
    ALPINA = "ALPINA", "Alpina"
    APEX = "APEX", "Apex"
    ATS = "ATS", "ATS"
    BBS = "BBS", "BBS"
    BC_FORGED = "BC_FORGED", "BC Forged"
    BORBET = "BORBET", "Borbet"
    BRAID = "BRAID", "Braid"
    BRIXTON = "BRIXTON", "Brixton Forged"
    COMPOMOTIVE = "COMPOMOTIVE", "Compomotive"
    CROMODORA = "CROMODORA", "Cromodora"
    DOTZ = "DOTZ", "Dotz"
    ENKEI = "ENKEI", "Enkei"
    FONDMETAL = "FONDMETAL", "Fondmetal"
    FORGELINE = "FORGELINE", "Forgeline"
    FUCHS = "FUCHS", "Fuchs"
    GOTTI = "GOTTI", "Gotti"
    HRE = "HRE", "HRE"
    JAPAN_RACING = "JAPAN_RACING", "Japan Racing"
    KONIG = "KONIG", "Konig"
    MAK = "MAK", "MAK"
    MOMO = "MOMO", "Momo"
    MSW = "MSW", "MSW (OZ)"
    OZ = "OZ", "OZ Racing"
    RAYS = "RAYS", "Rays / Volk Racing"
    RIAL = "RIAL", "Rial"
    RONAL = "RONAL", "Ronal"
    ROTIFORM = "ROTIFORM", "Rotiform"
    SPARCO = "SPARCO", "Sparco"
    SPEEDLINE = "SPEEDLINE", "Speedline Corse"
    TEAM_DYNAMICS = "TEAM_DYNAMICS", "Team Dynamics"
    VOSSEN = "VOSSEN", "Vossen"
    WEDS = "WEDS", "Weds"
    WORK = "WORK", "Work Wheels"
    AUTRE = "AUTRE", _("Autre")


class MatiereJante(models.TextChoices):
    ACIER = "ACIER", _("Acier (tôle)")
    ALUMINIUM = "ALUMINIUM", _("Aluminium")
    ALU_COULE = "ALU_COULE", _("Aluminium coulé")
    ALU_FLOW_FORMING = "ALU_FLOW_FORMING", _("Aluminium flow-forming")
    ALU_FORGE = "ALU_FORGE", _("Aluminium forgé")
    MAGNESIUM = "MAGNESIUM", _("Magnésium")
    COMPOSITE = "COMPOSITE", _("Composite")
    CARBONE = "CARBONE", _("Composite fibre de carbone")
    CARBONE_ALU = "CARBONE_ALU", _("Hybride carbone / aluminium")
    NON_PRECISEE = "NON_PRECISEE", _("Non précisée")


# Famille de matière (acier / aluminium / composite / magnésium) pour les filtres et l'affichage
FAMILLES_MATIERE = {
    MatiereJante.ACIER: _("Acier"),
    MatiereJante.ALUMINIUM: _("Aluminium"), MatiereJante.ALU_COULE: _("Aluminium"),
    MatiereJante.ALU_FLOW_FORMING: _("Aluminium"), MatiereJante.ALU_FORGE: _("Aluminium"),
    MatiereJante.MAGNESIUM: _("Magnésium"),
    MatiereJante.COMPOSITE: _("Composite"), MatiereJante.CARBONE: _("Composite"), MatiereJante.CARBONE_ALU: _("Composite"),
    MatiereJante.NON_PRECISEE: _("Non précisée"),
}


class TypeFixation(models.TextChoices):
    VIS = "VIS", _("Vis (boulons de roue)")
    ECROUS = "ECROUS", _("Écrous sur goujons")
    ECROU_CENTRAL = "ECROU_CENTRAL", _("Écrou central")


class ConstructionJante(models.TextChoices):
    MONOBLOC = "MONOBLOC", _("1 pièce (monobloc)")
    DEUX_PIECES = "DEUX_PIECES", _("2 pièces")
    TROIS_PIECES = "TROIS_PIECES", _("3 pièces")


class ProfilRebord(models.TextChoices):
    J = "J", "J"
    JJ = "JJ", "JJ"
    JK = "JK", "JK"
    K = "K", "K"
    B = "B", "B"
    P = "P", "P"


class NombreFixations(models.IntegerChoices):
    ECROU_CENTRAL = 1, _("Écrou central (centerlock)")
    TROIS = 3, "3"
    QUATRE = 4, "4"
    CINQ = 5, "5"
    SIX = 6, "6"
    HUIT = 8, "8"


# Valeurs à une décimale (« 18.0 ») : identiques à ce que renvoie la base,
# pour que le menu déroulant retrouve la valeur enregistrée.
DIAMETRES = sorted(
    (Decimal(f"{d:.1f}"), f'{d:g}"'.replace(".", ","))
    for d in (10, 12, 13, 14, 15, 16, 16.5, 17, 18, 19, 20, 21, 22, 23, 24)
)


class VoitureJante(models.Model):
    """Jeu de jantes du catalogue de la société, lié à un ou plusieurs véhicules."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    societe = models.ForeignKey(
        "societe.Societe",
        on_delete=models.CASCADE,
        related_name="jantes",
        null=True,
        blank=True,
    )

    voitures_modeles = models.ManyToManyField(
        "voiture_modele.VoitureModele",
        related_name="jantes",
        blank=True,
    )
    voitures_exemplaires = models.ManyToManyField(
        "voiture_exemplaire.VoitureExemplaire",
        related_name="jantes",
        blank=True,
        verbose_name=_("Véhicules"),
    )

    # ---------------- Identification ----------------
    fabricant = models.CharField(
        max_length=30, choices=FabricantJante.choices,
        default=FabricantJante.CONSTRUCTEUR_OEM, verbose_name=_("Fabricant"),
    )
    marque_constructeur = models.ForeignKey(
        "voiture_marque.VoitureMarque", null=True, blank=True, on_delete=models.SET_NULL, related_name="jantes_origine",
        verbose_name=_("Marque du véhicule"),
        help_text=_("Jantes du constructeur : marque de voiture d'origine."),
    )
    nom_modele = models.CharField(max_length=80, blank=True, default="", verbose_name=_("Modèle de jante"))
    reference = models.CharField(max_length=50, blank=True, default="", verbose_name=_("Référence jante avant / n° OEM"))
    reference_ar = models.CharField(max_length=50, blank=True, default="", verbose_name=_("Référence jante arrière / n° OEM"))
    origine = models.BooleanField(default=True, verbose_name=_("Jantes d'origine"))
    competition = models.BooleanField(default=False, verbose_name=_("Jantes compétition"))

    # ---------------- Construction ----------------
    matiere = models.CharField(
        max_length=20, choices=MatiereJante.choices,
        default=MatiereJante.ALU_COULE, verbose_name=_("Matière"),
    )
    construction = models.CharField(
        max_length=15, choices=ConstructionJante.choices,
        default=ConstructionJante.MONOBLOC, verbose_name=_("Jante en pièces"),
    )
    finition = models.CharField(max_length=60, blank=True, default="", verbose_name=_("Couleur / finition"))

    # ---------------- Fixation ----------------
    nombre_fixations = models.PositiveSmallIntegerField(
        choices=NombreFixations.choices, default=NombreFixations.CINQ,
        verbose_name=_("Nombre de goujons / vis"),
    )
    entraxe_mm = models.DecimalField(
        max_digits=5, decimal_places=1, null=True, blank=True,
        validators=[MinValueValidator(Decimal("70")), MaxValueValidator(Decimal("210"))],
        verbose_name=_("Entraxe (PCD, mm)"),
        help_text=_("Ex. 105 pour une jante 5x105."),
    )
    alesage_mm = models.DecimalField(
        max_digits=5, decimal_places=1, null=True, blank=True,
        validators=[MinValueValidator(Decimal("40")), MaxValueValidator(Decimal("170"))],
        verbose_name=_("Alésage central (mm)"),
    )
    type_fixation = models.CharField(
        max_length=15, choices=TypeFixation.choices, blank=True, default="",
        verbose_name=_("Type de fixation"),
    )
    filetage = models.CharField(
        max_length=20, blank=True, default="", verbose_name=_("Filetage"),
        help_text=_("Ex. M14 x 1,5"),
    )
    couple_serrage_nm = models.PositiveSmallIntegerField(
        null=True, blank=True, validators=[MaxValueValidator(1000)],
        verbose_name=_("Couple de serrage (Nm)"),
    )

    # ---------------- Dimensions avant ----------------
    diametre_av = models.DecimalField(
        max_digits=4, decimal_places=1, choices=DIAMETRES, default=Decimal("17.0"),
        verbose_name=_("Diamètre avant (pouces)"),
    )
    largeur_av = models.DecimalField(
        max_digits=4, decimal_places=1, default=Decimal("7.5"),
        validators=[MinValueValidator(Decimal("3")), MaxValueValidator(Decimal("16"))],
        verbose_name=_("Largeur avant (J, pouces)"),
    )
    profil = models.CharField(
        max_length=10, choices=ProfilRebord.choices, default=ProfilRebord.J,
        verbose_name=_("Profil du rebord avant"),
    )
    deport_av = models.SmallIntegerField(
        default=35, null=True, blank=True,
        validators=[MinValueValidator(-80), MaxValueValidator(120)],
        verbose_name=_("Déport avant (ET, mm)"),
    )

    # ---------------- Dimensions arrière ----------------
    diametre_ar = models.DecimalField(
        max_digits=4, decimal_places=1, choices=DIAMETRES, default=Decimal("17.0"),
        verbose_name=_("Diamètre arrière (pouces)"),
    )
    largeur_ar = models.DecimalField(
        max_digits=4, decimal_places=1, default=Decimal("7.5"),
        validators=[MinValueValidator(Decimal("3")), MaxValueValidator(Decimal("16"))],
        verbose_name=_("Largeur arrière (J, pouces)"),
    )
    profil_ar = models.CharField(
        max_length=10, choices=ProfilRebord.choices, default=ProfilRebord.J,
        verbose_name=_("Profil du rebord arrière"),
    )
    deport_ar = models.SmallIntegerField(
        default=35, null=True, blank=True,
        validators=[MinValueValidator(-80), MaxValueValidator(120)],
        verbose_name=_("Déport arrière (ET, mm)"),
    )

    # ---------------- Pneus d'origine ----------------
    pneu_av = models.CharField(max_length=80, blank=True, default="", verbose_name=_("Pneu(s) d'origine avant"),
                               help_text=_("Ex. 205/55 R16 91V"))
    pneu_ar = models.CharField(max_length=80, blank=True, default="", verbose_name=_("Pneu(s) d'origine arrière"))

    # ---------------- Caractéristiques ----------------
    poids_kg = models.DecimalField(
        max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Poids jante avant (kg)"),
    )
    poids_ar_kg = models.DecimalField(
        max_digits=5, decimal_places=2, null=True, blank=True, verbose_name=_("Poids jante arrière (kg)"),
    )
    charge_max_kg = models.PositiveIntegerField(null=True, blank=True, verbose_name=_("Charge maximale (kg)"))
    quantite = models.PositiveSmallIntegerField(default=4, verbose_name=_("Nombre de jantes"))

    # ---------------- Achat ----------------
    prix_achat = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA (jeu)"),
    )
    date_achat = models.DateField(null=True, blank=True, verbose_name=_("Date d'achat"))

    remarques = models.TextField(blank=True, default="", verbose_name=_("Remarques"))

    # ---------------- Référentiel des jantes d'origine ----------------
    referentiel = models.BooleanField(default=False, editable=False, verbose_name=_("Référentiel (jantes d'origine)"))
    code_referentiel = models.CharField(max_length=120, blank=True, default="", db_index=True, editable=False)
    source = models.CharField(max_length=255, blank=True, default="", verbose_name=_("Source"))

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)

    class Meta:
        verbose_name = _("Jante")
        verbose_name_plural = _("Jantes")
        ordering = ["fabricant", "nom_modele"]

    # ---------------- Affichage ----------------
    @staticmethod
    def _nombre(valeur):
        if valeur is None:
            return ""
        texte = f"{Decimal(valeur).normalize():f}"
        return texte.replace(".", ",")

    @property
    def entraxe(self):
        """« 5x105 », « Écrou central » ou ''."""
        if self.nombre_fixations == NombreFixations.ECROU_CENTRAL:
            return str(_("Écrou central"))
        if not self.entraxe_mm:
            return ""
        return f"{self.nombre_fixations}x{self._nombre(self.entraxe_mm)}"

    def _dimension(self, largeur, profil, diametre, deport):
        et = f" ET{deport}" if deport is not None else ""
        return f"{self._nombre(largeur)}{profil} x {self._nombre(diametre)}{et}"

    @property
    def famille_matiere(self):
        return FAMILLES_MATIERE.get(self.matiere, self.get_matiere_display())

    @property
    def fixation(self):
        """« 5x112 – Ø 57,1 – M14 x 1,5 – 120 Nm » (éléments connus seulement)."""
        parts = [self.entraxe]
        if self.alesage_mm:
            parts.append(f"Ø {self._nombre(self.alesage_mm)}")
        if self.filetage:
            parts.append(self.filetage)
        if self.couple_serrage_nm:
            parts.append(f"{self.couple_serrage_nm} Nm")
        return " – ".join(p for p in parts if p)

    def modeles_compatibles(self, limite=60):
        """Modèles du référentiel ayant la même fixation (entraxe + alésage) : ne garantit pas le déport."""
        if not (self.entraxe_mm and self.alesage_mm):
            return []
        from voiture.voiture_modele.models import VoitureModele
        ids = VoitureJante.objects.filter(
            referentiel=True, nombre_fixations=self.nombre_fixations, entraxe_mm=self.entraxe_mm,
            alesage_mm=self.alesage_mm,
        ).values("voitures_modeles")
        return list(
            VoitureModele.objects.filter(id__in=ids).select_related("voiture_marque")
            .order_by("voiture_marque__nom_marque", "nom_modele", "generation")
            .distinct("voiture_marque__nom_marque", "nom_modele", "generation")[:limite]
        )

    @property
    def dimension_av(self):
        return self._dimension(self.largeur_av, self.profil, self.diametre_av, self.deport_av)

    @property
    def dimension_ar(self):
        return self._dimension(self.largeur_ar, self.profil_ar or self.profil, self.diametre_ar, self.deport_ar)

    @property
    def est_decalee(self):
        return (
            (self.diametre_av, self.largeur_av, self.profil, self.deport_av)
            != (self.diametre_ar, self.largeur_ar, self.profil_ar or self.profil, self.deport_ar)
        )

    @property
    def poids_jeu_kg(self):
        """Poids estimé du jeu complet (moitié avant, moitié arrière)."""
        if not self.poids_kg and not self.poids_ar_kg:
            return None
        av = self.poids_kg or self.poids_ar_kg
        ar = self.poids_ar_kg or self.poids_kg
        moitie = Decimal(self.quantite or 0) / 2
        return (av * moitie + ar * moitie).quantize(Decimal("0.01"))

    @property
    def libelle(self):
        nom = self.get_fabricant_display()
        if self.nom_modele:
            nom = f"{nom} {self.nom_modele}"
        return nom

    def __str__(self):
        dims = self.dimension_av if not self.est_decalee else f"{self.dimension_av} / {self.dimension_ar}"
        entraxe = f" – {self.entraxe}" if self.entraxe else ""
        return f"{self.libelle} {dims}{entraxe}"
