import uuid
from django.core.exceptions import ValidationError
from django.db import models
from societe.models import Societe
from django.utils.translation import gettext_lazy as _
from django.db import models
from django.db.models import Q, F
from django.utils.timezone import now





class NombrePortes(models.IntegerChoices):
    ZERO = 0, _("0 portes")
    DEUX = 2, _("2 portes")
    TROIS = 3, _("3 portes")
    QUATRE = 4, _("4 portes")
    CINQ = 5, _("5 portes")





class VoitureModele(models.Model):

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    voiture_marque = models.ForeignKey(
        "voiture_marque.VoitureMarque",
        on_delete=models.PROTECT,
        related_name="modeles"
    )
    societe = models.ForeignKey(Societe, on_delete=models.CASCADE)

    nom_modele = models.CharField(max_length=100)
    generation = models.CharField(
        max_length=50, blank=True, null=True,
        help_text=_("Code génération / châssis (ex. R50, E46, Mk2)")
    )
    phase = models.CharField(
        max_length=30, blank=True, null=True,
        help_text=_("Phase de production (ex. 1, 2, 3, Facelift, LCI)")
    )
    nom_variante = models.CharField(max_length=100, blank=True, null=True)
    nombre_portes = models.IntegerField(choices=NombrePortes.choices)
    nbre_places = models.PositiveSmallIntegerField()
    taille_reservoir = models.DecimalField(max_digits=5, decimal_places=2, help_text=_("En litres"))
    capacite_batterie = models.PositiveIntegerField(null=True, blank=True, help_text=_("Capacité batterie en kWh"))
    poids_kg = models.PositiveIntegerField(
        _("Poids (kg)"), null=True, blank=True,
        help_text=_("Masse en ordre de marche de la variante ; sert au calcul des taxes (simulateur d'achat).")
    )
    co2_g_km = models.PositiveSmallIntegerField(
        _("Émissions CO2 (g/km)"), null=True, blank=True,
        help_text=_("Taux de CO2 de la variante ; sert au calcul des taxes (simulateur d'achat).")
    )
    co2_norme = models.CharField(
        _("Norme du CO2"), max_length=4, blank=True, default="",
        choices=[("WLTP", "WLTP"), ("NEDC", "NEDC"), ("EPA", "EPA (USA)")],
        help_text=_("Cycle de mesure de la valeur de CO2 : WLTP (depuis 2018) ou NEDC (avant).")
    )

    annee_debut = models.IntegerField(null=True, blank=True)
    annee_fin = models.IntegerField(null=True, blank=True)
    mois_debut = models.IntegerField(null=True, blank=True)
    mois_fin = models.IntegerField(null=True, blank=True)

    remarques = models.TextField(
        verbose_name=_("Remarques"),
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)


    class Meta:
        # Ordre alphabétique des modèles partout (listes, formulaires, admin), puis génération par date
        ordering = ["nom_modele", "annee_debut", "mois_debut", "generation", "phase", "nom_variante"]
        constraints = [
            models.UniqueConstraint(
                fields=["voiture_marque", "nom_modele", "generation", "phase", "nom_variante"],
                name="unique_modele_generation_phase_variante",
                nulls_distinct=False,
            ),
            models.CheckConstraint(
                check=Q(mois_debut__gte=1, mois_debut__lte=12) | Q(mois_debut__isnull=True),
                name="mois_debut_entre_1_12",
            ),

            # Mois fin entre 1 et 12 (ou NULL)
            models.CheckConstraint(
                check=Q(mois_fin__gte=1, mois_fin__lte=12) | Q(mois_fin__isnull=True),
                name="mois_fin_entre_1_12",
            ),

            # Année début entre 1860 (premiers véhicules, ex. Bollée 1873) et année actuelle
            models.CheckConstraint(
                check=Q(annee_debut__gte=1860, annee_debut__lte=now().year) | Q(annee_debut__isnull=True),
                name="annee_debut_valide",
            ),

            # Année fin >= année début (si les deux sont remplis)
            models.CheckConstraint(
                check=Q(annee_fin__gte=F("annee_debut")) | Q(annee_fin__isnull=True) | Q(annee_debut__isnull=True),
                name="annee_fin_apres_debut",
            ),

            # Si même année → mois fin >= mois début
            models.CheckConstraint(
                check=(
                        Q(annee_fin__gt=F("annee_debut"))
                        | Q(annee_fin__isnull=True)
                        | Q(annee_debut__isnull=True)
                        | Q(mois_fin__gte=F("mois_debut"))
                ),
                name="mois_fin_apres_debut_si_meme_annee",
            ),
        ]

    def __str__(self):
        return " ".join(
            p for p in (self.nom_modele, self.generation, self.phase and f"Ph.{self.phase}", self.nom_variante) if p
        )

    @property
    def en_production(self):
        """Toujours produit : début de production connu et pas d'année de fin."""
        return bool(self.annee_debut and not self.annee_fin)

    @property
    def production(self):
        """« 03/2019 → 12/2023 », « 03/2019 → en production » ou « — »."""
        from .arborescence import production
        return production(self.mois_debut, self.annee_debut, self.mois_fin, self.annee_fin)

    def clean(self):
        super().clean()
        if self.voiture_marque and self.nom_modele:
            qs = VoitureModele.objects.filter(
                voiture_marque=self.voiture_marque,
                nom_modele__iexact=self.nom_modele,
            )
            for champ in ("generation", "phase", "nom_variante"):
                valeur = getattr(self, champ)
                if valeur:
                    qs = qs.filter(**{f"{champ}__iexact": valeur})
                else:
                    qs = qs.filter(Q(**{f"{champ}__isnull": True}) | Q(**{champ: ""}))

            if self.pk:
                qs = qs.exclude(pk=self.pk)

            if qs.exists():
                raise ValidationError(_("Ce modèle (génération, phase, variante) existe déjà pour cette marque."))

    def save(self, *args, **kwargs):
        self.full_clean()  # Valide l’instance avant sauvegarde
        super().save(*args, **kwargs)