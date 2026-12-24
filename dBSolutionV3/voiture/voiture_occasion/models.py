"""
Module « Véhicules d'occasion » : achat-revente de véhicules.

Un véhicule dont le type d'utilisation est « Revente » bascule dans le module (fiche VehiculeOccasion).
On y suit sa préparation (réparations et entretiens du module maintenance, frais de préparation saisis ici),
on fixe le prix de vente affiché, puis la vente passe par la facture du module « Revente de véhicules »
(voiture_vente). Le profit, la garantie et les statistiques sont calculés dans calculs.py et stats.py.
"""
import uuid
from datetime import date
from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

ZERO = Decimal("0.00")


class VehiculeOccasion(models.Model):
    class Statut(models.TextChoices):
        PREPARATION = "PREPARATION", _("En préparation")
        EN_VENTE = "EN_VENTE", _("En vente")
        RESERVE = "RESERVE", _("Réservé")
        RETIRE = "RETIRE", _("Retiré de la vente")

    class Origine(models.TextChoices):
        PARTICULIER = "PARTICULIER", _("Achat à un particulier")
        PROFESSIONNEL = "PROFESSIONNEL", _("Achat à un professionnel")
        REPRISE = "REPRISE", _("Reprise d'un client")
        FLOTTE = "FLOTTE", _("Véhicule de la flotte")
        AUTRE = "AUTRE", _("Autre")

    class Regime(models.TextChoices):
        NORMAL = "NORMAL", _("Régime normal (TVA sur le prix de vente)")
        MARGE = "MARGE", _("Régime de la marge (biens d'occasion)")
        EXONERE = "EXONERE", _("Sans TVA (exonéré, intracommunautaire, export)")

    class Unite(models.TextChoices):
        MOIS = "MOIS", _("mois")
        ANS = "ANS", _("an(s)")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    societe = models.ForeignKey("societe.Societe", on_delete=models.CASCADE, related_name="vehicules_occasion")
    exemplaire = models.OneToOneField("voiture_exemplaire.VoitureExemplaire", on_delete=models.CASCADE,
                                      related_name="occasion", verbose_name=_("Véhicule"))
    statut = models.CharField(_("Statut"), max_length=12, choices=Statut.choices, default=Statut.PREPARATION)
    origine = models.CharField(_("Origine"), max_length=15, choices=Origine.choices, default=Origine.PARTICULIER)
    date_entree = models.DateField(_("Entrée en stock"), default=date.today)
    vendeur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
                                related_name="vehicules_occasion", verbose_name=_("Vendeur"))

    prix_affiche = models.DecimalField(
        _("Prix de vente affiché (TVA comprise)"), max_digits=12, decimal_places=2, null=True, blank=True,
        validators=[MinValueValidator(Decimal("0"))])
    regime_tva_prevu = models.CharField(_("Régime de TVA prévu"), max_length=10, choices=Regime.choices,
                                        default=Regime.MARGE)

    garantie_duree = models.PositiveSmallIntegerField(_("Garantie proposée"), null=True, blank=True)
    garantie_unite = models.CharField(_("Unité de la garantie"), max_length=5, choices=Unite.choices,
                                      default=Unite.MOIS)
    garantie_mois = models.PositiveSmallIntegerField(_("Garantie (mois)"), null=True, blank=True, editable=False)
    garantie_provision = models.DecimalField(
        _("Provision pour garantie (HTVA)"), max_digits=10, decimal_places=2, default=ZERO,
        validators=[MinValueValidator(Decimal("0"))],
        help_text=_("Coût attendu des réparations sous garantie : déduit du profit prévu."))
    remarques = models.TextField(_("Remarques"), blank=True)

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True)

    class Meta:
        verbose_name = _("Véhicule d'occasion")
        verbose_name_plural = _("Véhicules d'occasion")
        ordering = ["-date_entree", "-created_at"]

    def __str__(self):
        return f"{self.exemplaire} – {self.get_statut_display()}"

    def save(self, *args, **kwargs):
        self.garantie_mois = (self.garantie_duree * (12 if self.garantie_unite == self.Unite.ANS else 1)
                              if self.garantie_duree else None)
        super().save(*args, **kwargs)


class FraisOccasion(models.Model):
    """Frais de préparation hors atelier : les réparations et entretiens viennent du module maintenance."""

    class Type(models.TextChoices):
        TRANSPORT = "TRANSPORT", _("Transport / convoyage")
        CONTROLE = "CONTROLE", _("Contrôle technique")
        NETTOYAGE = "NETTOYAGE", _("Nettoyage / préparation esthétique")
        ANNONCE = "ANNONCE", _("Annonce / publicité")
        ADMINISTRATIF = "ADMINISTRATIF", _("Frais administratifs (documents, Car-Pass, plaques)")
        EXPERTISE = "EXPERTISE", _("Expertise")
        AUTRE = "AUTRE", _("Autre")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    occasion = models.ForeignKey(VehiculeOccasion, on_delete=models.CASCADE, related_name="frais")
    date = models.DateField(_("Date"), default=date.today)
    type_frais = models.CharField(_("Type"), max_length=15, choices=Type.choices, default=Type.AUTRE)
    libelle = models.CharField(_("Libellé"), max_length=120, blank=True)
    montant_htva = models.DecimalField(_("Montant HTVA"), max_digits=10, decimal_places=2,
                                       validators=[MinValueValidator(Decimal("0"))])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Frais de préparation")
        verbose_name_plural = _("Frais de préparation")
        ordering = ["date", "created_at"]

    def __str__(self):
        return f"{self.get_type_frais_display()} – {self.montant_htva}"
