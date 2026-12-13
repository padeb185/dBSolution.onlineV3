import uuid
from django.db import models
from core.pays import taux_tva_defaut
from django.utils.translation import gettext_lazy as _
from societe_cliente.models import validate_iban


class Fournisseur(models.Model):

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    societe = models.ForeignKey(
        "societe.Societe",
        on_delete=models.CASCADE,
        related_name="fournisseurs",
        null=True,
        blank=True,
    )

    nom = models.CharField(
        _("Nom du fournisseur"),
        max_length=200,
        unique=True
    )

    adresse = models.ForeignKey(
        "adresse.Adresse",
        verbose_name=_("Adresse"),
        on_delete=models.RESTRICT,  # ← au lieu de CASCADE
        related_name="fournisseurs",
        null=True,
        blank=True,
    )


    numero_tva = models.CharField(
        _("Numéro de TVA"),
        max_length=20,
        unique=True,
        null=True,
        blank=True,
        help_text=_("Obligatoire dans le formulaire ; vide seulement pour un garage officiel sans numéro de TVA."),
    )

    taux_tva = models.DecimalField(
        _("Taux de TVA (%)"),
        max_digits=5,
        decimal_places=2,
        default=taux_tva_defaut
    )

    peppol_id = models.CharField(
        _("Identifiant Peppol"),
        max_length=50,
        help_text=_("Identifiant Peppol, ex : 0208:BE0123456789")
    )

    country_code = models.CharField(
        _("Code pays"),
        max_length=2,
        default="BE",
        help_text=_("ISO 3166-1 alpha-2"),
        null=True,
        blank=True
    )

    email = models.EmailField(
        _("Email"),
        max_length=254,
        blank=True,
        null=True,
        help_text=_("Email du fournisseur")
    )

    telephone_fixe = models.CharField(
        _("Téléphone fixe"),
        max_length=20,
        blank=True,
        null=True,
        help_text=_("Numéro de téléphone fixe")
    )

    gsm = models.CharField(
        _("GSM"),
        max_length=20,
        blank=True,
        null=True,
        help_text=_("Numéro de téléphone mobile")
    )

    numero_compte = models.CharField(
        _("Numéro de compte bancaire"),
        max_length=34,
        null=True,
        blank=True,
        validators=[validate_iban]
    )

    # Garage officiel (concession / atelier agréé) repris automatiquement dans les fournisseurs
    garage_officiel = models.OneToOneField(
        "garage_officiel.GarageOfficiel",
        verbose_name=_("Garage officiel"),
        on_delete=models.SET_NULL,
        related_name="fournisseur",
        null=True,
        blank=True,
    )

    # --- Métadonnées ---

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)

    class Meta:
        unique_together = ("societe", "nom")
        verbose_name = _("Fournisseur")
        verbose_name_plural = _("Fournisseurs")
        indexes = [
            models.Index(fields=["numero_tva"]),
            models.Index(fields=["peppol_id"]),
        ]

    def __str__(self):
        return _("%(nom)s") % {"nom": self.nom}

    @property
    def peppol_scheme(self):
        return self.peppol_id.split(":")[0]

    @property
    def peppol_value(self):
        return self.peppol_id.split(":")[1]




