"""
Usinage moteur : travaux de rectification confiés à l'atelier d'usinage (rectifieur).

- Culasse : planage, sièges et guides de soupapes, rectification / rodage des soupapes, épreuve d'étanchéité…
- Bas moteur : alésage / réalésage, honage, chemisage (nouvelles chemises), surfaçage du bloc,
  alésage en ligne des paliers, rectification du vilebrequin…
- Pistons et embiellage : pistons à la cote, segments, axes, appariement, pesée, bielles…

Chaque opération porte une cote / valeur (mm), un statut (à faire / fait), une quantité et un prix
→ chiffrage. Les cotes globales (alésage d'origine / final, course, planages) donnent la cylindrée
avant / après et des points d'attention pour le remontage.
"""
from decimal import Decimal, ROUND_HALF_UP

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

from core.pays import pays_tenant_defaut
from maintenance.choices import FabricantPiece, TAUX_HORAIRE_CHOICES, TVAConfig
from maintenance.models import Maintenance
from utils.mixin import TechnicienMixin

CENTIME = Decimal("0.01")


class ZoneUsinage(models.TextChoices):
    CULASSE = "CULASSE", _("Culasse")
    BAS_MOTEUR = "BAS_MOTEUR", _("Bas moteur")
    PISTON = "PISTON", _("Pistons et embiellage")


# (zone, [(code, libellé), …]) — l'ordre est celui proposé dans le formulaire
OPERATIONS = {
    ZoneUsinage.CULASSE: [
        ("CU_NETTOYAGE", _("Nettoyage / décalaminage / microbillage")),
        ("CU_CONTROLE_FISSURES", _("Contrôle des fissures (ressuage / magnétoscopie)")),
        ("CU_EPREUVE", _("Épreuve d'étanchéité (test de pression)")),
        ("CU_CONTROLE_PLANEITE", _("Contrôle de planéité")),
        ("CU_PLANAGE", _("Planage / surfaçage de la culasse")),
        ("CU_SIEGES_RECTIF", _("Rectification des sièges de soupapes")),
        ("CU_SIEGES_REMPL", _("Remplacement des sièges de soupapes")),
        ("CU_GUIDES_REMPL", _("Remplacement des guides de soupapes")),
        ("CU_GUIDES_ALESAGE", _("Alésage des guides de soupapes")),
        ("CU_SOUPAPES_RECTIF", _("Rectification des soupapes")),
        ("CU_SOUPAPES_REMPL", _("Remplacement des soupapes")),
        ("CU_RODAGE", _("Rodage des soupapes")),
        ("CU_JOINTS_QUEUE", _("Joints de queue de soupapes")),
        ("CU_RESSORTS", _("Contrôle / remplacement des ressorts")),
        ("CU_PALIERS_AAC", _("Alésage des paliers d'arbre à cames")),
        ("CU_AAC_RECTIF", _("Rectification de l'arbre à cames")),
        ("CU_FILETAGES", _("Reprise de filetages (inserts)")),
        ("CU_SOUDURE", _("Soudure / réparation de fissure")),
        ("CU_CONDUITS", _("Reprise / polissage des conduits")),
        ("CU_CHAMBRES", _("Égalisation des volumes de chambres")),
        ("CU_ASSEMBLAGE", _("Assemblage de la culasse / réglage du jeu aux soupapes")),
        ("CU_AUTRE", _("Autre opération culasse")),
    ],
    ZoneUsinage.BAS_MOTEUR: [
        ("BM_NETTOYAGE", _("Nettoyage / dégraissage du bloc")),
        ("BM_CONTROLE_FISSURES", _("Contrôle des fissures du bloc")),
        ("BM_ALESAGE", _("Alésage des cylindres")),
        ("BM_REALESAGE", _("Réalésage à la cote de réparation")),
        ("BM_HONAGE", _("Honage des cylindres")),
        ("BM_CHEMISAGE", _("Chemisage (pose de nouvelles chemises sèches)")),
        ("BM_CHEMISES_HUMIDES", _("Remplacement des chemises humides / joints d'embase")),
        ("BM_DEPASSEMENT_CHEMISES", _("Réglage du dépassement des chemises")),
        ("BM_SURFACAGE", _("Surfaçage du plan de joint du bloc")),
        ("BM_LIGNE_PALIERS", _("Alésage en ligne des paliers de vilebrequin")),
        ("BM_VILEBREQUIN_CONTROLE", _("Contrôle / redressage du vilebrequin")),
        ("BM_VILEBREQUIN_RECTIF", _("Rectification du vilebrequin")),
        ("BM_COUSSINETS_PALIERS", _("Coussinets de paliers à la cote")),
        ("BM_EQUILIBRAGE", _("Équilibrage de l'embiellage / du vilebrequin")),
        ("BM_VOLANT", _("Rectification du volant moteur")),
        ("BM_BOUCHONS", _("Remplacement des bouchons de dessablage")),
        ("BM_FILETAGES", _("Reprise de filetages (inserts)")),
        ("BM_AUTRE", _("Autre opération bas moteur")),
    ],
    ZoneUsinage.PISTON: [
        ("PI_PISTONS", _("Pistons neufs (cote de réparation)")),
        ("PI_SEGMENTS", _("Segments")),
        ("PI_JEU_COUPE", _("Ajustage du jeu à la coupe des segments")),
        ("PI_AXES", _("Axes de piston / circlips")),
        ("PI_APPARIEMENT", _("Appariement pistons / cylindres (jeu)")),
        ("PI_DEPASSEMENT", _("Mesure du dépassement des pistons")),
        ("PI_PESEE", _("Pesée / égalisation des masses pistons-bielles")),
        ("PI_BIELLES_CONTROLE", _("Contrôle / redressage des bielles")),
        ("PI_BAGUES", _("Remplacement des bagues de pied de bielle")),
        ("PI_TETES_BIELLES", _("Rectification des têtes de bielles")),
        ("PI_COUSSINETS_BIELLES", _("Coussinets de bielles à la cote")),
        ("PI_REVETEMENT", _("Revêtement des pistons (jupe / tête)")),
        ("PI_AUTRE", _("Autre opération pistons / embiellage")),
    ],
}
OPERATIONS_CHOICES = [(zone.label, ops) for zone, ops in OPERATIONS.items()]
ZONE_DE_OPERATION = {code: zone for zone, ops in OPERATIONS.items() for code, _l in ops}
OPERATIONS_AUTRES = {"CU_AUTRE", "BM_AUTRE", "PI_AUTRE"}


class MotifUsinage(models.TextChoices):
    REFECTION = "REFECTION", _("Réfection (usure, consommation d'huile, kilométrage)")
    CASSE = "CASSE", _("Réparation suite à une casse")
    PREPARATION = "PREPARATION", _("Préparation / augmentation de cylindrée")
    CONTROLE = "CONTROLE", _("Contrôle avant remontage")
    AUTRE = "AUTRE", _("Autre")


class StatutOperation(models.TextChoices):
    A_FAIRE = "A_FAIRE", _("À faire")
    FAIT = "FAIT", _("Fait")


def _cylindree(alesage, course, n):
    if not (alesage and course and n):
        return None
    from maintenance.autres_interventions.moteur.metrologie_moteur.models import calcul_cylindree
    return calcul_cylindree(alesage, course, None, n)[2]


class UsinageMoteur(TechnicienMixin, models.Model):

    pays = models.CharField(max_length=5, choices=TVAConfig.PAYS_CHOICES, default=pays_tenant_defaut, verbose_name=_("Pays"))

    maintenance = models.ForeignKey(Maintenance, on_delete=models.CASCADE, related_name="usinage_moteur", null=True, blank=True)
    # Moteur monté sur le véhicule au moment de l'intervention (l'historique suit le moteur)
    moteur_lie = models.ForeignKey(
        "voiture_moteur.MoteurVoiture",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="interventions_%(app_label)s",
        verbose_name=_("Moteur"),
    )
    voiture_exemplaire = models.ForeignKey(
        "voiture_exemplaire.VoitureExemplaire", on_delete=models.CASCADE, related_name="usinage_moteur", null=True, blank=True
    )
    casse_liee = models.ForeignKey(
        "casse_moteur.CasseMoteur", on_delete=models.SET_NULL, null=True, blank=True, related_name="usinages",
        verbose_name=_("Casse moteur liée"),
    )

    # -------------------------
    # KILOMÉTRAGES
    # -------------------------
    kilometres_chassis = models.PositiveIntegerField(default=0, null=True, blank=True, verbose_name=_("Kilomètres chassis"))
    kilometres_rollback = models.PositiveIntegerField(default=0, null=True, blank=True, editable=False, verbose_name=_("Kilomètres rollback"))
    kilometres_boite = models.PositiveIntegerField(default=0, null=True, blank=True)
    kilometres_boite_rollback = models.PositiveIntegerField(default=0, null=True, blank=True, verbose_name=_("Kilomètres rollback boite"))
    kilometres_moteur = models.PositiveIntegerField(default=0, null=True, blank=True)
    kilometres_moteur_rollback = models.PositiveIntegerField(default=0, null=True, blank=True, verbose_name=_("Kilomètres rollback moteur"))
    kilometres_embrayage = models.PositiveIntegerField(default=0, null=True, blank=True)
    kilometres_embrayage_rollback = models.PositiveIntegerField(default=0, null=True, blank=True, verbose_name=_("Kilomètres rollback embrayage"))

    kilometrage_usinage = models.PositiveIntegerField(verbose_name=_("Kilométrage de l'intervention"))
    kilometrage_variation = models.PositiveIntegerField(default=0, editable=False, verbose_name=_("Variation du kilométrage"))

    # -------------------------
    # ATELIER D'USINAGE
    # -------------------------
    motif = models.CharField(max_length=15, choices=MotifUsinage.choices, default=MotifUsinage.REFECTION, verbose_name=_("Motif"))
    atelier_usinage = models.CharField(max_length=150, blank=True, verbose_name=_("Atelier d'usinage / rectifieur"))
    reference_devis = models.CharField(max_length=80, blank=True, verbose_name=_("Référence devis / facture"))
    date_depot = models.DateField(null=True, blank=True, verbose_name=_("Date de dépôt"))
    date_retour = models.DateField(null=True, blank=True, verbose_name=_("Date de retour"))

    # -------------------------
    # COTES
    # -------------------------
    nombre_cylindres = models.PositiveSmallIntegerField(
        default=4, validators=[MinValueValidator(1), MaxValueValidator(16)], verbose_name=_("Nombre de cylindres"),
    )
    alesage_origine_mm = models.DecimalField(max_digits=7, decimal_places=3, null=True, blank=True,
                                             verbose_name=_("Alésage d'origine (mm)"))
    alesage_final_mm = models.DecimalField(max_digits=7, decimal_places=3, null=True, blank=True,
                                           verbose_name=_("Alésage après usinage (mm)"))
    course_mm = models.DecimalField(max_digits=7, decimal_places=3, null=True, blank=True, verbose_name=_("Course (mm)"))
    planage_culasse_mm = models.DecimalField(max_digits=5, decimal_places=3, null=True, blank=True,
                                             verbose_name=_("Matière enlevée au planage de la culasse (mm)"))
    planage_bloc_mm = models.DecimalField(max_digits=5, decimal_places=3, null=True, blank=True,
                                          verbose_name=_("Matière enlevée au surfaçage du bloc (mm)"))
    epaisseur_joint_culasse_mm = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True,
                                                     verbose_name=_("Épaisseur du joint de culasse monté (mm)"))
    cote_vilebrequin = models.CharField(max_length=30, blank=True, verbose_name=_("Cote de rectification du vilebrequin"),
                                        help_text=_("Ex. : -0,25 mm (tourillons) / -0,25 mm (manetons)"))

    remarques = models.TextField(verbose_name=_("Remarques"), blank=True, null=True)

    TAG_CHOICES = [("VERT", _("Vert")), ("JAUNE", _("Jaune")), ("ROUGE", _("Rouge"))]
    tag = models.CharField(max_length=10, choices=TAG_CHOICES, default="JAUNE", verbose_name=_("État visuel / Tag"))

    tech_technicien = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
                                        verbose_name=_("Technicien"), related_name="usinage_moteur")
    tech_nom_technicien = models.CharField(_("Nom du technicien"), max_length=255, blank=True)
    tech_role_technicien = models.CharField(_("Rôle du technicien"), max_length=255, blank=True)
    tech_societe = models.ForeignKey("societe.Societe", on_delete=models.SET_NULL, null=True, blank=True,
                                     verbose_name=_("Société"), related_name="usinage_moteur")

    taux_horaire = models.DecimalField(max_digits=10, decimal_places=2, choices=TAUX_HORAIRE_CHOICES,
                                       default=Decimal("50.00"), verbose_name=_("Taux horaire"))
    main_oeuvre = models.ForeignKey("maindoeuvre.MainDoeuvre", on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name="usinage_moteur", verbose_name=_("Main d'oeuvre"))

    date = models.DateTimeField(auto_now_add=True, verbose_name=_("Date"))
    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)

    class Meta:
        verbose_name = _("Usinage moteur")
        verbose_name_plural = _("Usinages moteur")

    def __str__(self):
        return f"Usinage moteur - {self.voiture_exemplaire}"

    def assign_technicien(self, user):
        self.tech_technicien = user
        self.tech_nom_technicien = f"{user.prenom} {user.nom}"
        self.tech_role_technicien = user.role
        self.tech_societe = user.societe

    def clean(self):
        super().clean()
        if self.voiture_exemplaire and self.kilometrage_usinage is not None:
            if self.kilometrage_usinage < (self.voiture_exemplaire.kilometres_chassis or 0):
                raise ValidationError({
                    "kilometrage_usinage": _("Le kilométrage ne peut pas être inférieur au kilométrage du véhicule.")
                })
        if self.date_depot and self.date_retour and self.date_retour < self.date_depot:
            raise ValidationError({"date_retour": _("La date de retour précède la date de dépôt.")})

    # -------------------------
    # COTES / CALCULS
    # -------------------------
    @property
    def cylindree_origine(self):
        return _cylindree(self.alesage_origine_mm, self.course_mm, self.nombre_cylindres)

    @property
    def cylindree_finale(self):
        return _cylindree(self.alesage_final_mm or self.alesage_origine_mm, self.course_mm, self.nombre_cylindres)

    @property
    def surcote_alesage_mm(self):
        if self.alesage_origine_mm and self.alesage_final_mm:
            return (self.alesage_final_mm - self.alesage_origine_mm).quantize(Decimal("0.001"))
        return None

    @property
    def planage_total_mm(self):
        t = (self.planage_culasse_mm or 0) + (self.planage_bloc_mm or 0)
        return Decimal(t) if t else None

    @property
    def duree_immobilisation_jours(self):
        if self.date_depot and self.date_retour:
            return (self.date_retour - self.date_depot).days
        return None

    def codes_operations(self):
        return {o.operation for o in self.operations.all()} if self.pk else set()

    @property
    def points_attention(self):
        """Contrôles à prévoir au remontage, déduits des cotes et des opérations."""
        p = []
        codes = self.codes_operations()
        if self.planage_total_mm or codes & {"CU_PLANAGE", "BM_SURFACAGE"}:
            p.append(_("Planage / surfaçage : contrôler le dépassement des pistons et le jeu piston-soupapes, "
                       "choisir l'épaisseur du joint de culasse en conséquence (le taux de compression augmente) "
                       "et vérifier le calage de la distribution."))
        s = self.surcote_alesage_mm
        if (s and s > 0) or codes & {"BM_REALESAGE", "BM_ALESAGE"}:
            p.append(_("Réalésage : pistons et segments à la cote de réparation ; contrôler le jeu piston / cylindre "
                       "et le jeu à la coupe des segments ; honage obligatoire après alésage."))
        if codes & {"BM_CHEMISAGE", "BM_CHEMISES_HUMIDES"}:
            p.append(_("Chemises : contrôler le dépassement des chemises avant la pose du joint de culasse."))
        if self.cote_vilebrequin or codes & {"BM_VILEBREQUIN_RECTIF", "BM_LIGNE_PALIERS", "PI_TETES_BIELLES"}:
            p.append(_("Vilebrequin / paliers rectifiés : coussinets à la sous-cote, contrôle des jeux "
                       "(Plastigage ou comparateur) et du jeu axial."))
        if codes & {"CU_SIEGES_RECTIF", "CU_SIEGES_REMPL", "CU_SOUPAPES_RECTIF", "CU_SOUPAPES_REMPL"}:
            p.append(_("Sièges / soupapes rectifiés : contrôler la hauteur de queue des soupapes et régler le jeu "
                       "aux soupapes ; prévoir un test d'étanchéité des soupapes."))
        if codes & {"BM_EQUILIBRAGE", "PI_PESEE"} or (s and s > 0):
            p.append(_("Pistons changés : vérifier l'égalité des masses pistons-bielles."))
        if codes:
            p.append(_("Remontage : nettoyage soigné des canalisations d'huile, joints neufs, rodage moteur."))
        return p

    # -------------------------
    # RAPPORT / CHIFFRAGE
    # -------------------------
    def generer_rapport_remplacement(self):
        lignes = []
        total = Decimal("0.00")
        if not self.pk:
            return {"lignes": lignes, "total_general": total}
        for o in self.operations.all():
            quantite = Decimal(str(o.quantite or 0))
            prix = Decimal(str(o.prix or 0))
            if quantite <= 0:
                continue
            ligne_total = (prix * quantite).quantize(CENTIME, rounding=ROUND_HALF_UP)
            total += ligne_total
            lignes.append({
                "champ": o.libelle,
                "code": o.operation,
                "etat": o.statut,
                "etat_label": o.get_statut_display(),
                "fabricant": o.fabricant,
                "fabricant_label": o.get_fabricant_display() if o.fabricant and o.fabricant != FabricantPiece.CHOISIR else "",
                "prix": prix,
                "quantite": quantite,
                "total": ligne_total,
            })
        return {"lignes": lignes, "total_general": total}

    @property
    def zones_operations(self):
        """[{zone, libelle, operations, total}] pour les zones ayant au moins une opération."""
        if not self.pk:
            return []
        ops = list(self.operations.all())
        res = []
        for zone in ZoneUsinage:
            lignes = [o for o in ops if o.zone == zone]
            if lignes:
                res.append({"zone": zone, "libelle": zone.label, "operations": lignes,
                            "total": sum((o.total for o in lignes), Decimal("0.00"))})
        return res

    # -------------------------
    # SAVE
    # -------------------------
    def save(self, *args, **kwargs):
        if not self.tech_technicien_id and hasattr(self, "_user"):
            self.assign_technicien(self._user)

        voiture = None
        if self.voiture_exemplaire_id:
            voiture = type(self.voiture_exemplaire).objects.get(pk=self.voiture_exemplaire_id)

        if self.kilometrage_usinage is not None:
            self.kilometrage_variation = max(self.kilometrage_usinage - (self.kilometres_chassis or 0), 0)
        else:
            self.kilometrage_variation = 0

        if self.main_oeuvre_id and self.voiture_exemplaire_id:
            self.main_oeuvre.descriptif = _("Usinage moteur") + " " + str(self.voiture_exemplaire)
            self.main_oeuvre.save(update_fields=["descriptif"])

        if self.maintenance_id and self.voiture_exemplaire_id:
            self.maintenance.type_maintenance = Maintenance.TypeMaintenance.USINAGE_MOTEUR
            self.maintenance.voiture_exemplaire = self.voiture_exemplaire
            if self.kilometrage_usinage is not None:
                self.maintenance.kilometres_chassis = self.kilometrage_usinage
            self.maintenance.save(update_fields=["type_maintenance", "voiture_exemplaire", "kilometres_chassis"])

        super().save(*args, **kwargs)

        # Ne jamais faire redescendre le kilométrage général du véhicule
        if voiture is not None and self.kilometrage_usinage is not None:
            if int(self.kilometrage_usinage) >= int(voiture.kilometres_chassis or 0):
                voiture.kilometres_chassis = int(self.kilometrage_usinage)
                voiture.save(update_fields=["kilometres_chassis"])

    # -------------------------
    # MAIN-D'ŒUVRE
    # -------------------------
    @property
    def temps_main_oeuvre_display(self):
        if not self.main_oeuvre:
            return "0h00"
        heures, minutes = divmod(self.main_oeuvre.temps_minutes or 0, 60)
        return f"{heures}h{minutes:02d}"

    @property
    def taux_horaire_main_oeuvre(self):
        if self.main_oeuvre and self.main_oeuvre.taux_horaire is not None:
            return self.main_oeuvre.taux_horaire
        return Decimal("0.00")

    @property
    def cout_main_oeuvre(self):
        if not self.main_oeuvre:
            return Decimal("0.00")
        cout = (Decimal(str(self.main_oeuvre.temps_minutes or 0)) / Decimal("60")
                * Decimal(str(self.main_oeuvre.taux_horaire or 0)))
        return cout.quantize(CENTIME, rounding=ROUND_HALF_UP)

    @property
    def total_general_avec_main_oeuvre(self):
        return (self.generer_rapport_remplacement()["total_general"] + self.cout_main_oeuvre).quantize(
            CENTIME, rounding=ROUND_HALF_UP)


# =====================================================================
# OPÉRATIONS D'USINAGE
# =====================================================================
class OperationUsinage(models.Model):
    usinage = models.ForeignKey(UsinageMoteur, on_delete=models.CASCADE, related_name="operations",
                                verbose_name=_("Usinage moteur"))
    zone = models.CharField(max_length=15, choices=ZoneUsinage.choices, editable=False, verbose_name=_("Zone"))
    operation = models.CharField(max_length=30, choices=OPERATIONS_CHOICES, verbose_name=_("Opération"))
    precision = models.CharField(max_length=150, blank=True, verbose_name=_("Précision"))
    cylindre = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name=_("Cylindre n°"),
                                                help_text=_("Vide : tous les cylindres / pièce commune."))
    cote_mm = models.DecimalField(max_digits=7, decimal_places=3, null=True, blank=True,
                                  verbose_name=_("Cote / valeur (mm)"))
    statut = models.CharField(max_length=10, choices=StatutOperation.choices, default=StatutOperation.FAIT,
                              verbose_name=_("Statut"))
    fabricant = models.CharField(max_length=30, choices=FabricantPiece.choices, default=FabricantPiece.CHOISIR,
                                 blank=True, verbose_name=_("Fabricant"))
    quantite = models.PositiveIntegerField(default=1, verbose_name=_("Quantité"))
    prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix HTVA"))
    ordre = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["zone", "ordre", "id"]
        verbose_name = _("Opération d'usinage")
        verbose_name_plural = _("Opérations d'usinage")

    def save(self, *args, **kwargs):
        self.zone = ZONE_DE_OPERATION.get(self.operation, self.zone or ZoneUsinage.CULASSE)
        super().save(*args, **kwargs)

    @property
    def libelle(self):
        base = self.precision if self.operation in OPERATIONS_AUTRES and self.precision else self.get_operation_display()
        if self.precision and self.operation not in OPERATIONS_AUTRES:
            base = f"{base} ({self.precision})"
        if self.cylindre:
            base = f"{base} – {_('cyl.')} {self.cylindre}"
        if self.cote_mm is not None:
            base = f"{base} – {self.cote_mm.normalize():f} mm"
        return base

    @property
    def total(self):
        return (Decimal(str(self.prix or 0)) * Decimal(self.quantite or 0)).quantize(CENTIME, rounding=ROUND_HALF_UP)

    def __str__(self):
        return self.libelle
