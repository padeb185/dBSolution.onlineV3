from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
from django.db.models import Sum
from decimal import Decimal, ROUND_HALF_UP

from recharge.models import NiveauReservoir, RechargeCarburant
from utilisateurs.models import Utilisateur
from societe.models import Societe



class TypeCarburant(models.TextChoices):
    ESSENCE98 = "ESSENCE98", _("Essence 98")
    ESSENCE95 = "ESSENCE95", _("Essence 95")
    DIESEL = "DIESEL", _("Diesel")
    DIESELPLUS = "DIESELPLUS", _("Diesel +")
    HYDROGENE = "HYDROGENE", _("Hydrogène")
    LPG = "LPG", _("LPG")
    CNG = "CNG", _("CNG")
    ETHANOL = "ETHANOL", _("Ethanol")



class Fuel(models.Model):
    # Choix des pays
    PAYS_CHOICES = [
        ('AT', _("Autriche")),
        ('BE', _("Belgique")),
        ('BG', _("Bulgarie")),
        ('HR', _("Croatie")),
        ('CY', _("Chypre")),
        ('CZ', _("Tchéquie")),
        ('DK', _("Danemark")),
        ('EE', _("Estonie")),
        ('FI', _("Finlande")),
        ('FR', _("France")),
        ('DE', _("Allemagne")),
        ('GR', _("Grèce")),
        ('HU', _("Hongrie")),
        ('IE', _("Irlande")),
        ('IT', _("Italie")),
        ('LV', _("Lettonie")),
        ('LT', _("Lituanie")),
        ('LU', _("Luxembourg")),
        ('MT', _("Malte")),
        ('NL', _("Pays-Bas")),
        ('PL', _("Pologne")),
        ('PT', _("Portugal")),
        ('RO', _("Roumanie")),
        ('SK', _("Slovaquie")),
        ('SI', _("Slovénie")),
        ('ES', _("Espagne")),
        ('SE', _("Suède")),
        ('GB', _("Royaume-Uni")),
    ]

    # Taux de TVA sur le carburant
    TVA_CARBURANT = {
        'AT': 20,
        'BE': 21,
        'BG': 20,
        'HR': 25,
        'CY': 19,
        'CZ': 21,
        'DK': 25,
        'EE': 24,
        'FI': 25.5,
        'FR': 20,
        'DE': 19,
        'GR': 24,
        'HU': 27,
        'IE': 23,
        'IT': 22,
        'LV': 21,
        'LT': 21,
        'LU': 17,
        'MT': 18,
        'NL': 21,
        'PL': 23,
        'PT': 23,
        'RO': 21,
        'SK': 23,
        'SI': 22,
        'ES': 21,
        'SE': 25,
        'GB': 20,
    }


    id = models.AutoField(primary_key=True)

    societe = models.ForeignKey(
        Societe,
        on_delete=models.CASCADE,
        related_name="fuel",
        verbose_name=_("Societe"),
        null=True,
        blank=True,
    )

    utilisateur = models.ForeignKey(
        Utilisateur,  # FK vers ton modèle concret
        on_delete=models.SET_NULL,
        related_name="fuels",
        verbose_name=_("Utilisateur"),
        null=True,
        blank=True,
    )


    voiture_exemplaire = models.ForeignKey(
        "voiture_exemplaire.VoitureExemplaire",
        on_delete=models.CASCADE,
        related_name="fuels",
        verbose_name=_("Véhicule")
    )
    kilometres_chassis = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres chassis")
    )

    kilometres_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        editable=False,
        verbose_name=_("Kilomètres rollback")
    )

    kilometres_boite = models.PositiveIntegerField(default=0, null=True, blank=True)

    kilometres_boite_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres rollback boite")
    )

    kilometres_moteur = models.PositiveIntegerField(default=0, null=True, blank=True)

    kilometres_moteur_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres rollback moteur")
    )

    kilometres_embrayage = models.PositiveIntegerField(default=0, null=True, blank=True)

    kilometres_embrayage_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres rollback embrayage")
    )

    immatriculation = models.CharField(
        max_length=20,
        verbose_name=_("Immatriculation"),
        blank=True,
    )

    type_carburant = models.CharField(
        max_length=10,
        choices=TypeCarburant.choices,
        default=TypeCarburant.ESSENCE98,
        verbose_name=_("Type de carburant"),

    )


    kilometrage_fuel = models.IntegerField(
        _("Kilométrage au plein"),
    )

    kilometrage_variation = models.PositiveIntegerField(
        default=0,
        editable=False,
        verbose_name=_("Variation du kilométrage"),
    )

    nom_station = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    date = models.DateTimeField(default=timezone.now, verbose_name=_("Date du plein"))
    litres = models.DecimalField(max_digits = 10 , decimal_places = 2, verbose_name=_("Litres"))
    niveau_restant = models.CharField(
        _("Carburant restant"), max_length=12, choices=NiveauReservoir.choices, blank=True,
        help_text=_("Niveau dans le réservoir avant le plein."),
    )
    plein_complet = models.BooleanField(
        _("Plein complet (réservoir rempli)"), default=True,
        help_text=_("Décochez pour un plein partiel : la consommation est alors calculée de plein complet à plein complet."),
    )

    prix_refuelling = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_("Prix du plein (€)"))

    prix_litre = models.DecimalField(max_digits=6, decimal_places=3, verbose_name="Prix au litre (€)")


    pays = models.CharField(
        max_length=25,
        choices=PAYS_CHOICES,
        verbose_name=_("Pays de la station")
    )

    montant_ht = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_("Montant HT"))

    montant_tva = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_("TVA"), blank=True, null=True)


    remarques = models.TextField(null=True, blank=True, verbose_name=_("Remarques"))

    validation = models.BooleanField(default=True, verbose_name=_("Validation"))


    # Carte carburant / recharge utilisée (paiement instantané ou relevé périodique)
    carte = models.ForeignKey("fuel.CarteCarburant", on_delete=models.SET_NULL, null=True, blank=True,
                              related_name="fuels", verbose_name=_("Carte carburant / recharge"))

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)


    class Meta:
        verbose_name = _("Carburant")
        verbose_name_plural = _("Carburants")
        ordering = ['-date']

    def __str__(self):
        voiture = getattr(self, "voiture_exemplaire", None)
        immat = str(voiture) if voiture else "N/A"
        date = self.date if self.date else "N/A"
        litres = f"{self.litres} L" if self.litres else "N/A"
        return f"{immat} – {date} – {litres}"

    def save(self, *args, **kwargs):
        tva_percent = self.TVA_CARBURANT.get(self.pays, 0)

        tva_decimal = Decimal(str(tva_percent)) / Decimal("100")

        prix_refuelling = self.prix_refuelling or Decimal("0.00")

        self.montant_ht = (
                prix_refuelling / (Decimal("1") + tva_decimal)
        ).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

        self.montant_tva = (
                prix_refuelling - self.montant_ht
        ).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

        super().save(*args, **kwargs)

    @classmethod
    def total_litres_mois(cls, vehicule, year=None, month=None):
        qs = cls.objects.filter(voiture_exemplaire=vehicule)
        if year and month:
            qs = qs.filter(date__year=year, date__month=month)
        return qs.aggregate(total=Sum('litres'))['total'] or 0



    @classmethod
    def total_litres_an(cls, vehicule, year=None):
        qs = cls.objects.filter(voiture_exemplaire=vehicule)
        if year:
            qs = qs.filter(date__year=year)
        return qs.aggregate(total=Sum('litres'))['total'] or 0




    @classmethod
    def total_litres_all(cls, vehicule):
        return cls.objects.filter(vehicule=vehicule).aggregate(total=Sum('litres'))['total'] or 0



    @classmethod
    def total_prix_mois(cls, vehicule, year=None, month=None):
        qs = cls.objects.filter(vehicule=vehicule)
        if year and month:
            qs = qs.filter(date__year=year, date__month=month)
        return qs.aggregate(total=Sum('prix_refuelling'))['total'] or 0


    @classmethod
    def total_prix_an(cls, vehicule, year=None):
        qs = cls.objects.filter(vehicule=vehicule)
        if year:
            qs = qs.filter(date__year=year)
        return qs.aggregate(total=Sum('prix_refuelling'))['total'] or 0

    @classmethod
    def total_prix_all(cls, vehicule):
        return cls.objects.filter(vehicule=vehicule).aggregate(total=Sum('prix_refuelling'))['total'] or 0

    @classmethod
    def total_tva_par_pays(cls, year=None, month=None):

        qs = cls.objects.all()
        if year and month:
            qs = qs.filter(date__year=year, date__month=month)
        elif year:
            qs = qs.filter(date__year=year)

        result = {}
        for code, nom in cls.RechargeCarburant.PAYS_CHOICES:
            total = qs.filter(pays=code).aggregate(total=Sum('montant_tva'))['total'] or Decimal('0.00')
            result[code] = total
        return result


    @classmethod
    def total_tva_global(cls, year=None, month=None):

        qs = cls.objects.all()
        if year and month:
            qs = qs.filter(date__year=year, date__month=month)
        elif year:
            qs = qs.filter(date__year=year)

        return qs.aggregate(total=Sum('montant_tva'))['total'] or Decimal('0.00')



 # Totaux par exemplaire

    @classmethod
    def total_litres_mois_exemplaire(cls, exemplaire, year=None, month=None):
        qs = cls.objects.filter(voiture_exemplaire=exemplaire)
        if year and month:
            qs = qs.filter(date__year=year, date__month=month)
        return qs.aggregate(total=Sum('litres'))['total'] or 0


    @classmethod
    def total_litres_an_exemplaire(cls, exemplaire, year=None):
        qs = cls.objects.filter(voiture_exemplaire=exemplaire)
        if year:
            qs = qs.filter(date__year=year)
        return qs.aggregate(total=Sum('litres'))['total'] or 0


    @classmethod
    def total_litres_all_exemplaire(cls, exemplaire):
        return cls.objects.filter(voiture_exemplaire=exemplaire).aggregate(total=Sum('litres'))['total'] or 0


    @classmethod
    def total_prix_mois_exemplaire(cls, exemplaire, year=None, month=None):
        qs = cls.objects.filter(voiture_exemplaire=exemplaire)
        if year and month:
            qs = qs.filter(date__year=year, date__month=month)
        return qs.aggregate(total=Sum('prix_refuelling'))['total'] or 0


    @classmethod
    def total_prix_an_exemplaire(cls, exemplaire, year=None):
        qs = cls.objects.filter(voiture_exemplaire=exemplaire)
        if year:
            qs = qs.filter(date__year=year)
        return qs.aggregate(total=Sum('prix_refuelling'))['total'] or 0


    @classmethod
    def total_prix_all_exemplaire(cls, exemplaire):
        return cls.objects.filter(voiture_exemplaire=exemplaire).aggregate(total=Sum('prix_refuelling'))['total'] or 0


    @classmethod
    def total_tva_mois_exemplaire(cls, exemplaire, year=None, month=None):
        qs = cls.objects.filter(voiture_exemplaire=exemplaire)
        if year and month:
            qs = qs.filter(date__year=year, date__month=month)
        return qs.aggregate(total=Sum('montant_tva'))['total'] or Decimal('0.00')


    @classmethod
    def total_tva_an_exemplaire(cls, exemplaire, year=None):
        qs = cls.objects.filter(voiture_exemplaire=exemplaire)
        if year:
            qs = qs.filter(date__year=year)
        return qs.aggregate(total=Sum('montant_tva'))['total'] or Decimal('0.00')


    @classmethod
    def total_tva_par_pays_exemplaire(cls, exemplaire, year=None, month=None):

        qs = cls.objects.filter(voiture_exemplaire=exemplaire)

        if year and month:
            qs = qs.filter(date__year=year, date__month=month)
        elif year:
            qs = qs.filter(date__year=year)

        result = {}
        for code, nom in RechargeCarburant.PAYS_CHOICES:
            total = qs.filter(pays=code).aggregate(total=Sum('montant_tva'))['total'] or Decimal('0.00')
            result[code] = total
        return result


    @classmethod
    def total_tva_all_exemplaire(cls, exemplaire):
        return cls.objects.filter(voiture_exemplaire=exemplaire).aggregate(total=Sum('montant_tva'))['total'] or Decimal('0.00')


    @classmethod
    def total_tva_global_exemplaire(cls, year=None, month=None):

        qs = cls.objects.all()
        if year and month:
            qs = qs.filter(date__year=year, date__month=month)
        elif year:
            qs = qs.filter(date__year=year)

        return qs.aggregate(total=Sum('montant_tva'))['total'] or Decimal('0.00')


    @staticmethod
    def capacite_reservoir(exemplaire):
        """Taille du réservoir du modèle (litres), ou None."""
        modele = getattr(exemplaire, "voiture_modele", None) if exemplaire else None
        taille = getattr(modele, "taille_reservoir", None)
        return taille if taille and taille > 0 else None

    @property
    def litres_restants(self):
        """Litres qui restaient avant le plein (niveau saisi, ou réservoir − litres si plein complet) ; None si inconnu."""
        from core.plein_a_plein import restant_avant
        return restant_avant(self.litres, self.plein_complet, self.niveau_restant,
                             self.capacite_reservoir(self.voiture_exemplaire))

    @classmethod
    def releves_consommation(cls, qs):
        """Pleins au format de core.plein_a_plein (ordre chronologique)."""
        qs = qs.select_related("voiture_exemplaire__voiture_modele").order_by("date", "kilometrage_fuel")
        return [{"ref": f.pk, "km": f.kilometrage_fuel, "quantite": f.litres, "complet": f.plein_complet,
                 "niveau": f.niveau_restant, "capacite": cls.capacite_reservoir(f.voiture_exemplaire),
                 "cout": f.prix_refuelling,
                 "date": timezone.localtime(f.date) if f.date and timezone.is_aware(f.date) else f.date}
                for f in qs]

    @classmethod
    def _consommation(cls, qs):
        from core.plein_a_plein import consommation
        conso, _methode = consommation(cls.releves_consommation(qs))
        return conso.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP) if conso else Decimal('0.0')

    @classmethod
    def _consommation_periode(cls, exemplaire, debut=None, fin=None):
        from core.plein_a_plein import bilan_periode, troncons
        tr, _methode = troncons(cls.releves_consommation(cls.objects.filter(voiture_exemplaire=exemplaire)))
        return bilan_periode(tr, debut, fin)["conso"].quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    @classmethod
    def consommation_moyenne_all(cls, exemplaire):
        """L/100 km ; le dernier plein n'est pas compté (core.plein_a_plein)."""
        return cls._consommation(cls.objects.filter(voiture_exemplaire=exemplaire))

    @classmethod
    def consommation_moyenne_mois(cls, vehicule, year, month):
        import calendar
        from datetime import date
        return cls._consommation_periode(vehicule, date(year, month, 1),
                                         date(year, month, calendar.monthrange(year, month)[1]))

    @classmethod
    def consommation_moyenne_an(cls, vehicule, year):
        from datetime import date
        return cls._consommation_periode(vehicule, date(year, 1, 1), date(year, 12, 31))

# ======================================================================
# CARTES CARBURANT / RECHARGE (TotalEnergies, Shell, DKV, Q8, Ionity…)
# ======================================================================
class CarteCarburant(models.Model):
    """
    Carte carburant / recharge électrique / AdBlue d'un fournisseur.
    Paiement :
      - instantané : chaque transaction est débitée tout de suite du compte bancaire de la carte ;
      - hebdomadaire / mensuel : les transactions sont regroupées sur un relevé (dette envers le fournisseur,
        compte 440000) payé à l'échéance (fin de période + délai de paiement).
    Par sécurité, seuls les 4 derniers chiffres de la carte sont enregistrés.
    """

    class Type(models.TextChoices):
        CARBURANT = "CARBURANT", _("Carburant")
        RECHARGE = "RECHARGE", _("Recharge électrique")
        MIXTE = "MIXTE", _("Carburant et recharge")

    class ModePaiement(models.TextChoices):
        INSTANTANE = "INSTANTANE", _("Instantané (débit à chaque transaction)")
        HEBDOMADAIRE = "HEBDOMADAIRE", _("Hebdomadaire (relevé chaque semaine)")
        MENSUEL = "MENSUEL", _("Mensuel (relevé chaque mois)")

    societe = models.ForeignKey(Societe, on_delete=models.CASCADE, related_name="cartes_carburant",
                                null=True, blank=True, verbose_name=_("Société"))
    fournisseur = models.ForeignKey("fournisseur.Fournisseur", on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name="cartes_carburant", verbose_name=_("Fournisseur"),
                                    help_text=_("Émetteur de la carte (TotalEnergies, Shell, DKV, Q8, Ionity…)."))
    nom = models.CharField(_("Nom de la carte"), max_length=100,
                           help_text=_("Ex. : « Total Card Golf GTI », « DKV flotte »."))
    type_carte = models.CharField(_("Type"), max_length=10, choices=Type.choices, default=Type.CARBURANT)
    numero_fin = models.CharField(_("4 derniers chiffres"), max_length=4, blank=True,
                                  help_text=_("Seuls les 4 derniers chiffres sont enregistrés (sécurité)."))
    # Réseau déduit du numéro complet contrôlé à la saisie (Visa, Mastercard, carte carburant…), jamais enregistré
    reseau = models.CharField(_("Réseau"), max_length=20, blank=True)
    voiture_exemplaire = models.ForeignKey("voiture_exemplaire.VoitureExemplaire", on_delete=models.SET_NULL,
                                           null=True, blank=True, related_name="cartes_carburant",
                                           verbose_name=_("Véhicule attribué"),
                                           help_text=_("Vide : carte utilisable pour tous les véhicules."))
    titulaire = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, null=True, blank=True,
                                  related_name="cartes_carburant", verbose_name=_("Titulaire / conducteur"))
    date_expiration = models.DateField(_("Date d'expiration"), null=True, blank=True)
    plafond_journalier = models.DecimalField(_("Plafond journalier (€)"), max_digits=10, decimal_places=2,
                                             null=True, blank=True)
    plafond_mensuel = models.DecimalField(_("Plafond mensuel (€)"), max_digits=10, decimal_places=2,
                                          null=True, blank=True)

    mode_paiement = models.CharField(_("Paiement"), max_length=12, choices=ModePaiement.choices,
                                     default=ModePaiement.INSTANTANE)
    delai_paiement_jours = models.PositiveSmallIntegerField(
        _("Délai de paiement du relevé (jours)"), default=0,
        help_text=_("Hebdomadaire / mensuel : nombre de jours entre la fin de la période et le prélèvement."))
    compte_tresorerie = models.ForeignKey("compta.CompteTresorerie", on_delete=models.SET_NULL, null=True,
                                          blank=True, related_name="cartes_carburant",
                                          verbose_name=_("Compte de paiement"),
                                          help_text=_("Compte bancaire débité. Vide : compte bancaire principal (550000)."))
    actif = models.BooleanField(_("Active"), default=True)
    remarques = models.TextField(_("Remarques"), blank=True)

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True)

    class Meta:
        verbose_name = _("Carte carburant / recharge")
        verbose_name_plural = _("Cartes carburant / recharge")
        ordering = ["-actif", "nom"]

    @property
    def reseau_libelle(self):
        from core.paiement import libelle_reseau
        return libelle_reseau(self.reseau)

    def __str__(self):
        fin = f" •••• {self.numero_fin}" if self.numero_fin else ""
        fournisseur = f" ({self.fournisseur.nom})" if self.fournisseur_id else ""
        return f"{self.nom}{fin}{fournisseur}"

    @property
    def est_periodique(self):
        return self.mode_paiement != self.ModePaiement.INSTANTANE

    @property
    def est_expiree(self):
        return bool(self.date_expiration and self.date_expiration < timezone.localdate())

    @property
    def compte_banque(self):
        """Compte PCMN de trésorerie débité (compte de la carte, sinon 550000)."""
        return getattr(self.compte_tresorerie, "compte_pcmn", None) or "550000"

    def periode_de(self, jour):
        """(début, fin) de la période de relevé contenant le jour (semaine du lundi au dimanche, ou mois civil)."""
        import calendar
        from datetime import timedelta
        if self.mode_paiement == self.ModePaiement.HEBDOMADAIRE:
            debut = jour - timedelta(days=jour.weekday())
            return debut, debut + timedelta(days=6)
        if self.mode_paiement == self.ModePaiement.MENSUEL:
            return jour.replace(day=1), jour.replace(day=calendar.monthrange(jour.year, jour.month)[1])
        return jour, jour

    def date_prelevement(self, fin_periode):
        from datetime import timedelta
        return fin_periode + timedelta(days=self.delai_paiement_jours or 0)

    def accepte(self, famille):
        """famille : carburant | electricite | adblue."""
        if self.type_carte == self.Type.MIXTE:
            return True
        if self.type_carte == self.Type.RECHARGE:
            return famille == "electricite"
        return famille in ("carburant", "adblue")
