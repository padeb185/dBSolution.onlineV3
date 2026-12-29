"""
Véhicule de remplacement (véhicule prêté à un client, par exemple pendant la réparation du sien) :
contrat, état au départ et au retour, durée, caution, prix gratuit / forfaitaire / au kilomètre.
Les prix saisis sont TVAC (comme les locations) ; HTVA et TVA sont calculés au taux du pays de la société.
"""
import math
import uuid
from decimal import Decimal, ROUND_HALF_UP

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

DEUX = Decimal("0.01")
ZERO = Decimal("0.00")

CONDITIONS_DEFAUT = _(
    "1. Le véhicule est mis à disposition du client pour la durée indiquée ; il doit être restitué à la date "
    "prévue, dans l'état constaté au départ, avec le même niveau de carburant.\n"
    "2. Le conducteur doit être titulaire d'un permis de conduire valable ; le véhicule ne peut pas être prêté "
    "à un tiers, ni utilisé sur circuit, en compétition ou pour le transport rémunéré.\n"
    "3. Les amendes, péages et infractions pendant la période de mise à disposition sont à charge du client.\n"
    "4. Tout dommage, toute perte ou tout vol doit être signalé immédiatement ; les dommages constatés au retour "
    "peuvent être retenus sur la caution.\n"
    "5. Le carburant manquant au retour est facturé."
)


class Tarification(models.TextChoices):
    GRATUIT = "GRATUIT", _("Gratuit")
    FORFAIT = "FORFAIT", _("Prix fixe (forfait)")
    KILOMETRE = "KILOMETRE", _("Au kilomètre")


class Statut(models.TextChoices):
    EN_COURS = "EN_COURS", _("En cours")
    CLOTURE = "CLOTURE", _("Clôturé (véhicule rendu)")
    ANNULE = "ANNULE", _("Annulé")


MODES_CAUTION = [
    ("ESPECES", _("Espèces (caisse)")),
    ("VIREMENT", _("Virement bancaire")),
    ("CARTE", _("Carte bancaire / Bancontact")),
    ("CHEQUE", _("Chèque")),
    ("AUTRE", _("Autre (banque)")),
]

NIVEAUX_CARBURANT = [(i, f"{i}/8") for i in range(9)]


class ContratRemplacement(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    societe = models.ForeignKey("societe.Societe", on_delete=models.CASCADE, related_name="contrats_remplacement")
    numero = models.CharField(_("Numéro du contrat"), max_length=30, blank=True, editable=False)
    statut = models.CharField(_("Statut"), max_length=10, choices=Statut.choices, default=Statut.EN_COURS)

    # Véhicule prêté et client
    vehicule = models.ForeignKey("voiture_exemplaire.VoitureExemplaire", on_delete=models.PROTECT,
                                 related_name="contrats_remplacement", verbose_name=_("Véhicule de remplacement"))
    client_particulier = models.ForeignKey("client_particulier.ClientParticulier", on_delete=models.SET_NULL,
                                           null=True, blank=True, related_name="contrats_remplacement",
                                           verbose_name=_("Client particulier"))
    societe_cliente = models.ForeignKey("societe_cliente.SocieteCliente", on_delete=models.SET_NULL, null=True,
                                        blank=True, related_name="contrats_remplacement",
                                        verbose_name=_("Société cliente"))
    conducteur = models.CharField(_("Conducteur"), max_length=120, blank=True,
                                  help_text=_("Vide : le client lui-même."))
    numero_permis = models.CharField(_("Numéro de permis de conduire"), max_length=40, blank=True)
    vehicule_client = models.CharField(_("Véhicule du client (en réparation)"), max_length=120, blank=True,
                                       help_text=_("Ex. : immatriculation, marque et modèle."))
    motif = models.CharField(_("Motif"), max_length=255, blank=True, help_text=_("Ex. : entretien, réparation, carrosserie."))

    # Durée
    date_depart = models.DateTimeField(_("Départ"), default=timezone.now)
    date_retour_prevue = models.DateTimeField(_("Retour prévu"), null=True, blank=True)
    date_retour = models.DateTimeField(_("Retour effectif"), null=True, blank=True)

    # État au départ et au retour
    km_depart = models.PositiveIntegerField(_("Kilométrage au départ"))
    km_retour = models.PositiveIntegerField(_("Kilométrage au retour"), null=True, blank=True)
    carburant_depart = models.PositiveSmallIntegerField(_("Carburant / batterie au départ"), choices=NIVEAUX_CARBURANT, default=8)
    carburant_retour = models.PositiveSmallIntegerField(_("Carburant / batterie au retour"), choices=NIVEAUX_CARBURANT,
                                                        null=True, blank=True)
    etat_depart = models.TextField(_("État au départ"), blank=True,
                                   help_text=_("Rayures, bosses, propreté, accessoires présents…"))
    etat_retour = models.TextField(_("État au retour"), blank=True)
    dommages = models.TextField(_("Dommages constatés au retour"), blank=True)
    frais_dommages_tvac = models.DecimalField(_("Frais de dommages TVAC (€)"), max_digits=10, decimal_places=2,
                                              default=ZERO, validators=[MinValueValidator(ZERO)])

    # Prix
    tarification = models.CharField(_("Prix"), max_length=10, choices=Tarification.choices, default=Tarification.GRATUIT)
    prix_forfait_tvac = models.DecimalField(_("Prix fixe TVAC (€)"), max_digits=10, decimal_places=2, null=True,
                                            blank=True, validators=[MinValueValidator(ZERO)])
    prix_km_tvac = models.DecimalField(_("Prix par kilomètre TVAC (€)"), max_digits=8, decimal_places=3, null=True,
                                       blank=True, validators=[MinValueValidator(ZERO)])
    km_inclus = models.PositiveIntegerField(_("Kilomètres gratuits inclus"), default=0,
                                            help_text=_("Au kilomètre : kilomètres non facturés."))

    # Caution
    caution_montant = models.DecimalField(_("Caution (€)"), max_digits=10, decimal_places=2, default=ZERO,
                                          validators=[MinValueValidator(ZERO)], help_text=_("0 : pas de caution."))
    caution_mode = models.CharField(_("Caution payée par"), max_length=10, choices=MODES_CAUTION, default="CARTE")
    caution_date = models.DateField(_("Caution reçue le"), null=True, blank=True)
    caution_retenue = models.DecimalField(_("Montant retenu sur la caution (€)"), max_digits=10, decimal_places=2,
                                          default=ZERO, validators=[MinValueValidator(ZERO)])
    caution_restituee_le = models.DateField(_("Caution restituée le"), null=True, blank=True)

    conditions = models.TextField(_("Conditions du contrat"), blank=True)
    remarques = models.TextField(_("Remarques"), blank=True)
    cree_par = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
                                 related_name="contrats_remplacement_crees", editable=False)
    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True)

    class Meta:
        verbose_name = _("Contrat de véhicule de remplacement")
        verbose_name_plural = _("Contrats de véhicule de remplacement")
        ordering = ["-date_depart"]

    def __str__(self):
        return f"{self.numero or _('Contrat')} – {self.vehicule} – {self.client_nom}"

    # -------------------------------------------------------------- client, durée, kilomètres
    @property
    def client_nom(self):
        if self.client_particulier_id:
            return f"{self.client_particulier.prenom} {self.client_particulier.nom}".strip()
        if self.societe_cliente_id:
            return str(self.societe_cliente)
        return ""

    @property
    def fin(self):
        return self.date_retour or self.date_retour_prevue

    @property
    def duree_jours(self):
        """Jours entamés entre le départ et le retour (effectif, sinon prévu, sinon maintenant) ; au moins 1."""
        fin = self.date_retour or self.date_retour_prevue or timezone.now()
        secondes = (fin - self.date_depart).total_seconds()
        return max(1, math.ceil(secondes / 86400)) if secondes > 0 else 1

    @property
    def en_retard(self):
        return (self.statut == Statut.EN_COURS and self.date_retour_prevue is not None
                and self.date_retour_prevue < timezone.now())

    @property
    def km_parcourus(self):
        return max(int(self.km_retour) - int(self.km_depart), 0) if self.km_retour is not None else None

    @property
    def km_factures(self):
        if self.tarification != Tarification.KILOMETRE or self.km_parcourus is None:
            return 0
        return max(self.km_parcourus - int(self.km_inclus or 0), 0)

    # -------------------------------------------------------------- montants (TVAC saisis)
    @property
    def taux_tva(self):
        from core.pays import pays_societe
        from maintenance.choices import TVAConfig
        return Decimal(str(TVAConfig.get_tva(pays_societe(self.societe if self.societe_id else None)))).quantize(DEUX)

    @property
    def prix_tvac(self):
        if self.tarification == Tarification.FORFAIT:
            return Decimal(self.prix_forfait_tvac or 0).quantize(DEUX)
        if self.tarification == Tarification.KILOMETRE:
            return (Decimal(self.km_factures) * Decimal(self.prix_km_tvac or 0)).quantize(DEUX, rounding=ROUND_HALF_UP)
        return ZERO

    @property
    def total_tvac(self):
        return (self.prix_tvac + Decimal(self.frais_dommages_tvac or 0)).quantize(DEUX)

    @property
    def total_htva(self):
        from voiture.voiture_location.models import prix_htva_depuis_tvac
        return prix_htva_depuis_tvac(self.total_tvac, self.taux_tva)

    @property
    def total_tva(self):
        return (self.total_tvac - self.total_htva).quantize(DEUX)

    @property
    def a_caution(self):
        return bool(self.caution_montant and self.caution_montant > 0)

    @property
    def caution_a_rendre(self):
        if not self.a_caution:
            return ZERO
        return max(Decimal(self.caution_montant) - Decimal(self.caution_retenue or 0), ZERO).quantize(DEUX)

    @property
    def tarif_affichage(self):
        if self.tarification == Tarification.FORFAIT:
            return f"{self.get_tarification_display()} : {self.prix_forfait_tvac or 0} € TVAC"
        if self.tarification == Tarification.KILOMETRE:
            txt = f"{self.prix_km_tvac or 0} € TVAC / km"
            if self.km_inclus:
                txt += f" ({self.km_inclus} km " + str(_("inclus")) + ")"
            return txt
        return str(self.get_tarification_display())

    # -------------------------------------------------------------- contrôles
    def clean(self):
        super().clean()
        e = {}
        if not self.client_particulier_id and not self.societe_cliente_id and not getattr(self, "_client_nouveau", False):
            e["client_particulier"] = _("Choisissez un client (particulier ou société) ou créez-en un nouveau.")
        if self.date_retour_prevue and self.date_depart and self.date_retour_prevue < self.date_depart:
            e["date_retour_prevue"] = _("Le retour prévu doit être postérieur au départ.")
        if self.date_retour and self.date_depart and self.date_retour < self.date_depart:
            e["date_retour"] = _("Le retour doit être postérieur au départ.")
        if self.km_retour is not None and self.km_depart is not None and self.km_retour < self.km_depart:
            e["km_retour"] = _("Le kilométrage au retour ne peut pas être inférieur à celui du départ.")
        if self.tarification == Tarification.FORFAIT and self.prix_forfait_tvac is None:
            e["prix_forfait_tvac"] = _("Indiquez le prix fixe.")
        if self.tarification == Tarification.KILOMETRE and self.prix_km_tvac is None:
            e["prix_km_tvac"] = _("Indiquez le prix par kilomètre.")
        if self.a_caution:
            if Decimal(self.caution_retenue or 0) > Decimal(self.caution_montant):
                e["caution_retenue"] = _("La retenue ne peut pas dépasser la caution.")
            if self.caution_mode == "ESPECES" and self.caution_date:
                from core.pays import pays_societe
                from facture.paiements import depasse_plafond, plafond_especes
                pays = pays_societe(self.societe if self.societe_id else None)
                plafond = plafond_especes(pays, self.caution_date)
                if depasse_plafond(Decimal(self.caution_montant), plafond):
                    e["caution_mode"] = _("Caution en espèces refusée : %(montant)s € dépasse le plafond autorisé "
                                          "(%(plafond)s €). Utilisez un virement ou une carte.") % {
                        "montant": self.caution_montant, "plafond": plafond["montant"]}
        else:
            self.caution_retenue = ZERO
        # Un véhicule ne peut pas être prêté deux fois en même temps
        if self.vehicule_id and self.statut == Statut.EN_COURS and self.societe_id:
            autres = ContratRemplacement.objects.filter(societe_id=self.societe_id, vehicule_id=self.vehicule_id,
                                                        statut=Statut.EN_COURS).exclude(pk=self.pk)
            if autres.exists():
                e["vehicule"] = _("Ce véhicule est déjà prêté (contrat %(n)s en cours).") % {"n": autres.first().numero}
        if e:
            raise ValidationError(e)

    def save(self, *args, **kwargs):
        if not self.numero:
            annee = (self.date_depart or timezone.now()).year
            n = ContratRemplacement.objects.filter(societe_id=self.societe_id, numero__startswith=f"VR-{annee}-").count() + 1
            self.numero = f"VR-{annee}-{n:04d}"
            while ContratRemplacement.objects.filter(societe_id=self.societe_id, numero=self.numero).exists():
                n += 1
                self.numero = f"VR-{annee}-{n:04d}"
        if not self.conditions:
            self.conditions = str(CONDITIONS_DEFAUT)
        super().save(*args, **kwargs)
