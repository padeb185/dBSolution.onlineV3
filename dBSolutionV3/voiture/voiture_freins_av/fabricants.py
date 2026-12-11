"""
Fabricants des systèmes de freinage (avant, arrière, tambours) : un ou plusieurs constructeurs automobiles.

Un même système peut équiper plusieurs marques (groupes VW, Stellantis, Renault-Nissan…). Les fabricants sont
saisis dans la fiche et complétés automatiquement par les marques des modèles équipés et des véhicules liés.
Ils servent à filtrer les listes, le catalogue de « Lier des freins » et le tableau de bord des freins.
"""
from django.db.models import Q


def champ_fabricants(verbose_name=None):
    from django.db import models
    from django.utils.translation import gettext_lazy as _
    return models.ManyToManyField(
        "voiture_marque.VoitureMarque", blank=True, related_name="+",
        verbose_name=verbose_name or _("Fabricants (constructeurs automobiles)"),
        help_text=_("Un ou plusieurs constructeurs. Complété automatiquement par les marques des modèles équipés."),
    )


def completer_fabricants(systeme):
    """Ajoute aux fabricants les marques des modèles équipés et des véhicules liés."""
    if not systeme.pk:
        return
    marques = set(systeme.voitures_modeles.values_list("voiture_marque_id", flat=True))
    if hasattr(systeme, "voitures_exemplaires"):
        marques |= set(systeme.voitures_exemplaires.values_list("voiture_marque_id", flat=True))
    marques.discard(None)
    if marques:
        systeme.fabricants.add(*marques)


def q_fabricant(marque_id):
    """Systèmes d'un fabricant : saisi dans la fiche ou marque d'un modèle équipé."""
    return Q(fabricants=marque_id) | Q(voitures_modeles__voiture_marque_id=marque_id)


def filtrer_par_fabricant(qs, marque_id):
    if not marque_id:
        return qs
    return qs.filter(pk__in=qs.filter(q_fabricant(marque_id)).values("pk"))


def marques_utilisees(*querysets):
    """Marques présentes comme fabricant (ou via les modèles équipés) dans les systèmes donnés."""
    from voiture.voiture_marque.models import VoitureMarque
    ids = set()
    for qs in querysets:
        ids |= set(qs.values_list("fabricants", flat=True))
        ids |= set(qs.values_list("voitures_modeles__voiture_marque_id", flat=True))
    ids.discard(None)
    return VoitureMarque.objects.filter(pk__in=ids).order_by("nom_marque")


def fabricants_effectifs(systeme):
    """Liste triée des noms de fabricants (fiche + modèles équipés)."""
    noms = {str(m) for m in systeme.fabricants.all()}
    noms |= {str(m.voiture_marque) for m in systeme.voitures_modeles.all() if m.voiture_marque_id}
    return sorted(noms)
