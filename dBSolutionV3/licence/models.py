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
    libre_service = models.BooleanField(
        _("Modification par le client"), default=True,
        help_text=_("La direction peut choisir elle-même son nombre d'utilisateurs et ses modules, "
                    "puis payer en ligne (au prorata si un abonnement est en cours)."))
    utilisateurs_max_libre_service = models.PositiveIntegerField(
        _("Utilisateurs maximum en libre-service"), default=50,
        help_text=_("Au-delà, la société doit contacter CarsCosts."))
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
    libre_service_bloque = models.BooleanField(
        _("Modification en ligne bloquée"), default=False,
        help_text=_("Coché : la direction ne peut pas changer elle-même ses utilisateurs et modules "
                    "(tenants internes, partenaires, conditions particulières)."))
    commande_en_attente = models.JSONField(
        _("Configuration en attente de paiement"), null=True, blank=True, editable=False,
        help_text=_("Utilisateurs, modules et périodicité choisis par la direction, appliqués au paiement."))
    cree_le = models.DateTimeField(auto_now_add=True)
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Licence")
        verbose_name_plural = _("Licences")

    def __str__(self):
        return str(self.societe)

    def fin(self):
        return self.date_fin or getattr(self.societe, "paid_until", None)


class TarifSociete(models.Model):
    """Tarif particulier d'une société : chaque prix vide reprend le tarif général (TarifLicence).
    Ordre de priorité d'un module : prix particulier du module pour la société > prix par module de la société
    > prix particulier du module (tarif général) > prix par module (tarif général)."""
    licence = models.OneToOneField(LicenceSociete, on_delete=models.CASCADE, related_name="tarif_societe",
                                   verbose_name=_("Licence"))
    actif = models.BooleanField(_("Tarif particulier actif"), default=True)
    prix_base_mensuel = models.DecimalField(_("Prix de base par mois (HT)"), max_digits=10, decimal_places=2,
                                            null=True, blank=True)
    prix_utilisateur_mensuel = models.DecimalField(_("Prix par utilisateur et par mois (HT)"), max_digits=10,
                                                   decimal_places=2, null=True, blank=True)
    prix_module_mensuel = models.DecimalField(_("Prix par module et par mois (HT)"), max_digits=10,
                                              decimal_places=2, null=True, blank=True)
    prix_par_module = models.JSONField(_("Prix particuliers des modules"), default=dict, blank=True)
    remise_annuelle = models.DecimalField(_("Remise annuelle (%)"), max_digits=5, decimal_places=2, null=True,
                                          blank=True, validators=[MinValueValidator(0), MaxValueValidator(100)])
    remise_pourcentage = models.DecimalField(
        _("Remise commerciale (%)"), max_digits=5, decimal_places=2, default=Decimal("0"),
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text=_("Remise sur le total mensuel (base, utilisateurs et modules)."))
    valable_jusqu_au = models.DateField(_("Valable jusqu'au"), null=True, blank=True,
                                        help_text=_("Vide : sans limite. Après cette date, le tarif général s'applique."))
    motif = models.CharField(_("Motif"), max_length=200, blank=True)
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Tarif de la société")
        verbose_name_plural = _("Tarifs des sociétés")

    def __str__(self):
        return str(self.licence)

    def en_vigueur(self, jour=None):
        from datetime import date
        return self.actif and (self.valable_jusqu_au is None or (jour or date.today()) <= self.valable_jusqu_au)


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


# ==================================================================
# CONTRAT DE FOURNITURE / CONDITIONS GÉNÉRALES DE VENTE
# ==================================================================
class ContratFourniture(models.Model):
    """Version du contrat type de fourniture de la solution (CGV). Une seule version en vigueur à la fois."""
    version = models.CharField(_("Version"), max_length=20, unique=True)
    titre = models.CharField(_("Titre"), max_length=200,
                             default=_("Contrat de fourniture de la solution logicielle et conditions générales de vente"))
    date_vigueur = models.DateField(_("Date d'entrée en vigueur"))
    en_vigueur_flag = models.BooleanField(_("Version en vigueur"), default=False)
    contenu = models.TextField(_("Texte du contrat"),
                               help_text=_("# titre, ## article, - liste, **gras**. Variables : {{client_nom}}, "
                                           "{{fournisseur_nom}}… (liste sous le texte)."))
    # Fournisseur
    fournisseur_nom = models.CharField(_("Dénomination du fournisseur"), max_length=150, blank=True)
    fournisseur_forme = models.CharField(_("Forme juridique"), max_length=30, blank=True, help_text=_("Ex. SRL, SA."))
    fournisseur_bce = models.CharField(_("Numéro d'entreprise (BCE)"), max_length=20, blank=True)
    fournisseur_tva = models.CharField(_("Numéro de TVA"), max_length=20, blank=True)
    fournisseur_adresse = models.CharField(_("Siège"), max_length=250, blank=True)
    fournisseur_email = models.EmailField(_("E-mail de contact"), blank=True)
    fournisseur_site = models.CharField(_("Site internet"), max_length=200, blank=True)
    tribunal = models.CharField(_("Tribunal compétent (arrondissement)"), max_length=100, blank=True,
                                help_text=_("Ex. Liège, division Liège."))
    # Délais
    delai_paiement_jours = models.PositiveSmallIntegerField(_("Délai de paiement (jours)"), default=30,
                                                            validators=[MaxValueValidator(60)])
    preavis_modification_jours = models.PositiveSmallIntegerField(_("Préavis de modification (jours)"), default=30,
                                                                  validators=[MinValueValidator(15)])
    restitution_donnees_jours = models.PositiveSmallIntegerField(_("Délai d'export des données après la fin (jours)"),
                                                                 default=30, validators=[MinValueValidator(15)])
    remarques = models.TextField(_("Remarques internes"), blank=True)
    cree_le = models.DateTimeField(auto_now_add=True)
    modifie_le = models.DateTimeField(auto_now=True)
    modifie_par = models.CharField(max_length=150, blank=True)

    class Meta:
        verbose_name = _("Contrat de fourniture (CGV)")
        verbose_name_plural = _("Contrats de fourniture (CGV)")
        ordering = ["-date_vigueur", "-cree_le"]

    def __str__(self):
        return f"{self.titre} – v{self.version}"

    @classmethod
    def en_vigueur(cls):
        return cls.objects.filter(en_vigueur_flag=True).order_by("-date_vigueur").first()

    @property
    def modifiable(self):
        """Une version déjà acceptée par un client n'est plus modifiable (créer une nouvelle version)."""
        return not self.acceptations.exists()


class AcceptationContrat(models.Model):
    """Preuve de l'acceptation d'une version du contrat par une société (texte, empreinte, utilisateur, IP)."""
    contrat = models.ForeignKey(ContratFourniture, on_delete=models.PROTECT, related_name="acceptations",
                                verbose_name=_("Contrat"))
    societe = models.ForeignKey("societe.Societe", on_delete=models.CASCADE, related_name="acceptations_contrat",
                                verbose_name=_("Société"))
    date = models.DateTimeField(_("Date d'acceptation"), auto_now_add=True)
    utilisateur_nom = models.CharField(_("Accepté par"), max_length=200)
    utilisateur_email = models.CharField(_("E-mail"), max_length=254, blank=True)
    utilisateur_id_ref = models.CharField(max_length=64, blank=True)
    adresse_ip = models.GenericIPAddressField(_("Adresse IP"), null=True, blank=True)
    navigateur = models.CharField(max_length=300, blank=True)
    texte = models.TextField(_("Texte accepté"))
    empreinte = models.CharField(_("Empreinte SHA-256"), max_length=64)

    class Meta:
        verbose_name = _("Acceptation du contrat")
        verbose_name_plural = _("Acceptations du contrat")
        ordering = ["-date"]

    def __str__(self):
        return f"{self.societe} – v{self.contrat.version} – {self.date:%d/%m/%Y}"


class ModeStripe(models.TextChoices):
    TEST = "test", _("Test")
    PRODUCTION = "production", _("Production")


class ReglagesStripe(models.Model):
    """Réglages Stripe saisis par l'administrateur (une seule ligne). Les clés sont chiffrées en base.
    Clé ou secret vide : valeur du fichier .env (STRIPE_SECRET_KEY, STRIPE_WEBHOOK_SECRET)."""
    mode = models.CharField(_("Mode"), max_length=12, choices=ModeStripe.choices, default=ModeStripe.TEST)
    cle_test = models.TextField(blank=True, editable=False)
    cle_production = models.TextField(blank=True, editable=False)
    webhook_test = models.TextField(blank=True, editable=False)
    webhook_production = models.TextField(blank=True, editable=False)
    pays_vendeur = models.CharField(_("Pays du vendeur (TVA)"), max_length=2, default="BE",
                                    help_text=_("Pays d'établissement de CarsCosts : taux de TVA et autoliquidation."))
    carte = models.BooleanField(_("Carte bancaire"), default=True)
    sepa = models.BooleanField(_("Prélèvement SEPA"), default=True)
    modifie_le = models.DateTimeField(auto_now=True)
    modifie_par = models.CharField(max_length=254, blank=True, editable=False)

    class Meta:
        verbose_name = _("Réglages Stripe")
        verbose_name_plural = _("Réglages Stripe")

    def __str__(self):
        return str(_("Réglages Stripe"))

    @classmethod
    def courant(cls):
        try:
            return cls.objects.order_by("pk").first()
        except Exception:      # table absente (migration pas encore appliquée)
            return None
