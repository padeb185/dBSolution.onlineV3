"""
Licences du logiciel web (sociétés / tenants) : tarif, licence de chaque société, factures Stripe, rappels.

Tables dans le schéma public (app partagée) : le webhook Stripe arrive sans tenant.
Une société sans licence « facturée » (facturation_active = False) n'est jamais limitée :
les tenants existants ne changent pas tant que l'administrateur n'active pas la facturation.
"""
from decimal import Decimal

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _


class PeriodeLicence(models.TextChoices):
    MENSUELLE = "mensuelle", _("Mensuelle")
    ANNUELLE = "annuelle", _("Annuelle")


class StatutPaiementLicence(models.TextChoices):
    OK = "ok", _("À jour")
    ECHEC = "echec", _("Paiement refusé")


class TarifLicence(models.Model):
    """Tarif du logiciel web (une seule ligne utilisée : la plus récente)."""
    devise = models.CharField(_("Devise"), max_length=3, default="EUR")
    prix_base_mensuel = models.DecimalField(_("Prix de base par mois (HT)"), max_digits=10, decimal_places=2,
                                            default=Decimal("0"))
    prix_utilisateur_mensuel = models.DecimalField(_("Prix par utilisateur et par mois (HT)"), max_digits=10,
                                                   decimal_places=2, default=Decimal("0"))
    prix_module_mensuel = models.DecimalField(
        _("Prix par module et par mois (HT)"), max_digits=10, decimal_places=2, default=Decimal("0"),
        help_text=_("Prix appliqué aux modules sans prix particulier."))
    prix_par_module = models.JSONField(
        _("Prix particuliers des modules"), default=dict, blank=True,
        help_text=_("Code du module → prix mensuel HT, ex. {\"comptabilite\": 15, \"paie\": 20}."))
    remise_annuelle = models.DecimalField(
        _("Remise annuelle (%)"), max_digits=5, decimal_places=2, default=Decimal("0"),
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text=_("Licence annuelle = 12 mois moins cette remise."))
    jours_grace = models.PositiveIntegerField(
        _("Délai de grâce (jours)"), default=14,
        help_text=_("Après la date de fin non payée : jours d'accès normal avant le passage en lecture seule."))
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Tarif des licences")
        verbose_name_plural = _("Tarifs des licences")
        ordering = ("-modifie_le",)

    def __str__(self):
        return str(_("Tarif des licences (%(devise)s)") % {"devise": self.devise})

    @classmethod
    def courant(cls):
        return cls.objects.order_by("-modifie_le").first() or cls()


class LicenceSociete(models.Model):
    societe = models.OneToOneField("societe.Societe", on_delete=models.CASCADE, related_name="licence",
                                   verbose_name=_("Société"))
    facturation_active = models.BooleanField(
        _("Facturation active"), default=False,
        help_text=_("Décoché : la société n'est ni facturée ni limitée (tenants internes, partenaires…)."))
    periode = models.CharField(_("Périodicité"), max_length=10, choices=PeriodeLicence.choices,
                               default=PeriodeLicence.MENSUELLE)
    date_fin = models.DateField(_("Payée jusqu'au"), null=True, blank=True,
                                help_text=_("Vide : date « payé jusqu'au » de la société."))
    statut_paiement = models.CharField(_("Paiement"), max_length=10, choices=StatutPaiementLicence.choices,
                                       default=StatutPaiementLicence.OK)
    renouvellement_auto = models.BooleanField(_("Prélèvement automatique actif"), default=False)
    prix_mensuel_personnalise = models.DecimalField(
        _("Prix mensuel HT personnalisé"), max_digits=10, decimal_places=2, null=True, blank=True,
        help_text=_("Vide : prix calculé avec le tarif (base + utilisateurs + modules)."))
    remarques = models.TextField(_("Remarques internes"), blank=True)
    email_facturation = models.EmailField(_("E-mail de facturation"), blank=True,
                                          help_text=_("Vide : e-mail des utilisateurs Direction."))
    stripe_client = models.CharField(_("Client Stripe"), max_length=64, blank=True)
    stripe_abonnement = models.CharField(_("Abonnement Stripe"), max_length=64, blank=True)
    lecture_seule_depuis = models.DateField(_("En lecture seule depuis"), null=True, blank=True)
    cree_le = models.DateTimeField(auto_now_add=True)
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Licence")
        verbose_name_plural = _("Licences")

    def __str__(self):
        return str(self.societe)

    def fin(self):
        return self.date_fin or getattr(self.societe, "paid_until", None)


class FactureLicence(models.Model):
    """Copie des factures Stripe (numéro, montants, liens vers la facture et le PDF)."""
    licence = models.ForeignKey(LicenceSociete, on_delete=models.CASCADE, related_name="factures")
    stripe_facture = models.CharField(max_length=64, unique=True)
    numero = models.CharField(_("Numéro"), max_length=64, blank=True)
    date = models.DateField(_("Date"))
    periode_debut = models.DateField(_("Début de période"), null=True, blank=True)
    periode_fin = models.DateField(_("Fin de période"), null=True, blank=True)
    devise = models.CharField(_("Devise"), max_length=3, default="EUR")
    montant_ht = models.DecimalField(_("Montant HT"), max_digits=12, decimal_places=2, default=Decimal("0"))
    montant_tva = models.DecimalField(_("TVA"), max_digits=12, decimal_places=2, default=Decimal("0"))
    montant_ttc = models.DecimalField(_("Montant TTC"), max_digits=12, decimal_places=2, default=Decimal("0"))
    statut = models.CharField(_("Statut"), max_length=20, blank=True)
    lien = models.URLField(_("Facture en ligne"), max_length=500, blank=True)
    lien_pdf = models.URLField(_("PDF"), max_length=500, blank=True)

    class Meta:
        verbose_name = _("Facture de licence")
        verbose_name_plural = _("Factures de licence")
        ordering = ("-date", "-numero")

    def __str__(self):
        return self.numero or self.stripe_facture


class RappelLicence(models.Model):
    """Rappels envoyés (une seule fois par type et par échéance)."""
    licence = models.ForeignKey(LicenceSociete, on_delete=models.CASCADE, related_name="rappels")
    type = models.CharField(max_length=30)
    echeance = models.CharField(max_length=64)
    envoye_le = models.DateTimeField(auto_now_add=True)
    destinataires = models.TextField(blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["licence", "type", "echeance"], name="rappel_licence_unique")]
        ordering = ("-envoye_le",)


class EvenementStripe(models.Model):
    """Événements du webhook déjà traités (Stripe peut renvoyer un événement plusieurs fois)."""
    stripe_id = models.CharField(max_length=64, unique=True)
    type = models.CharField(max_length=80)
    recu_le = models.DateTimeField(auto_now_add=True)


class ObjetStripe(models.Model):
    """Produits et taux de TVA créés chez Stripe, réutilisés (clé : « produit:base », « tva:21.00 »…)."""
    cle = models.CharField(max_length=40, unique=True)
    stripe_id = models.CharField(max_length=64)
