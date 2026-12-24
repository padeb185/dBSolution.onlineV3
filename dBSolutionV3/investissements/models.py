from django.db import models
from django.utils.translation import gettext_lazy as _



class Investissement(models.Model):
    id_investissement = models.AutoField(primary_key=True)

    societe = models.ForeignKey(
        "societe.Societe",
        on_delete=models.CASCADE,
        related_name="investissements",
        null=True,
        blank=True,
    )

    fournisseur = models.ForeignKey(
        "fournisseur.Fournisseur",
        verbose_name=_("Fournisseur"),
        on_delete=models.CASCADE,
        related_name="investissements"
    )

    # Libellé de l'investissement
    class Libelle(models.TextChoices):
        PONT = "PONT", _("Pont")
        MACHINE_GEOMETRIE = "MACHINE_GEOMETRIE", _("Machine de géométrie")
        MACHINE_PNEUS = "MACHINE_PNEUS", _("Machine à pneus")
        EQUILIBREUSE = "EQUILIBREUSE", _("Équilibreuse")
        COMPRESSEUR = "COMPRESSEUR", _("Compresseur")
        BOOSTER_BATTERIE = "BOOSTER_BATTERIE", _("Booster batterie")
        BOOSTER_PNEUS = "BOOSTER_PNEUS", _("Booster pneus")
        TUYAUX_AIR = "TUYAUX_AIR", _("Tuyaux pression d’air")
        CONNECTEURS = "CONNECTEURS", _("Connecteurs")
        MOBILIER = "MOBILIER", _("Mobilier")
        ORDINATEUR = "ORDINATEUR", _("Ordinateur")
        APPAREIL_DIAGNOSTIC = "APPAREIL_DIAGNOSTIC", _("Appareil de diagnostic")

    libelle = models.CharField(
        _("Libellé"),
        max_length=50,
        choices=Libelle.choices
    )

    # Détails de l'investissement
    details = models.TextField(_("Détails"), blank=True, null=True)

    temps_amortissement = models.PositiveIntegerField(
        _("Durée d'amortissement"),
        help_text=_("Durée d'amortissement en mois ou années")
    )

    # Type d'amortissement
    class TypeAmortissement(models.TextChoices):
        LINEAIRE = "LINEAIRE", _("Linéaire")
        DEGRESSIF = "DEGRESSIF", _("Dégressif")
        AUTRE = "AUTRE", _("Autre")

    type_amortissement = models.CharField(
        _("Type d'amortissement"),
        max_length=20,
        choices=TypeAmortissement.choices,
        default=TypeAmortissement.LINEAIRE
    )

    class Meta:
        verbose_name = _("Investissement")
        verbose_name_plural = _("Investissements")

    def __str__(self):
        return _("%(libelle)s - Fournisseur: %(fournisseur)s") % {
            "libelle": self.get_libelle_display(),
            "fournisseur": self.fournisseur
        }


class CommandeVehicule(models.Model):
    """
    Projet d'achat ou commande d'un véhicule neuf (espace Direction).
    D'abord une simulation (modèle, variante, moteur, boîte, couleur, options, prix) ; elle peut être concrétisée :
    commande passée (date, numéro, acompte, livraison prévue), puis véhicule livré.
    """

    class Statut(models.TextChoices):
        SIMULATION = "SIMULATION", _("Simulation")
        COMMANDEE = "COMMANDEE", _("Commande passée")
        LIVREE = "LIVREE", _("Véhicule livré")
        ANNULEE = "ANNULEE", _("Annulée")

    class Boite(models.TextChoices):
        MANUELLE = "MANUELLE", _("Manuelle")
        AUTOMATIQUE = "AUTOMATIQUE", _("Automatique")
        DOUBLE_EMBRAYAGE = "DOUBLE_EMBRAYAGE", _("Double embrayage")
        ROBOTISEE = "ROBOTISEE", _("Robotisée")
        CVT = "CVT", _("Variation continue (CVT)")
        REDUCTEUR = "REDUCTEUR", _("Réducteur (électrique)")

    class Energie(models.TextChoices):
        ESSENCE = "ESSENCE", _("Essence")
        DIESEL = "DIESEL", _("Diesel")
        HYBRIDE = "HYBRIDE", _("Hybride")
        HYBRIDE_RECHARGEABLE = "HYBRIDE_RECHARGEABLE", _("Hybride rechargeable")
        ELECTRIQUE = "ELECTRIQUE", _("Électrique")
        GPL = "GPL", _("GPL / CNG")
        AUTRE = "AUTRE", _("Autre")

    societe = models.ForeignKey("societe.Societe", on_delete=models.CASCADE, related_name="commandes_vehicules",
                                null=True, blank=True)
    cree_par = models.ForeignKey("utilisateurs.Utilisateur", on_delete=models.SET_NULL, null=True, blank=True,
                                 related_name="commandes_vehicules", verbose_name=_("Créé par"))
    statut = models.CharField(_("Statut"), max_length=12, choices=Statut.choices, default=Statut.SIMULATION)

    # Véhicule
    variante = models.ForeignKey("voiture_modele.VoitureModele", on_delete=models.SET_NULL, null=True, blank=True,
                                 related_name="commandes", verbose_name=_("Variante du référentiel"))
    marque = models.CharField(_("Marque"), max_length=100)
    modele = models.CharField(_("Modèle"), max_length=100)
    generation = models.CharField(_("Génération"), max_length=100, blank=True)
    variante_libelle = models.CharField(_("Variante / finition"), max_length=150, blank=True)
    moteur = models.CharField(_("Moteur"), max_length=100, blank=True)
    puissance_ch = models.PositiveSmallIntegerField(_("Puissance (ch)"), null=True, blank=True)
    energie = models.CharField(_("Énergie"), max_length=22, choices=Energie.choices, blank=True)
    boite = models.CharField(_("Boîte de vitesses"), max_length=18, choices=Boite.choices, blank=True)
    couleur = models.CharField(_("Couleur extérieure"), max_length=100, blank=True)
    code_couleur = models.CharField(_("Code couleur"), max_length=30, blank=True)
    interieur = models.CharField(_("Intérieur (sellerie, couleur)"), max_length=100, blank=True)
    options = models.JSONField(_("Options"), default=list, blank=True)   # [{"libelle": "...", "prix": "1250.00"}]

    # Prix (montants TTC)
    prix_base = models.DecimalField(_("Prix de base TTC"), max_digits=12, decimal_places=2)
    remise = models.DecimalField(_("Remise"), max_digits=12, decimal_places=2, default=0)
    frais = models.DecimalField(_("Frais (livraison, immatriculation…)"), max_digits=12, decimal_places=2, default=0)
    prix_total = models.DecimalField(_("Prix total TTC"), max_digits=12, decimal_places=2, default=0, editable=False)

    # Vendeur
    fournisseur = models.ForeignKey("fournisseur.Fournisseur", on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name="commandes_vehicules", verbose_name=_("Fournisseur"))
    vendeur = models.CharField(_("Concession / vendeur"), max_length=150, blank=True)

    # Commande
    numero_commande = models.CharField(_("Numéro de commande"), max_length=60, blank=True)
    date_commande = models.DateField(_("Date de la commande"), null=True, blank=True)
    date_livraison_prevue = models.DateField(_("Livraison prévue"), null=True, blank=True)
    date_livraison = models.DateField(_("Date de livraison"), null=True, blank=True)
    acompte = models.DecimalField(_("Acompte versé"), max_digits=12, decimal_places=2, default=0)
    date_acompte = models.DateField(_("Date de l'acompte"), null=True, blank=True)
    remarques = models.TextField(_("Remarques"), blank=True)

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True)

    class Meta:
        verbose_name = _("Commande de véhicule")
        verbose_name_plural = _("Commandes de véhicules")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.libelle_vehicule} – {self.get_statut_display()}"

    @property
    def libelle_vehicule(self):
        return " ".join(p for p in (self.marque, self.modele, self.generation, self.variante_libelle) if p)

    @property
    def total_options(self):
        from .commande_calcul import total_options
        return total_options(self.options)

    @property
    def solde(self):
        """Reste à payer : prix total moins l'acompte."""
        return (self.prix_total or 0) - (self.acompte or 0)

    @property
    def est_simulation(self):
        return self.statut == self.Statut.SIMULATION

    @property
    def est_commandee(self):
        return self.statut == self.Statut.COMMANDEE

    def save(self, *args, **kwargs):
        from .commande_calcul import prix_total
        self.prix_total = prix_total(self.prix_base, self.options, self.remise, self.frais)
        super().save(*args, **kwargs)


class SimulationAchat(models.Model):
    """
    Simulation du simulateur d'achat (espace Direction) enregistrée pour être rouverte et comparée.
    `parametres` reprend les hypothèses saisies (champs du formulaire) : la simulation est recalculée à
    l'ouverture ; les chiffres clés sont figés à l'enregistrement pour la liste.
    """
    societe = models.ForeignKey("societe.Societe", on_delete=models.CASCADE, related_name="simulations_achat",
                                null=True, blank=True)
    cree_par = models.ForeignKey("utilisateurs.Utilisateur", on_delete=models.SET_NULL, null=True, blank=True,
                                 related_name="simulations_achat", verbose_name=_("Créé par"))
    nom = models.CharField(_("Nom de la simulation"), max_length=150)
    vehicule = models.CharField(_("Véhicule"), max_length=250, blank=True)
    parametres = models.JSONField(_("Hypothèses"), default=dict, blank=True)

    # Chiffres clés figés à l'enregistrement
    prix = models.DecimalField(_("Prix d'achat"), max_digits=12, decimal_places=2, default=0)
    a_payer_achat = models.DecimalField(_("À payer à l'achat"), max_digits=12, decimal_places=2, default=0)
    mensualite = models.DecimalField(_("Mensualité du prêt"), max_digits=12, decimal_places=2, null=True, blank=True)
    budget_mensuel = models.DecimalField(_("Budget mensuel"), max_digits=12, decimal_places=2, default=0)
    valeur_revente = models.DecimalField(_("Valeur de revente espérée"), max_digits=12, decimal_places=2, default=0)
    cout_mois = models.DecimalField(_("Coût net par mois"), max_digits=12, decimal_places=2, default=0)
    cout_km = models.DecimalField(_("Coût au kilomètre"), max_digits=10, decimal_places=3, default=0)
    annees = models.PositiveSmallIntegerField(_("Durée de détention (années)"), default=0)
    km_an = models.PositiveIntegerField(_("Kilomètres par an"), default=0)

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True)

    class Meta:
        verbose_name = _("Simulation d'achat")
        verbose_name_plural = _("Simulations d'achat")
        ordering = ["-updated_at"]

    def __str__(self):
        return self.nom
