from django.db import models
import uuid
from django.db.models import Q
from django.utils.translation import gettext_lazy as _
from maintenance.choices import HuileBoiteEtat


# Types d'entretien pour la boîte
class TypeEntretienBoite(models.TextChoices):
    VIDANGE = "VIDANGE", _("Vidange")
    FILTRE = "FILTRE", _("Changement filtre")
    REMPLACEMENT = "REMPLACEMENT", _("Remplacement boîte")

# Types de boîte
class TypeBoite(models.TextChoices):
    MANUELLE = "MANUELLE", _("Manuelle")
    SEMIAUTOMATIQUE = "SEMI-AUTOMATIQUE", _("Semi-automatique")
    AUTOMATIQUE = "AUTOMATIQUE", _("Automatique")
    ELECTRIQUE = "ELECTRIQUE", _("Electrique")

class VoitureBoite(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    # Relations ManyToMany
    voitures_modeles = models.ManyToManyField(
        "voiture_modele.VoitureModele",
        related_name="boites",
        blank=True
    )

    voitures_exemplaires = models.ManyToManyField(
        "voiture_exemplaire.VoitureExemplaire",
        related_name="boites",
        blank=True
    )

    # Moteurs avec lesquels cette boîte est montée (déduit des modèles du référentiel :
    # commande lier_boites_moteurs, appelée aussi par populate_voitures ; modifiable à la main)
    voitures_moteurs = models.ManyToManyField(
        "voiture_moteur.MoteurVoiture",
        related_name="boites_compatibles",
        blank=True,
        verbose_name=_("Moteurs associés"),
    )

    # Informations générales
    fabricant = models.CharField(max_length=30, null=True, blank=True)
    nom_du_type = models.CharField(max_length=100, help_text="PDK, DSG ?", null=True, blank=True)
    type_de_boite = models.CharField(
        max_length=40,
        choices=TypeBoite.choices,
        default=TypeBoite.AUTOMATIQUE,
        null=True,
        blank=True
    )
    oem = models.CharField(max_length=50, null=True, blank=True)

    nombre_rapport = models.PositiveSmallIntegerField(default=5, help_text="nombre rapport", null=True, blank=True)

    # Lubrification
    qualite_huile = models.CharField(max_length=50, choices=HuileBoiteEtat.choices,default=HuileBoiteEtat.SEPTANTE_CINQ,verbose_name=_("Qualité de l'huile"))
    quantite_huile_l = models.FloatField(verbose_name="Quantité huile boîte (L)", null=True, blank=True)

    # Suivi kilométrique
    kilometres_chassis = models.PositiveIntegerField(default=0, null=True, blank=True)
    intervalle_entretien_km = models.PositiveIntegerField(default=60000, verbose_name="Intervalle entretien (km)", null=True, blank=True)

    # Historique entretien
    dernier_entretien = models.CharField(max_length=20, choices=TypeEntretienBoite.choices, null=True, blank=True)

    # Gestion remplacement
    numero_boite = models.PositiveSmallIntegerField(default=1, help_text="1 à 10 (incrémenté à chaque remplacement)", null=True, blank=True)

    date_creation = models.DateTimeField(auto_now_add=True)

    remarques = models.TextField(null=True, blank=True)

    nombre_remplacements_boites = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=Q(numero_boite__gte=1) & Q(numero_boite__lte=10),
                name="numero_boite_1_20"
            ),
        ]

    def __str__(self):
        return f"Boîte {self.nom_du_type} {self.fabricant} {self.nombre_rapport}"

    # Méthodes utilitaires
    def prochain_entretien_km(self):
        return self.kilometres_boite + self.intervalle_entretien_km

    def remplacer_boite(self):
        if self.numero_boite < 100:
            self.numero_boite += 1
            self.kilometres_remplacement_boite = self.kilometres_chassis  # met à jour le kilométrage de remplacement
            self.kilometres_boite = 0
            self.dernier_entretien = TypeEntretienBoite.REMPLACEMENT
            self.save()

    def vidange(self):
        self.dernier_entretien = TypeEntretienBoite.VIDANGE
        self.save()

    def changer_filtre(self):
        self.dernier_entretien = TypeEntretienBoite.FILTRE
        self.save()
