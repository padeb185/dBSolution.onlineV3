import uuid
from django.db import models
from voiture.voiture_freins_av.fabricants import champ_fabricants, fabricants_effectifs
from django.utils.translation import gettext_lazy as _



class MatiereFrein(models.TextChoices):
    ACIER = 'ACIER', _("Acier")
    CARBONE = 'CARBONE', _("Carbone")
    CERAMIQUE = 'CERAMIQUE', _("Céramique")
    COMPOSITE = 'COMPOSITE', _("Composite")



class MatierePlaquetteFrein(models.TextChoices):
    ORGANIC = 'ORGANIC', _("Organique (NAO)")
    LOW_METALLIC = 'LOW_METALLIC', _("Semi-métallique")
    METALLIC = 'METALLIC', _("Métallique")
    CERAMIC = 'CERAMIC', _("Céramique haute performance")
    COISIR = "CHOISIR", _("Choisir")


class TypeDisqueFrein(models.TextChoices):
    MONOBLOC_PLEIN = 'MONOBLOC_PLEIN', _("Plein (monobloc)")
    VENTILE = 'VENTILE', _("Ventilé")
    RAINURE = 'RAINURE', _("Rainuré")
    PERCE = 'PERCE', _("Percé")
    RAINURE_PERCE = 'RAINURE_PERCE', _("Rainuré et percé")



class TypeFrein(models.TextChoices):
    DISQUE = "DISQUE", _("Disques")
    TAMBOUR = "TAMBOUR", _("Tambours")


class VoitureFreinsAV(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    societe = models.ForeignKey(
        "societe.Societe",
        on_delete=models.CASCADE,
        related_name="freins_av",
        null=True,
        blank=True,
    )

    # Identification du système : un même système équipe plusieurs modèles (et un modèle
    # peut avoir plusieurs systèmes selon la motorisation ou la finition).
    designation = models.CharField(
        _("Désignation"), max_length=120, blank=True, default="",
        help_text=_("Ex : Disques ventilés 312 mm – étrier 2 pistons"),
    )
    type_frein = models.CharField(
        _("Type de frein"), max_length=10, choices=TypeFrein.choices, default=TypeFrein.DISQUE,
    )
    # Un ou plusieurs constructeurs automobiles (filtre des listes et de « Lier des freins »)
    fabricants = champ_fabricants()
    voitures_modeles = models.ManyToManyField(
        "voiture_modele.VoitureModele",
        related_name="freins_av",
        blank=True,
        verbose_name=_("Modèles équipés"),
        help_text=_("Constructeur, modèle, génération, phase et variante équipés de ce système."),
    )

    # Étrier (freins à disques)
    marque_etrier = models.CharField(_("Marque de l'étrier"), max_length=100, blank=True, default="")
    nombre_pistons = models.PositiveSmallIntegerField(_("Nombre de pistons de l'étrier"), null=True, blank=True)

    # Tambours
    diametre_tambour = models.FloatField(_("Diamètre du tambour (mm)"), null=True, blank=True)
    diametre_max_tambour = models.FloatField(_("Diamètre maximum du tambour (mm)"), null=True, blank=True)
    epaisseur_garnitures = models.FloatField(_("Épaisseur des garnitures (mm)"), null=True, blank=True)
    epaisseur_min_garnitures = models.FloatField(_("Épaisseur minimum des garnitures (mm)"), null=True, blank=True)

    # Fixation sur le moyeu (disques et tambours) : perçage « 5 × 120 » et alésage central
    nombre_trous = models.PositiveSmallIntegerField(
        _("Nombre de trous de fixation"), null=True, blank=True,
        help_text=_("Nombre de vis ou goujons de roue (ex : 5 pour un perçage 5 × 120)."),
    )
    entraxe = models.FloatField(
        _("Entraxe des trous (mm)"), null=True, blank=True,
        help_text=_("Diamètre du cercle passant par les trous (PCD), ex : 120 pour un perçage 5 × 120."),
    )
    alesage = models.FloatField(
        _("Alésage du moyeu (mm)"), null=True, blank=True,
        help_text=_("Diamètre de centrage du moyeu, ex : 72,6 mm."),
    )

    # 🔗 Relation principale
    voitures_exemplaires = models.ManyToManyField(
        "voiture_exemplaire.VoitureExemplaire",
        related_name="freins_av",
        blank=True,
    )

    # 🔧 Marques (TEXTES ou modèle Marque)
    marque_disques_av = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    numero_oem_disques_av = models.CharField(
        _("Numéro OEM disque AV"),
        max_length=25,
        blank=True,
        null=True
    )


    marque_plaquettes_av = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    numero_oem_plaquettes_av = models.CharField(
        _("Numéro OEM plaquette AV"),
        max_length=25,
        blank=True,
        null=True
    )

    frein_av_matiere = models.CharField(max_length=25, choices=MatiereFrein.choices, default=MatiereFrein.ACIER,verbose_name=_("Matière des disques avant"))

    type_disques_av = models.CharField(max_length=25, choices=TypeDisqueFrein.choices, default=TypeDisqueFrein.MONOBLOC_PLEIN, verbose_name=_("Type disque avant"))


    # 📏 Dimensions
    taille_disque_av = models.FloatField("Diamètre disque AV (mm)", null=True, blank=True)

    epaisseur_disque_av = models.FloatField("Épaisseur disque AV (mm)", null=True, blank=True)

    epaisseur_min_disque_av = models.FloatField("Épaisseur minimum disque AV (mm)", null=True, blank=True)



    plaquette_av_matiere = models.CharField(max_length=25, choices=MatierePlaquetteFrein.choices, default=MatierePlaquetteFrein.ORGANIC,verbose_name=_("Matière des plaquettes avant"))

    plaquettes_av = models.FloatField("Plaquettes AV (mm)", null=True, blank=True)


    remarques = models.TextField(verbose_name=_("Remarques"), blank=True, null=True)


    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)

    class Meta:
        verbose_name = "Voiture – Freins Avant"
        verbose_name_plural = "Voitures – Freins Avant"


    @property
    def fabricants_noms(self):
        """Fabricants (fiche + marques des modèles équipés), triés."""
        return fabricants_effectifs(self)
    def __str__(self):
        return self.libelle

    @property
    def libelle(self):
        """Désignation, sinon résumé technique (marque, type, dimensions)."""
        if self.designation:
            return self.designation
        if self.type_frein == TypeFrein.TAMBOUR:
            dim = f"Ø {self.diametre_tambour:g} mm" if self.diametre_tambour else ""
            morceaux = [str(TypeFrein.TAMBOUR.label), dim]
        else:
            dim = f"{self.taille_disque_av:g} × {self.epaisseur_disque_av:g} mm" if self.taille_disque_av and self.epaisseur_disque_av else (
                f"Ø {self.taille_disque_av:g} mm" if self.taille_disque_av else "")
            morceaux = [self.marque_disques_av or "", self.get_type_disques_av_display(), dim]
        return " – ".join(m for m in morceaux if m) or str(_("Freins avant"))

    @property
    def percage(self):
        """« 5 × 120 » (nombre de trous × entraxe), vide si inconnu."""
        if self.nombre_trous == 1:
            return str(_("Écrou central"))
        if self.nombre_trous and self.entraxe:
            return f"{self.nombre_trous} × {self.entraxe:g}"
        return ""

    @property
    def modeles_apercu(self):
        """Une ligne par modèle équipé (5 premiers, + « … ») :
        « Marque Modèle Génération Ph.X Variante – 136 ch »."""
        modeles = list(
            self.voitures_modeles.select_related("voiture_marque").prefetch_related("moteurs")[:6]
        )
        lignes = []
        for m in modeles[:5]:
            ligne = f"{m.voiture_marque} {m}"
            puissances = sorted({mo.puissance_ch for mo in m.moteurs.all() if mo.puissance_ch})
            if puissances:
                ligne += " – " + " / ".join(str(p) for p in puissances) + " ch"
            lignes.append(ligne)
        if len(modeles) > 5:
            lignes.append("…")
        return lignes

    @property
    def modeles_groupes(self):
        """Modèles équipés regroupés par « Marque Modèle Génération », avec le détail
        (phase, variante, puissances) de chaque groupe — affichage compact de la liste."""
        groupes = {}
        for m in self.voitures_modeles.select_related("voiture_marque").prefetch_related("moteurs"):
            titre = " ".join(p for p in (str(m.voiture_marque or ""), m.nom_modele, m.generation) if p)
            detail = " ".join(p for p in (m.phase and f"Ph.{m.phase}", m.nom_variante) if p)
            puissances = sorted({mo.puissance_ch for mo in m.moteurs.all() if mo.puissance_ch})
            if puissances:
                detail = (detail + " – " if detail else "") + " / ".join(str(p) for p in puissances) + " ch"
            groupes.setdefault(titre, []).append(detail)
        return [
            {"titre": t, "details": sorted({d for d in ds if d}), "nombre": len(ds)}
            for t, ds in sorted(groupes.items())
        ]

    @property
    def modeles_recherche(self):
        """Tous les modèles équipés en une chaîne (filtre « Modèles équipés » de la liste)."""
        return " | ".join(
            " ".join(str(p) for p in ligne if p)
            for ligne in self.voitures_modeles.values_list(
                "voiture_marque__nom_marque", "nom_modele", "generation", "phase", "nom_variante")
        )

    @property
    def resume_modeles(self):
        """« Volkswagen Golf VII, Audi A3 8V… » (5 premiers modèles équipés)."""
        modeles = list(self.voitures_modeles.select_related("voiture_marque")[:6])
        txt = ", ".join(f"{m.voiture_marque} {m}" for m in modeles[:5])
        return txt + ("…" if len(modeles) > 5 else "")
