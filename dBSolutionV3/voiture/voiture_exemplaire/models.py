import uuid
from decimal import Decimal
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.utils.translation import gettext_lazy as _
from client_particulier.models import ClientParticulier
from django.conf import settings
from maintenance.choices import CoteConduite
from societe.models import Societe
from voiture.voiture_exemplaire.utils_vin import VinDecoderService
from core.pays import taux_tva_defaut
from .plaques_usa import ETATS_CHOICES
from .couleurs import CHOIX_TEINTES, TEINTES


class TypeUtilisation(models.TextChoices):
    SOCIETE = "societe", _("Société")
    CLIENT = "client", _("Client")
    PRIVE = "prive", _("Privé")
    LOCATION = "location", _("Location")
    INTERNE = "interne", _("Interne")
    UTILITAIRE = "utilitaire", _("Véhicule utilitaire (société)")
    VTC = "vtc", _("VTC / taxi")
    # Véhicule acheté pour être revendu : bascule dans le module occasion (voiture_occasion)
    REVENTE = "revente", _("Revente (véhicule d'occasion)")

class NomPays(models.TextChoices):
    # Les valeurs doivent correspondre exactement à celles testées dans
    # maintenance/templates/maintenance/partials/plaque.html
    # --- Benelux ---
    BE = "Belgique", _("Belgique")
    LU = "Luxembourg", _("Luxembourg")
    NL = "Pays-Bas", _("Pays-Bas")
    # --- Europe de l'Ouest ---
    DE = "Allemagne", _("Allemagne")
    FR = "France", _("France")
    AT = "Autriche", _("Autriche")
    IE = "Irlande", _("Irlande")
    # --- Europe du Sud ---
    IT = "Italie", _("Italie")
    ES = "Espagne", _("Espagne")
    PT = "Portugal", _("Portugal")
    GR = "Grèce", _("Grèce")
    CY = "Chypre", _("Chypre")
    MT = "Malte", _("Malte")
    # --- Europe du Nord ---
    DK = "Danemark", _("Danemark")
    SE = "Suède", _("Suède")
    FI = "Finlande", _("Finlande")
    EE = "Estonie", _("Estonie")
    LV = "Lettonie", _("Lettonie")
    LT = "Lituanie", _("Lituanie")
    # --- Europe centrale et de l'Est ---
    PL = "Pologne", _("Pologne")
    CZ = "Tchéquie", _("Tchéquie")
    SK = "Slovaquie", _("Slovaquie")
    HU = "Hongrie", _("Hongrie")
    SI = "Slovénie", _("Slovénie")
    HR = "Croatie", _("Croatie")
    RO = "Roumanie", _("Roumanie")
    BG = "Bulgarie", _("Bulgarie")
    # --- Hors UE ---
    GB = "Royaume-Uni", _("Royaume-Uni")
    NO = "Norvège", _("Norvège")
    CH = "Suisse", _("Suisse")
    MC = "Monaco", _("Monaco")
    # --- Amérique du Nord ---
    US = "États-Unis", _("États-Unis")
    CA = "Canada", _("Canada")
    MX = "Mexique", _("Mexique")


class KilometresRodage(models.IntegerChoices):
    FAIT_EN_USINE = 1, _("Fait en usine")
    PAS_DE_RODAGE = 0, _("Pas de rodage")
    KM_1000 = 1000, _("1000 km")
    KM_2000 = 2000, _("2000 km")
    KM_3000 = 3000, _("3000 km")
    KM_4000 = 4000, _("4000 km")
    KM_5000 = 5000, _("5000 km")

class KilometresEntretien(models.IntegerChoices):
    # Voitures électriques (et véhicules à entretien variable) : entretien quand le témoin s'allume
    TEMOIN = 0, _("Au déclenchement du témoin (électrique)")
    KM_5000 = 5000, _("5000 km")
    KM_6000 = 6000, _("6000 km")
    KM_7000 = 7000, _("7000 km")
    KM_7500 = 7500, _("7500 km")
    KM_8000 = 8000, _("8000 km")
    KM_9000 = 9000, _("9000 km")
    KM_10000 = 10000, _("10000 km")
    KM_12000 = 12000, _("12000 km")
    KM_12500 = 12500, _("12500 km")
    KM_15000 = 15000, _("15000 km")
    KM_20000 = 20000, _("20000 km")
    KM_25000 = 25000, _("25000 km")
    KM_30000 = 30000, _("30000 km")


def intervalle_entretien_valide(km):
    """Intervalle d'entretien d'un moteur ramené au choix kilométrique le plus proche (None si inconnu)."""
    if not km:
        return None
    return min((v for v in KilometresEntretien.values if v), key=lambda v: abs(v - km))


def moteur_electrique(moteur):
    return getattr(moteur, "type_moteur", "") == "ELEC" or getattr(moteur, "carburant", "") == "ELEC"


def intervalle_moteur(moteur):
    """Intervalle proposé pour un véhicule d'après son moteur : au témoin (0) pour un moteur électrique,
    sinon l'intervalle du moteur ramené au choix le plus proche (None si inconnu)."""
    if moteur_electrique(moteur):
        return KilometresEntretien.TEMOIN
    return intervalle_entretien_valide(getattr(moteur, "intervalle_km_entretien", None))


class VoitureExemplaire(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)


    voiture_marque = models.ForeignKey(
        "voiture_marque.VoitureMarque",
        on_delete=models.PROTECT,
        related_name="voitures"
    )

    voiture_modele = models.ForeignKey(
        "voiture_modele.VoitureModele",
        on_delete=models.PROTECT,
        related_name="voitures"
    )

    voiture_embrayage = models.ForeignKey(
        "voiture_embrayage.VoitureEmbrayage",
        on_delete=models.PROTECT,
        related_name="voitures",
        null=True,
        blank=True
    )

    voiture_boite = models.OneToOneField(
        "voiture_boite.VoitureBoite",
        on_delete=models.PROTECT,
        related_name="voitures",
        null=True,
        blank=True
    )

    voiture_moteur = models.OneToOneField(
        "voiture_moteur.MoteurVoiture",
        on_delete=models.PROTECT,
        related_name="voitures",
        null=True,
        blank=True
    )

    societe = models.ForeignKey(Societe, on_delete=models.CASCADE)

    # 🚗 Identification
    immatriculation = models.CharField(
        max_length=12,
        unique=True,
    )

    pays = models.CharField(
        max_length=20,
        choices=NomPays.choices,
        null=True,
        blank=True
    )

    # Plaques américaines : État puis comté (mise en forme de la plaque)
    etat_us = models.CharField(
        _("État (USA)"), max_length=2, blank=True, default="", choices=ETATS_CHOICES,
    )
    comte_us = models.CharField(
        _("Comté (USA)"), max_length=60, blank=True, default="",
    )
    # Plaques canadiennes (province / territoire) et mexicaines (État) : code de la subdivision
    region_plaque = models.CharField(
        _("Province / État / département (plaque)"), max_length=3, blank=True, default="",
        help_text=_("Canada : province ou territoire ; Mexique : État (imprimé en haut de la plaque) ; "
                    "France : département sur la bande bleue de droite."),
    )

    vin_validator = RegexValidator(
        regex=r'^[A-HJ-NPR-Z0-9]{17}$',
        message=_("Le numéro VIN doit contenir exactement 17 caractères alphanumériques (lettres A-H, J-N, P, R-Z et chiffres).")
    )

    numero_vin = models.CharField(
        max_length=17,
        unique=True,
        verbose_name="Numéro VIN",
        validators=[vin_validator],
    )

    vin_simplifie = models.CharField(
        max_length=10,
        verbose_name="VIN simplifié",
        editable=False,
    )

    est_apres_2010 = models.BooleanField(
        default=True,
        editable=False,
        verbose_name="Véhicule de 2010 ou après",
    )

    annee_production = models.PositiveIntegerField(
        verbose_name="Année de production",
        editable=False,
        blank=True,
        null=True,
    )
    mois_production = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(12),
        ],
        blank=True,
        null=True,
        verbose_name="Mois de production",
    )

    type_utilisation = models.CharField(
        max_length=10,
        choices=TypeUtilisation.choices,
        default=TypeUtilisation.CLIENT
    )

    cote_conduite = models.CharField(
        max_length=25,
        choices=CoteConduite.choices,
        default=CoteConduite.GAUCHE,
        verbose_name=_("Coté conducteur"),
        null=True,
        blank=True,
    )

    # 📏 Kilométrage châssis
    kilometres_chassis = models.PositiveIntegerField(default=0, null=True, blank=True, verbose_name="Kilomètres châssis")

    kilometres_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres rollback")
    )

    kilometres_rodage = models.PositiveIntegerField(
        choices=KilometresRodage.choices,
        default=KilometresRodage.KM_1000,
        verbose_name=_("Kilométrage de rodage"),
    )

    kilometres_entretien = models.PositiveIntegerField(
        choices=KilometresEntretien.choices,
        default=KilometresEntretien.KM_15000,
        verbose_name=_("Intervalle d'entretien"),
    )
    # Prévision d'entretien (prevision_entretien.py) : gros entretien, disques et plaquettes avant / arrière
    intervalle_gros_entretien = models.PositiveIntegerField(
        null=True, blank=True, verbose_name=_("Intervalle du gros entretien (km)"),
        help_text=_("Vide : deux fois l'intervalle d'entretien."))
    intervalle_freins_avant = models.PositiveIntegerField(
        default=60000, verbose_name=_("Disques et plaquettes avant (km)"))
    intervalle_freins_arriere = models.PositiveIntegerField(
        default=80000, verbose_name=_("Disques et plaquettes arrière (km)"))

    kilometres_dernier_entretien = models.PositiveIntegerField(default=0, null=True, blank=True)
    # Entretien « au témoin » : date à laquelle le témoin d'entretien s'est allumé (vide : éteint).
    # Remis à vide à l'enregistrement d'un entretien (petit, grand ou complet).
    temoin_entretien_le = models.DateField(
        null=True, blank=True, verbose_name=_("Témoin d'entretien allumé le"),
        help_text=_("Entretien au témoin : date d'allumage du témoin d'entretien au tableau de bord."))

    # Compteurs d'entretiens (mis à jour à chaque entretien créé ou supprimé)
    nb_entretiens = models.PositiveIntegerField(default=0, editable=False, verbose_name=_("Nombre d'entretiens"))
    nb_petits_entretiens = models.PositiveIntegerField(default=0, editable=False, verbose_name=_("Nombre de petits entretiens"))
    nb_grands_entretiens = models.PositiveIntegerField(default=0, editable=False, verbose_name=_("Nombre de grands entretiens"))
    kilometres_entretien_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres rollback entretien")
    )

    kilometres_embrayage = models.PositiveIntegerField(default=0, null=True, blank=True)
    kilometres_remplacement_embrayage = models.PositiveIntegerField(default=0, null=True, blank=True)

    kilometres_embrayage_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres rollback embrayage")
    )


    kilometres_boite = models.PositiveIntegerField(default=0, null=True, blank=True)

    kilometres_remplacement_boite = models.PositiveIntegerField(default=0, null=True, blank=True)

    kilometres_boite_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres rollback boite")
    )

    kilometres_moteur = models.PositiveIntegerField(default=0, null=True, blank=True)
    kilometres_remplacement_moteur = models.PositiveIntegerField(default=0, null=True, blank=True)

    kilometres_moteur_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres rollback boite")
    )


    variation_kilometres = models.PositiveIntegerField(
        default=0,
        editable=False,
        help_text="Calculé automatiquement : total - dernièr entretien"
    )

    date_derniere_intervention = models.DateField(blank=True, null=True)

    # 🏭 Production

    nombre_remplacements_moteurs = models.PositiveIntegerField(default=0)
    nombre_remplacements_boites = models.PositiveIntegerField(default=0)
    # ⚙️ Moteur / transmission
    numero_moteur = models.CharField(max_length=50, null=True, blank=True)

    date_mise_en_circulation = models.DateField(null=True, blank=True)


    teinte = models.CharField(_("Teinte"), max_length=20, blank=True, default="",
                              choices=CHOIX_TEINTES)
    couleur = models.CharField(_("Couleur (nom officiel)"), max_length=50, blank=True, null=True)
    code_couleur = models.CharField(_("Code couleur constructeur"), max_length=50, blank=True, null=True)

    # 💰 Données financières
    ETAT_ACHAT_CHOICES = [
        ("NEUF", _("Neuf")),
        ("OCCASION", _("Occasion")),
    ]

    etat_achat = models.CharField(
        max_length=10,
        choices=ETAT_ACHAT_CHOICES,
        null=True,
        blank=True,
        verbose_name=_("Véhicule acheté"),
    )

    # Kilométrage au moment de l'achat : 0 pour un véhicule neuf, à compléter pour une occasion
    kilometrage_achat = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name=_("Kilométrage de départ"),
    )

    prix_achat = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True
    )

    assurance = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True
    )

    taxe_mise_en_circulation = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True
    )

    taxe_roulage = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True
    )

    # Date d'achat : point de départ des coûts annuels (assurance, taxe, vignettes)
    date_achat = models.DateField(
        null=True,
        blank=True,
        verbose_name=_("Date d'achat"),
    )

    # Autres frais d'achat : immatriculation, plaques, transport, préparation, carte grise…
    frais_achat = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name=_("Autres frais d'achat"),
    )

    # Valeur de revente estimée (ou prix de vente réel) : déduite du coût total du véhicule
    valeur_revente = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name=_("Valeur de revente"),
    )

    # Premier kilométrage introduit (compteur châssis à la création de la fiche) :
    # point de départ de l'estimation du carburant non encodé
    kilometrage_creation = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name=_("Kilométrage à la création du véhicule"),
    )

    # Estimation du carburant non encodé (pleins manquants depuis la création du véhicule)
    consommation_estimee = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name=_("Consommation moyenne (L/100 km)"),
    )
    prix_carburant_estime = models.DecimalField(
        max_digits=6,
        decimal_places=3,
        null=True,
        blank=True,
        verbose_name=_("Prix approximatif du carburant (€/L TVAC)"),
    )

    # 👥 Propriétaires
    nombre_proprietaires = models.PositiveSmallIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        null=True,
        blank=True
    )

    part_proprietaires_pourcent = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        null=True,
        blank=True
    )

    client = models.ForeignKey(
        ClientParticulier,
        on_delete=models.CASCADE,
        related_name="exemplaires",
        null=True,
        blank=True
    )


    last_maintained_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="entretien_voitures"
    )

    TAG_CHOICES = [
        ("VERT", _("Vert")),
        ("JAUNE", _("Jaune")),
        ("ROUGE", _("Rouge")),
    ]

    tag = models.CharField(
        max_length=10,
        choices=TAG_CHOICES,
        default="JAUNE",
        verbose_name=_("État visuel / Tag"),
    )

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)

    @property
    def pneu_avant(self):
        return (
            self.pneus.filter(emplacement="avant").first()
            or self.pneus.filter(emplacement="avant_arriere").first()
        )

    @property
    def pneu_arriere(self):
        return (
            self.pneus.filter(emplacement="arriere").first()
            or self.pneus.filter(emplacement="avant_arriere").first()
        )

    def __str__(self):
        return f"{self.voiture_marque.nom_marque} {self.voiture_modele.nom_modele} {self.voiture_modele.nom_variante} - {self.immatriculation}"

    @property
    def apercu_teinte(self):
        """Couleur d'aperçu de la teinte (classement CarsCosts)."""
        return TEINTES.get(self.teinte or "", ("", ""))[1]

    def save(self, *args, **kwargs):

        if self.numero_vin:
            # -----------------------------------------------------
            # Normalisation VIN
            # -----------------------------------------------------
            self.numero_vin = self.numero_vin.strip().upper()
            self.vin_simplifie = self.numero_vin[-10:]

            # -----------------------------------------------------
            # Marque
            # -----------------------------------------------------
            brand = None

            if self.voiture_marque_id:
                brand = self.voiture_marque.nom_marque

            # -----------------------------------------------------
            # Année de première mise en circulation
            # -----------------------------------------------------
            registration_year = None

            if self.date_mise_en_circulation:
                registration_year = self.date_mise_en_circulation.year

            # -----------------------------------------------------
            # Décodage VIN
            # -----------------------------------------------------
            decoder = VinDecoderService(
                vin=self.numero_vin,
                brand=brand,
                registration_year=registration_year,
            )

            data = decoder.decode()

            production_year = data.get("production_year")

            # -----------------------------------------------------
            # Année de production
            # -----------------------------------------------------
            if production_year is not None:
                self.annee_production = production_year

                self.est_apres_2010 = (
                        production_year >= 2010
                )

            else:
                self.annee_production = None

        else:
            self.vin_simplifie = None
            self.annee_production = None

        # ---------------------------------------------------------
        # Kilométrages
        # ---------------------------------------------------------
        self.update_kilometres()
        # Premier kilométrage introduit : mémorisé à la création de la fiche
        if self._state.adding and self.kilometrage_creation is None:
            self.kilometrage_creation = self.kilometres_chassis or 0

        super().save(*args, **kwargs)



    # ---------------------------------------------------------
    # Alertes rodage / entretien
    # ---------------------------------------------------------
    INTERVALLE_ENTRETIEN_DEFAUT = 15000

    @property
    def entretien_au_temoin(self):
        """Entretien déclenché par le témoin du tableau de bord (voitures électriques) et non par un kilométrage."""
        return self.kilometres_entretien == KilometresEntretien.TEMOIN

    @property
    def intervalle_entretien(self):
        """Intervalle d'entretien choisi sur le véhicule (kilometres_entretien), 15 000 km par défaut
        (entretien au témoin : 15 000 km servent seulement d'estimation pour la prévision d'entretien)."""
        return self.kilometres_entretien or self.INTERVALLE_ENTRETIEN_DEFAUT

    @property
    def vendu_le(self):
        """Date de vente si une facture de vente du véhicule est émise (non annulée), sinon None.
        Préchargé par precharger_alertes() dans les listes (une requête pour tous les véhicules)."""
        if not hasattr(self, "_vendu_le"):
            from voiture.voiture_vente.models import VenteVehicule
            self._vendu_le = (VenteVehicule.objects.filter(exemplaire_id=self.pk, statut=VenteVehicule.Statut.EMISE)
                              .order_by("-date_vente").values_list("date_vente", flat=True).first())
        return self._vendu_le

    @property
    def km_debut_moteur(self):
        """Kilométrage châssis au montage du moteur actuel (0 = moteur d'origine)."""
        return self.kilometres_remplacement_moteur or 0

    @property
    def moteur_neuf(self):
        """
        Moteur à roder : moteur remplacé, ou véhicule créé avec un moteur
        n'ayant pas encore parcouru la distance de rodage.
        """
        if self.kilometres_remplacement_moteur:
            return True
        km_creation = self.kilometrage_achat
        return km_creation is not None and km_creation < self.distance_rodage

    @property
    def km_rodage_effectue(self):
        """
        Kilométrage châssis du dernier rodage au tag vert pour le moteur actuel
        (None si le rodage n'a pas encore été validé).
        """
        if not self.pk:
            return None
        if not hasattr(self, "_km_rodage_effectue"):
            from django.db.models import Max
            from maintenance.autres_interventions.moteur.rodage.models import Rodage
            self._km_rodage_effectue = Rodage.objects.filter(
                voiture_exemplaire_id=self.pk, tag="VERT",
                kilometres_rodage__gte=self.km_debut_moteur,
            ).aggregate(m=Max("kilometres_rodage"))["m"]
        return self._km_rodage_effectue

    @property
    def rodage_valide(self):
        """Un rodage au tag vert a été enregistré pour le moteur actuel."""
        return self.km_rodage_effectue is not None

    @property
    def premier_entretien_fait(self):
        """Un entretien a été fait depuis le montage du moteur actuel."""
        dernier = self.kilometres_dernier_entretien or 0
        return dernier > 0 and dernier >= self.km_debut_moteur

    @property
    def sans_rodage(self):
        """Rodage fait en usine ou pas de rodage : aucune distance de rodage à suivre."""
        return self.kilometres_rodage in (KilometresRodage.FAIT_EN_USINE, KilometresRodage.PAS_DE_RODAGE)

    @property
    def distance_rodage(self):
        """Distance de rodage en km (0 si fait en usine / pas de rodage)."""
        return 0 if self.sans_rodage else (self.kilometres_rodage or 0)

    @property
    def alerte_rodage(self):
        """
        None, ou {"niveau": "info"|"alerte", "restant": km} :
        - pendant le rodage (km moteur < distance de rodage) : info ;
        - distance de rodage atteinte sans rodage au tag vert : alerte.
        S'arrête dès qu'un rodage au tag vert est enregistré pour le moteur actuel ;
        se réactive après un remplacement moteur.
        """
        if self.sans_rodage or not self.moteur_neuf or self.rodage_valide:
            return None
        km_moteur = self.kilometres_moteur or 0
        distance = self.distance_rodage
        if km_moteur < distance:
            return {"niveau": "info", "restant": distance - km_moteur}
        return {"niveau": "alerte", "restant": 0}

    @property
    def km_reference_entretien(self):
        """
        Kilométrage châssis à partir duquel court l'intervalle d'entretien :
        le plus récent entre le dernier entretien (du moteur actuel) et le rodage effectué.
        None si ni entretien ni rodage depuis le montage du moteur.
        """
        refs = []
        if self.premier_entretien_fait:
            refs.append(self.kilometres_dernier_entretien or 0)
        if self.km_rodage_effectue is not None:
            refs.append(self.km_rodage_effectue)
        return max(refs) if refs else None

    @property
    def prochain_entretien_km(self):
        """Kilométrage châssis du prochain entretien (None si rien ne sert de référence ou entretien au témoin)."""
        if self.entretien_au_temoin:
            return None
        ref = self.km_reference_entretien
        return None if ref is None else ref + self.intervalle_entretien

    @property
    def alerte_entretien(self):
        """
        None, ou {"depasse": km, "seuil": km, "premier": bool} ({"temoin": date, …} pour l'entretien au témoin) :
        - rodage effectué : alerte quand km châssis > km du rodage effectué + intervalle ;
        - ensuite : km châssis > km du dernier entretien + intervalle ;
        - sans rodage ni entretien depuis le montage du moteur :
          km moteur > distance de rodage + intervalle (moteur neuf) ou > intervalle.
        """
        if self.entretien_au_temoin:
            # Entretien au témoin : alerte seulement quand le témoin est signalé allumé
            if self.temoin_entretien_le:
                return {"temoin": self.temoin_entretien_le, "depasse": 0, "seuil": None,
                        "premier": not self.premier_entretien_fait}
            return None
        intervalle = self.intervalle_entretien
        ref = self.km_reference_entretien
        if ref is not None:
            depuis = (self.kilometres_chassis or 0) - ref
            if depuis > intervalle:
                premier = not self.premier_entretien_fait or ref == self.km_rodage_effectue
                return {"depasse": depuis - intervalle, "seuil": ref + intervalle, "premier": premier}
            return None
        km_moteur = self.kilometres_moteur or 0
        seuil = intervalle + (self.distance_rodage if self.moteur_neuf else 0)
        if km_moteur > seuil:
            return {"depasse": km_moteur - seuil, "seuil": seuil, "premier": True}
        return None

    def estimation_revente(self, aujourdhui=None):
        """Valeur de revente estimée automatiquement (âge, énergie, kilométrage, coefficient de la marque) :
        dict de core/decote.estimer, None sans prix d'achat ni date."""
        from core.decote import estimer
        moteur = self.voiture_moteur
        energie = ""
        if moteur is not None:
            if moteur_electrique(moteur):
                energie = "electrique"
            elif (moteur.type_moteur or "").startswith("HYB"):
                energie = "hybride"
            else:
                energie = moteur.carburant
        modele = self.voiture_modele
        marque = getattr(getattr(modele, "voiture_marque", None), "nom_marque", "") if modele else ""
        return estimer(self.prix_achat, marque, energie, self.date_mise_en_circulation, self.date_achat,
                       self.kilometres_chassis, self.kilometrage_achat, aujourdhui=aujourdhui)

    def update_kilometres(self):
        km_chassis = self.kilometres_chassis or 0

        self.variation_kilometres = max(
            0,
            km_chassis - (self.kilometres_dernier_entretien or 0)
        )

        # -------------------------
        # MOTEUR
        # -------------------------
        if self.kilometres_remplacement_moteur:
            # Jamais négatif (remplacement saisi au-delà du compteur châssis actuel)
            self.kilometres_moteur = max(0, km_chassis - self.kilometres_remplacement_moteur)
        else:
            self.kilometres_moteur = km_chassis

        # -------------------------
        # BOÎTE
        # -------------------------
        if self.kilometres_remplacement_boite:
            self.kilometres_boite = max(0, km_chassis - self.kilometres_remplacement_boite)
        else:
            self.kilometres_boite = km_chassis

        # -------------------------
        # EMBRAYAGE
        # -------------------------
        if self.kilometres_remplacement_embrayage:
            self.kilometres_embrayage = max(0, km_chassis - self.kilometres_remplacement_embrayage)
        else:
            self.kilometres_embrayage = km_chassis


def filtre_vendus(exemplaires, vendus=True):
    """Véhicules vendus (facture de vente émise, non annulée) ou, avec vendus=False, ceux encore en flotte."""
    from django.db.models import Exists, OuterRef
    from voiture.voiture_vente.models import VenteVehicule
    vente = Exists(VenteVehicule.objects.filter(exemplaire=OuterRef("pk"), statut=VenteVehicule.Statut.EMISE))
    return exemplaires.filter(vente) if vendus else exemplaires.exclude(vente)


def precharger_alertes(exemplaires):
    """
    Listes de véhicules : lit en UNE requête les rodages au tag vert
    (kilométrage du rodage effectué pour le moteur actuel), au lieu d'une requête par véhicule,
    et en une requête les ventes émises (ex.vendu_le : bandeau « Vendu »).
    """
    from maintenance.autres_interventions.moteur.rodage.models import Rodage
    exemplaires = list(exemplaires)
    par_id = {ex.pk: ex for ex in exemplaires}
    for ex in exemplaires:
        ex._km_rodage_effectue = None
        ex._vendu_le = None
    # Véhicules vendus (facture de vente émise) : bandeau « Vendu » dans les listes
    from voiture.voiture_vente.models import VenteVehicule
    for vid, date_vente in VenteVehicule.objects.filter(exemplaire_id__in=par_id, statut=VenteVehicule.Statut.EMISE) \
            .values_list("exemplaire_id", "date_vente"):
        par_id[vid]._vendu_le = date_vente
    for vid, km in Rodage.objects.filter(voiture_exemplaire_id__in=par_id, tag="VERT").values_list(
            "voiture_exemplaire_id", "kilometres_rodage"):
        ex = par_id.get(vid)
        if ex is None or km is None or km < ex.km_debut_moteur:
            continue
        if ex._km_rodage_effectue is None or km > ex._km_rodage_effectue:
            ex._km_rodage_effectue = km
    return exemplaires


class CoutAnnuelVehicule(models.Model):
    """
    Coût annuel d'un véhicule, modifiable année par année :
    assurance, taxe de circulation, vignettes (Allemagne, Autriche, Suisse…), contrôle technique…
    Sans ligne pour une année, l'assurance et la taxe de circulation reprennent
    les montants annuels par défaut des données financières du véhicule.
    """

    class Type(models.TextChoices):
        ASSURANCE = "ASSURANCE", _("Assurance")
        TAXE_CIRCULATION = "TAXE_CIRCULATION", _("Taxe de circulation")
        VIGNETTE = "VIGNETTE", _("Vignette / péage")
        CONTROLE_TECHNIQUE = "CONTROLE_TECHNIQUE", _("Contrôle technique")
        AUTRE = "AUTRE", _("Autre")

    class PaysVignette(models.TextChoices):
        AUCUN = "", _("—")
        DE = "DE", _("Allemagne (Umweltplakette)")
        AT = "AT", _("Autriche")
        CH = "CH", _("Suisse")
        FR = "FR", _("France (Crit'Air)")
        BE = "BE", _("Belgique (LEZ)")
        NL = "NL", _("Pays-Bas")
        LU = "LU", _("Luxembourg")
        IT = "IT", _("Italie")
        SI = "SI", _("Slovénie")
        CZ = "CZ", _("Tchéquie")
        SK = "SK", _("Slovaquie")
        HU = "HU", _("Hongrie")
        RO = "RO", _("Roumanie")
        BG = "BG", _("Bulgarie")
        AUTRE = "XX", _("Autre pays")

    exemplaire = models.ForeignKey(
        VoitureExemplaire,
        on_delete=models.CASCADE,
        related_name="couts_annuels",
        verbose_name=_("Véhicule"),
    )
    annee = models.PositiveIntegerField(verbose_name=_("Année"))
    type_cout = models.CharField(max_length=20, choices=Type.choices, verbose_name=_("Type"))
    pays = models.CharField(max_length=2, choices=PaysVignette.choices, blank=True, default="", verbose_name=_("Pays"))
    libelle = models.CharField(max_length=100, blank=True, verbose_name=_("Libellé"))
    montant = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_("Montant (€)"))
    date = models.DateField(null=True, blank=True, verbose_name=_("Date de paiement"))

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Coût annuel du véhicule")
        verbose_name_plural = _("Coûts annuels du véhicule")
        ordering = ["-annee", "type_cout", "pays"]

    def __str__(self):
        return f"{self.exemplaire} – {self.annee} – {self.get_type_cout_display()} : {self.montant} €"



# ======================================================================
# FINANCEMENT DU VÉHICULE (achat, crédit, leasing financier, renting)
# ======================================================================
class FinancementVehicule(models.Model):
    class Mode(models.TextChoices):
        ACHAT = "achat", _("Achat comptant")
        CREDIT = "credit", _("Achat financé par crédit")
        LEASING = "leasing", _("Leasing financier (location-financement)")
        RENTING = "renting", _("Renting / leasing opérationnel")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    exemplaire = models.OneToOneField(VoitureExemplaire, on_delete=models.CASCADE, related_name="financement",
                                      verbose_name=_("Véhicule"))
    mode = models.CharField(_("Mode de financement"), max_length=10, choices=Mode.choices, default=Mode.ACHAT)
    organisme = models.CharField(_("Organisme (banque, société de leasing)"), max_length=120, blank=True)
    contrat = models.CharField(_("Référence du contrat / de la facture"), max_length=100, blank=True)
    date_debut = models.DateField(_("Date d'achat / de début du contrat"))
    valeur_htva = models.DecimalField(
        _("Valeur du véhicule HTVA"), max_digits=12, decimal_places=2, validators=[MinValueValidator(0)],
        help_text=_("Prix d'achat HTVA (achat, crédit) ou valeur financée du véhicule (leasing). Renting : facultatif."),
        null=True, blank=True,
    )
    taux_tva = models.DecimalField(_("Taux de TVA (%)"), max_digits=5, decimal_places=2, default=taux_tva_defaut)
    tva_deductible = models.DecimalField(
        _("TVA déductible (%)"), max_digits=5, decimal_places=2, null=True, blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text=_("Vide : selon l'usage et le pays (location 100 %, voiture de société 50 % en Belgique, "
                    "100 % en Allemagne, 0 % en France ; véhicule privé : non comptabilisé)."),
    )
    apport = models.DecimalField(
        _("Apport / acompte / premier loyer majoré"), max_digits=12, decimal_places=2, default=0,
        validators=[MinValueValidator(0)],
        help_text=_("Crédit : montant payé comptant (TVAC). Leasing / renting : premier loyer majoré HTVA."),
    )
    duree_mois = models.PositiveSmallIntegerField(_("Durée du contrat (mois)"), null=True, blank=True)
    taux_interet = models.DecimalField(_("Taux d'intérêt annuel (%)"), max_digits=6, decimal_places=3, default=0,
                                       validators=[MinValueValidator(0)])
    mensualite_htva = models.DecimalField(
        _("Mensualité / loyer mensuel"), max_digits=12, decimal_places=2, null=True, blank=True,
        validators=[MinValueValidator(0)],
        help_text=_("Leasing : loyer HTVA ; crédit : mensualité. Vide : calculée (annuité constante). "
                    "Renting : obligatoire (loyer HTVA)."),
    )
    valeur_residuelle = models.DecimalField(
        _("Option d'achat / valeur résiduelle HTVA"), max_digits=12, decimal_places=2, default=0,
        validators=[MinValueValidator(0)], help_text=_("Leasing financier : montant de la levée d'option en fin de contrat."),
    )
    duree_amortissement_annees = models.PositiveSmallIntegerField(
        _("Durée d'amortissement (années)"), null=True, blank=True,
        help_text=_("Vide : durée usuelle du pays (Belgique 5 ans, Allemagne 6 ans…)."),
    )
    compte_paiement = models.ForeignKey("compta.CompteTresorerie", on_delete=models.SET_NULL, null=True, blank=True,
                                        related_name="financements_vehicules", verbose_name=_("Payé depuis le compte"))
    immobilisation = models.ForeignKey("compta.Immobilisation", on_delete=models.SET_NULL, null=True, blank=True,
                                       editable=False, related_name="financements_vehicules")
    remarques = models.TextField(_("Remarques"), blank=True)
    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True)

    class Meta:
        verbose_name = _("Financement de véhicule")
        verbose_name_plural = _("Financements de véhicules")

    def __str__(self):
        return f"{self.exemplaire} – {self.get_mode_display()}"

    @property
    def pays(self):
        from core.pays import pays_societe
        return pays_societe(self.exemplaire.societe)

    @property
    def usage(self):
        from .financement import usage
        return usage(self.exemplaire)

    @property
    def usage_display(self):
        from .financement import libelle_usage
        return libelle_usage(self.usage)

    @property
    def comptabilise(self):
        from .financement import comptabilise
        return comptabilise(self.exemplaire)

    @property
    def tva_deductible_effective(self):
        from .financement import tva_deductible_auto
        if self.tva_deductible is not None:
            return Decimal(self.tva_deductible)
        return tva_deductible_auto(self.exemplaire, self.pays)

    @property
    def valeur_revente_estimee(self):
        return self.exemplaire.valeur_revente or Decimal("0")

    def save(self, *args, **kwargs):
        from .financement import duree_amortissement_auto
        if not self.duree_amortissement_annees:
            self.duree_amortissement_annees = duree_amortissement_auto(self.pays)
        super().save(*args, **kwargs)
        from .financement import synchroniser_immobilisation
        synchroniser_immobilisation(self)

    def delete(self, *args, **kwargs):
        immo = self.immobilisation
        super().delete(*args, **kwargs)
        if immo:
            immo.delete()
