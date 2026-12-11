"""
Freins à tambours : catalogue des tambours (diamètre, cote maximale de réalésage, garnitures des
mâchoires, fixation sur le moyeu) liés aux modèles de voiture et aux exemplaires.

Les tambours étaient auparavant enregistrés comme systèmes de freinage avant / arrière de type
« Tambours » (voiture_freins_av / voiture_freins_ar) ; la migration 0002 les a déplacés ici.
"""
import uuid

from django.db import models
from voiture.voiture_freins_av.fabricants import champ_fabricants, fabricants_effectifs
from django.utils.translation import gettext_lazy as _


class Essieu(models.TextChoices):
    AR = "AR", _("Arrière")
    AV = "AV", _("Avant")


class VoitureFreinsTambour(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    societe = models.ForeignKey(
        "societe.Societe", on_delete=models.CASCADE, related_name="freins_tambours", null=True, blank=True,
    )

    designation = models.CharField(
        _("Désignation"), max_length=120, blank=True, default="",
        help_text=_("Ex : Tambours Ø 228 mm – 4 × 100"),
    )
    essieu = models.CharField(_("Essieu"), max_length=2, choices=Essieu.choices, default=Essieu.AR)
    # Un ou plusieurs constructeurs automobiles (filtre des listes et de « Lier des freins »)
    fabricants = champ_fabricants()
    voitures_modeles = models.ManyToManyField(
        "voiture_modele.VoitureModele", related_name="freins_tambours", blank=True,
        verbose_name=_("Modèles équipés"),
        help_text=_("Constructeur, modèle, génération, phase et variante équipés de ces tambours."),
    )
    voitures_exemplaires = models.ManyToManyField(
        "voiture_exemplaire.VoitureExemplaire", related_name="freins_tambours", blank=True,
    )

    # Tambour
    marque_tambour = models.CharField(_("Marque du tambour"), max_length=100, blank=True, default="")
    numero_oem_tambour = models.CharField(_("N° OEM du tambour"), max_length=25, blank=True, default="")
    diametre_tambour = models.FloatField(_("Diamètre du tambour (mm)"), null=True, blank=True)
    diametre_max_tambour = models.FloatField(
        _("Diamètre maximum du tambour (mm)"), null=True, blank=True,
        help_text=_("Cote maximale après usure ou réalésage, gravée dans le tambour."),
    )
    largeur_tambour = models.FloatField(_("Largeur de la piste de freinage (mm)"), null=True, blank=True)

    # Mâchoires
    marque_machoires = models.CharField(_("Marque des mâchoires"), max_length=100, blank=True, default="")
    numero_oem_machoires = models.CharField(_("N° OEM des mâchoires"), max_length=25, blank=True, default="")
    epaisseur_garnitures = models.FloatField(_("Épaisseur des garnitures (mm)"), null=True, blank=True)
    epaisseur_min_garnitures = models.FloatField(_("Épaisseur minimum des garnitures (mm)"), null=True, blank=True)

    # Fixation sur le moyeu : perçage « 4 × 100 » et alésage central
    nombre_trous = models.PositiveSmallIntegerField(
        _("Nombre de trous de fixation"), null=True, blank=True,
        help_text=_("Nombre de vis ou goujons de roue (ex : 4 pour un perçage 4 × 100)."),
    )
    entraxe = models.FloatField(
        _("Entraxe des trous (mm)"), null=True, blank=True,
        help_text=_("Diamètre du cercle passant par les trous (PCD), ex : 100 pour un perçage 4 × 100."),
    )
    alesage = models.FloatField(
        _("Alésage du moyeu (mm)"), null=True, blank=True,
        help_text=_("Diamètre de centrage du moyeu, ex : 57,1 mm."),
    )

    remarques = models.TextField(_("Remarques"), blank=True, null=True)
    created_at = models.DateTimeField(_("Créé le"), auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(_("Mis à jour le"), auto_now=True, blank=True, null=True)

    class Meta:
        verbose_name = _("Freins à tambours")
        verbose_name_plural = _("Freins à tambours")
        ordering = ["essieu", "designation"]


    @property
    def fabricants_noms(self):
        """Fabricants (fiche + marques des modèles équipés), triés."""
        return fabricants_effectifs(self)
    def __str__(self):
        return self.libelle

    @property
    def libelle(self):
        if self.designation:
            return self.designation
        morceaux = [self.marque_tambour, str(_("Tambours")),
                    f"Ø {self.diametre_tambour:g} mm" if self.diametre_tambour else "", self.get_essieu_display()]
        return " – ".join(m for m in morceaux if m)

    @property
    def percage(self):
        if self.nombre_trous == 1:
            return str(_("Écrou central"))
        if self.nombre_trous and self.entraxe:
            return f"{self.nombre_trous} × {self.entraxe:g}"
        return ""

    @property
    def modeles_groupes(self):
        """Modèles équipés regroupés par « Marque Modèle Génération » (affichage compact de la liste)."""
        groupes = {}
        for m in self.voitures_modeles.select_related("voiture_marque").prefetch_related("moteurs"):
            titre = " ".join(p for p in (str(m.voiture_marque or ""), m.nom_modele, m.generation) if p)
            detail = " ".join(p for p in (m.phase and f"Ph.{m.phase}", m.nom_variante) if p)
            puissances = sorted({mo.puissance_ch for mo in m.moteurs.all() if mo.puissance_ch})
            if puissances:
                detail = (detail + " – " if detail else "") + " / ".join(str(p) for p in puissances) + " ch"
            groupes.setdefault(titre, []).append(detail)
        return [{"titre": t, "details": sorted({d for d in ds if d}), "nombre": len(ds)}
                for t, ds in sorted(groupes.items())]

    @property
    def modeles_recherche(self):
        return " | ".join(
            " ".join(str(p) for p in ligne if p)
            for ligne in self.voitures_modeles.values_list(
                "voiture_marque__nom_marque", "nom_modele", "generation", "phase", "nom_variante")
        )
