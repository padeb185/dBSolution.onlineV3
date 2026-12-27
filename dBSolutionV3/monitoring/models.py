"""
Monitoring : trafic par tenant (tranches de 5 minutes) et mesures périodiques du serveur.
Tables du schéma public (app partagée) : une seule vue pour tous les tenants.
"""
from django.db import models
from django.utils.translation import gettext_lazy as _


class TraficTenant(models.Model):
    """Requêtes HTTP agrégées par tenant et par tranche de 5 minutes."""
    schema_name = models.CharField(_("Schéma"), max_length=63, db_index=True)
    tranche = models.DateTimeField(_("Tranche (5 min)"), db_index=True)
    requetes = models.PositiveIntegerField(_("Requêtes"), default=0)
    erreurs_4xx = models.PositiveIntegerField(_("Erreurs 4xx"), default=0)
    erreurs_5xx = models.PositiveIntegerField(_("Erreurs 5xx"), default=0)
    duree_ms_total = models.BigIntegerField(_("Durée totale (ms)"), default=0)
    duree_ms_max = models.PositiveIntegerField(_("Durée max (ms)"), default=0)

    class Meta:
        verbose_name = _("Trafic tenant")
        verbose_name_plural = _("Trafic tenants")
        constraints = [
            models.UniqueConstraint(fields=["schema_name", "tranche"], name="monitoring_trafic_unique"),
        ]
        ordering = ["-tranche"]

    def __str__(self):
        return f"{self.schema_name} {self.tranche:%d/%m %H:%M} – {self.requetes}"


class MesureServeur(models.Model):
    """Photo de l'état du serveur (prise toutes les 5 minutes environ)."""
    horodatage = models.DateTimeField(_("Horodatage"), auto_now_add=True, db_index=True)
    cpu = models.FloatField(_("CPU (%)"), null=True, blank=True)
    charge_1 = models.FloatField(_("Charge 1 min"), null=True, blank=True)
    ram_pourcent = models.FloatField(_("RAM (%)"), null=True, blank=True)
    ram_utilisee = models.BigIntegerField(_("RAM utilisée (octets)"), null=True, blank=True)
    swap_pourcent = models.FloatField(_("Swap (%)"), null=True, blank=True)
    disque_pourcent = models.FloatField(_("Disque (%)"), null=True, blank=True)
    app_memoire = models.BigIntegerField(_("Mémoire de l'application (octets)"), null=True, blank=True)
    db_connexions = models.PositiveIntegerField(_("Connexions PostgreSQL"), null=True, blank=True)
    en_ligne = models.PositiveIntegerField(_("Utilisateurs en ligne"), default=0)
    sessions = models.PositiveIntegerField(_("Sessions ouvertes"), default=0)
    # {"schema": nb_en_ligne}
    en_ligne_par_tenant = models.JSONField(_("En ligne par tenant"), default=dict, blank=True)

    class Meta:
        verbose_name = _("Mesure serveur")
        verbose_name_plural = _("Mesures serveur")
        ordering = ["-horodatage"]

    def __str__(self):
        return f"{self.horodatage:%d/%m/%Y %H:%M}"


class VisiteJour(models.Model):
    """
    Audience : une ligne par visiteur, par tenant et par jour (compteurs de visites et de pages vues).
    « cle » est une empreinte non réversible : identifiant aléatoire du cookie « cc_vid » si le visiteur a accepté
    la mesure d'audience, sinon empreinte du jour (adresse IP + navigateur + sel quotidien, rien n'est stocké en clair,
    elle change chaque jour). Lignes supprimées après 13 mois.
    """
    date = models.DateField(_("Date"), db_index=True)
    schema_name = models.CharField(_("Schéma"), max_length=63, db_index=True)
    cle = models.CharField(_("Visiteur (empreinte)"), max_length=64)
    consentement = models.BooleanField(_("Mesure d'audience acceptée"), default=False)
    authentifie = models.BooleanField(_("Utilisateur connecté"), default=False)
    pages_vues = models.PositiveIntegerField(_("Pages vues"), default=0)
    visites = models.PositiveIntegerField(_("Visites"), default=0)
    premiere = models.DateTimeField(_("Première page"))
    derniere = models.DateTimeField(_("Dernière page"))

    class Meta:
        verbose_name = _("Visite (jour)")
        verbose_name_plural = _("Visites (jour)")
        constraints = [
            models.UniqueConstraint(fields=["date", "schema_name", "cle"], name="monitoring_visite_unique"),
        ]
        ordering = ["-date"]

    def __str__(self):
        return f"{self.date:%d/%m/%Y} {self.schema_name} – {self.visites} visite(s), {self.pages_vues} page(s)"


class AlerteReferentiel(models.Model):
    """
    Information pour les administrateurs de la plateforme : un utilisateur d'un tenant a créé une entrée du
    référentiel (marque, modèle, génération, variante, moteur, boîte, embrayage, freins, tambours), saisi une
    couleur absente des couleurs d'origine ou des tolérances de métrologie. Table du schéma public, jamais
    affichée dans les tenants (voir monitoring/alertes_referentiel.py).
    """

    class Type(models.TextChoices):
        MARQUE = "marque", _("Marque")
        MODELE = "modele", _("Modèle")
        GENERATION = "generation", _("Génération")
        VARIANTE = "variante", _("Variante")
        MOTEUR = "moteur", _("Moteur")
        BOITE = "boite", _("Boîte de vitesses")
        EMBRAYAGE = "embrayage", _("Embrayage")
        COULEUR = "couleur", _("Couleur")
        FREINS_AV = "freins_av", _("Freins avant")
        FREINS_AR = "freins_ar", _("Freins arrière")
        TAMBOURS = "tambours", _("Freins à tambour")
        TOLERANCES = "tolerances", _("Tolérances de métrologie (référentiel)")
        TOLERANCES_METRO = "tolerances_metro", _("Tolérances saisies dans une métrologie")

    class Action(models.TextChoices):
        CREATION = "creation", _("Création")
        MODIFICATION = "modification", _("Modification")

    cree_le = models.DateTimeField(_("Date"), auto_now_add=True, db_index=True)
    schema_name = models.CharField(_("Schéma"), max_length=63, db_index=True)
    tenant_nom = models.CharField(_("Tenant"), max_length=200, blank=True, default="")
    type = models.CharField(_("Type"), max_length=20, choices=Type.choices, db_index=True)
    action = models.CharField(_("Action"), max_length=15, choices=Action.choices, default=Action.CREATION)
    objet = models.CharField(_("Objet"), max_length=255, blank=True, default="")
    objet_id = models.CharField(_("Identifiant de l'objet"), max_length=64, blank=True, default="")
    auteur_email = models.CharField(_("Auteur (e-mail)"), max_length=254, blank=True, default="")
    auteur_nom = models.CharField(_("Auteur"), max_length=200, blank=True, default="")
    # [[libellé, valeur], …] : valeurs saisies (ou modifiées)
    details = models.JSONField(_("Détails"), default=list, blank=True)
    lu = models.BooleanField(_("Lue"), default=False, db_index=True)
    lu_le = models.DateTimeField(_("Lue le"), null=True, blank=True)
    lu_par = models.CharField(_("Lue par"), max_length=254, blank=True, default="")

    class Meta:
        verbose_name = _("Alerte référentiel")
        verbose_name_plural = _("Alertes référentiel")
        ordering = ["-cree_le"]

    def __str__(self):
        return f"{self.cree_le:%d/%m/%Y %H:%M} {self.schema_name} – {self.get_type_display()} : {self.objet}"
