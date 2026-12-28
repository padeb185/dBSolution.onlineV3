import uuid
from django.db.models import Q
from django.db import models
from django.utils.translation import gettext_lazy as _
from maintenance.choices import FabricantEmbrayage


class TypeEmbrayage(models.TextChoices):
    CHOISIR = "CHOISIR", _("Choisir")

    MONDISQUE = "MONDISQUE", _("Mono-disque")
    MULTIDISQUE = "MULTIDISQUE", _("Multi-disque")
    AUTOMATIQUE = "AUTOMATIQUE", _("Automatique")
    HYDRAULIQUE = "HYDRAULIQUE", _("Hydraulique")
    MECANIQUE = "MECANIQUE", _("Mécanique")

class TypeLubrification(models.TextChoices):
    CHOISIR = "CHOISIR", _("Choisir")

    SEC = "SEC", _("Sec")
    BAIN_HUILE = "BAIN_HUILE", _("Bain d'huile")

class TypeVolantMoteur(models.TextChoices):
    CHOISIR = "CHOISIR", _("Choisir")

    MONOMASSE = "MONOMASSE", _("Mono-masse")
    BIMASSE = "BIMASSE", _("Bi-masse")
    ALLEGE = "ALLEGE", _("Allégé / Performance")
    SEGMENTE = "SEGMENTE", _("Segmenté / Compétition")
    AUTOMATIQUE = "AUTOMATIQUE", _("Automatique / Plaque flexible")


class TypePlateauPression(models.TextChoices):
    CHOISIR = "CHOISIR", _("Choisir")

    CLASSIQUE = "CLASSIQUE", _("Classique (mono-disque)")
    RESSORTS_CONCENTRIQUES = "CONCENTRIQUES", _("Ressorts concentriques")
    RESSORTS_HELICOIDAUX = "HELICOIDAUX", _("Ressorts hélicoïdaux")
    RENFORCE = "RENFORCE", _("Renforcé / Compétition")
    BIMASSE = "BIMASSE", _("Bi-masse (pour volant moteur DMF)")
    AUTOMATIQUE = "AUTOMATIQUE", _("Automatique / non présent")

class TypeButeeDEmbrayage(models.TextChoices):
    CHOISIR = "CHOISIR", _("Choisir")

    MECANIQUE = "MECANIQUE", _("Mécanique")
    HYDRAULIQUE = "HYDRAULIQUE", _("Hydraulique")
    AROULEMENT = "AROULEMENT", _("A roulement")
    CONCENTRIQUES = "CONCENTRIQUES", _("Concentriques")
    ACABLE = "ACABLE", _("A cable")
    AUTOMATIQUE = "AUTOMATIQUE", _("Automatique, sans butée")


class VoitureEmbrayage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    societe = models.ForeignKey(
        "societe.Societe",
        on_delete=models.CASCADE,
        related_name="embrayages",
        null=True,
        blank=True,
    )

    # Relations (1 des 2 obligatoire)
    voitures_modeles = models.ManyToManyField(
        "voiture_modele.VoitureModele",
        related_name="embrayages",
        blank=True
    )

    voitures_exemplaires = models.ManyToManyField(
        "voiture_exemplaire.VoitureExemplaire",
        related_name="embrayages",
        blank=True
    )
    # Boîtes de vitesses avec lesquelles cet embrayage fonctionne (référentiel)
    boites = models.ManyToManyField(
        "voiture_boite.VoitureBoite",
        related_name="embrayages",
        blank=True,
        verbose_name=_("Boîtes de vitesses"),
    )

    kilometres_chassis = models.PositiveIntegerField(default=0, null=True, blank=True)

    # Référentiel : constructeur du véhicule + désignation (clé du catalogue, comme les boîtes)
    constructeur = models.CharField(_("Constructeur"), max_length=30, null=True, blank=True,
                                    help_text=_("Marque du véhicule (ex. Volkswagen)"))
    nom_du_type = models.CharField(_("Type / désignation"), max_length=150, null=True, blank=True)
    diametre_mm = models.PositiveSmallIntegerField(_("Diamètre du disque (mm)"), null=True, blank=True)
    intervalle_remplacement_km = models.PositiveIntegerField(_("Intervalle de remplacement (km)"),
                                                             null=True, blank=True)

    fabricant = models.CharField(max_length=25,
                                 choices=FabricantEmbrayage.choices,
                                 default=FabricantEmbrayage.CHOISIR,
                                 verbose_name=_("Fabricant"),
                                 blank=True
                                 )




    oem = models.CharField(max_length=50, null=True, blank=True)

    type_embrayage = models.CharField(
        max_length=20,
        choices=TypeEmbrayage.choices,
        default=TypeEmbrayage.CHOISIR,
        null=True,
        blank=True,
    )

    type_lubrification = models.CharField(
        max_length=20,
        choices=TypeLubrification.choices,
        default=TypeLubrification.CHOISIR,
        null=True,
        blank=True,
    )

    volant_moteur = models.CharField(
        max_length=30, choices=TypeVolantMoteur,
        default=TypeVolantMoteur.CHOISIR,
        null=True, blank=True)

    plateau_pression = models.CharField(
        max_length=30, choices=TypePlateauPression.choices,
        default=TypePlateauPression.CHOISIR,
        null=True, blank=True

    )

    butee_embrayage = models.CharField(
        max_length=30, choices=TypeButeeDEmbrayage.choices,
        default=TypeButeeDEmbrayage.CHOISIR,
        null=True,
        blank=True

    )


    numero_embrayage = models.PositiveSmallIntegerField(
        default=1,
        help_text="1 à 10 (incrémenté à chaque remplacement)",
        null=True,
        blank=True
    )

    remarques = models.TextField(null=True, blank=True)

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)

    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [

        ]

    def __str__(self):
        nom = self.nom_du_type or self.get_type_embrayage_display()
        return f"Embrayage {self.constructeur or self.get_fabricant_display()} – {nom} – {self.diametre_affichage}"

    @property
    def diametre_affichage(self):
        """« Ø 228 mm » ; sans diamètre : « Ø non renseigné » (distingue des embrayages de même nom)."""
        return f"Ø {self.diametre_mm} mm" if self.diametre_mm else str(_("Ø non renseigné"))

    def remplacer_embrayage(self):
        # (les champs kilométriques ont été retirés du modèle : seul le numéro est incrémenté)
        if (self.numero_embrayage or 1) < 20:
            self.numero_embrayage = (self.numero_embrayage or 1) + 1
            self.save(update_fields=["numero_embrayage", "updated_at"])