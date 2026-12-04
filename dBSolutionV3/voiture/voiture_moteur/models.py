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
                    "remplacement_courroie_km", "remplacement_courroie_ans",
                ]

                for champ in champs_a_copier:
                    setattr(self, champ, getattr(moteur_existant, champ))

        if not self.architecture:
            from .architecture import architecture_par_defaut
            self.architecture = architecture_par_defaut(
                self.motoriste, self.code_moteur, self.nombre_cylindres, self.type_moteur)

        super().save(*args, **kwargs)
