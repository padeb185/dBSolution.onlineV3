import uuid
from decimal import Decimal
from django.db import models
from django.utils.translation import gettext_lazy as _


class MainDoeuvre(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    societe = models.ForeignKey(
        "societe.Societe",
        on_delete=models.CASCADE,
        related_name="main_oeuvres",
        null=True,
        blank=True,
    )

    utilisateur = models.ForeignKey(
        "utilisateurs.Utilisateur",
        on_delete=models.SET_NULL,
        related_name="main_oeuvres",
        null=True,
        blank=True,
    )

    voiture_exemplaire = models.ForeignKey(
        "voiture_exemplaire.VoitureExemplaire",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="main_oeuvres",
        verbose_name=_("Véhicule"),
    )

    kilometres_chassis = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres chassis")
    )

    # 💰 Prix facturé au client
    taux_horaire = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal("50.00"),
        verbose_name="Taux horaire",
    )



    # ⏱ Temps total en minutes
    temps_minutes = models.PositiveIntegerField(default=0)

    descriptif = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    remarques = models.TextField(
        blank=True,
        null=True
    )

    date = models.DateTimeField(auto_now_add=True)

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)

    # -------------------------
    # TEMPS
    # -------------------------
    @property
    def heures(self):
        return self.temps_minutes // 60

    @property
    def minutes(self):
        return self.temps_minutes % 60

    @property
    def temps_decimal(self):
        return Decimal(self.temps_minutes) / Decimal(60)

    @property
    def temps_display(self):
        return f"{self.heures}h{self.minutes:02d}"

    # -------------------------
    # FACTURATION
    # -------------------------
    @property
    def cout_total(self):
        heures = Decimal(self.temps_minutes or 0) / Decimal("60")
        return (heures * self.taux_horaire).quantize(Decimal("0.01"))

    @property
    def taux_revient_horaire(self):
        """
        Coût de revient horaire du technicien (salaire total employeur / heures prestées),
        repris de sa paie du mois de l'intervention. À défaut : salaire brut / heure.
        """
        from utilisateurs.cout_main_oeuvre import cout_horaire_utilisateur

        if not hasattr(self, "_taux_revient_cache"):
            jour = self.date or self.created_at
            taux = cout_horaire_utilisateur(
                self.utilisateur,
                jour.year if jour else None,
                jour.month if jour else None,
            )
            if not taux:
                taux = getattr(self.utilisateur, "salaire_brut_heure", None) or Decimal("0.00")
            self._taux_revient_cache = Decimal(taux)
        return self._taux_revient_cache

    @property
    def cout_interne(self):
        # Mode multi-mécaniciens : temps de chaque intervenant × son propre coût de revient
        liste = self.liste_intervenants
        if liste:
            return sum((i.cout_interne for i in liste), Decimal("0.00")).quantize(Decimal("0.01"))
        return (self.temps_decimal * self.taux_revient_horaire).quantize(Decimal("0.01"))

    # -------------------------
    # MODE MULTI-MÉCANICIENS
    # -------------------------
    @property
    def liste_intervenants(self):
        if not self.pk:
            return []
        if not hasattr(self, "_intervenants_cache"):
            if "intervenants" in getattr(self, "_prefetched_objects_cache", {}):
                self._intervenants_cache = list(self.intervenants.all())
            else:
                self._intervenants_cache = list(self.intervenants.select_related("utilisateur").all())
            for i in self._intervenants_cache:
                i.main_oeuvre = self
        return self._intervenants_cache

    @property
    def multi_mecaniciens(self):
        return len(self.liste_intervenants) > 0

    @property
    def temps_travaille_minutes(self):
        """Temps cumulé des intervenants (mode multi), sinon le temps de la fiche."""
        liste = self.liste_intervenants
        return sum((i.temps_minutes or 0 for i in liste), 0) if liste else (self.temps_minutes or 0)

    @property
    def temps_travaille_display(self):
        t = self.temps_travaille_minutes
        return f"{t // 60}h{t % 60:02d}"

    @property
    def mecaniciens_display(self):
        liste = self.liste_intervenants
        if not liste:
            return str(self.utilisateur or "")
        return ", ".join(f"{i.nom} ({i.temps_display})" for i in liste)

    def parts(self):
        """
        Répartition par intervenant : [{utilisateur_id, minutes, facture, cout}].
        Le montant facturé est réparti au prorata du temps de chacun ; sans intervenant, une seule part.
        """
        liste = self.liste_intervenants
        if not liste:
            return [{"utilisateur_id": self.utilisateur_id, "minutes": self.temps_minutes or 0,
                     "facture": self.cout_total, "cout": None}]
        total = sum((i.temps_minutes or 0 for i in liste), 0)
        facture = self.cout_total
        parts = []
        for i in liste:
            part = (facture * Decimal(i.temps_minutes or 0) / Decimal(total)).quantize(Decimal("0.01")) if total else Decimal("0.00")
            parts.append({"utilisateur_id": i.utilisateur_id, "minutes": i.temps_minutes or 0, "facture": part,
                          "cout": i.cout_interne})
        return parts



    @property
    def cout_interne_display(self):
        cout = self.cout_interne or Decimal("0.00")
        return f"{cout.quantize(Decimal('0.01'))} €"

    @property
    def prix_facture(self):
        return self.cout_total

    def __str__(self):
        return f"{self.temps_display} - {self.utilisateur}"

class RoleIntervenant(models.TextChoices):
    PRINCIPAL = "principal", _("Mécanicien principal")
    AIDE = "aide", _("Aide / second mécanicien")
    APPRENTI = "apprenti", _("Apprenti")
    CONTROLE = "controle", _("Contrôle (chef mécanicien)")
    DIAGNOSTIC = "diagnostic", _("Diagnostic")


class IntervenantMainDoeuvre(models.Model):
    """Mode multi-mécaniciens : temps passé par chaque mécanicien sur une même fiche main-d'œuvre."""
    main_oeuvre = models.ForeignKey(MainDoeuvre, on_delete=models.CASCADE, related_name="intervenants",
                                    verbose_name=_("Main d'œuvre"))
    utilisateur = models.ForeignKey("utilisateurs.Utilisateur", on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name="interventions_multi", verbose_name=_("Mécanicien"))
    nom_utilisateur = models.CharField(_("Nom"), max_length=200, blank=True)
    role = models.CharField(_("Rôle"), max_length=12, choices=RoleIntervenant.choices, default=RoleIntervenant.AIDE)
    temps_minutes = models.PositiveIntegerField(_("Temps (minutes)"), default=0)
    ordre = models.PositiveSmallIntegerField(default=0)

    class Meta:
        verbose_name = _("Intervenant")
        verbose_name_plural = _("Intervenants")
        ordering = ["ordre", "pk"]

    def __str__(self):
        return f"{self.nom} – {self.temps_display}"

    def save(self, *args, **kwargs):
        if self.utilisateur_id and not self.nom_utilisateur:
            u = self.utilisateur
            self.nom_utilisateur = (f"{u.prenom} {u.nom}".strip() or str(u))[:200]
        super().save(*args, **kwargs)

    @property
    def nom(self):
        if self.utilisateur_id and self.utilisateur:
            return f"{self.utilisateur.prenom} {self.utilisateur.nom}".strip() or str(self.utilisateur)
        return self.nom_utilisateur or "—"

    @property
    def temps_display(self):
        t = self.temps_minutes or 0
        return f"{t // 60}h{t % 60:02d}"

    @property
    def taux_revient_horaire(self):
        from utilisateurs.cout_main_oeuvre import cout_horaire_utilisateur
        if not hasattr(self, "_taux_cache"):
            mo = self.main_oeuvre
            jour = mo.date or mo.created_at
            taux = None
            if self.utilisateur_id:
                taux = cout_horaire_utilisateur(self.utilisateur, jour.year if jour else None, jour.month if jour else None)
                if not taux:
                    taux = getattr(self.utilisateur, "salaire_brut_heure", None)
            self._taux_cache = Decimal(taux or 0)
        return self._taux_cache

    @property
    def cout_interne(self):
        return (Decimal(self.temps_minutes or 0) / Decimal(60) * self.taux_revient_horaire).quantize(Decimal("0.01"))
