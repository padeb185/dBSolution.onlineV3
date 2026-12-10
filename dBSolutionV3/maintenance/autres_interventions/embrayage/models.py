from decimal import ROUND_HALF_UP, Decimal
from django.conf import settings
from django.core.validators import StepValueValidator
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.translation import gettext_lazy as _
from core.pays import pays_tenant_defaut
from maintenance.choices import FabricantLubrifiant, RouesSerrageEtat, TAUX_HORAIRE_CHOICES, FabricantEmbrayage, \
    FabricantJointSpi, TVAConfig, FabricantPiece
from maintenance.entretien.models import LiquideFreinsQualite
from maintenance.models import Maintenance
from maintenance.services import sync_maintenance
from utils.mixin import TechnicienMixin





class EtatOKNotOK(models.TextChoices):
    OK = "OK", _("OK")
    NOT_OK = "NOT_OK", _("A Remplacer")
    REMPLACE = "REMPLACE", _("Remplacé")




class TypeEmbrayageBoite(models.TextChoices):
    """Type d'embrayage selon la boîte du véhicule : décide des pièces proposées dans le formulaire."""
    MANUEL = "MANUEL", _("Boîte manuelle (mono-disque)")
    ROBOTISE = "ROBOTISE", _("Boîte robotisée (embrayage piloté par actionneur)")
    DOUBLE_SEC = "DOUBLE_SEC", _("Double embrayage à sec (DSG DQ200, EDC, Powershift…)")
    DOUBLE_HUILE = "DOUBLE_HUILE", _("Embrayages à bain d'huile (DSG DQ250/381, S tronic, PDK, Multitronic…)")
    SANS = "SANS", _("Boîte automatique sans embrayage (convertisseur de couple, CVT, réducteur)")


# Pièces des boîtes robotisées et à double embrayage (rapport de remplacement)
PIECES_BOITE_AUTO = ("double_embrayage", "butees_k1_k2", "actionneur_embrayage", "huile_boite_dct",
                     "filtre_huile_dct")


class EtatApprentissage(models.TextChoices):
    A_FAIRE = "A_FAIRE", _("À faire")
    FAIT = "FAIT", _("Fait")
    NON_REQUIS = "NON_REQUIS", _("Non requis")


class Embrayage(TechnicienMixin, models.Model):


    pays = models.CharField(
        max_length=5,
        choices=TVAConfig.PAYS_CHOICES,
        default=pays_tenant_defaut,
        verbose_name=_("Pays"),
    )
    # -------------------------
    # RELATIONS
    # -------------------------
    maintenance = models.ForeignKey(
        Maintenance,
        on_delete=models.CASCADE,
        related_name="embrayage",
        null=True,
        blank=True
    )


    voiture_exemplaire = models.ForeignKey(
        "voiture_exemplaire.VoitureExemplaire",
        on_delete=models.CASCADE,
        related_name="embrayage",
        null=True,
        blank=True
    )

    # Boîte montée sur le véhicule au moment de l'intervention (l'historique suit la boîte)
    boite_liee = models.ForeignKey(
        "voiture_boite.VoitureBoite",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="interventions_%(app_label)s",
        verbose_name=_("Boîte de vitesses"),
    )

    kilometres_chassis = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name= _("Kilomètres chassis")
    )

    kilometres_rollback = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        editable=False,
        verbose_name=_("Kilomètres rollback")
    )

    kilometres_remplacement_embrayage = models.PositiveIntegerField(
        default=0,
        null=True,
        blank=True,
        verbose_name=_("Kilomètres au moment du remplacement")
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

    # -------------------------
    # INFOS
    # -------------------------
    kilometrage_embrayage = models.PositiveIntegerField(
        verbose_name= _("Kilométrage du contrôle de l'embrayage")
    )

    kilometrage_variation = models.PositiveIntegerField(
        default=0,
        editable=False,
        verbose_name=_("Variation du kilométrage"),
    )


    # -------------------------
    # PIECES
    # -------------------------
    def piece_fields(prefix):
        return {
            f"{prefix}": models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK),
            f"{prefix}_prix": models.DecimalField(max_digits=10, decimal_places=2, default=0),
            f"{prefix}_quantite": models.IntegerField(default=0),
        }





    disque_embrayage = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK,verbose_name=_("Disque d'embrayage"))
    disque_embrayage_fabricant = models.CharField(max_length=25, choices=FabricantEmbrayage.choices,default=FabricantEmbrayage.CHOISIR, verbose_name=_("Fabricant"), blank=True)
    disque_embrayage_quantite = models.PositiveIntegerField(default=0, verbose_name=_("Quantité"))
    disque_embrayage_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA"))



    mecanisme_embrayage = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK,verbose_name=_("Plateau de pression"))
    mecanisme_embrayage_fabricant = models.CharField(max_length=25, choices=FabricantEmbrayage.choices,default=FabricantEmbrayage.CHOISIR, verbose_name=_("Fabricant"), blank=True)
    mecanisme_embrayage_quantite = models.PositiveIntegerField(default=0, verbose_name=_("Quantité"))
    mecanisme_embrayage_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA"))



    butee_embrayage = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK,verbose_name=_("Butée d'embrayage"))
    butee_embrayage_fabricant = models.CharField(max_length=25, choices=FabricantEmbrayage.choices,default=FabricantEmbrayage.CHOISIR, verbose_name=_("Fabricant"), blank=True)
    butee_embrayage_quantite = models.PositiveIntegerField(default=0, verbose_name=_("Quantité"))
    butee_embrayage_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA"))



    fourchette_embrayage = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK,verbose_name=_("Fourchette d'embrayage"))
    fourchette_embrayage_fabricant = models.CharField(max_length=25, choices=FabricantEmbrayage.choices,default=FabricantEmbrayage.CHOISIR, verbose_name=_("Fabricant"), blank=True)
    fourchette_embrayage_quantite = models.PositiveIntegerField(default=0, verbose_name=_("Quantité"))
    fourchette_embrayage_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA"))



    guide_butee = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK,verbose_name=_("Guide de la butée"))
    guide_butee_fabricant = models.CharField(max_length=25, choices=FabricantEmbrayage.choices,default=FabricantEmbrayage.CHOISIR, verbose_name=_("Fabricant"), blank=True)
    guide_butee_quantite = models.PositiveIntegerField(default=0, verbose_name=_("Quantité"))
    guide_butee_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA"))



    volant_moteur = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK,verbose_name=_("Volant moteur"))
    volant_moteur_fabricant = models.CharField(max_length=25, choices=FabricantEmbrayage.choices,default=FabricantEmbrayage.CHOISIR, verbose_name=_("Fabricant"), blank=True)
    volant_moteur_quantite = models.PositiveIntegerField(default=0, verbose_name=_("Quantité"))
    volant_moteur_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA"))



    joint_spi_vilebrequin = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK,verbose_name=_("Joint spi vilebrequin"))
    joint_spi_vilebrequin_fabricant = models.CharField(max_length=25, choices=FabricantJointSpi.choices,default=FabricantJointSpi.CHOISIR, verbose_name=_("Fabricant"), blank=True)
    joint_spi_vilebrequin_quantite = models.PositiveIntegerField(default=0, verbose_name=_("Quantité"))
    joint_spi_vilebrequin_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA"))



    joint_spi_boite = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK,verbose_name=_("Joint spi vilebrequin"))
    joint_spi_boite_fabricant = models.CharField(max_length=25, choices=FabricantJointSpi.choices, default=FabricantJointSpi.CHOISIR, verbose_name=_("Fabricant"),blank=True)
    joint_spi_boite_quantite = models.PositiveIntegerField(default=0, verbose_name=_("Quantité"))
    joint_spi_boite_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0,verbose_name=_("Prix d'achat HTVA"))



    liquide_frein = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK,
                                          verbose_name=_("État liquide de frein"))
    liquide_frein_fabricant = models.CharField(
        max_length=25,
        choices=FabricantLubrifiant.choices,
        default=FabricantLubrifiant.CHOISIR,
        verbose_name=_("Fabricant du liquide de frein")
    )
    liquide_frein_specif = models.CharField(
        max_length=100, choices=LiquideFreinsQualite.choices,
        default=LiquideFreinsQualite.DOT4, blank=True,
        verbose_name=_("Spécification liquide de frein")
    )
    liquide_frein_quantite = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        default=0.0,
        null=True,
        blank=True,
        verbose_name=_("Quantité liquide de frein (L)"),
        validators=[StepValueValidator(0.1)],
    )

    liquide_frein_prix = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name=_("Prix d'achat du liquide HTVA")
    )




    # ======================================================
    # BOÎTES AUTOMATIQUES : robotisée et double embrayage
    # ======================================================
    type_embrayage_boite = models.CharField(_("Type d'embrayage"), max_length=20, choices=TypeEmbrayageBoite.choices,
                                            default=TypeEmbrayageBoite.MANUEL)

    # --- Double embrayage (K1 / K2) ---
    double_embrayage = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK, verbose_name=_("Double embrayage (K1 / K2)"))
    double_embrayage_fabricant = models.CharField(max_length=25, choices=FabricantEmbrayage.choices, default=FabricantEmbrayage.CHOISIR, verbose_name=_("Fabricant"))
    double_embrayage_quantite = models.PositiveIntegerField(default=0, verbose_name=_("Quantité"))
    double_embrayage_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA"))

    # --- Butées et leviers K1 / K2 (double embrayage à sec) ---
    butees_k1_k2 = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK, verbose_name=_("Butées et leviers K1 / K2"))
    butees_k1_k2_fabricant = models.CharField(max_length=25, choices=FabricantEmbrayage.choices, default=FabricantEmbrayage.CHOISIR, verbose_name=_("Fabricant"))
    butees_k1_k2_quantite = models.PositiveIntegerField(default=0, verbose_name=_("Quantité"))
    butees_k1_k2_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA"))

    # --- Actionneur d'embrayage / mécatronique (robotisée, double embrayage) ---
    actionneur_embrayage = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK, verbose_name=_("Actionneur d'embrayage / mécatronique"))
    actionneur_embrayage_fabricant = models.CharField(max_length=25, choices=FabricantEmbrayage.choices, default=FabricantEmbrayage.CHOISIR, verbose_name=_("Fabricant"))
    actionneur_embrayage_quantite = models.PositiveIntegerField(default=0, verbose_name=_("Quantité"))
    actionneur_embrayage_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA"))

    # --- Huile et filtre de boîte (embrayages à bain d'huile) ---
    huile_boite_dct = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK, verbose_name=_("Huile de boîte (embrayages à bain d'huile)"))
    huile_boite_dct_fabricant = models.CharField(max_length=25, choices=FabricantLubrifiant.choices, default=FabricantLubrifiant.CHOISIR, verbose_name=_("Fabricant de l'huile"))
    huile_boite_dct_quantite = models.DecimalField(max_digits=5, decimal_places=2, default=0, verbose_name=_("Quantité d'huile (L)"), validators=[StepValueValidator(0.1)])
    huile_boite_dct_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA par litre"))

    filtre_huile_dct = models.CharField(max_length=25, choices=EtatOKNotOK.choices, default=EtatOKNotOK.OK, verbose_name=_("Filtre à huile de boîte"))
    filtre_huile_dct_fabricant = models.CharField(max_length=25, choices=FabricantPiece.choices, default=FabricantPiece.CHOISIR, verbose_name=_("Fabricant"))
    filtre_huile_dct_quantite = models.PositiveIntegerField(default=0, verbose_name=_("Quantité"))
    filtre_huile_dct_prix = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name=_("Prix d'achat HTVA"))

    # --- Apprentissage des embrayages (outil de diagnostic) ---
    apprentissage_embrayage = models.CharField(
        _("Apprentissage / adaptation des embrayages"), max_length=12, choices=EtatApprentissage.choices,
        default=EtatApprentissage.NON_REQUIS,
        help_text=_("Réglage de base / adaptation au diagnostic après remplacement de l'embrayage ou de "
                    "l'actionneur (point de patinage, course des embrayages)."))

    serrage_roues = models.CharField(max_length=25, choices=RouesSerrageEtat.choices, default=RouesSerrageEtat.A_FAIRE,verbose_name=_("Serrage des roues"))

    remarques = models.TextField(
        verbose_name=_("Remarques"),
        blank=True,
        null=True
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

    main_oeuvre = models.ForeignKey(
        "maindoeuvre.MainDoeuvre",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="embrayage",
        verbose_name=_("Main d'oeuvre")
    )

    # Technicien qui fait le checkup (toujours l'utilisateur courant)
    tech_technicien = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("Technicien"),
        related_name="embrayage"
    )

    tech_nom_technicien = models.CharField(
        _("Nom du technicien"),
        max_length=255,
        blank=True
    )

    tech_role_technicien = models.CharField(
        _("Rôle du technicien"),
        max_length=255,
        blank=True
    )

    tech_societe = models.ForeignKey(
        "societe.Societe",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("Société"),
        related_name="embrayage"
    )

    taux_horaire = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        choices=TAUX_HORAIRE_CHOICES,
        default=Decimal("50.00"),
        verbose_name=_("Taux horaire"),
    )
    # --- Date d'enregistrement ---
    date = models.DateTimeField(auto_now_add=True, verbose_name=_("Date"))

    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)


    def assign_technicien(self, user):
        self.tech_technicien = user
        self.tech_nom_technicien = f"{user.prenom} {user.nom}"
        self.tech_role_technicien = user.role
        self.tech_societe = user.societe

    class Meta:
        verbose_name = _("Embrayage")
        verbose_name_plural = _("Embrayages")

    def __str__(self):
        return f"Remplacement embrayage - {self.voiture_exemplaire} {self.date}"

    def clean(self):
        super().clean()
        if self.voiture_exemplaire and self.kilometrage_embrayage is not None:
            if self.kilometrage_embrayage < self.voiture_exemplaire.kilometres_chassis:
                raise ValidationError({
                    'kilometrage_embrayage': _("Le kilométrage de l'embrayage (%(kilometrage_embrayage)s) ne peut pas être inférieur au kilométrage actuel de la voiture (%(kilometres_chassis)s).") % {"kilometrage_embrayage": self.kilometrage_embrayage, "kilometres_chassis": self.voiture_exemplaire.kilometres_chassis}
                })

    # -------------------------
    # CALCUL GENERIQUE
    # -------------------------
    def calcul_piece(self, prefix):

        prix = getattr(self, f"{prefix}_prix", Decimal("0"))
        quantite = getattr(self, f"{prefix}_quantite", 0)

        total = prix * quantite

        return {
            "prix": prix,
            "quantite": quantite,
            "total": total,
        }

    # -------------------------
    # SAVE
    # -------------------------
    def save(self, *args, **kwargs):

        # ----------------------------
        # CALCUL DES PIÈCES
        # ----------------------------
        self.calcul_piece("disque_embrayage")
        self.calcul_piece("mecanisme_embrayage")
        self.calcul_piece("butee_embrayage")
        self.calcul_piece("fourchette_embrayage")
        self.calcul_piece("guide_butee")
        self.calcul_piece("volant_moteur")
        self.calcul_piece("joint_spi_vilebrequin")
        self.calcul_piece("joint_spi_boite")
        self.calcul_piece("liquide_frein")
        for prefix in PIECES_BOITE_AUTO:
            self.calcul_piece(prefix)



        # =========================
        # TECHNICIEN
        # =========================
        if not self.tech_technicien_id and hasattr(self, "_user"):
            self.assign_technicien(self._user)

        # =========================
        # RÉCUPÉRATION DU VÉHICULE
        # =========================
        voiture = None
        ancien_kilometrage = 0

        if self.voiture_exemplaire_id:
            voiture = type(self.voiture_exemplaire).objects.get(
                pk=self.voiture_exemplaire_id
            )

            ancien_kilometrage = (
                    voiture.kilometres_chassis or 0
            )

            # Snapshot AVANT intervention
            self.kilometres_chassis = ancien_kilometrage

        # =========================
        # CALCUL VARIATION
        # =========================
        if self.kilometrage_embrayage is not None:

            self.kilometrage_variation = (
                    self.kilometrage_embrayage
                    - ancien_kilometrage
            )

        else:
            self.kilometrage_variation = 0

        # =========================
        # MAIN D'ŒUVRE
        # =========================
        if self.main_oeuvre_id and self.voiture_exemplaire_id:
            task_name = (
                    _("Remplacement de l'embrayage")
                    + " "
                    + str(self.voiture_exemplaire)
            )

            self.main_oeuvre.descriptif = task_name

            self.main_oeuvre.save(
                update_fields=["descriptif"]
            )

        # =========================
        # MAINTENANCE
        # =========================
        if self.maintenance_id and self.voiture_exemplaire_id:
            self.maintenance.type_maintenance = (
                Maintenance.TypeMaintenance.EMBRAYAGE
            )

            self.maintenance.voiture_exemplaire = (
                self.voiture_exemplaire
            )

            self.maintenance.kilometres_chassis = (
                self.kilometrage_embrayage
                if self.kilometrage_embrayage is not None
                else ancien_kilometrage
            )

            self.maintenance.save(
                update_fields=[
                    "type_maintenance",
                    "voiture_exemplaire",
                    "kilometres_chassis",
                ]
            )

        # =========================
        # SAUVEGARDE ÉCHAPPEMENT
        # =========================
        super().save(*args, **kwargs)

        # =========================
        # MISE À JOUR DU VÉHICULE
        # =========================
        if (
                voiture is not None
                and self.kilometrage_embrayage is not None
        ):

            nouveau_kilometrage = int(
                self.kilometrage_embrayage
            )

            ancien_km_voiture = int(
                voiture.kilometres_chassis or 0
            )

            if nouveau_kilometrage >= ancien_km_voiture:
                voiture.kilometres_chassis = (
                    nouveau_kilometrage
                )

                voiture.save(
                    update_fields=[
                        "kilometres_chassis"
                    ]
                )

        # ----------------------------
        # SYNC MAINTENANCE
        # ----------------------------
        sync_maintenance(
            self,
            Maintenance.TypeMaintenance.EMBRAYAGE
        )
    # -------------------------
    # RAPPORT
    # -------------------------
    from decimal import Decimal

    def composants_boite_auto(self):
        """État des pièces propres aux boîtes robotisées / à double embrayage (PDF), selon le type."""
        from .type_boite import champ_masque
        lignes = []
        for nom in (*PIECES_BOITE_AUTO, "apprentissage_embrayage"):
            if champ_masque(nom, self.type_embrayage_boite):
                continue
            lignes.append({"libelle": self._meta.get_field(nom).verbose_name, "etat": getattr(self, nom),
                           "etat_label": getattr(self, f"get_{nom}_display")()})
        return lignes

    def generer_rapport_remplacement(self):
        rapport = []
        total_pieces = Decimal("0.00")

        pieces = [
            "disque_embrayage",
            "mecanisme_embrayage",
            "butee_embrayage",
            "fourchette_embrayage",
            "guide_butee",
            "volant_moteur",
            "joint_spi_vilebrequin",
            "joint_spi_boite",
            "liquide_frein",
            *PIECES_BOITE_AUTO,
        ]

        for field_name in pieces:
            valeur = getattr(
                self,
                field_name,
                None,
            )

            # Pièces à remplacer ou déjà remplacées
            if valeur not in [
                EtatOKNotOK.NOT_OK,
                EtatOKNotOK.REMPLACE,
            ]:
                continue

            # -------------------------
            # PRIX
            # -------------------------
            prix = getattr(
                self,
                f"{field_name}_prix",
                Decimal("0.00"),
            )

            if prix is None:
                prix = Decimal("0.00")

            prix = Decimal(str(prix))

            # -------------------------
            # QUANTITÉ
            # -------------------------
            quantite = getattr(
                self,
                f"{field_name}_quantite",
                0,
            )

            if quantite is None:
                quantite = 0

            quantite = Decimal(str(quantite))

            # -------------------------
            # FABRICANT
            # -------------------------
            fabricant = getattr(
                self,
                f"{field_name}_fabricant",
                None,
            )

            if fabricant:
                display_method = getattr(
                    self,
                    f"get_{field_name}_fabricant_display",
                    None,
                )

                if callable(display_method):
                    fabricant_label = display_method()
                else:
                    fabricant_label = fabricant
            else:
                fabricant_label = "-"

            # -------------------------
            # ÉTAT AFFICHÉ
            # -------------------------
            etat_display_method = getattr(
                self,
                f"get_{field_name}_display",
                None,
            )

            if callable(etat_display_method):
                etat_label = etat_display_method()
            else:
                etat_label = valeur

            # -------------------------
            # TOTAL
            # -------------------------
            total = prix * quantite
            total_pieces += total

            rapport.append({
                "champ": self._meta.get_field(
                    field_name
                ).verbose_name,

                "code": field_name,

                "etat": valeur,

                "etat_label": etat_label,

                "fabricant": fabricant_label,

                "prix": prix,

                "quantite": quantite,

                "total": total,
            })

        return {
            "lignes": rapport,
            "total_pieces": total_pieces,
            "total_general": total_pieces,
        }


        # ======================================================
        # MAIN-D'ŒUVRE
        # ======================================================

    @property
    def temps_main_oeuvre_display(self):
        if not self.main_oeuvre:
            return "0h00"

        temps_minutes = self.main_oeuvre.temps_minutes or 0
        heures, minutes = divmod(temps_minutes, 60)

        return f"{heures}h{minutes:02d}"

    @property
    def taux_horaire_main_oeuvre(self):
        if (
                self.main_oeuvre
                and self.main_oeuvre.taux_horaire is not None
        ):
            return self.main_oeuvre.taux_horaire

        return Decimal("0.00")

    @property
    def cout_main_oeuvre(self):
        if not self.main_oeuvre:
            return Decimal("0.00")

        temps_minutes = self.main_oeuvre.temps_minutes or 0
        taux_horaire = (
                self.main_oeuvre.taux_horaire or Decimal("0.00")
        )

        cout = (
                Decimal(str(temps_minutes))
                / Decimal("60")
                * Decimal(str(taux_horaire))
        )

        return cout.quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )

    @property
    def total_general_avec_main_oeuvre(self):
        rapport = self.generer_rapport_remplacement()

        return (
                rapport["total_general"]
                + self.cout_main_oeuvre
        ).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )