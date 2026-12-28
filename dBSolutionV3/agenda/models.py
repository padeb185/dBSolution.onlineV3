from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from maintenance.models import Maintenance


class AgendaTache(models.Model):
    """Une maintenance planifiée pour un jour donné."""

    class Statut(models.TextChoices):
        A_FAIRE = "A_FAIRE", _("À faire")
        EN_COURS = "EN_COURS", _("En cours")
        FAIT = "FAIT", _("Fait")

    class Creneau(models.TextChoices):
        JOURNEE = "JOURNEE", _("Toute la journée")
        HORAIRE = "HORAIRE", _("Créneau horaire")

    date = models.DateField(_("Date"), db_index=True)
    # Plusieurs jours : la maintenance apparaît chaque jour, de « date » à « date_fin »
    date_fin = models.DateField(_("Jusqu'au (plusieurs jours)"), null=True, blank=True, db_index=True,
                                help_text=_("Vide : un seul jour."))
    creneau = models.CharField(_("Horaire"), max_length=10, choices=Creneau.choices, default=Creneau.JOURNEE)
    heure_debut = models.TimeField(_("De"), null=True, blank=True)
    heure_fin = models.TimeField(_("À"), null=True, blank=True)

    type_maintenance = models.CharField(
        _("Maintenance"),
        max_length=50,
        choices=Maintenance.TypeMaintenance.choices,
    )

    voiture_exemplaire = models.ForeignKey(
        "voiture_exemplaire.VoitureExemplaire",
        on_delete=models.CASCADE,
        related_name="agenda_taches",
        verbose_name=_("Véhicule"),
        null=True,
        blank=True,
        help_text=_("Peut être renseigné plus tard (rendez-vous pris pour un client dont le véhicule n'est pas encore encodé)."),
    )
    # Client du rendez-vous (repris du véhicule s'il en a un ; nouveau client possible depuis le formulaire)
    client = models.ForeignKey(
        "client_particulier.ClientParticulier",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="agenda_taches",
        verbose_name=_("Client"),
    )

    technicien = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="agenda_taches",
        verbose_name=_("Technicien"),
    )

    tag = models.CharField(
        _("Tag"),
        max_length=10,
        choices=Maintenance.Tag.choices,
        default=Maintenance.Tag.JAUNE,
    )

    # Pour toutes les maintenances sauf le checkup piste
    statut = models.CharField(
        _("Statut"),
        max_length=10,
        choices=Statut.choices,
        default=Statut.A_FAIRE,
    )

    # Uniquement pour le checkup piste
    prete_pour = models.CharField(
        _("Prête pour"),
        max_length=255,
        blank=True,
        help_text=_("Ex. : roulage Spa-Francorchamps du 18/10"),
    )

    remarques = models.TextField(_("Remarques"), blank=True)

    # Tâche créée automatiquement depuis une location (checkup piste)
    location = models.OneToOneField(
        "voiture_location.Location",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="agenda_tache",
        verbose_name=_("Location"),
    )

    societe = models.ForeignKey(
        "societe.Societe",
        on_delete=models.CASCADE,
        related_name="agenda_taches",
        verbose_name=_("Société"),
    )

    cree_par = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="agenda_taches_creees",
        verbose_name=_("Créé par"),
    )

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True)

    class Meta:
        verbose_name = _("Tâche d'agenda")
        verbose_name_plural = _("Agenda")
        ordering = ["date", "technicien__nom", "id"]

    def __str__(self):
        return f"{self.date:%d/%m/%Y} - {self.get_type_maintenance_display()} - {self.voiture_exemplaire}"

    @staticmethod
    def q_du_jour(jour):
        """Maintenances présentes un jour donné (un seul jour, ou période qui contient ce jour)."""
        return models.Q(date=jour) | models.Q(date__lte=jour, date_fin__gte=jour)

    @property
    def plusieurs_jours(self):
        return bool(self.date_fin and self.date_fin > self.date)

    @property
    def horaire_affichage(self):
        """« Toute la journée », « 08:00 – 12:00 » ; période : « du 28/12 au 30/12 » en plus."""
        if self.creneau == self.Creneau.HORAIRE and self.heure_debut:
            h = self.heure_debut.strftime("%H:%M") + (f" – {self.heure_fin:%H:%M}" if self.heure_fin else "")
        else:
            h = str(_("Toute la journée"))
        if self.plusieurs_jours:
            return f"{_('du')} {self.date:%d/%m} {_('au')} {self.date_fin:%d/%m/%Y} · {h}"
        return h

    @property
    def est_checkup_track(self):
        return self.type_maintenance == Maintenance.TypeMaintenance.CHECKUP_TRACK

    @property
    def est_terminee(self):
        """Checkup piste : terminé quand le tag est vert. Autres : statut « Fait »."""
        if self.est_checkup_track:
            return self.tag == Maintenance.Tag.VERT
        return self.statut == self.Statut.FAIT

    @property
    def immatriculation(self):
        return getattr(self.voiture_exemplaire, "immatriculation", "") or ""

    @property
    def url_maintenance(self):
        """Lien direct vers la maintenance à effectuer pour le véhicule concerné."""
        from .liens import url_maintenance
        return url_maintenance(self.type_maintenance, self.voiture_exemplaire_id)

    @property
    def url_vehicule(self):
        from .liens import url_vehicule
        return url_vehicule(self.voiture_exemplaire_id)


class AgendaLocation(models.Model):
    """
    Suivi d'une location dans l'agenda :
    sortie (si le checkup piste est vert) puis contrôle au retour.
    """

    class Controle(models.TextChoices):
        OK = "OK", _("OK")
        PROBLEME = "PROBLEME", _("Problème")

    class NiveauEssence(models.TextChoices):
        RESERVE = "RESERVE", _("Réserve")
        QUART = "1_4", _("1/4")
        DEMI = "1_2", _("1/2")
        TROIS_QUARTS = "3_4", _("3/4")
        PLEIN = "PLEIN", _("Plein")

    location = models.OneToOneField(
        "voiture_location.Location",
        on_delete=models.CASCADE,
        related_name="agenda_location",
        verbose_name=_("Location"),
    )

    societe = models.ForeignKey(
        "societe.Societe",
        on_delete=models.CASCADE,
        related_name="agenda_locations",
        verbose_name=_("Société"),
    )

    # ---- Sortie
    kilometrage_avant = models.PositiveIntegerField(_("Kilométrage avant location"), null=True, blank=True)
    niveau_essence_depart = models.CharField(
        _("Niveau d'essence au départ"), max_length=10, choices=NiveauEssence.choices, blank=True,
    )
    sortie_effectuee = models.BooleanField(_("Sortie effectuée"), default=False)
    sortie_le = models.DateTimeField(_("Sortie le"), null=True, blank=True)
    sortie_par = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="agenda_locations_sorties", verbose_name=_("Sortie validée par"),
    )

    # ---- Retour
    kilometrage_apres = models.PositiveIntegerField(_("Kilométrage après location"), null=True, blank=True)
    tours_effectues = models.PositiveIntegerField(
        _("Tours effectués"), null=True, blank=True,
        help_text=_("Circuit : nombre de tours réellement effectués (calcul des kilomètres supplémentaires)."),
    )
    controle_carrosserie = models.CharField(
        _("Contrôle visuel carrosserie"), max_length=10, choices=Controle.choices, blank=True,
    )
    bruit_moteur = models.CharField(_("Bruit moteur"), max_length=10, choices=Controle.choices, blank=True)
    niveau_essence_retour = models.CharField(
        _("Niveau d'essence au retour"), max_length=10, choices=NiveauEssence.choices, blank=True,
    )
    tag_retour = models.CharField(
        _("Tag retour"), max_length=10, choices=Maintenance.Tag.choices, blank=True,
    )
    retour_effectue = models.BooleanField(_("Retour effectué"), default=False)
    retour_le = models.DateTimeField(_("Retour le"), null=True, blank=True)
    retour_par = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="agenda_locations_retours", verbose_name=_("Retour contrôlé par"),
    )

    remarques = models.TextField(_("Remarques"), blank=True)

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True)

    class Meta:
        verbose_name = _("Location (agenda)")
        verbose_name_plural = _("Agenda des locations")

    def __str__(self):
        return str(self.location)

    # ---------------------------------------------------------
    @property
    def checkup(self):
        """Checkup piste lié à la location (agenda maintenances)."""
        return getattr(self.location, "agenda_tache", None)

    @property
    def checkup_vert(self):
        c = self.checkup
        return bool(c and c.tag == Maintenance.Tag.VERT)

    @property
    def caution_payee(self):
        """Pas de caution demandée, ou caution marquée comme payée."""
        return self.location.caution_statut != "ATTENDUE"

    @property
    def location_payee(self):
        return bool(self.location.payee)

    @property
    def sortie_possible(self):
        """Départ en piste autorisé : checkup piste au vert, location payée ET caution payée."""
        return self.checkup_vert and self.location_payee and self.caution_payee

    @property
    def ok_pour_sortie(self):
        return self.sortie_possible and not self.sortie_effectuee

    @property
    def probleme_retour(self):
        return _controle_probleme(self.controle_carrosserie, self.bruit_moteur)

    @property
    def km_parcourus(self):
        if self.kilometrage_avant is not None and self.kilometrage_apres is not None:
            return max(0, self.kilometrage_apres - self.kilometrage_avant)
        return None

    # ---- Kilomètres supplémentaires (extra mileage)
    @property
    def km_prevus(self):
        """Kilométrage prévu de la location (saisi ou calculé à partir des tours)."""
        return self.location.kilometrage

    @property
    def calcul_km_supplementaires(self):
        """
        {"km": int | None, "mode": "tours" | "compteur" | None, "detail": str}
        - Circuit avec tours prévus et tours effectués : (tours effectués − tours prévus) × longueur du circuit ;
        - sinon : km parcourus (compteur) − kilométrage prévu.
        """
        from decimal import Decimal, ROUND_HALF_UP
        loc = self.location
        longueur = loc.longueur_circuit_km if loc.type_location == "circuit" else None
        if loc.nombre_tours and self.tours_effectues is not None and longueur:
            tours_sup = max(0, self.tours_effectues - loc.nombre_tours)
            km = int((Decimal(tours_sup) * Decimal(str(longueur))).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
            return {"km": km, "mode": "tours", "tours_sup": tours_sup, "longueur": longueur}
        if self.km_parcourus is not None and self.km_prevus is not None:
            return {"km": max(0, self.km_parcourus - self.km_prevus), "mode": "compteur", "tours_sup": None, "longueur": longueur}
        return {"km": None, "mode": None, "tours_sup": None, "longueur": longueur}

    @property
    def etat(self):
        """PREPARATION → OK_SORTIE → EN_LOCATION → RETOUR (tag jaune) / PROBLEME (tag rouge)."""
        if self.retour_effectue:
            return "PROBLEME" if self.tag_retour == Maintenance.Tag.ROUGE else "RETOUR"
        if self.sortie_effectuee:
            return "EN_LOCATION"
        return "OK_SORTIE" if self.sortie_possible else "PREPARATION"

    ETATS = {
        "PREPARATION": _("En préparation (checkup non vert)"),
        "OK_SORTIE": _("OK pour sortie"),
        "EN_LOCATION": _("En location"),
        "RETOUR": _("Rentrée – tag jaune"),
        "PROBLEME": _("Rentrée – problème (tag rouge)"),
    }

    @property
    def etat_display(self):
        return self.ETATS[self.etat]


def _controle_probleme(*valeurs):
    return any(v == AgendaLocation.Controle.PROBLEME for v in valeurs)
