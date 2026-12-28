"""
Choix de la boîte de vitesses à la création d'un véhicule, d'après le référentiel du modèle :

  - le modèle a une boîte manuelle ET une (ou des) boîte(s) automatique(s) → l'utilisateur choisit ;
  - le modèle n'a qu'une boîte (ex. seulement une automatique : pas de version manuelle) → liée d'office ;
  - plusieurs boîtes du même type (ex. deux automatiques) → l'utilisateur choisit aussi.

Boîtes d'une variante (marque › modèle › génération › phase › variante) : celles liées à la variante ;
si aucune n'y est liée dans le référentiel, celles des autres variantes de la même génération / phase,
puis celles du modèle (toutes générations).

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


def trier(boites):
    """Manuelle(s) d'abord, puis par nombre de rapports, fabricant et nom."""
    return sorted(boites, key=lambda b: (ORDRE_TYPES.get(b.type_de_boite, 9), b.nombre_rapport or 0,
                                         b.fabricant or "", b.nom_du_type or ""))


def cle_libelle(texte):
    return " ".join(str(texte or "").split()).casefold()


def dedoublonner(objets, libelle, alias=None):
    """
    Fiches du référentiel au même libellé (doublons : même boîte ou même embrayage encodé plusieurs fois) :
    une seule est proposée, la plus ancienne (pk le plus petit, ordre stable). alias : {pk du doublon: pk gardé}.
    """
    groupes = {}
    for o in objets:
        groupes.setdefault(cle_libelle(libelle(o)), []).append(o)
    gardes = []
    for groupe in groupes.values():
        garde = min(groupe, key=lambda o: (getattr(o, "date_creation", None) is None,
                                           getattr(o, "date_creation", None) or 0, str(o.pk)))
        gardes.append(garde)
        if alias is not None:
            for o in groupe:
                alias[o.pk] = garde.pk
    # Ordre d'origine conservé
    ordre = {o.pk: i for i, o in enumerate(objets)}
    return sorted(gardes, key=lambda o: ordre[o.pk])


def _cle_generation(m):
    return ((m.nom_modele or "").strip().casefold(), (m.generation or "").strip().casefold(),
            (m.phase or "").strip().casefold())


def boites_par_variante(modeles):
    """
    {id de variante: [boîtes]} pour des VoitureModele d'une même marque (boîtes préchargées) :
    boîtes de la variante, sinon celles de sa génération / phase, sinon celles du modèle.
    """
    propres = {m.pk: list(m.boites.all()) for m in modeles}
    par_gen, par_modele = {}, {}
    for m in modeles:
        cle = _cle_generation(m)
        for b in propres[m.pk]:
            par_gen.setdefault(cle, {})[b.pk] = b
            par_modele.setdefault(cle[0], {})[b.pk] = b
    resultat = {}
    for m in modeles:
        cle = _cle_generation(m)
        boites = propres[m.pk] or list(par_gen.get(cle, {}).values()) or list(par_modele.get(cle[0], {}).values())
        resultat[m.pk] = trier(boites)
    return resultat


def boites_compatibles(modele, alias=None, doublons=False):
    """
    Boîtes proposées pour la variante choisie (même règle que boites_par_variante), manuelle(s) d'abord.
    Doublons (même libellé) proposés une seule fois, sauf doublons=True ; alias : {pk doublon: pk gardé}.
    """
    if not modele:
        return []
    from voiture.voiture_modele.models import VoitureModele
    try:
        if not isinstance(modele, VoitureModele):
            modele = VoitureModele.objects.filter(pk=getattr(modele, "pk", modele)).first()
        if modele is None:
            return []
        boites = list(VoitureBoite.objects.filter(voitures_modeles=modele.pk).distinct())
        if not boites:
            freres = VoitureModele.objects.filter(voiture_marque_id=modele.voiture_marque_id,
                                                  nom_modele__iexact=(modele.nom_modele or "").strip())
            cle = _cle_generation(modele)
            meme_gen = [m.pk for m in freres.only("pk", "nom_modele", "generation", "phase")
                        if _cle_generation(m) == cle]
            boites = list(VoitureBoite.objects.filter(voitures_modeles__in=meme_gen).distinct())
            if not boites:
                boites = list(VoitureBoite.objects.filter(voitures_modeles__in=freres).distinct())
    except (ValueError, TypeError, ValidationError):
        return []
    if not doublons:
        boites = dedoublonner(boites, libelle_boite, alias)
    return trier(boites)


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
