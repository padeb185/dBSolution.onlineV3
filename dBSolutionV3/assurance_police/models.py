import uuid
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _





def chemin_document_police(instance, filename):
    """
    Nom de fichier imprévisible, rangé par société : le PDF n'est jamais deviné ni servi directement,
    il passe par la vue protégée « assurance_police:document_pdf ».
    """
    import uuid
    from django.db import connection
    schema = getattr(connection, "schema_name", "") or "public"
    return f"prive/assurances/polices/{schema}/{uuid.uuid4().hex}.pdf"

def chemin_carte_verte(instance, filename):
    """Carte verte : même rangement privé que le PDF de la police (servie par une vue protégée)."""
    import os
    import uuid
    from django.db import connection
    schema = getattr(connection, "schema_name", "") or "public"
    ext = os.path.splitext(filename or "")[1].lower()
    ext = ext if ext in (".pdf", ".jpg", ".jpeg", ".png", ".webp") else ".pdf"
    return f"prive/assurances/cartes_vertes/{schema}/{uuid.uuid4().hex}{ext}"


class AssurancePolice(models.Model):
    FREQUENCE_CHOICES = [
        ('mensuel', _('Mensuel')),
        ('annuel', _('Annuel')),
    ]

    MODE_PAIEMENT_CHOICES = [
        ('virement', _('Virement')),
        ('domiciliation', _('Domiciliation')),
        ('cash', _('Cash')),
        ('carte', _('Carte bancaire')),
    ]

    TYPE_COUVERTURE_CHOICES = [
        ('rc', _('Responsabilité civile')),
        ('mini_omnium', _('Mini-Omnium')),
        ('omnium', _('Omnium complète')),
        ('omnium_financiere', _('Omnium financière')),
    ]



    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    assurance = models.ForeignKey(
        'assurance.Assurance',
        on_delete=models.CASCADE,
        related_name='polices',
        null=True,
        blank=True,
    )

    voiture_exemplaire = models.ForeignKey(
        'voiture_exemplaire.VoitureExemplaire',
        on_delete=models.PROTECT,
        related_name='polices_assurance',
        null=True,
        blank=True,
        verbose_name=_("Véhicule"),
    )
    # Objet assuré : un véhicule OU une remorque
    remorque = models.ForeignKey(
        'voiture_remorque.Remorque',
        on_delete=models.PROTECT,
        related_name='polices_assurance',
        null=True,
        blank=True,
        verbose_name=_("Remorque"),
    )

    societe = models.ForeignKey(
        "societe.Societe",
        on_delete=models.CASCADE,
        related_name="polices_assurance",
        null=True,
        blank=True,
    )



    numero_contrat = models.CharField(max_length=100, unique=True)

    date_debut = models.DateField()
    date_fin = models.DateField(null=True, blank=True)

    prime_mensuelle = models.DecimalField(
        max_digits=10, decimal_places=2,
        validators=[MinValueValidator(0)],
        null=True, blank=True
    )

    prime_annuelle = models.DecimalField(
        max_digits=10, decimal_places=2,
        validators=[MinValueValidator(0)],
        null=True, blank=True
    )

    franchise = models.DecimalField(
        max_digits=10, decimal_places=2,
        validators=[MinValueValidator(0)],
        null=True, blank=True
    )

    franchise_detail = models.CharField(
        _("Détail des franchises"), max_length=255, blank=True, default="",
        help_text=_("Ex. 10 % des dégâts, minimum 250 €, maximum 1 250 € ; franchise vol, bris de vitre…"))

    type_couverture = models.CharField(
        max_length=20,
        choices=TYPE_COUVERTURE_CHOICES,
        default='rc',
        verbose_name=_("Type de couverture")
    )

    bonus_malus = models.IntegerField(null=True, blank=True)

    frequence_paiement = models.CharField(
        max_length=10,
        choices=FREQUENCE_CHOICES,
        default='annuel',
        verbose_name=_("Fréquence de paiement")
    )

    mode_paiement = models.CharField(
        max_length=15,
        choices=MODE_PAIEMENT_CHOICES,
        null=True,
        blank=True,
        verbose_name=_("Mode de paiement")
    )

    courtier = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )

    document_pdf = models.FileField(
        upload_to=chemin_document_police,
        null=True,
        blank=True
    )

    # Carte verte (certificat international d'assurance)
    carte_verte = models.FileField(_("Carte verte (PDF ou photo)"), upload_to=chemin_carte_verte, null=True,
                                   blank=True)
    carte_verte_numero = models.CharField(_("Numéro de la carte verte"), max_length=60, blank=True, default="")
    carte_verte_debut = models.DateField(_("Carte verte valable du"), null=True, blank=True)
    carte_verte_fin = models.DateField(_("Carte verte valable jusqu'au"), null=True, blank=True)

    actif = models.BooleanField(default=True)

    remarques = models.TextField(null=True, blank=True)

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)


    class Meta:
        ordering = ['-date_debut']

    @property
    def objet_assure(self):
        """Véhicule ou remorque assuré."""
        return self.voiture_exemplaire or self.remorque

    @property
    def immatriculation_assuree(self):
        objet = self.objet_assure
        return getattr(objet, "immatriculation", "") or ""
        verbose_name = _("Police d'assurance")
        verbose_name_plural = _("Polices d'assurance")

    def __str__(self):
        return f"{self.numero_contrat} - {self.voiture_exemplaire}"

    # 🔎 PROPRIÉTÉS UTILES

    @property
    def est_expiree(self):
        return self.date_fin and self.date_fin < timezone.now().date()

    @property
    def expire_bientot(self):
        if not self.date_fin:
            return False
        return timezone.now().date() <= self.date_fin <= timezone.now().date() + timezone.timedelta(days=30)

    @property
    def carte_verte_expiree(self):
        return bool(self.carte_verte_fin and self.carte_verte_fin < timezone.now().date())

    @property
    def carte_verte_expire_bientot(self):
        if not self.carte_verte_fin:
            return False
        aujourd_hui = timezone.now().date()
        return aujourd_hui <= self.carte_verte_fin <= aujourd_hui + timezone.timedelta(days=30)

    @staticmethod
    def cout_total_annuel():
        polices = AssurancePolice.objects.filter(actif=True)

        total = 0
        for p in polices:
            if p.prime_annuelle:
                total += p.prime_annuelle
            elif p.prime_mensuelle:
                total += p.prime_mensuelle * 12

        return total

    @staticmethod
    def cout_total_mensuel():
        polices = AssurancePolice.objects.filter(actif=True)

        total = 0
        for p in polices:
            if p.prime_mensuelle:
                total += p.prime_mensuelle
            elif p.prime_annuelle:
                total += p.prime_annuelle / 12

        return total

    @property
    def adresse_assurance(self):
        return self.assurance.adresse if self.assurance else None










class Sinistre(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    police = models.ForeignKey(
        'AssurancePolice',
        on_delete=models.CASCADE,
        related_name='sinistres'
    )

    date_sinistre = models.DateField()
    description = models.TextField()

    montant_estime = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    responsable = models.BooleanField(
        default=True,
        verbose_name=_("Responsable")
    )

    cloture = models.BooleanField(default=False)

    class Meta:
        ordering = ['-date_sinistre']
        verbose_name = _("Sinistre")
        verbose_name_plural = _("Sinistres")

    def __str__(self):
        return f"Sinistre {self.date_sinistre} - {self.police.numero_contrat}"





def cout_total_annuel():
    polices = AssurancePolice.objects.filter(actif=True)

    total = 0
    for p in polices:
        if p.prime_annuelle:
            total += p.prime_annuelle
        elif p.prime_mensuelle:
            total += p.prime_mensuelle * 12
    return total

