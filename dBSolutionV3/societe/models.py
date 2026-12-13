from django.db import models
import uuid
from django.utils.text import slugify
from django_tenants.models import TenantMixin, DomainMixin
from django.utils.translation import gettext_lazy as _

from core.etats_us import ETATS_US
from maintenance.choices import TVAConfig


class Societe(TenantMixin):
    schema_name = models.CharField(max_length=63, unique=True)

    adresse = models.ForeignKey(
        'adresse.Adresse',
        on_delete=models.CASCADE,
        related_name='société',
        verbose_name='Adresse',
        null=True,
        blank=True
    )

    slug = models.SlugField(unique=True)
    paid_until = models.DateField(null=True, blank=True)
    on_trial = models.BooleanField(default=True)
    created_on = models.DateField(auto_now_add=True)

    auto_create_schema = True

    id_societe = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

    nom = models.CharField(max_length=100, unique=True)
    directeur = models.CharField(max_length=100)

    numero_tel = models.CharField(
        max_length=30,
        verbose_name=_("Numéro de téléphone"),
        null=True,
        blank=True,
    )

    numero_tva = models.CharField(
        max_length=20,
        unique=True,
        verbose_name=_("Numéro de TVA"),
    )

    iban = models.CharField(
        max_length=34,
        blank=True,
        verbose_name=_("IBAN"),
    )

    max_utilisateurs = models.PositiveIntegerField(
        default=3,
        verbose_name=_("Nombre maximum d'utilisateurs")
    )

    site = models.URLField(max_length=200, blank=True, null=True)

    # Pays d'établissement : pilote la TVA (taux, déclaration), les factures / Peppol,
    # les plafonds de paiement en espèces, les ventes et la comptabilité.
    pays = models.CharField(
        _("Pays"),
        max_length=2,
        choices=TVAConfig.PAYS_SOCIETE_CHOICES,
        default=TVAConfig.DEFAULT_PAYS,
        help_text=_("Pays d'établissement de la société (TVA, factures, comptabilité)."),
    )

    # États-Unis : État d'établissement (sales tax de l'État, comptabilité). Vide hors États-Unis.
    etat = models.CharField(
        _("État"),
        max_length=2,
        blank=True,
        default="",
        choices=ETATS_US,
        help_text=_("États-Unis uniquement : État d'établissement (sales tax, comptabilité)."),
    )

    # Statut juridique : société (personne morale, comptabilité en partie double, bilan) ou indépendant
    # (personne physique, Belgique : comptabilité simplifiée, art. III.85 CDE – compta/independant.py)
    class Statut(models.TextChoices):
        SOCIETE = "societe", _("Société (personne morale)")
        INDEPENDANT = "independant", _("Indépendant (personne physique)")

    statut = models.CharField(
        _("Statut"),
        max_length=12,
        choices=Statut.choices,
        default=Statut.SOCIETE,
        help_text=_("Indépendant (personne physique, Belgique) : comptabilité simplifiée – journaux des achats, des "
                    "ventes et financier, inventaire –, résultat de l'indépendant, cotisations sociales et IPP estimés."),
    )

    # Modules activés (societe/modules.py) : vide (null) = tous les modules
    modules = models.JSONField(
        _("Modules activés"),
        null=True,
        blank=True,
        help_text=_("Vide : tous les modules. Sinon, liste des modules activés pour ce tenant."),
    )

    class Meta:
        verbose_name = "Société"
        verbose_name_plural = "Sociétés"

    def clean(self):
        from django.core.exceptions import ValidationError
        super().clean()
        if self.pays == "US" and not self.etat:
            raise ValidationError({"etat": _("Choisissez l'État de la société (États-Unis).")})
        if self.pays != "US":
            self.etat = ""
        if self.statut == self.Statut.INDEPENDANT and self.pays != "BE":
            raise ValidationError({"statut": _("Le statut d'indépendant (comptabilité simplifiée) n'est disponible "
                                               "que pour la Belgique.")})

    @property
    def est_independant(self):
        return self.statut == self.Statut.INDEPENDANT

    def save(self, *args, **kwargs):
        if self.pays != "US":
            self.etat = ""
        if not self.slug:
            self.slug = slugify(self.nom)

        if not self.schema_name:
            self.schema_name = slugify(self.nom).replace("-", "_")

        super().save(*args, **kwargs)

    def __str__(self):
        return self.nom

    # ------------------------------------------------------------
    # Modules
    # ------------------------------------------------------------
    def module_actif(self, code):
        return self.modules is None or code in self.modules

    @property
    def modules_actifs(self):
        from .modules import ModulesActifs
        return ModulesActifs(self)

    # ------------------------------------------------------------
    # Pays
    # ------------------------------------------------------------
    @property
    def code_pays(self):
        from core.pays import pays_societe
        return pays_societe(self)

    @property
    def profil_pays(self):
        from core.pays import profil_pays
        return profil_pays(self.code_pays, self.etat)

    @property
    def taux_tva_normal(self):
        from core.pays import taux_tva_normal
        return taux_tva_normal(self.code_pays, self.etat)

    @property
    def nom_etat(self):
        from core.etats_us import nom_etat
        return nom_etat(self.etat)

    @property
    def nom_taxe(self):
        """« TVA » ou « Sales tax » (États-Unis)."""
        return self.profil_pays["taxe_nom"]


class Domain(DomainMixin):
    pass