"""
Espace « particuliers » (application Flutter) : données d'un particulier, rangées dans le tenant
partagé settings.PARTICULIERS_SCHEMA (un seul schéma pour tous les particuliers).

Chaque enregistrement appartient à un utilisateur (proprietaire) : l'API filtre TOUJOURS par
propriétaire (voir particulier/api/views.py). Les fichiers (tickets, documents) ne sont jamais servis
par /media/ : ils passent par l'API, qui vérifie le propriétaire.
"""
import os
import uuid
from datetime import date
from decimal import Decimal

from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

from utilisateurs.models import Utilisateur

ZERO = Decimal("0.00")


def _chemin(instance, nom_fichier, dossier):
    ext = os.path.splitext(nom_fichier)[1].lower()[:10]
    proprietaire = getattr(instance, "proprietaire_id", None) or instance.vehicule.proprietaire_id
    return f"particuliers/{proprietaire}/{dossier}/{uuid.uuid4().hex}{ext}"


def chemin_photo(instance, nom):
    return _chemin(instance, nom, "photos")


def chemin_ticket(instance, nom):
    return _chemin(instance, nom, "tickets")


def chemin_facture(instance, nom):
    return _chemin(instance, nom, "factures")


def chemin_document(instance, nom):
    return _chemin(instance, nom, "documents")


class Energie(models.TextChoices):
    ESSENCE = "essence", _("Essence")
    DIESEL = "diesel", _("Diesel")
    HYBRIDE = "hybride", _("Hybride")
    HYBRIDE_RECHARGEABLE = "phev", _("Hybride rechargeable")
    ELECTRIQUE = "electrique", _("Électrique")
    GPL = "gpl", _("GPL")
    GNC = "gnc", _("GNC")


class Vehicule(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    proprietaire = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                     related_name="vehicules_particulier")
    marque = models.CharField(_("Marque"), max_length=60)
    modele = models.CharField(_("Modèle"), max_length=80)
    version = models.CharField(_("Version / finition"), max_length=120, blank=True)
    puissance_ch = models.PositiveSmallIntegerField(_("Puissance (ch)"), null=True, blank=True)
    immatriculation = models.CharField(_("Immatriculation"), max_length=20, blank=True)
    pays_immatriculation = models.CharField(_("Pays d'immatriculation"), max_length=2, default="BE")
    # Plaques nord-américaines (comme dBSolution) : État / province (US, CA, MX) et comté (US)
    region_plaque = models.CharField(_("État / province de la plaque"), max_length=3, blank=True)
    comte_plaque = models.CharField(_("Comté (plaque)"), max_length=60, blank=True)
    # Plaque personnalisée (tous les pays) : 1 à 8 caractères A-Z / 0-9, sans mise au format officiel
    plaque_personnalisee = models.BooleanField(_("Plaque personnalisée"), default=False)
    vin = models.CharField(_("VIN"), max_length=17, blank=True)
    energie = models.CharField(_("Énergie"), max_length=12, choices=Energie.choices, default=Energie.ESSENCE)
    # Distribution du moteur (reprise du référentiel à la création) et préconisation constructeur de la courroie
    distribution = models.CharField(_("Distribution"), max_length=12, blank=True, choices=[
        ("COURROIE", _("Courroie")), ("CHAINE", _("Chaîne")), ("ENGRENAGES", _("Engrenages")), ("AUCUNE", _("Aucune"))])
    courroie_km = models.PositiveIntegerField(_("Remplacement courroie (km)"), null=True, blank=True)
    courroie_ans = models.PositiveSmallIntegerField(_("Remplacement courroie (années)"), null=True, blank=True)
    # Usage du véhicule : règles de TVA et de déductibilité (utilitaire / location : TVA sur toute la part pro)
    type_vehicule = models.CharField(_("Type de véhicule"), max_length=12, default="personnel", choices=[
        ("personnel", _("Personnel")), ("utilitaire", _("Utilitaire")), ("societe", _("Société")),
        ("location", _("Location")), ("vtc", _("VTC / taxi"))])
    annee = models.PositiveSmallIntegerField(_("Année du modèle"), null=True, blank=True)
    date_mise_en_circulation = models.DateField(_("Première mise en circulation"), null=True, blank=True)
    date_achat = models.DateField(_("Date d'achat"), null=True, blank=True)
    prix_achat = models.DecimalField(_("Prix d'achat"), max_digits=12, decimal_places=2, null=True, blank=True,
                                     validators=[MinValueValidator(0)])
    kilometrage_achat = models.PositiveIntegerField(_("Kilométrage à l'achat"), null=True, blank=True)
    valeur_estimee = models.DecimalField(_("Valeur de revente estimée"), max_digits=12, decimal_places=2,
                                         null=True, blank=True, validators=[MinValueValidator(0)])
    couleur = models.CharField(_("Couleur"), max_length=40, blank=True)
    photo = models.ImageField(_("Photo"), upload_to=chemin_photo, null=True, blank=True)
    archive = models.BooleanField(_("Archivé (vendu)"), default=False)
    # Unités propres au véhicule (ex. voiture importée des États-Unis, compteur en miles) ;
    # vide : unités des réglages du compte. Les valeurs restent enregistrées en km et en litres.
    unite_distance = models.CharField(_("Distances"), max_length=2, blank=True, choices=[("km", "km"), ("mi", "mi")])
    unite_volume = models.CharField(_("Volumes de carburant"), max_length=6, blank=True,
                                    choices=[("L", "L"), ("gal_us", "gal US"), ("gal_uk", "gal UK")])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Véhicule (particulier)")
        verbose_name_plural = _("Véhicules (particuliers)")
        ordering = ["archive", "marque", "modele"]

    def __str__(self):
        return f"{self.marque} {self.modele} {self.immatriculation}".strip()

    @property
    def kilometrage_actuel(self):
        """Plus haut kilométrage connu (relevés, pleins, entretiens, achat)."""
        valeurs = [self.kilometrage_achat or 0]
        for qs in (self.releves.all(), self.pleins.all(), self.entretiens.all(), self.maintenances.all()):
            km = qs.aggregate(m=models.Max("kilometrage"))["m"]
            if km:
                valeurs.append(km)
        return max(valeurs)

    def estimation_revente(self, km_actuel=None, aujourdhui=None):
        """Valeur de revente estimée automatiquement (âge, énergie, kilométrage, coefficient de la marque) :
        dict de core/decote.estimer, None sans prix d'achat ni date."""
        from core.decote import estimer
        return estimer(self.prix_achat, self.marque, self.energie, self.date_mise_en_circulation, self.date_achat,
                       self.kilometrage_actuel if km_actuel is None else km_actuel, self.kilometrage_achat,
                       annee_modele=self.annee, aujourdhui=aujourdhui)

    @property
    def kilometrage_depart(self):
        """Kilométrage de départ des calculs au km : celui de l'achat, sinon le plus bas kilométrage saisi."""
        if self.kilometrage_achat is not None:
            return self.kilometrage_achat
        valeurs = [km for qs in (self.releves.all(), self.pleins.all(), self.entretiens.all(), self.maintenances.all())
                   for km in [qs.aggregate(m=models.Min("kilometrage"))["m"]] if km]
        return min(valeurs) if valeurs else None


class ReleveKilometrique(models.Model):
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name="releves")
    date = models.DateField(_("Date"), default=date.today)
    kilometrage = models.PositiveIntegerField(_("Kilométrage"))
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Relevé kilométrique")
        verbose_name_plural = _("Relevés kilométriques")
        ordering = ["-date", "-kilometrage"]


class Carburant(models.TextChoices):
    SP95 = "sp95", _("Essence SP95 (E5)")
    SP95_E10 = "sp95_e10", _("Essence SP95-E10")
    SP98 = "sp98", _("Essence SP98 (Super Plus)")
    SP102 = "sp102", _("Essence 102 (Ultimate 102)")
    DIESEL = "diesel", _("Diesel (B7)")
    DIESEL_PREMIUM = "diesel_premium", _("Diesel premium (Diesel+)")
    HVO = "hvo", _("HVO (diesel renouvelable, XTL)")
    E85 = "e85", _("Éthanol E85 (superéthanol)")
    GPL = "gpl", _("GPL (LPG)")
    GNC = "gnc", _("GNC (CNG)")
    ELECTRICITE = "electricite", _("Électricité")


# Unité de la quantité selon le carburant (consommation : unité / 100 km)
UNITES_CARBURANT = {Carburant.ELECTRICITE: "kWh", Carburant.GNC: "kg"}

# Carburant proposé par défaut selon l'énergie du véhicule
CARBURANT_PAR_ENERGIE = {
    "essence": Carburant.SP95, "hybride": Carburant.SP95, "phev": Carburant.SP95,
    "diesel": Carburant.DIESEL, "gpl": Carburant.GPL, "gnc": Carburant.GNC, "electrique": Carburant.ELECTRICITE,
}


def unite_carburant(carburant):
    return UNITES_CARBURANT.get(carburant, "L")


class NiveauCarburant(models.TextChoices):
    """Carburant restant dans le réservoir au moment du plein (recharge : batterie restante)."""
    TROIS_QUARTS = "3/4", _("¾")
    MOITIE = "1/2", _("½")
    QUART = "1/4", _("¼")
    RESERVE = "reserve", _("Réserve")
    FIN_RESERVE = "fin_reserve", _("Fin de réserve")
    MINIMUM = "minimum", _("Au minimum")


class LieuRecharge(models.TextChoices):
    DOMICILE = "domicile", _("Domicile")
    TRAVAIL = "travail", _("Travail")
    BORNE_PUBLIQUE = "borne", _("Borne publique (AC)")
    BORNE_RAPIDE = "rapide", _("Borne rapide (DC)")


class TypeCarte(models.TextChoices):
    CARBURANT = "carburant", _("Carburant")
    RECHARGE = "recharge", _("Recharge électrique")
    MIXTE = "mixte", _("Carburant et recharge")


class CarteCarburantParticulier(models.Model):
    """
    Carte carburant / recharge d'un particulier (TotalEnergies, Shell, Ionity, carte de la société…).
    Choisie lors d'un plein ou d'une recharge ; rapport des dépenses par carte et par mois.
    Par sécurité, seuls les 4 derniers chiffres sont enregistrés.
    """
    proprietaire = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                     related_name="cartes_carburant_particulier")
    nom = models.CharField(_("Nom de la carte"), max_length=80)
    fournisseur = models.CharField(_("Émetteur"), max_length=80, blank=True,
                                   help_text=_("TotalEnergies, Shell, Ionity, employeur…"))
    type_carte = models.CharField(_("Type"), max_length=10, choices=TypeCarte.choices, default=TypeCarte.CARBURANT)
    numero_fin = models.CharField(_("4 derniers chiffres"), max_length=4, blank=True)
    # Réseau (Visa, Mastercard, carte carburant…) : numéro complet contrôlé sur l'appareil, jamais envoyé
    reseau = models.CharField(_("Réseau"), max_length=20, blank=True)
    vehicule = models.ForeignKey(Vehicule, on_delete=models.SET_NULL, null=True, blank=True,
                                 related_name="cartes_carburant", verbose_name=_("Véhicule attribué"),
                                 help_text=_("Vide : carte utilisable pour tous vos véhicules."))
    date_expiration = models.DateField(_("Date d'expiration"), null=True, blank=True)
    plafond_mensuel = models.DecimalField(_("Plafond mensuel"), max_digits=10, decimal_places=2, null=True,
                                          blank=True, validators=[MinValueValidator(0)])
    payee_par_employeur = models.BooleanField(
        _("Payée par l'employeur"), default=False,
        help_text=_("Carte de la société : les dépenses ne sont pas à votre charge (exclues du coût au km)."))
    actif = models.BooleanField(_("Active"), default=True)
    remarques = models.TextField(_("Remarques"), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Carte carburant / recharge")
        verbose_name_plural = _("Cartes carburant / recharge")
        ordering = ["-actif", "nom"]

    def __str__(self):
        return f"{self.nom} •••• {self.numero_fin}" if self.numero_fin else self.nom

    def accepte(self, electrique):
        if self.type_carte == TypeCarte.MIXTE:
            return True
        return (self.type_carte == TypeCarte.RECHARGE) == bool(electrique)

    @property
    def est_expiree(self):
        return bool(self.date_expiration and self.date_expiration < date.today())


class Plein(models.Model):
    """Plein de carburant ou recharge électrique (carburant « electricite », API « recharges »)."""
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name="pleins")
    date = models.DateField(_("Date"), default=date.today)
    kilometrage = models.PositiveIntegerField(_("Kilométrage"))
    quantite = models.DecimalField(_("Quantité (litres, kWh ou kg)"), max_digits=8, decimal_places=2,
                                   validators=[MinValueValidator(0)])
    montant = models.DecimalField(_("Montant payé TVAC"), max_digits=10, decimal_places=2,
                                  validators=[MinValueValidator(0)])
    niveau_restant = models.CharField(_("Carburant restant"), max_length=12, choices=NiveauCarburant.choices,
                                      blank=True)
    # Recharge électrique
    lieu_recharge = models.CharField(_("Lieu de recharge"), max_length=10, choices=LieuRecharge.choices, blank=True)
    plein_complet = models.BooleanField(_("Plein complet"), default=True,
                                        help_text=_("Nécessaire pour calculer la consommation."))
    carburant = models.CharField(_("Carburant"), max_length=20, choices=Carburant.choices, blank=True)
    # Déduit du carburant (compatibilité) : recharge électrique
    electrique = models.BooleanField(_("Recharge électrique"), default=False, editable=False)
    station = models.CharField(_("Station"), max_length=120, blank=True)
    # Pays de la station et TVA (taux du pays, modifiable) : montant TVAC ventilé en HTVA + TVA
    pays = models.CharField(_("Pays de la station"), max_length=2, blank=True)
    taux_tva = models.DecimalField(_("Taux de TVA (%)"), max_digits=5, decimal_places=2, null=True, blank=True,
                                   validators=[MinValueValidator(0)])
    montant_htva = models.DecimalField(_("Montant HTVA"), max_digits=10, decimal_places=2, null=True, blank=True,
                                       editable=False)
    montant_tva = models.DecimalField(_("TVA"), max_digits=10, decimal_places=2, null=True, blank=True,
                                      editable=False)
    ticket = models.ImageField(_("Photo du ticket"), upload_to=chemin_ticket, null=True, blank=True)
    carte = models.ForeignKey(CarteCarburantParticulier, on_delete=models.SET_NULL, null=True, blank=True,
                              related_name="pleins", verbose_name=_("Carte carburant / recharge"))
    remarques = models.TextField(_("Remarques"), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Plein")
        verbose_name_plural = _("Pleins")
        ordering = ["-date", "-kilometrage"]

    def save(self, *args, **kwargs):
        if not self.carburant:
            self.carburant = CARBURANT_PAR_ENERGIE.get(self.vehicule.energie, Carburant.SP95)
        self.electrique = self.carburant == Carburant.ELECTRICITE
        from .tva import taux_tva, ventiler
        if not self.pays:
            self.pays = self.vehicule.pays_immatriculation or "BE"
        if self.taux_tva is None:
            self.taux_tva = taux_tva(self.pays)
        self.montant_htva, self.montant_tva = ventiler(self.montant, self.taux_tva)
        super().save(*args, **kwargs)

    @property
    def unite(self):
        return unite_carburant(self.carburant)

    @property
    def prix_unitaire(self):
        return (self.montant / self.quantite).quantize(Decimal("0.001")) if self.quantite else None


class TypeEntretien(models.TextChoices):
    REVISION = "revision", _("Révision / entretien périodique")
    VIDANGE = "vidange", _("Vidange")
    PNEUS = "pneus", _("Pneus")
    FREINS = "freins", _("Freins")
    DISTRIBUTION = "distribution", _("Distribution")
    BATTERIE = "batterie", _("Batterie")
    CLIMATISATION = "climatisation", _("Climatisation")
    CONTROLE_TECHNIQUE = "controle_technique", _("Contrôle technique")
    CARROSSERIE = "carrosserie", _("Carrosserie")
    REPARATION = "reparation", _("Réparation")
    AUTRE = "autre", _("Autre")


class Essieu(models.TextChoices):
    AVANT = "avant", _("Avant")
    ARRIERE = "arriere", _("Arrière")
    LES_DEUX = "les_deux", _("Avant et arrière")


class Entretien(models.Model):
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name="entretiens")
    date = models.DateField(_("Date"), default=date.today)
    kilometrage = models.PositiveIntegerField(_("Kilométrage"), null=True, blank=True)
    type = models.CharField(_("Type"), max_length=20, choices=TypeEntretien.choices, default=TypeEntretien.REVISION)
    description = models.CharField(_("Description"), max_length=255, blank=True)
    garage = models.CharField(_("Garage"), max_length=120, blank=True)
    # Prévision d'entretien (prevision.py) : gros entretien (remet aussi le petit à zéro) et essieu des freins
    gros_entretien = models.BooleanField(_("Gros entretien (grande révision)"), default=False,
                                         help_text=_("Filtres à air, habitacle et carburant, bougies… en plus de la vidange."))
    essieu = models.CharField(_("Essieu (freins)"), max_length=8, choices=Essieu.choices, blank=True,
                              help_text=_("Disques et plaquettes remplacés : avant, arrière ou les deux."))
    # Pièces et main-d'œuvre TVAC (facultatifs) : s'ils sont indiqués, le montant est leur total
    pieces = models.DecimalField(_("Pièces TVAC"), max_digits=10, decimal_places=2, null=True, blank=True,
                                 validators=[MinValueValidator(0)])
    main_oeuvre = models.DecimalField(_("Main-d'œuvre TVAC"), max_digits=10, decimal_places=2, null=True, blank=True,
                                      validators=[MinValueValidator(0)])
    montant = models.DecimalField(_("Montant TVAC"), max_digits=10, decimal_places=2, default=ZERO,
                                  validators=[MinValueValidator(0)])
    facture = models.FileField(_("Facture"), upload_to=chemin_facture, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Entretien")
        verbose_name_plural = _("Entretiens")
        ordering = ["-date"]

    def save(self, *args, **kwargs):
        if self.pieces is not None or self.main_oeuvre is not None:
            self.montant = Decimal(self.pieces or 0) + Decimal(self.main_oeuvre or 0)
        super().save(*args, **kwargs)


class TypeDocument(models.TextChoices):
    ASSURANCE = "assurance", _("Assurance")
    CONTROLE_TECHNIQUE = "controle_technique", _("Contrôle technique")
    CARTE_GRISE = "carte_grise", _("Certificat d'immatriculation (carte grise)")
    COC = "coc", _("Certificat de conformité (COC)")
    FACTURE_ACHAT = "facture_achat", _("Facture d'achat")
    AUTRE = "autre", _("Autre")


class Document(models.Model):
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name="documents")
    type = models.CharField(_("Type"), max_length=20, choices=TypeDocument.choices)
    titre = models.CharField(_("Titre"), max_length=120, blank=True)
    numero = models.CharField(_("Numéro (police, certificat…)"), max_length=60, blank=True)
    organisme = models.CharField(_("Organisme (assureur, centre…)"), max_length=120, blank=True)
    date_debut = models.DateField(_("Valable du"), null=True, blank=True)
    date_expiration = models.DateField(_("Valable jusqu'au"), null=True, blank=True)
    montant = models.DecimalField(_("Montant (prime, redevance…)"), max_digits=10, decimal_places=2,
                                  null=True, blank=True, validators=[MinValueValidator(0)])
    # Assurance : prime payée par mois ou par an (vide : montant payé une fois, à la date de début)
    mode_paiement = models.CharField(_("Mode de paiement"), max_length=8, blank=True,
                                     choices=[("mensuel", _("Mensuel")), ("annuel", _("Annuel"))])
    fichier = models.FileField(_("Fichier"), upload_to=chemin_document, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Document")
        verbose_name_plural = _("Documents")
        ordering = ["type", "-date_expiration"]

    @property
    def prime_annuelle(self):
        """Mensuel : montant × 12 ; annuel : le montant ; sinon None."""
        if self.montant is None or not self.mode_paiement:
            return None
        return (Decimal(self.montant) * 12).quantize(Decimal("0.01")) if self.mode_paiement == "mensuel" \
            else Decimal(self.montant)

    @property
    def prime_mensuelle(self):
        """Annuel : montant ÷ 12 ; mensuel : le montant ; sinon None."""
        if self.montant is None or not self.mode_paiement:
            return None
        return Decimal(self.montant) if self.mode_paiement == "mensuel" \
            else (Decimal(self.montant) / 12).quantize(Decimal("0.01"))


class Rappel(models.Model):
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name="rappels")
    libelle = models.CharField(_("Libellé"), max_length=120)
    type_entretien = models.CharField(_("Type d'entretien"), max_length=20, choices=TypeEntretien.choices, blank=True)
    echeance_date = models.DateField(_("Échéance (date)"), null=True, blank=True)
    echeance_km = models.PositiveIntegerField(_("Échéance (kilométrage)"), null=True, blank=True)
    intervalle_mois = models.PositiveSmallIntegerField(_("Répéter tous les (mois)"), null=True, blank=True)
    intervalle_km = models.PositiveIntegerField(_("Répéter tous les (km)"), null=True, blank=True)
    document = models.OneToOneField(Document, on_delete=models.CASCADE, null=True, blank=True, related_name="rappel")
    # Rappel automatique du plan d'entretien (voir rappels_auto.py) : « entretien », « controle_technique »
    code = models.CharField(max_length=20, blank=True, default="", editable=False)
    actif = models.BooleanField(_("Actif"), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Rappel")
        verbose_name_plural = _("Rappels")
        ordering = ["echeance_date", "echeance_km"]


class CategorieDepense(models.TextChoices):
    TAXE = "taxe", _("Taxe de circulation / vignette")
    ASSURANCE = "assurance", _("Assurance")
    PARKING = "parking", _("Parking / péage")
    LAVAGE = "lavage", _("Lavage")
    ACCESSOIRE = "accessoire", _("Accessoires / équipements")
    AMENDE = "amende", _("Amende")
    FINANCEMENT = "financement", _("Crédit / leasing")
    ADBLUE = "adblue", _("AdBlue")
    AUTRE = "autre", _("Autre")


class Depense(models.Model):
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name="depenses")
    date = models.DateField(_("Date"), default=date.today)
    categorie = models.CharField(_("Catégorie"), max_length=15, choices=CategorieDepense.choices)
    libelle = models.CharField(_("Libellé"), max_length=120, blank=True)
    montant = models.DecimalField(_("Montant TVAC"), max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Dépense")
        verbose_name_plural = _("Dépenses")
        ordering = ["-date"]



class CompteParticulier(Utilisateur):
    """Comptes de l'application (rôle « particulier ») pour l'admin Django – modèle proxy, sans table."""

    class Meta:
        proxy = True
        verbose_name = _("Compte particulier")
        verbose_name_plural = _("Comptes particuliers")


# ==================================================================
# ABONNEMENTS (formules de l'application) – voir particulier/abonnements.py
# ==================================================================
class Formule(models.TextChoices):
    GRATUIT = "gratuit", _("Gratuit")
    BRONZE = "bronze", _("Bronze")
    SILVER = "silver", _("Silver")
    GOLD = "gold", _("Gold")


class SourceAbonnement(models.TextChoices):
    AUCUNE = "", _("—")
    ADMIN = "admin", _("Administration")
    APPLE = "apple", _("App Store")
    GOOGLE = "google", _("Google Play")
    TEST = "test", _("Achat de test (développement)")


class PeriodeFacturation(models.TextChoices):
    AUCUNE = "", _("—")
    MENSUEL = "mensuel", _("Mensuel")
    ANNUEL = "annuel", _("Annuel")


class StatutPaiement(models.TextChoices):
    OK = "ok", _("Paiement à jour")
    GRACE = "grace", _("Paiement refusé – délai de grâce")
    ECHEC = "echec", _("Paiement refusé – accès limité")


class AbonnementParticulier(models.Model):
    """Formule d'un compte particulier. Sans ligne, ou échue (date_fin passée) : formule gratuite."""
    utilisateur = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                       related_name="abonnement_particulier")
    formule = models.CharField(_("Formule"), max_length=10, choices=Formule.choices, default=Formule.GRATUIT)
    date_fin = models.DateTimeField(_("Fin de validité"), null=True, blank=True,
                                    help_text=_("Vide : sans limite de durée (attribution par l'administration)."))
    source = models.CharField(_("Source"), max_length=10, choices=SourceAbonnement.choices, blank=True, default="")
    produit = models.CharField(_("Produit (store)"), max_length=120, blank=True)
    reference_store = models.CharField(_("Référence store"), max_length=255, null=True, blank=True, unique=True,
                                       help_text=_("originalTransactionId (Apple) ou purchaseToken (Google)."))
    environnement = models.CharField(_("Environnement"), max_length=20, blank=True,
                                     help_text=_("Production ou Sandbox (achats de test des stores)."))
    renouvellement_auto = models.BooleanField(_("Renouvellement automatique"), default=False)
    periode = models.CharField(_("Période de facturation"), max_length=10, choices=PeriodeFacturation.choices,
                               blank=True, default="")
    date_debut = models.DateTimeField(_("Début de l'abonnement"), null=True, blank=True,
                                      help_text=_("Premier achat (date de facturation initiale)."))
    date_derniere_facturation = models.DateTimeField(_("Dernière facturation"), null=True, blank=True)
    statut_paiement = models.CharField(_("Statut du paiement"), max_length=10, choices=StatutPaiement.choices,
                                       default=StatutPaiement.OK)
    date_fin_grace = models.DateTimeField(_("Fin du délai de grâce"), null=True, blank=True,
                                          help_text=_("Paiement refusé : la formule reste active jusqu'à cette date."))
    note = models.CharField(_("Note"), max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Abonnement")
        verbose_name_plural = _("Abonnements")

    def __str__(self):
        return f"{self.utilisateur_id} – {self.get_formule_display()}"


class NotificationAbonnement(models.Model):
    """Notification d'abonnement déjà envoyée (évite les doublons : un type par échéance)."""
    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                    related_name="notifications_abonnement")
    type = models.CharField(_("Type"), max_length=30)
    cle = models.CharField(_("Échéance"), max_length=40, blank=True)
    canaux = models.CharField(_("Canaux"), max_length=40, blank=True)
    envoyee_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Notification d'abonnement")
        verbose_name_plural = _("Notifications d'abonnement")
        constraints = [models.UniqueConstraint(fields=["utilisateur", "type", "cle"], name="notif_abonnement_unique")]

    def __str__(self):
        return f"{self.utilisateur_id} – {self.type} ({self.cle})"


class CategorieJournal(models.TextChoices):
    STORE = "store", _("Notification d'un store")
    ACHAT = "achat", _("Achat dans l'application")
    ADMIN = "admin", _("Administration")
    NOTIFICATION = "notification", _("Notification envoyée")
    EMAIL = "email", _("E-mail")
    PUSH = "push", _("Push")
    TACHE = "tache", _("Tâche planifiée")


class JournalAbonnement(models.Model):
    """Journal des actions liées aux abonnements (monitoring de l'application des particuliers)."""
    date = models.DateTimeField(auto_now_add=True, db_index=True)
    categorie = models.CharField(_("Catégorie"), max_length=15, choices=CategorieJournal.choices, db_index=True)
    type = models.CharField(_("Type"), max_length=60, blank=True)
    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name="journal_abonnement")
    destinataire = models.CharField(_("Destinataire"), max_length=255, blank=True)
    message = models.TextField(_("Message"), blank=True)
    succes = models.BooleanField(_("Réussi"), default=True)
    details = models.JSONField(_("Détails"), default=dict, blank=True)

    class Meta:
        verbose_name = _("Journal d'abonnement")
        verbose_name_plural = _("Journal des abonnements")
        ordering = ["-date"]

    def __str__(self):
        return f"{self.date:%d/%m/%Y %H:%M} – {self.categorie} {self.type}"


class AppareilNotification(models.Model):
    """Jeton Firebase Cloud Messaging d'un appareil (notifications push)."""
    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                    related_name="appareils_notification")
    jeton = models.CharField(_("Jeton FCM"), max_length=255, unique=True)
    plateforme = models.CharField(_("Plateforme"), max_length=10, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Appareil (notifications)")
        verbose_name_plural = _("Appareils (notifications)")

    def __str__(self):
        return f"{self.utilisateur_id} – {self.plateforme}"


class SessionAppareil(models.Model):
    """Connexion de l'application sur un appareil : jeton d'accès court + jeton de renouvellement tournant.

    Seules les empreintes SHA-256 des jetons sont enregistrées. La session est invalide si elle est révoquée,
    expirée, ou si le mot de passe du compte a changé depuis sa création (empreinte_mdp).
    """
    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                    related_name="sessions_appareil")
    appareil_id = models.CharField(_("Identifiant de l'appareil"), max_length=64, db_index=True)
    nom = models.CharField(_("Appareil"), max_length=100, blank=True)
    plateforme = models.CharField(_("Plateforme"), max_length=10, blank=True)
    empreinte_acces = models.CharField(max_length=64, unique=True)
    acces_expire = models.DateTimeField()
    empreinte_renouvellement = models.CharField(max_length=64, unique=True)
    renouvellement_precedent = models.CharField(max_length=64, blank=True, db_index=True)
    renouvellement_expire = models.DateTimeField()
    empreinte_mdp = models.CharField(max_length=64)
    ip = models.GenericIPAddressField(_("Adresse IP"), null=True, blank=True)
    cree_le = models.DateTimeField(_("Connecté le"), auto_now_add=True)
    derniere_activite = models.DateTimeField(_("Dernière activité"), auto_now_add=True)
    revoque_le = models.DateTimeField(_("Déconnecté le"), null=True, blank=True)
    motif_revocation = models.CharField(_("Motif"), max_length=30, blank=True)

    class Meta:
        verbose_name = _("Appareil connecté")
        verbose_name_plural = _("Appareils connectés")
        ordering = ["-derniere_activite"]

    def __str__(self):
        return f"{self.utilisateur_id} – {self.nom or self.plateforme}"


class UniteDistance(models.TextChoices):
    KM = "km", _("Kilomètres")
    MI = "mi", _("Miles")


class UniteVolume(models.TextChoices):
    L = "L", _("Litres")
    GAL_US = "gal_us", _("Gallons US")
    GAL_UK = "gal_uk", _("Gallons impériaux (UK)")


class SystemeMesure(models.TextChoices):
    """Pneus : indice de charge en kg ou en livres, dimensions métriques ou US (pouces), pression en bar ou psi."""
    METRIQUE = "metrique", _("Métrique (kg, mm, bar)")
    IMPERIAL = "imperial", _("Impérial (lb, pouces, psi)")


# Pays en miles (et gallons US) ; Royaume-Uni : miles, carburant en litres (consommation en mpg impériaux)
PAYS_MILES = {"US", "GB", "LR", "MM", "PR", "GU", "VI", "AS", "MP", "UM"}
PAYS_GALLONS_US = {"US", "LR", "PR", "GU", "VI", "AS", "MP", "UM"}


def unites_par_defaut(pays):
    """(distance, volume) d'après le pays de l'utilisateur."""
    pays = (pays or "").upper()
    return ("mi" if pays in PAYS_MILES else "km", "gal_us" if pays in PAYS_GALLONS_US else "L")


def systeme_par_defaut(pays):
    """Système de mesure des pneus d'après le pays (États-Unis… : livres et pouces)."""
    from voiture.voiture_pneus.imperial import imperial_par_defaut
    return SystemeMesure.IMPERIAL if imperial_par_defaut(pays) else SystemeMesure.METRIQUE


class PreferencesParticulier(models.Model):
    """Réglages de l'application d'un particulier (langue, pays par défaut, unités).
    Les données restent enregistrées en km et en litres : l'application convertit à l'affichage et à la saisie."""
    utilisateur = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                       related_name="preferences_particulier")
    langue = models.CharField(_("Langue"), max_length=5, choices=settings.LANGUAGES, default="fr")
    pays_defaut = models.CharField(_("Pays d'immatriculation par défaut"), max_length=2, default="BE")
    unite_distance = models.CharField(_("Distances"), max_length=2, choices=UniteDistance.choices, default="km")
    unite_volume = models.CharField(_("Volumes de carburant"), max_length=6, choices=UniteVolume.choices, default="L")
    systeme_mesure = models.CharField(_("Pneus : système de mesure"), max_length=8, choices=SystemeMesure.choices,
                                      default=SystemeMesure.METRIQUE)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Préférences")
        verbose_name_plural = _("Préférences")

    def __str__(self):
        return f"{self.utilisateur_id} – {self.langue}"


# ==================================================================
# TYPE D'ACHAT (formule Bronze minimum) : comptant, prêt, leasing, renting
# ==================================================================
class TypeAchat(models.TextChoices):
    COMPTANT = "comptant", _("Comptant")
    PRET = "pret", _("Prêt (crédit auto)")
    LEASING = "leasing", _("Leasing avec option d'achat (LOA)")
    RENTING = "renting", _("Renting / location longue durée (LLD)")


class Financement(models.Model):
    """Comment le véhicule est payé ; les mensualités entrent dans les coûts (voir calculs.financement)."""
    vehicule = models.OneToOneField(Vehicule, on_delete=models.CASCADE, related_name="financement")
    type_achat = models.CharField(_("Type d'achat"), max_length=10, choices=TypeAchat.choices,
                                  default=TypeAchat.COMPTANT)
    organisme = models.CharField(_("Organisme (banque, société de leasing)"), max_length=120, blank=True)
    date_debut = models.DateField(_("Début du contrat"), null=True, blank=True)
    duree_mois = models.PositiveSmallIntegerField(_("Durée (mois)"), null=True, blank=True)
    # Prêt
    apport = models.DecimalField(_("Apport"), max_digits=12, decimal_places=2, null=True, blank=True,
                                 validators=[MinValueValidator(0)])
    montant_emprunte = models.DecimalField(_("Montant emprunté"), max_digits=12, decimal_places=2, null=True,
                                           blank=True, validators=[MinValueValidator(0)])
    taux_annuel = models.DecimalField(_("Taux annuel (TAEG, %)"), max_digits=5, decimal_places=2, null=True,
                                      blank=True, validators=[MinValueValidator(0)])
    # Mensualité (prêt : calculée si vide) ; leasing / renting : loyer mensuel
    mensualite = models.DecimalField(_("Mensualité"), max_digits=10, decimal_places=2, null=True, blank=True,
                                     validators=[MinValueValidator(0)])
    # Leasing / renting
    premier_loyer = models.DecimalField(_("Premier loyer majoré / acompte"), max_digits=12, decimal_places=2,
                                        null=True, blank=True, validators=[MinValueValidator(0)])
    valeur_residuelle = models.DecimalField(_("Option d'achat (valeur résiduelle)"), max_digits=12,
                                            decimal_places=2, null=True, blank=True,
                                            validators=[MinValueValidator(0)])
    option_levee = models.BooleanField(_("Option d'achat levée"), default=False)
    km_annuels = models.PositiveIntegerField(_("Kilométrage autorisé par an"), null=True, blank=True)
    prix_km_supplementaire = models.DecimalField(_("Prix du km supplémentaire"), max_digits=6, decimal_places=3,
                                                 null=True, blank=True, validators=[MinValueValidator(0)])
    services_inclus = models.CharField(_("Services inclus (entretien, assurance, pneus…)"), max_length=255,
                                       blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Type d'achat")
        verbose_name_plural = _("Types d'achat")

    def __str__(self):
        return f"{self.vehicule} – {self.get_type_achat_display()}"


class StatutFiscal(models.TextChoices):
    PARTICULIER = "particulier", _("Particulier (usage privé)")
    INDEPENDANT = "independant", _("Indépendant / profession libérale")
    SOCIETE = "societe", _("Société (voiture de société)")


class ProfilFiscal(models.Model):
    """Données de déductibilité d'un véhicule (règles du pays d'immatriculation, voir deductibilite.py)."""
    vehicule = models.OneToOneField(Vehicule, on_delete=models.CASCADE, related_name="profil_fiscal")
    statut = models.CharField(_("Statut"), max_length=12, choices=StatutFiscal.choices,
                              default=StatutFiscal.INDEPENDANT)
    usage_pro = models.PositiveSmallIntegerField(_("Usage professionnel (%)"), default=100,
                                                 validators=[MaxValueValidator(100)])
    co2 = models.PositiveSmallIntegerField(_("Émissions CO2 (g/km, WLTP)"), null=True, blank=True)
    date_commande = models.DateField(_("Date de commande / signature du contrat"), null=True, blank=True)
    duree_amortissement = models.PositiveSmallIntegerField(_("Amortissement (années)"), default=5,
                                                           validators=[MinValueValidator(1), MaxValueValidator(10)])
    taux_tva_manuel = models.DecimalField(_("TVA déductible imposée (%)"), max_digits=5, decimal_places=2,
                                          null=True, blank=True,
                                          validators=[MinValueValidator(0), MaxValueValidator(100)])
    taux_impot_manuel = models.DecimalField(_("Frais déductibles imposés (%)"), max_digits=5, decimal_places=2,
                                            null=True, blank=True,
                                            validators=[MinValueValidator(0), MaxValueValidator(120)])
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Profil fiscal")
        verbose_name_plural = _("Profils fiscaux")


def types_maintenance():
    """Types de maintenance de dBSolution (mêmes codes et libellés, donc mêmes traductions)."""
    from maintenance.models import Maintenance
    return Maintenance.TypeMaintenance.choices


# Familles des types de maintenance (regroupement du choix dans l'application ; libellés traduits par l'app)
FAMILLES_MAINTENANCE = {
    "entretien": ["checkup", "entretien", "niveaux", "LUBRIFICATION", "RODAGE", "checkup_track",
                  "BOUGIES_ALLUMAGE", "BOUGIES_PRECHAUFFAGE"],
    "moteur": ["ADMISSION", "TURBO", "MONTAGE_TURBO", "REMPLACEMENT_MOTEUR", "COURROIE_DISTRI", "CHAINE_DISTRI",
               "ELECTRONIQUE_MOTEUR", "COURROIE_ACCESS", "REFROIDISSEMENT", "ALLUMAGE", "INJECTION", "CULASSE",
               "BAS_MOTEUR", "BANC_PUISSANCE", "PC_MOTEUR", "METROLOGIE_MOTEUR", "CASSE_MOTEUR", "USINAGE_MOTEUR"],
    "transmission": ["remplacement_boite", "BOITE", "BOITE_AUTO", "EMBRAYAGE", "CARDAN", "ARBRE_TRANSMISSION",
                     "BOITE_TRANSFERT", "remplacement_bte_auto", "CASSE_BOITE"],
    "freinage": ["freins", "ABS", "NETTOYAGE_FREINS", "TAMBOURS", "FREIN_MAIN", "FREIN_MAIN_HYDRAULIQUE",
                 "RENOVATION_MACHOIRES"],
    "roues": ["pneus", "GEOMETRIE", "GEOMETRIE_COURSE", "ROULEMENT", "CREVAISON", "silent_bloc",
              "SUSPENSION_ORIGINE", "SUSPENSION_SPORT", "PC_AIR_JACK"],
    "echappement": ["ECHAPPEMENT", "PC_ECHAPPEMENT"],          # + tous les codes ECH_… et ADBLUE_…
    "electricite": ["BATTERIE", "ALTERNATEUR", "DEMARREUR", "ECLAIRAGE", "FUSIBLES", "BOITIER_ELECTRONIQUE",
                    "AIDE_STATIONNEMENT", "PC_CABLAGE", "PC_BOITIER"],
    "confort": ["CLIMATISATION", "VENTILATION", "ESSUYAGE"],
    "securite": ["ESP", "SECURITE", "PC_ARCEAU", "PC_EXTINCTEUR", "PC_SIEGES"],
    "carrosserie": ["nettoyage_exterieur", "nettoyage_interieur", "CARROSSERIE_INTERNE", "POLISH", "DECONTAMINATION",
                    "CIRE", "CERAMIQUE", "VITRAGE", "ACCIDENT", "PC_DEMONTAGE"],
}
_FAMILLE_PAR_TYPE = {code: f for f, codes in FAMILLES_MAINTENANCE.items() for code in codes}


def famille_maintenance(code):
    if code.startswith(("ECH_", "ADBLUE_")):
        return "echappement"
    return _FAMILLE_PAR_TYPE.get(code, "autres")


class MaintenanceParticulier(models.Model):
    """
    Maintenance faite par un garage (même principe que les maintenances externes de dBSolution) :
    pièces et main-d'œuvre HTVA séparées, TVA du pays, montants calculés pour les statistiques.
    Formule Bronze minimum.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name="maintenances")
    type_maintenance = models.CharField(_("Type de maintenance"), max_length=50, choices=types_maintenance,
                                        default="entretien")
    date = models.DateField(_("Date de la facture"), default=date.today)
    garage = models.CharField(_("Garage"), max_length=120, blank=True)
    numero_facture = models.CharField(_("Numéro de facture du garage"), max_length=50, blank=True)
    kilometrage = models.PositiveIntegerField(_("Kilométrage"), null=True, blank=True)
    gros_entretien = models.BooleanField(_("Gros entretien (grande révision)"), default=False,
                                         help_text=_("Filtres à air, habitacle et carburant, bougies… en plus de la vidange."))
    essieu = models.CharField(_("Essieu (freins)"), max_length=8, choices=Essieu.choices, blank=True,
                              help_text=_("Disques et plaquettes remplacés : avant, arrière ou les deux."))
    pays = models.CharField(_("Pays de la TVA"), max_length=2, blank=True)
    taux_tva = models.DecimalField(_("Taux de TVA (%)"), max_digits=5, decimal_places=2, null=True, blank=True,
                                   validators=[MinValueValidator(0), MaxValueValidator(100)])
    pieces_htva = models.DecimalField(_("Pièces HTVA (€)"), max_digits=10, decimal_places=2, default=ZERO,
                                      validators=[MinValueValidator(0)])
    main_oeuvre_htva = models.DecimalField(_("Main-d'œuvre HTVA (€)"), max_digits=10, decimal_places=2,
                                           default=ZERO, validators=[MinValueValidator(0)])
    # Montants calculés (listes, statistiques, TVA)
    tva_pieces = models.DecimalField(_("TVA pièces (€)"), max_digits=10, decimal_places=2, default=ZERO, editable=False)
    tva_main_oeuvre = models.DecimalField(_("TVA main-d'œuvre (€)"), max_digits=10, decimal_places=2, default=ZERO,
                                          editable=False)
    total_pieces_tvac = models.DecimalField(_("Total pièces TVAC (€)"), max_digits=10, decimal_places=2,
                                            default=ZERO, editable=False)
    total_main_oeuvre_tvac = models.DecimalField(_("Total main-d'œuvre TVAC (€)"), max_digits=10, decimal_places=2,
                                                 default=ZERO, editable=False)
    total_htva = models.DecimalField(_("Total HTVA (€)"), max_digits=10, decimal_places=2, default=ZERO, editable=False)
    total_tva = models.DecimalField(_("Total TVA (€)"), max_digits=10, decimal_places=2, default=ZERO, editable=False)
    total_tvac = models.DecimalField(_("Total TVAC (€)"), max_digits=10, decimal_places=2, default=ZERO, editable=False)
    description = models.TextField(_("Description des travaux"), blank=True)
    facture = models.FileField(_("Facture"), upload_to=chemin_facture, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Maintenance (garage)")
        verbose_name_plural = _("Maintenances (garage)")
        ordering = ["-date", "-created_at"]

    def calculer(self):
        from decimal import ROUND_HALF_UP
        from .tva import taux_tva
        arrondi = lambda v: Decimal(v or 0).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)  # noqa: E731
        if not self.pays:
            self.pays = (self.vehicule.pays_immatriculation or "").upper()
        if self.taux_tva is None:
            self.taux_tva = taux_tva(self.pays) or ZERO
        taux = Decimal(self.taux_tva) / Decimal(100)
        self.pieces_htva = arrondi(self.pieces_htva)
        self.main_oeuvre_htva = arrondi(self.main_oeuvre_htva)
        self.tva_pieces = arrondi(self.pieces_htva * taux)
        self.tva_main_oeuvre = arrondi(self.main_oeuvre_htva * taux)
        self.total_pieces_tvac = arrondi(self.pieces_htva + self.tva_pieces)
        self.total_main_oeuvre_tvac = arrondi(self.main_oeuvre_htva + self.tva_main_oeuvre)
        self.total_htva = arrondi(self.pieces_htva + self.main_oeuvre_htva)
        self.total_tva = arrondi(self.tva_pieces + self.tva_main_oeuvre)
        self.total_tvac = arrondi(self.total_htva + self.total_tva)

    def save(self, *args, **kwargs):
        self.calculer()
        super().save(*args, **kwargs)


class TrainPneus(models.Model):
    """
    Train de pneus d'un essieu (avant ou arrière), comme TrainPneus de dBSolution :
    - première monte (ex. été) et seconde monte (ex. hiver) : une seule montée à la fois par essieu ;
      les km de chaque monte se cumulent d'une saison à l'autre (km_cumules + km depuis le dernier montage) ;
    - remplacement : l'ancien train est archivé (actif=False) avec ses km, le nouveau repart de zéro ;
    - numéro de train : 1 pour les premiers pneus, +1 à chaque remplacement, par essieu.
    """

    class Position(models.TextChoices):
        AVANT = "avant", _("Avant")
        ARRIERE = "arriere", _("Arrière")

    class Monte(models.TextChoices):
        PREMIERE = "premiere", _("Première monte")
        SECONDE = "seconde", _("Seconde monte")

    class TypePneus(models.TextChoices):
        ETE = "ete", _("Été")
        HIVER = "hiver", _("Hiver")
        QUATRE_SAISONS = "4saisons", _("4 saisons")
        PLUIE = "pluie", _("Pluie")
        SEMI_SLICK = "semi_slick", _("Semi-slick")
        SLICK = "slick", _("Slick")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name="trains_pneus")
    position = models.CharField(_("Essieu"), max_length=10, choices=Position.choices)
    monte = models.CharField(_("Monte"), max_length=10, choices=Monte.choices, default=Monte.PREMIERE)
    type_pneus = models.CharField(_("Type de pneus"), max_length=12, choices=TypePneus.choices, default=TypePneus.ETE)
    marque = models.CharField(_("Marque des pneus"), max_length=60, blank=True)
    modele = models.CharField(_("Modèle"), max_length=80, blank=True)
    largeur = models.CharField(_("Largeur"), max_length=5, blank=True)
    hauteur = models.CharField(_("Hauteur"), max_length=5, blank=True)
    jante = models.CharField(_("Jante (pouces)"), max_length=5, blank=True)
    indice_charge = models.CharField(_("Indice de charge"), max_length=5, blank=True)
    indice_vitesse = models.CharField(_("Indice de vitesse"), max_length=5, blank=True)
    prix = models.DecimalField(_("Prix TVAC"), max_digits=10, decimal_places=2, null=True, blank=True,
                               validators=[MinValueValidator(0)])
    # Date d'achat (coûts) : la date de montage change à chaque changement de monte
    date_achat = models.DateField(_("Date d'achat"), null=True, blank=True)
    numero = models.PositiveSmallIntegerField(_("N° de train"), default=1)
    actif = models.BooleanField(_("Actif"), default=True)          # faux une fois remplacé (historique)
    est_monte = models.BooleanField(_("Monté"), default=False)     # monté actuellement sur le véhicule
    date_montage = models.DateField(_("Date de montage"), default=date.today)
    km_montage = models.PositiveIntegerField(_("Kilométrage au montage"), default=0)
    km_cumules = models.PositiveIntegerField(_("Km cumulés lors des montages précédents"), default=0)
    date_remplacement = models.DateField(_("Date de remplacement"), null=True, blank=True)
    km_remplacement = models.PositiveIntegerField(_("Kilométrage au remplacement"), null=True, blank=True)
    train_remplace = models.ForeignKey("self", on_delete=models.SET_NULL, null=True, blank=True,
                                       related_name="remplace_par")
    remarques = models.TextField(_("Remarques"), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Train de pneus")
        verbose_name_plural = _("Trains de pneus")
        ordering = ["position", "-actif", "monte", "-numero"]

    @property
    def taille(self):
        if not (self.largeur and self.hauteur and self.jante):
            return ""
        indices = f" {self.indice_charge}{self.indice_vitesse}" if self.indice_charge or self.indice_vitesse else ""
        return f"{self.largeur}/{self.hauteur} R{self.jante}{indices}"

    def km_effectues(self, km_actuel=None):
        """Km parcourus avec ce train (cumul de tous ses montages)."""
        total = self.km_cumules or 0
        if self.est_monte and self.actif:
            km = self.vehicule.kilometrage_actuel if km_actuel is None else km_actuel
            total += max(0, km - (self.km_montage or 0))
        return total

    def demonter(self, km):
        if self.est_monte:
            self.km_cumules = (self.km_cumules or 0) + max(0, km - (self.km_montage or 0))
            self.est_monte = False

    def monter(self, km):
        if not self.est_monte:
            self.est_monte = True
            self.km_montage = km


class VenteParticulier(models.Model):
    """
    (Re)vente du véhicule, comme le module de vente de dBSolution : acheteur, prix (et TVA si usage
    professionnel), frais de vente, documents et clés remis, état, garantie, paiement ; bilan financier et
    certificat de cession en PDF. Vente finalisée : le véhicule est archivé (vendu), la valeur de revente
    devient le prix de vente. Formule Bronze minimum.
    """

    class Statut(models.TextChoices):
        BROUILLON = "brouillon", _("Brouillon")
        VENDUE = "vendue", _("Vendue")

    class RegimeTVA(models.TextChoices):
        PRIVE = "PRIVE", _("Vente entre particuliers (sans TVA)")
        NORMAL = "NORMAL", _("Régime normal (TVA sur le prix de vente)")
        MARGE = "MARGE", _("Régime de la marge (biens d'occasion)")
        INTRACOM = "INTRACOM", _("Livraison intracommunautaire exonérée (acheteur assujetti UE)")
        EXPORT = "EXPORT", _("Exportation hors Union européenne (exonérée)")
        EXONERE = "EXONERE", _("Exonéré (TVA non déduite à l'achat)")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    vehicule = models.OneToOneField(Vehicule, on_delete=models.CASCADE, related_name="vente")
    statut = models.CharField(_("Statut"), max_length=10, choices=Statut.choices, default=Statut.BROUILLON,
                              editable=False)
    date_vente = models.DateField(_("Date de la vente"), default=date.today)
    date_livraison = models.DateField(_("Date de livraison"), null=True, blank=True)
    kilometrage_vente = models.PositiveIntegerField(_("Kilométrage à la vente"), null=True, blank=True)
    # Vendeur (pour le certificat de cession)
    vendeur_nom = models.CharField(_("Nom du vendeur"), max_length=255, blank=True)
    vendeur_adresse = models.TextField(_("Adresse du vendeur"), blank=True)
    vendeur_tva = models.CharField(_("N° de TVA du vendeur"), max_length=30, blank=True)
    # Compte du vendeur pour un paiement par virement : IBAN ou compte hors IBAN (US, CA, MX, CN…)
    vendeur_compte = models.CharField(_("Compte bancaire du vendeur"), max_length=40, blank=True,
                                      help_text=_("IBAN, ou code pays devant un compte hors IBAN "
                                                  "(US 021000021 123456789)."))
    vendeur_bic = models.CharField(_("BIC du vendeur"), max_length=11, blank=True)
    # Acheteur
    acheteur_type = models.CharField(_("Type d'acheteur"), max_length=15, default="particulier",
                                     choices=[("particulier", _("Particulier")), ("professionnel", _("Professionnel"))])
    acheteur_nom = models.CharField(_("Nom de l'acheteur"), max_length=255, blank=True)
    acheteur_adresse = models.TextField(_("Adresse de l'acheteur"), blank=True)
    acheteur_pays = models.CharField(_("Pays de l'acheteur"), max_length=2, blank=True)
    acheteur_tva = models.CharField(_("N° de TVA de l'acheteur"), max_length=30, blank=True)
    acheteur_email = models.EmailField(_("Email de l'acheteur"), blank=True)
    acheteur_telephone = models.CharField(_("Téléphone de l'acheteur"), max_length=30, blank=True)
    # Prix et TVA
    regime_tva = models.CharField(_("Régime de TVA"), max_length=10, choices=RegimeTVA.choices, default=RegimeTVA.PRIVE)
    montant_saisi = models.DecimalField(_("Prix de vente"), max_digits=12, decimal_places=2, default=ZERO,
                                        validators=[MinValueValidator(0)])
    saisie_tvac = models.BooleanField(_("Prix encodé TVA comprise"), default=True)
    taux_tva = models.DecimalField(_("Taux de TVA (%)"), max_digits=5, decimal_places=2, null=True, blank=True)
    pourcentage_taxable = models.DecimalField(_("Pourcentage taxable (%)"), max_digits=5, decimal_places=2,
                                              default=Decimal("100.00"),
                                              validators=[MinValueValidator(0), MaxValueValidator(100)])
    frais_vente = models.DecimalField(_("Frais de vente TVAC"), max_digits=12, decimal_places=2, default=ZERO,
                                      validators=[MinValueValidator(0)])
    prix_htva = models.DecimalField(_("Prix HTVA"), max_digits=12, decimal_places=2, default=ZERO, editable=False)
    montant_tva = models.DecimalField(_("TVA"), max_digits=12, decimal_places=2, default=ZERO, editable=False)
    prix_tvac = models.DecimalField(_("Total à payer"), max_digits=12, decimal_places=2, default=ZERO, editable=False)
    # Paiement
    mode_paiement = models.CharField(_("Mode de paiement"), max_length=10, default="virement",
                                     choices=[("virement", _("Virement")), ("especes", _("Espèces")),
                                              ("autre", _("Autre"))])
    date_paiement = models.DateField(_("Date du paiement"), null=True, blank=True)
    # Documents, clés, état
    doc_certificat_immatriculation = models.BooleanField(_("Certificat d'immatriculation"), default=True)
    doc_coc = models.BooleanField(_("Certificat de conformité (COC)"), default=True)
    doc_carnet_entretien = models.BooleanField(_("Carnet d'entretien / historique"), default=True)
    doc_car_pass = models.BooleanField(_("Car-Pass (Belgique)"), default=False)
    doc_controle_technique = models.BooleanField(_("Certificat de contrôle technique"), default=False)
    doc_ct_occasion = models.BooleanField(_("Contrôle technique occasion (vente)"), default=False)
    nombre_cles = models.PositiveSmallIntegerField(_("Nombre de clés"), default=2)
    etat_vehicule = models.TextField(_("État du véhicule / défauts connus"), blank=True)
    garantie_mois = models.PositiveSmallIntegerField(_("Garantie (mois)"), default=0)
    remarques = models.TextField(_("Remarques"), blank=True)
    # Conditions générales de vente entre particuliers (texte type modifiable, voiture_vente/cgv.py)
    conditions_generales = models.TextField(_("Conditions générales de vente"), blank=True)
    # Avant la vente (pour l'annulation)
    valeur_estimee_avant = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Vente du véhicule")
        verbose_name_plural = _("Ventes de véhicules")

    def recalculer(self):
        from .vente import calculer_prix
        p = calculer_prix(self)
        self.prix_htva, self.montant_tva, self.prix_tvac = p["htva"], p["tva"], p["tvac"]
        return p

    def save(self, *args, **kwargs):
        self.recalculer()
        super().save(*args, **kwargs)


class NiveauReservoir(models.TextChoices):
    """Carburant (ou batterie) au départ et au retour d'une location."""
    PLEIN = "plein", _("Plein / 100 %")
    TROIS_QUARTS = "3/4", _("¾")
    MOITIE = "1/2", _("½")
    QUART = "1/4", _("¼")
    RESERVE = "reserve", _("Réserve")


class LocationParticulier(models.Model):
    """
    Location du véhicule à un autre particulier (sans plateforme) : contrat type prérempli avec le véhicule et
    les coordonnées du loueur, coordonnées du locataire, dates, prix, kilomètres inclus, caution, assurance,
    état du véhicule au départ et au retour, conditions générales ; contrat et état des lieux en PDF.
    Calculs (jours, montant, km supplémentaires, caution à rendre) : location.py. Formule Bronze minimum.
    """

    class Statut(models.TextChoices):
        BROUILLON = "brouillon", _("Brouillon")
        EN_COURS = "en_cours", _("En cours (véhicule remis)")
        TERMINEE = "terminee", _("Terminée (véhicule rendu)")
        ANNULEE = "annulee", _("Annulée")

    class Tarif(models.TextChoices):
        JOUR = "jour", _("Prix par jour")
        FORFAIT = "forfait", _("Forfait pour toute la location")

    class ModeCaution(models.TextChoices):
        VIREMENT = "virement", _("Virement")
        ESPECES = "especes", _("Espèces")
        AUCUNE = "aucune", _("Pas de caution")

    class RegleCarburant(models.TextChoices):
        MEME_NIVEAU = "meme_niveau", _("Rendu au même niveau")
        PLEIN_PLEIN = "plein_plein", _("Pris plein, rendu plein")
        INCLUS = "inclus", _("Carburant / recharge inclus dans le prix")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name="locations")
    numero = models.CharField(_("Numéro du contrat"), max_length=30, blank=True)
    statut = models.CharField(_("Statut"), max_length=10, choices=Statut.choices, default=Statut.BROUILLON,
                              editable=False)
    # Loueur (propriétaire) : prérempli depuis le compte ou le dernier contrat
    loueur_nom = models.CharField(_("Nom du loueur"), max_length=255, blank=True)
    loueur_adresse = models.TextField(_("Adresse du loueur"), blank=True)
    loueur_telephone = models.CharField(_("Téléphone du loueur"), max_length=30, blank=True)
    loueur_email = models.EmailField(_("Email du loueur"), blank=True)
    # Compte du loueur pour le paiement et la caution par virement : IBAN ou compte hors IBAN (US, CA, MX, CN…)
    loueur_compte = models.CharField(_("Compte bancaire du loueur"), max_length=40, blank=True,
                                     help_text=_("IBAN, ou code pays devant un compte hors IBAN "
                                                 "(US 021000021 123456789)."))
    loueur_bic = models.CharField(_("BIC du loueur"), max_length=11, blank=True)
    # Locataire (conducteur principal)
    locataire_nom = models.CharField(_("Nom et prénom du locataire"), max_length=255, blank=True)
    locataire_adresse = models.TextField(_("Adresse du locataire"), blank=True)
    locataire_date_naissance = models.DateField(_("Date de naissance du locataire"), null=True, blank=True)
    locataire_telephone = models.CharField(_("Téléphone du locataire"), max_length=30, blank=True)
    locataire_email = models.EmailField(_("Email du locataire"), blank=True)
    locataire_piece_identite = models.CharField(_("Pièce d'identité (type et numéro)"), max_length=80, blank=True)
    locataire_permis_numero = models.CharField(_("N° du permis de conduire"), max_length=40, blank=True)
    locataire_permis_date = models.DateField(_("Permis délivré le"), null=True, blank=True)
    locataire_permis_pays = models.CharField(_("Pays du permis"), max_length=2, blank=True)
    conducteurs_additionnels = models.TextField(_("Conducteurs additionnels (nom, n° de permis)"), blank=True)
    # Période et lieux
    date_debut = models.DateTimeField(_("Début de la location"), null=True, blank=True)
    date_fin = models.DateTimeField(_("Fin de la location"), null=True, blank=True)
    lieu_depart = models.CharField(_("Lieu de remise du véhicule"), max_length=255, blank=True)
    lieu_retour = models.CharField(_("Lieu de restitution"), max_length=255, blank=True)
    # Prix et kilomètres
    tarif = models.CharField(_("Tarif"), max_length=8, choices=Tarif.choices, default=Tarif.JOUR)
    prix = models.DecimalField(_("Prix de la location"), max_digits=10, decimal_places=2, default=ZERO,
                               validators=[MinValueValidator(0)])
    km_inclus = models.PositiveIntegerField(_("Kilomètres inclus"), default=0,
                                            help_text=_("Pour toute la location ; 0 : kilométrage illimité."))
    prix_km_supplementaire = models.DecimalField(_("Prix du km supplémentaire"), max_digits=6, decimal_places=3,
                                                 default=ZERO, validators=[MinValueValidator(0)])
    regle_carburant = models.CharField(_("Carburant / recharge"), max_length=12, choices=RegleCarburant.choices,
                                       default=RegleCarburant.MEME_NIVEAU)
    mode_paiement = models.CharField(_("Paiement de la location"), max_length=10, default="virement",
                                     choices=[("virement", _("Virement")), ("especes", _("Espèces")),
                                              ("autre", _("Autre"))])
    # Caution
    caution = models.DecimalField(_("Caution"), max_digits=10, decimal_places=2, default=ZERO,
                                  validators=[MinValueValidator(0)])
    caution_mode = models.CharField(_("Caution versée par"), max_length=10, choices=ModeCaution.choices,
                                    default=ModeCaution.VIREMENT)
    # Assurance
    assurance_assureur = models.CharField(_("Assureur du véhicule"), max_length=120, blank=True)
    assurance_police = models.CharField(_("N° de police"), max_length=60, blank=True)
    franchise = models.DecimalField(_("Franchise en cas de sinistre"), max_digits=10, decimal_places=2,
                                    null=True, blank=True, validators=[MinValueValidator(0)])
    assurance_location_autorisee = models.BooleanField(
        _("Mon assurance couvre la location à un tiers"), default=False,
        help_text=_("À vérifier avec l'assureur : beaucoup de contrats excluent la location entre particuliers."))
    # Départ (état des lieux)
    km_depart = models.PositiveIntegerField(_("Kilométrage au départ"), null=True, blank=True)
    niveau_depart = models.CharField(_("Carburant / batterie au départ"), max_length=8, choices=NiveauReservoir.choices,
                                     default=NiveauReservoir.PLEIN)
    etat_depart = models.TextField(_("État du véhicule au départ"), blank=True)
    dommages_depart = models.TextField(_("Dommages existants au départ (rayures, chocs…)"), blank=True)
    nombre_cles = models.PositiveSmallIntegerField(_("Nombre de clés remises"), default=1)
    doc_immatriculation = models.BooleanField(_("Certificat d'immatriculation remis"), default=True)
    doc_assurance = models.BooleanField(_("Certificat d'assurance (carte verte) remis"), default=True)
    doc_constat = models.BooleanField(_("Constat amiable remis"), default=True)
    # Retour (état des lieux)
    date_retour_effective = models.DateTimeField(_("Retour effectif"), null=True, blank=True)
    km_retour = models.PositiveIntegerField(_("Kilométrage au retour"), null=True, blank=True)
    niveau_retour = models.CharField(_("Carburant / batterie au retour"), max_length=8, choices=NiveauReservoir.choices,
                                     blank=True)
    etat_retour = models.TextField(_("État du véhicule au retour"), blank=True)
    dommages_retour = models.TextField(_("Nouveaux dommages au retour"), blank=True)
    frais_supplementaires = models.DecimalField(_("Frais supplémentaires (carburant, nettoyage, retard…)"),
                                                max_digits=10, decimal_places=2, default=ZERO,
                                                validators=[MinValueValidator(0)])
    retenue_caution = models.DecimalField(_("Retenue sur la caution"), max_digits=10, decimal_places=2, default=ZERO,
                                          validators=[MinValueValidator(0)])
    # Suivi de la caution : reçue (virement ou espèces), puis rendue au locataire, en tout ou en partie
    caution_recue_le = models.DateField(_("Caution reçue le"), null=True, blank=True)
    caution_rendue_le = models.DateField(_("Caution rendue le"), null=True, blank=True,
                                         help_text=_("Date de la restitution (ou de l'encaissement total)."))
    caution_mode_restitution = models.CharField(_("Caution rendue par"), max_length=10, default="virement",
                                                choices=[("virement", _("Virement")), ("especes", _("Espèces"))])
    retenue_motif = models.TextField(_("Motif de la retenue"), blank=True)
    # Conditions générales (texte type, modifiable) et remarques
    conditions_generales = models.TextField(_("Conditions générales de location"), blank=True)
    remarques = models.TextField(_("Remarques"), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Location entre particuliers")
        verbose_name_plural = _("Locations entre particuliers")
        ordering = ["-date_debut", "-created_at"]

    def __str__(self):
        return f"{self.numero or self.pk} – {self.vehicule} – {self.locataire_nom}"


def chemin_dommage(instance, nom):
    return _chemin(instance, nom, "dommages")


class DommageLocationParticulier(models.Model):
    """Dommage constaté au retour d'une location : montant des réparations (devis ou facture), photo."""

    class Categorie(models.TextChoices):
        CARROSSERIE = "carrosserie", _("Carrosserie")
        MECANIQUE = "mecanique", _("Mécanique / moteur / boîte")
        PNEUS_JANTES = "pneus_jantes", _("Pneus et jantes")
        INTERIEUR = "interieur", _("Intérieur")
        VITRAGE = "vitrage", _("Vitrage / éclairage")
        IMMOBILISATION = "immobilisation", _("Immobilisation du véhicule")
        AUTRE = "autre", _("Autre")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    location = models.ForeignKey(LocationParticulier, on_delete=models.CASCADE, related_name="dommages")
    date_constat = models.DateField(_("Constaté le"), default=date.today)
    categorie = models.CharField(_("Catégorie"), max_length=15, choices=Categorie.choices, default=Categorie.CARROSSERIE)
    description = models.CharField(_("Description"), max_length=255)
    montant_pieces = models.DecimalField(_("Pièces"), max_digits=10, decimal_places=2, default=ZERO,
                                         validators=[MinValueValidator(0)])
    montant_main_oeuvre = models.DecimalField(_("Main-d'œuvre"), max_digits=10, decimal_places=2, default=ZERO,
                                              validators=[MinValueValidator(0)])
    reference_devis = models.CharField(_("Devis / facture de réparation"), max_length=100, blank=True)
    photo = models.ImageField(_("Photo"), upload_to=chemin_dommage, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Dommage de location")
        verbose_name_plural = _("Dommages de location")
        ordering = ["date_constat", "created_at"]

    def __str__(self):
        return f"{self.get_categorie_display()} – {self.description}"

    @property
    def vehicule(self):
        return self.location.vehicule

    @property
    def vehicule_id(self):
        return self.location.vehicule_id

    @property
    def total(self):
        return (Decimal(self.montant_pieces or 0) + Decimal(self.montant_main_oeuvre or 0)).quantize(Decimal("0.01"))



class PlateformeVTC(models.TextChoices):
    UBER = "uber", "Uber"
    BOLT = "bolt", "Bolt"
    HEETCH = "heetch", "Heetch"
    FREENOW = "freenow", "FREENOW"
    CABIFY = "cabify", "Cabify"
    DIRECT = "direct", _("Clients directs")
    AUTRE = "autre", _("Autre plateforme")


class RevenuVTC(models.Model):
    """
    Revenus d'un chauffeur VTC sur une période (jour, semaine…) et une plateforme : montant payé par les clients
    (brut), commission de la plateforme, pourboires, primes et montant net versé ; heures en ligne, courses et km
    en course. Saisi à la main ou importé depuis un relevé CSV de la plateforme (vtc.py).
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name="revenus_vtc")
    plateforme = models.CharField(_("Plateforme"), max_length=10, choices=PlateformeVTC.choices,
                                  default=PlateformeVTC.UBER)
    date_debut = models.DateField(_("Du"))
    date_fin = models.DateField(_("Au"), null=True, blank=True, help_text=_("Vide : une seule journée."))
    courses = models.PositiveIntegerField(_("Nombre de courses"), null=True, blank=True)
    brut = models.DecimalField(_("Montant des courses (brut)"), max_digits=10, decimal_places=2, default=ZERO,
                               help_text=_("Prix payé par les clients, avant la commission."))
    commission = models.DecimalField(_("Commission de la plateforme"), max_digits=10, decimal_places=2, default=ZERO,
                                     validators=[MinValueValidator(0)])
    pourboires = models.DecimalField(_("Pourboires"), max_digits=10, decimal_places=2, default=ZERO,
                                     validators=[MinValueValidator(0)])
    bonus = models.DecimalField(_("Primes et promotions"), max_digits=10, decimal_places=2, default=ZERO)
    net = models.DecimalField(_("Montant net versé"), max_digits=10, decimal_places=2, null=True, blank=True,
                              help_text=_("Vide : brut − commission + pourboires + primes."))
    heures_en_ligne = models.DecimalField(_("Heures en ligne"), max_digits=6, decimal_places=2, null=True, blank=True,
                                          validators=[MinValueValidator(0)])
    km_en_course = models.PositiveIntegerField(_("Kilomètres en course"), null=True, blank=True)
    source = models.CharField(_("Source"), max_length=8, default="manuel",
                              choices=[("manuel", _("Saisie")), ("import", _("Import"))])
    reference = models.CharField(_("Référence d'import"), max_length=80, blank=True, db_index=True)
    remarques = models.TextField(_("Remarques"), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Revenu VTC")
        verbose_name_plural = _("Revenus VTC")
        ordering = ["-date_debut", "plateforme"]

    def __str__(self):
        return f"{self.get_plateforme_display()} {self.date_debut} – {self.vehicule}"

    @property
    def net_calcule(self):
        return (Decimal(self.brut or 0) - Decimal(self.commission or 0) + Decimal(self.pourboires or 0)
                + Decimal(self.bonus or 0)).quantize(Decimal("0.01"))

    @property
    def net_effectif(self):
        return Decimal(self.net) if self.net is not None else self.net_calcule


class TarifFormule(models.Model):
    """
    Prix affichés des formules de l'application (modifiables dans « Particuliers – administration › Tarifs »).
    Le montant réellement facturé est celui configuré dans App Store Connect et la Google Play Console :
    garder les deux identiques. Sans ligne : prix par défaut (abonnements.TARIFS_DEFAUT).
    """
    formule = models.CharField(_("Formule"), max_length=10, choices=Formule.choices, unique=True)
    prix_mensuel = models.DecimalField(_("Prix par mois (TVAC)"), max_digits=8, decimal_places=2)
    prix_annuel = models.DecimalField(_("Prix par an (TVAC)"), max_digits=8, decimal_places=2)
    devise = models.CharField(_("Devise"), max_length=3, default="EUR")
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Tarif de formule")
        verbose_name_plural = _("Tarifs des formules")
        ordering = ("prix_mensuel",)

    def __str__(self):
        return f"{self.get_formule_display()} : {self.prix_mensuel} / {self.prix_annuel} {self.devise}"



# ==================================================================
# Facturation des abonnements par les stores (App Store / Google Play)
# ==================================================================
class TypeTransaction(models.TextChoices):
    ACHAT = "achat", _("Premier achat")
    RENOUVELLEMENT = "renouvellement", _("Renouvellement")
    ESSAI = "essai", _("Essai gratuit")
    CHANGEMENT = "changement", _("Changement de formule")


class StatutTransaction(models.TextChoices):
    ATTENDU = "attendu", _("Encaissé par le store – versement attendu")
    VERSE = "verse", _("Versé par le store")
    REMBOURSE = "rembourse", _("Remboursé au client")


class VersementStore(models.Model):
    """Versement (payout) reçu d'Apple ou de Google pour une période : rapproché des transactions de la période."""
    plateforme = models.CharField(_("Plateforme"), max_length=10, choices=SourceAbonnement.choices)
    date_versement = models.DateField(_("Date du versement"))
    periode_debut = models.DateField(_("Période du"))
    periode_fin = models.DateField(_("Période au"))
    montant = models.DecimalField(_("Montant reçu"), max_digits=12, decimal_places=2)
    devise = models.CharField(_("Devise"), max_length=3, default="EUR")
    reference = models.CharField(_("Référence (rapport financier, virement)"), max_length=120, blank=True)
    note = models.CharField(_("Note"), max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Versement d'un store")
        verbose_name_plural = _("Versements des stores")
        ordering = ["-date_versement"]

    def __str__(self):
        return f"{self.get_plateforme_display()} {self.date_versement:%d/%m/%Y} – {self.montant} {self.devise}"


class TransactionStore(models.Model):
    """
    Facturation d'un abonnement par un store (achat, renouvellement, essai) : prix payé par le client, TVA
    collectée et reversée par le store, commission retenue par le store, montant net attendu, puis versé.
    """
    plateforme = models.CharField(_("Plateforme"), max_length=10, choices=SourceAbonnement.choices, db_index=True)
    reference_transaction = models.CharField(_("Référence de la transaction"), max_length=255,
                                             help_text=_("transactionId (Apple) ou orderId (Google)."))
    reference_abonnement = models.CharField(_("Référence de l'abonnement"), max_length=255, blank=True,
                                            help_text=_("originalTransactionId (Apple) ou purchaseToken (Google)."))
    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name="transactions_store")
    type = models.CharField(_("Type"), max_length=15, choices=TypeTransaction.choices, default=TypeTransaction.ACHAT)
    formule = models.CharField(_("Formule"), max_length=10, choices=Formule.choices)
    periode = models.CharField(_("Période"), max_length=10, choices=PeriodeFacturation.choices, blank=True)
    produit = models.CharField(_("Produit (store)"), max_length=120, blank=True)
    date = models.DateTimeField(_("Date de facturation"), db_index=True)
    pays = models.CharField(_("Pays du client"), max_length=2, blank=True)
    devise = models.CharField(_("Devise"), max_length=3, default="EUR")
    montant_ttc = models.DecimalField(_("Prix payé par le client (TVAC)"), max_digits=10, decimal_places=2)
    taux_tva = models.DecimalField(_("Taux de TVA (%)"), max_digits=5, decimal_places=2, null=True, blank=True)
    montant_tva = models.DecimalField(_("TVA collectée et reversée par le store"), max_digits=10, decimal_places=2,
                                      default=0)
    montant_ht = models.DecimalField(_("Prix hors TVA"), max_digits=10, decimal_places=2, default=0)
    taux_commission = models.DecimalField(_("Commission du store (%)"), max_digits=5, decimal_places=2, default=0)
    commission = models.DecimalField(_("Commission retenue par le store"), max_digits=10, decimal_places=2, default=0)
    net = models.DecimalField(_("Montant net revenant à CarsCosts"), max_digits=10, decimal_places=2, default=0)
    montant_estime = models.BooleanField(_("Montant estimé"), default=False,
                                         help_text=_("Prix non transmis par le store : tarif de la formule appliqué."))
    statut = models.CharField(_("Statut"), max_length=10, choices=StatutTransaction.choices,
                              default=StatutTransaction.ATTENDU, db_index=True)
    versement = models.ForeignKey(VersementStore, on_delete=models.SET_NULL, null=True, blank=True,
                                  related_name="transactions")
    date_remboursement = models.DateTimeField(_("Date du remboursement"), null=True, blank=True)
    environnement = models.CharField(_("Environnement"), max_length=20, blank=True)
    details = models.JSONField(_("Détails"), default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Transaction d'un store")
        verbose_name_plural = _("Transactions des stores")
        ordering = ["-date"]
        constraints = [models.UniqueConstraint(fields=["plateforme", "reference_transaction"],
                                               name="transaction_store_unique")]

    def __str__(self):
        return f"{self.get_plateforme_display()} {self.reference_transaction} – {self.montant_ttc} {self.devise}"


class ReglagesStores(models.Model):
    """Taux de commission des stores (une seule ligne, modifiable dans « Facturation › Réglages »)."""
    apple_petite_entreprise = models.BooleanField(
        _("Inscrit au App Store Small Business Program"), default=True,
        help_text=_("Moins d'un million de dollars de produits par an : 15 % sur toutes les ventes."))
    apple_taux_standard = models.DecimalField(_("Apple – taux standard (1re année d'abonnement)"), max_digits=5,
                                              decimal_places=2, default=30)
    apple_taux_ue = models.DecimalField(_("Apple – taux standard dans l'Union européenne"), max_digits=5,
                                        decimal_places=2, default=26)
    apple_date_ue = models.DateField(_("Apple – taux de l'Union européenne à partir du"), null=True, blank=True)
    apple_taux_reduit = models.DecimalField(_("Apple – taux réduit (Small Business Program, abonnement après un an)"),
                                            max_digits=5, decimal_places=2, default=15)
    google_taux = models.DecimalField(_("Google Play – abonnements (frais de service et de facturation)"),
                                      max_digits=5, decimal_places=2, default=15)
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Réglages des stores")
        verbose_name_plural = _("Réglages des stores")

    def __str__(self):
        return str(_("Réglages des stores"))

    @classmethod
    def actuels(cls):
        obj = cls.objects.first()
        if obj is None:
            from datetime import date as _date
            obj = cls(apple_date_ue=_date(2026, 10, 1))
        return obj
