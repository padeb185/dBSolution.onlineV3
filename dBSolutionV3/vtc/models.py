"""
Module VTC (voiture de transport avec chauffeur) : exploitant, chauffeurs, véhicules, documents
à échéance, plateformes et relevés de courses, redevances des chauffeurs.
"""
import os
import uuid
from decimal import Decimal, ROUND_HALF_UP

from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from . import reglementation as reg

ZERO = Decimal("0.00")


def r2(x):
    return Decimal(x or 0).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def chemin_document_vtc(instance, filename):
    """Scan du document : nom imprévisible, rangé par schéma ; servi uniquement par la vue protégée."""
    from django.db import connection
    schema = getattr(connection, "schema_name", "") or "public"
    extension = os.path.splitext(filename or "")[1].lower()
    if extension not in (".pdf", ".jpg", ".jpeg", ".png"):
        extension = ".pdf"
    return f"prive/vtc/{schema}/{uuid.uuid4().hex}{extension}"


class ExploitantVTC(models.Model):
    """Inscription de la société comme exploitant VTC (une fiche par société)."""
    societe = models.OneToOneField("societe.Societe", on_delete=models.CASCADE, related_name="exploitant_vtc")
    numero_registre = models.CharField(_("N° d'inscription / de licence"), max_length=60, blank=True)
    autorite = models.CharField(_("Autorité de délivrance"), max_length=120, blank=True,
                                help_text=_("Ex. : ministère, préfecture, région, commune, Kiwa…"))
    date_inscription = models.DateField(_("Date d'inscription"), null=True, blank=True)
    date_expiration = models.DateField(_("Date d'expiration / de renouvellement"), null=True, blank=True)
    # --- Fiscalité (rapport « imposition et rentabilité ») ---
    region = models.CharField(_("Région de l'autorisation (Belgique)"), max_length=10, blank=True,
                              choices=[("BXL", _("Région de Bruxelles-Capitale")), ("WAL", _("Région wallonne")),
                                       ("VLA", _("Région flamande"))])
    taxe_vehicule = models.DecimalField(
        _("Taxe VTC annuelle par véhicule"), max_digits=8, decimal_places=2, null=True, blank=True,
        help_text=_("Montant de votre avertissement-extrait de rôle. Vide : montant connu pour la région, s'il existe."))
    taux_reduit = models.BooleanField(
        _("Taux réduit de l'impôt des sociétés applicable"), default=True,
        help_text=_("Belgique : 20 % sur 100 000 € si les conditions PME sont remplies (rémunération du dirigeant…) ; "
                    "France : 15 % sur 42 500 €."))
    class RegimeTVA(models.TextChoices):
        NORMAL = "NORMAL", _("Assujetti ordinaire (déclarations périodiques)")
        FRANCHISE = "FRANCHISE", _("Franchise des petites entreprises (art. 56bis du Code TVA)")

    regime_tva = models.CharField(
        _("Régime de TVA (Belgique)"), max_length=10, choices=RegimeTVA.choices, default=RegimeTVA.NORMAL,
        help_text=_("Franchise : chiffre d'affaires annuel jusqu'à 25 000 € HTVA ; pas de TVA facturée ni "
                    "déduite, la TVA autoliquidée sur les commissions étrangères reste due."))
    hebesatz = models.PositiveSmallIntegerField(_("Taux communal de la taxe professionnelle (Hebesatz, %)"), null=True,
                                                blank=True, help_text=_("Allemagne : au moins 200 %."))
    remarques = models.TextField(_("Remarques"), blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Exploitant VTC")
        verbose_name_plural = _("Exploitants VTC")

    def __str__(self):
        return str(self.societe)


class ChauffeurVTC(models.Model):
    class Remuneration(models.TextChoices):
        SALARIE = "SALARIE", _("Salarié : le chiffre d'affaires revient à la société")
        REDEVANCE_POURCENT = "REDEVANCE_POURCENT", _("Redevance en % du net des courses")
        REDEVANCE_FIXE = "REDEVANCE_FIXE", _("Redevance fixe (location du véhicule)")

    class Periodicite(models.TextChoices):
        SEMAINE = "SEMAINE", _("par semaine")
        MOIS = "MOIS", _("par mois")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    societe = models.ForeignKey("societe.Societe", on_delete=models.CASCADE, related_name="chauffeurs_vtc")
    utilisateur = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="chauffeur_vtc",
        verbose_name=_("Compte utilisateur"),
        help_text=_("Compte avec lequel le chauffeur consulte ses documents et ses courses (« Mon espace VTC »)."))
    nom = models.CharField(_("Nom"), max_length=100)
    prenom = models.CharField(_("Prénom"), max_length=100, blank=True)
    telephone = models.CharField(_("Téléphone"), max_length=30, blank=True)
    email = models.EmailField(_("E-mail"), blank=True)
    date_entree = models.DateField(_("Date d'entrée"), null=True, blank=True)
    date_sortie = models.DateField(_("Date de sortie"), null=True, blank=True)
    remuneration = models.CharField(_("Rémunération / redevance"), max_length=20, choices=Remuneration.choices,
                                    default=Remuneration.SALARIE)
    taux_redevance = models.DecimalField(_("Taux de redevance (%)"), max_digits=5, decimal_places=2, null=True,
                                         blank=True, help_text=_("Pourcentage du net des courses reversé à la société."))
    montant_redevance = models.DecimalField(_("Montant de la redevance fixe (HT)"), max_digits=10, decimal_places=2,
                                            null=True, blank=True)
    periodicite_redevance = models.CharField(_("Périodicité de la redevance"), max_length=10,
                                             choices=Periodicite.choices, default=Periodicite.SEMAINE)
    vehicule_habituel = models.ForeignKey("vtc.VehiculeVTC", on_delete=models.SET_NULL, null=True, blank=True,
                                          related_name="chauffeurs_habituels", verbose_name=_("Véhicule habituel"))
    actif = models.BooleanField(_("Actif"), default=True)
    remarques = models.TextField(_("Remarques"), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Chauffeur VTC")
        verbose_name_plural = _("Chauffeurs VTC")
        ordering = ["nom", "prenom"]

    def __str__(self):
        return f"{self.prenom} {self.nom}".strip()

    def redevance_proposee(self, net):
        """Redevance d'un relevé : % du net ; fixe et salarié : rien de calculé automatiquement."""
        if self.remuneration == self.Remuneration.REDEVANCE_POURCENT and self.taux_redevance is not None:
            return r2(Decimal(net or 0) * self.taux_redevance / 100)
        return None


class VehiculeVTC(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    societe = models.ForeignKey("societe.Societe", on_delete=models.CASCADE, related_name="vehicules_vtc")
    voiture_exemplaire = models.OneToOneField("voiture_exemplaire.VoitureExemplaire", on_delete=models.CASCADE,
                                              related_name="vtc", verbose_name=_("Véhicule"))
    date_debut = models.DateField(_("En service VTC depuis"), null=True, blank=True)
    date_fin = models.DateField(_("Retiré du service VTC le"), null=True, blank=True)
    numero_licence = models.CharField(_("N° de licence / vignette"), max_length=60, blank=True)
    actif = models.BooleanField(_("Actif"), default=True)
    remarques = models.TextField(_("Remarques"), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Véhicule VTC")
        verbose_name_plural = _("Véhicules VTC")

    def __str__(self):
        ex = self.voiture_exemplaire
        modele = getattr(ex.voiture_modele, "nom_modele", "") if ex.voiture_modele_id else ""
        return f"{ex.immatriculation or ''} – {ex.voiture_marque or ''} {modele or ''}".strip(" –")


class PlateformeVTC(models.Model):
    class Type(models.TextChoices):
        PLATEFORME = "PLATEFORME", _("Plateforme de réservation")
        CENTRALE = "CENTRALE", _("Centrale / partenaire")
        DIRECT = "DIRECT", _("Clients directs")

    societe = models.ForeignKey("societe.Societe", on_delete=models.CASCADE, related_name="plateformes_vtc")
    nom = models.CharField(_("Nom"), max_length=80)
    type_plateforme = models.CharField(_("Type"), max_length=12, choices=Type.choices, default=Type.PLATEFORME)
    taux_commission = models.DecimalField(_("Commission habituelle (%)"), max_digits=5, decimal_places=2, null=True,
                                          blank=True, help_text=_("Proposée à la saisie d'un relevé ; le montant "
                                                                  "réel du relevé reste modifiable."))
    autoliquidation = models.BooleanField(
        _("Commission facturée depuis un autre pays de l'UE (autoliquidation)"), default=False,
        help_text=_("Ex. : Uber B.V. (Pays-Bas). La TVA belge sur la commission est due et déduite par "
                    "l'exploitant (grilles 88, 55 et 59)."))
    actif = models.BooleanField(_("Active"), default=True)

    class Meta:
        verbose_name = _("Plateforme VTC")
        verbose_name_plural = _("Plateformes VTC")
        ordering = ["nom"]
        constraints = [models.UniqueConstraint(fields=["societe", "nom"], name="vtc_plateforme_nom_unique")]

    def __str__(self):
        return self.nom


class DocumentVTC(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    societe = models.ForeignKey("societe.Societe", on_delete=models.CASCADE, related_name="documents_vtc")
    cible = models.CharField(_("Concerne"), max_length=12, choices=reg.CIBLES)
    chauffeur = models.ForeignKey(ChauffeurVTC, on_delete=models.CASCADE, null=True, blank=True,
                                  related_name="documents", verbose_name=_("Chauffeur"))
    vehicule = models.ForeignKey(VehiculeVTC, on_delete=models.CASCADE, null=True, blank=True,
                                 related_name="documents", verbose_name=_("Véhicule"))
    type_document = models.CharField(_("Type de document"), max_length=40)
    libelle = models.CharField(_("Intitulé"), max_length=120, blank=True,
                               help_text=_("Obligatoire pour « Autre document »."))
    numero = models.CharField(_("Numéro"), max_length=80, blank=True)
    autorite = models.CharField(_("Délivré par"), max_length=120, blank=True)
    date_delivrance = models.DateField(_("Date de délivrance"), null=True, blank=True)
    date_expiration = models.DateField(_("Date d'expiration"), null=True, blank=True)
    fichier = models.FileField(_("Scan (PDF ou photo)"), upload_to=chemin_document_vtc, null=True, blank=True)
    remarques = models.TextField(_("Remarques"), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    JOURS_ALERTE = 60

    class Meta:
        verbose_name = _("Document VTC")
        verbose_name_plural = _("Documents VTC")
        ordering = ["date_expiration"]

    def __str__(self):
        return f"{self.nom_type} – {self.titulaire}"

    @property
    def nom_type(self):
        if self.type_document == reg.AUTRE and self.libelle:
            return self.libelle
        from core.pays import pays_societe
        societe = self.societe if self.societe_id else None
        return self.libelle or reg.libelle_type(pays_societe(societe), self.type_document)

    @property
    def titulaire(self):
        if self.cible == reg.CHAUFFEUR:
            return self.chauffeur
        if self.cible == reg.VEHICULE:
            return self.vehicule
        return self.societe

    def etat(self, aujourdhui=None):
        """'expire', 'bientot' (dans les 60 jours), 'valide' ou 'sans_date'."""
        if not self.date_expiration:
            return "sans_date"
        aujourdhui = aujourdhui or timezone.localdate()
        if self.date_expiration < aujourdhui:
            return "expire"
        if (self.date_expiration - aujourdhui).days <= self.JOURS_ALERTE:
            return "bientot"
        return "valide"

    @property
    def jours_restants(self):
        if not self.date_expiration:
            return None
        return (self.date_expiration - timezone.localdate()).days


class ReleveVTC(models.Model):
    """Course ou relevé de plateforme (journée, semaine…) d'un chauffeur. Montants hors TVA."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    societe = models.ForeignKey("societe.Societe", on_delete=models.CASCADE, related_name="releves_vtc")
    chauffeur = models.ForeignKey(ChauffeurVTC, on_delete=models.PROTECT, related_name="releves",
                                  verbose_name=_("Chauffeur"))
    vehicule = models.ForeignKey(VehiculeVTC, on_delete=models.PROTECT, null=True, blank=True,
                                 related_name="releves", verbose_name=_("Véhicule"))
    plateforme = models.ForeignKey(PlateformeVTC, on_delete=models.PROTECT, null=True, blank=True,
                                   related_name="releves", verbose_name=_("Plateforme / origine"))
    date_debut = models.DateField(_("Du"))
    date_fin = models.DateField(_("Au"), null=True, blank=True, help_text=_("Vide : course ou journée unique."))
    nb_courses = models.PositiveIntegerField(_("Nombre de courses"), default=1)
    km = models.PositiveIntegerField(_("Kilomètres"), null=True, blank=True)
    montant_brut = models.DecimalField(_("Chiffre d'affaires brut (HT)"), max_digits=10, decimal_places=2)
    tva = models.DecimalField(_("TVA"), max_digits=10, decimal_places=2, default=ZERO)
    commission = models.DecimalField(_("Commission de la plateforme (HT)"), max_digits=10, decimal_places=2,
                                     default=ZERO)
    pourboires = models.DecimalField(_("Pourboires et primes"), max_digits=10, decimal_places=2, default=ZERO)
    net = models.DecimalField(_("Net des courses"), max_digits=10, decimal_places=2, default=ZERO, editable=False)
    redevance = models.DecimalField(_("Redevance du chauffeur (HT)"), max_digits=10, decimal_places=2, null=True,
                                    blank=True, help_text=_("Vide : calculée d'après le taux du chauffeur."))
    revenu_societe = models.DecimalField(_("Revenu de la société"), max_digits=10, decimal_places=2, default=ZERO,
                                         editable=False)
    reference = models.CharField(_("Référence du relevé"), max_length=60, blank=True)
    remarques = models.TextField(_("Remarques"), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Relevé de courses VTC")
        verbose_name_plural = _("Relevés de courses VTC")
        ordering = ["-date_debut"]

    def __str__(self):
        return f"{self.chauffeur} – {self.date_debut:%d/%m/%Y}"

    def calculer(self):
        """Net = brut − commission + pourboires ; revenu de la société selon la rémunération du chauffeur."""
        self.net = r2(self.montant_brut) - r2(self.commission) + r2(self.pourboires)
        if self.redevance is None and self.chauffeur_id:
            self.redevance = self.chauffeur.redevance_proposee(self.net)
        if self.chauffeur_id and self.chauffeur.remuneration == ChauffeurVTC.Remuneration.SALARIE:
            self.revenu_societe = self.net
        else:
            self.revenu_societe = r2(self.redevance)

    def save(self, *args, **kwargs):
        self.calculer()
        super().save(*args, **kwargs)

    @property
    def date_reference(self):
        return self.date_fin or self.date_debut
