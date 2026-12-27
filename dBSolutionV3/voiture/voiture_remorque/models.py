"""Remorques de la société : immatriculation (plaque), type, essieux, freinage, masses, contrôle technique."""
import uuid
from datetime import date
from decimal import Decimal

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

from voiture.voiture_exemplaire.models import NomPays
from voiture.voiture_exemplaire.plaques_usa import ETATS_CHOICES
from core.pays import taux_tva_defaut


class TypeRemorque(models.TextChoices):
    PLATEAU = "PLATEAU", _("Plateau ouvert")
    PLATEAU_FERME = "PLATEAU_FERME", _("Plateau fermé (porte-voiture fermé)")
    PORTE_VOITURE = "PORTE_VOITURE", _("Porte-voiture ouvert")
    BASCULANT = "BASCULANT", _("Plateau basculant")
    BACHEE = "BACHEE", _("Remorque bâchée")
    FOURGON = "FOURGON", _("Remorque fourgon (caisse fermée)")
    PORTE_ENGIN = "PORTE_ENGIN", _("Porte-engin")
    BAGAGERE = "BAGAGERE", _("Bagagère")
    AUTRE = "AUTRE", _("Autre")


class Essieux(models.TextChoices):
    SIMPLE = "SIMPLE", _("Simple essieu")
    DOUBLE = "DOUBLE", _("Double essieu")
    TRIPLE = "TRIPLE", _("Triple essieu")


class Remorque(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    societe = models.ForeignKey("societe.Societe", on_delete=models.CASCADE, related_name="remorques")

    # Identification
    immatriculation = models.CharField(_("Immatriculation"), max_length=15)
    pays = models.CharField(_("Pays de la plaque"), max_length=20, choices=NomPays.choices, blank=True, default="Belgique")
    # Subdivision imprimée sur la plaque (même mise en forme que les véhicules)
    etat_us = models.CharField(_("État (USA)"), max_length=2, blank=True, default="", choices=ETATS_CHOICES)
    comte_us = models.CharField(_("Comté (USA)"), max_length=60, blank=True, default="")
    region_plaque = models.CharField(
        _("Province / État / département (plaque)"), max_length=3, blank=True, default="",
        help_text=_("Canada : province ou territoire ; Mexique : État ; France : département (bande bleue de droite)."))
    nom = models.CharField(_("Nom / repère"), max_length=100, blank=True,
                           help_text=_("Ex. : Plateau rouge, Remorque course 2…"))
    marque = models.CharField(_("Marque"), max_length=60, blank=True)
    modele = models.CharField(_("Modèle"), max_length=60, blank=True)
    numero_chassis = models.CharField(_("Numéro de châssis (VIN)"), max_length=30, blank=True)
    annee = models.PositiveSmallIntegerField(_("Année"), null=True, blank=True)
    date_premiere_immatriculation = models.DateField(_("Date de 1re immatriculation"), null=True, blank=True)

    # Caractéristiques
    type_remorque = models.CharField(_("Type"), max_length=20, choices=TypeRemorque.choices, default=TypeRemorque.PLATEAU)
    essieux = models.CharField(_("Essieux"), max_length=10, choices=Essieux.choices, default=Essieux.SIMPLE)
    freinee = models.BooleanField(_("Freinée"), default=False,
                                  help_text=_("Obligatoire au-delà de 750 kg de masse maximale autorisée."))
    mma_kg = models.PositiveIntegerField(_("Masse maximale autorisée (MMA, kg)"), null=True, blank=True)
    poids_vide_kg = models.PositiveIntegerField(_("Poids à vide (kg)"), null=True, blank=True)
    longueur_plateau_cm = models.PositiveIntegerField(_("Longueur utile du plateau (cm)"), null=True, blank=True)
    largeur_plateau_cm = models.PositiveIntegerField(_("Largeur utile du plateau (cm)"), null=True, blank=True)
    treuil = models.BooleanField(_("Treuil"), default=False)
    rampes = models.BooleanField(_("Rampes de chargement"), default=False)
    roue_jockey = models.BooleanField(_("Roue jockey"), default=False)
    dimension_pneus = models.CharField(_("Dimension des pneus"), max_length=30, blank=True,
                                       help_text=_("Ex. : 195/50 R13C"))

    # Administratif
    controle_technique = models.DateField(_("Prochain contrôle technique"), null=True, blank=True)
    assurance = models.CharField(_("Assurance / n° de police"), max_length=100, blank=True)
    prime_assurance = models.DecimalField(_("Prime d'assurance annuelle TVAC"), max_digits=10, decimal_places=2,
                                          null=True, blank=True, validators=[MinValueValidator(0)])
    echeance_assurance = models.DateField(_("Échéance de l'assurance"), null=True, blank=True)
    prix_achat = models.DecimalField(_("Prix d'achat HTVA"), max_digits=10, decimal_places=2, null=True, blank=True,
                                     validators=[MinValueValidator(0)])
    date_achat = models.DateField(_("Date d'achat"), null=True, blank=True)
    actif = models.BooleanField(_("En service"), default=True)
    remarques = models.TextField(_("Remarques"), blank=True)

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True)

    class Meta:
        verbose_name = _("Remorque")
        verbose_name_plural = _("Remorques")
        ordering = ["immatriculation"]
        constraints = [
            models.UniqueConstraint(fields=["societe", "immatriculation"], name="remorque_immatriculation_unique"),
        ]

    def __str__(self):
        return f"{self.immatriculation} – {self.nom or self.get_type_remorque_display()}"

    def save(self, *args, **kwargs):
        self.immatriculation = (self.immatriculation or "").upper().strip()
        super().save(*args, **kwargs)

    # Financement / immobilisation : une remorque est du matériel roulant utilitaire (TVA déductible 100 %)
    type_utilisation = "utilitaire"

    @property
    def assurance_bientot(self):
        return bool(self.echeance_assurance and 0 <= (self.echeance_assurance - date.today()).days <= 30)

    @property
    def charge_utile_kg(self):
        if self.mma_kg and self.poids_vide_kg is not None:
            return max(0, self.mma_kg - self.poids_vide_kg)
        return None

    @property
    def freinage_requis(self):
        """Une remorque de plus de 750 kg (MMA) doit être freinée."""
        return bool(self.mma_kg and self.mma_kg > 750)

    @property
    def alerte_freinage(self):
        return self.freinage_requis and not self.freinee

    @property
    def permis(self):
        """Permis indicatif : B jusqu'à 750 kg de MMA ; au-delà B (ensemble ≤ 3 500 kg), B96 ou BE."""
        if not self.mma_kg:
            return ""
        return "B" if self.mma_kg <= 750 else "B / B96 / BE"

    @property
    def ct_depasse(self):
        return bool(self.controle_technique and self.controle_technique < date.today())

    @property
    def ct_bientot(self):
        return bool(self.controle_technique and not self.ct_depasse
                    and (self.controle_technique - date.today()).days <= 30)


class FinancementRemorque(models.Model):
    """
    Acquisition et financement d'une remorque, avec l'immobilisation comptable liée (amortissement) :
      - nouvelle acquisition : fournisseur, achat comptant / crédit / leasing financier / renting, banque ;
      - remorque déjà en possession : valeur d'origine, durée et valeur résiduelle ; reprise sans écriture
        d'achat ni de paiement (bien déjà payé), seuls les amortissements restants sont comptabilisés.
    Échéancier et écritures : voiture/voiture_exemplaire/financement.py (mêmes règles que les véhicules).
    """
    class Origine(models.TextChoices):
        NEUVE = "neuve", _("Nouvelle acquisition")
        EXISTANTE = "existante", _("Remorque déjà en possession (reprise)")

    class Mode(models.TextChoices):
        ACHAT = "achat", _("Achat comptant")
        CREDIT = "credit", _("Achat financé par crédit")
        LEASING = "leasing", _("Leasing financier (location-financement)")
        RENTING = "renting", _("Renting / leasing opérationnel")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    remorque = models.OneToOneField(Remorque, on_delete=models.CASCADE, related_name="financement",
                                    verbose_name=_("Remorque"))
    origine = models.CharField(_("Origine"), max_length=10, choices=Origine.choices, default=Origine.NEUVE)
    mode = models.CharField(_("Mode de financement"), max_length=10, choices=Mode.choices, default=Mode.ACHAT)
    fournisseur = models.ForeignKey("fournisseur.Fournisseur", on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name="financements_remorques", verbose_name=_("Fournisseur"))
    organisme = models.CharField(_("Banque / société de leasing"), max_length=120, blank=True)
    contrat = models.CharField(_("Référence de la facture / du contrat"), max_length=100, blank=True)
    date_debut = models.DateField(_("Date d'achat / de début du contrat"))
    valeur_htva = models.DecimalField(
        _("Valeur d'achat HTVA"), max_digits=12, decimal_places=2, null=True, blank=True,
        validators=[MinValueValidator(0)],
        help_text=_("Prix d'achat HTVA (valeur d'origine pour une remorque déjà en possession). Renting : facultatif."))
    taux_tva = models.DecimalField(_("Taux de TVA (%)"), max_digits=5, decimal_places=2, default=taux_tva_defaut)
    tva_deductible = models.DecimalField(_("TVA déductible (%)"), max_digits=5, decimal_places=2, default=Decimal("100"),
                                         validators=[MinValueValidator(0), MaxValueValidator(100)])
    apport = models.DecimalField(
        _("Apport / acompte / premier loyer majoré"), max_digits=12, decimal_places=2, default=0,
        validators=[MinValueValidator(0)],
        help_text=_("Crédit : montant payé comptant (TVAC). Leasing / renting : premier loyer majoré HTVA."))
    duree_mois = models.PositiveSmallIntegerField(_("Durée du contrat (mois)"), null=True, blank=True)
    taux_interet = models.DecimalField(_("Taux d'intérêt annuel (%)"), max_digits=6, decimal_places=3, default=0,
                                       validators=[MinValueValidator(0)])
    mensualite_htva = models.DecimalField(
        _("Mensualité / loyer mensuel"), max_digits=12, decimal_places=2, null=True, blank=True,
        validators=[MinValueValidator(0)],
        help_text=_("Leasing : loyer HTVA ; crédit : mensualité. Vide : calculée. Renting : obligatoire (loyer HTVA)."))
    valeur_residuelle = models.DecimalField(
        _("Option d'achat (leasing) HTVA"), max_digits=12, decimal_places=2, default=0,
        validators=[MinValueValidator(0)], help_text=_("Leasing financier : montant de la levée d'option."))
    duree_amortissement_annees = models.PositiveSmallIntegerField(
        _("Durée d'amortissement (années)"), default=5,
        help_text=_("Remorque : 5 ans en usage courant (20 % par an). 0 : pas d'amortissement."))
    valeur_residuelle_amortissement = models.DecimalField(
        _("Valeur résiduelle"), max_digits=12, decimal_places=2, default=0, validators=[MinValueValidator(0)],
        help_text=_("Valeur en fin d'amortissement (non amortie). Remorque déjà amortie : sa valeur résiduelle actuelle."))
    compte_paiement = models.ForeignKey("compta.CompteTresorerie", on_delete=models.SET_NULL, null=True, blank=True,
                                        related_name="financements_remorques", verbose_name=_("Payé depuis le compte"))
    immobilisation = models.ForeignKey("compta.Immobilisation", on_delete=models.SET_NULL, null=True, blank=True,
                                       editable=False, related_name="financements_remorques")
    remarques = models.TextField(_("Remarques"), blank=True)
    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True)

    class Meta:
        verbose_name = _("Financement de remorque")
        verbose_name_plural = _("Financements de remorques")

    def __str__(self):
        return f"{self.remorque} – {self.get_mode_display()}"

    # Interface commune avec FinancementVehicule (échéancier et écritures de voiture_exemplaire/financement.py)
    @property
    def exemplaire(self):
        return self.remorque

    @property
    def tva_deductible_effective(self):
        return Decimal(self.tva_deductible if self.tva_deductible is not None else 100)

    @property
    def valeur_revente_estimee(self):
        return self.valeur_residuelle_amortissement or Decimal("0")

    @property
    def est_reprise(self):
        return self.origine == self.Origine.EXISTANTE

    def save(self, *args, **kwargs):
        if self.est_reprise:
            self.mode = self.Mode.ACHAT          # bien déjà payé : ni crédit ni loyer à comptabiliser
        super().save(*args, **kwargs)
        from .financement import synchroniser_immobilisation
        synchroniser_immobilisation(self)

    def delete(self, *args, **kwargs):
        immo = self.immobilisation
        super().delete(*args, **kwargs)
        if immo:
            immo.delete()
