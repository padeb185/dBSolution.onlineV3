"""
Choix de la boîte de vitesses à la création d'un véhicule, d'après le référentiel du modèle :

  - le modèle a une boîte manuelle ET une (ou des) boîte(s) automatique(s) → l'utilisateur choisit ;
  - le modèle n'a qu'une boîte (ex. seulement une automatique : pas de version manuelle) → liée d'office ;
  - plusieurs boîtes du même type (ex. deux automatiques) → l'utilisateur choisit aussi.

    from voiture.voiture_boite.choix import boites_compatibles, choix_boites, libelle_boite
"""
from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _

from .models import TypeBoite, VoitureBoite

# Ordre d'affichage : manuelle d'abord, puis les transmissions automatiques
ORDRE_TYPES = {TypeBoite.MANUELLE: 0, TypeBoite.SEMIAUTOMATIQUE: 1, TypeBoite.AUTOMATIQUE: 2,
               TypeBoite.ELECTRIQUE: 3}


def est_manuelle(boite):
    return boite.type_de_boite == TypeBoite.MANUELLE


def boites_compatibles(modele):
    """Boîtes du référentiel liées au modèle, manuelle(s) d'abord."""
    if not modele:
        return []
    modele_id = getattr(modele, "pk", modele)
    try:
        boites = list(VoitureBoite.objects.filter(voitures_modeles=modele_id).distinct())
    except (ValueError, TypeError, ValidationError):
        return []
    return sorted(boites, key=lambda b: (ORDRE_TYPES.get(b.type_de_boite, 9), b.nombre_rapport or 0,
                                         b.fabricant or "", b.nom_du_type or ""))


def libelle_boite(boite):
    """« Manuelle 6 rapports – Volkswagen MQ250 »."""
    type_ = boite.get_type_de_boite_display() if boite.type_de_boite else _("Boîte")
    rapports = _("%(n)s rapports") % {"n": boite.nombre_rapport} if boite.nombre_rapport else ""
    nom = " ".join(x for x in (boite.fabricant, boite.nom_du_type) if x)
    debut = " ".join(x for x in (str(type_), rapports) if x)
    return f"{debut} – {nom}" if nom else debut


def groupe_boite(boite):
    return _("Boîte manuelle") if est_manuelle(boite) else _("Boîte automatique")


def choix_boites(boites):
    """Choix groupés pour un <select> : [(« Boîte manuelle », [(id, libellé)…]), (« Boîte automatique », […])]."""
    groupes = {}
    for b in boites:
        groupes.setdefault(groupe_boite(b), []).append((str(b.pk), libelle_boite(b)))
    return list(groupes.items())


def boites_json(boites):
    """Pour le JavaScript du formulaire de création (référentiel des modèles)."""
    return [{"id": str(b.pk), "libelle": libelle_boite(b), "groupe": str(groupe_boite(b)),
             "manuelle": est_manuelle(b)} for b in boites]
