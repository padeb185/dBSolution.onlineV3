"""
Suppression des doublons du référentiel (boîtes de vitesses, embrayages…).

Deux fiches du référentiel (non liées à un véhicule précis) sont des doublons quand leur clé est identique,
sans tenir compte de la casse ni des espaces multiples (ex. fabricant + nom du type). La plus ancienne est
gardée ; toutes les relations des doublons lui sont transférées (modèles, véhicules, moteurs, embrayages,
interventions…), puis les doublons sont supprimés. Les champs vides de la fiche gardée sont complétés.
"""
from django.db import models


def normaliser(*valeurs):
    return tuple(" ".join(str(v or "").split()).casefold() for v in valeurs)


def _transferer(garde, doublon):
    modele = type(garde)
    # Relations plusieurs-à-plusieurs déclarées sur le modèle (ex. voitures_modeles)
    for champ in modele._meta.many_to_many:
        getattr(garde, champ.name).add(*getattr(doublon, champ.name).all())
    for rel in modele._meta.get_fields():
        if not (rel.auto_created and not rel.concrete):
            continue
        if rel.one_to_many or rel.one_to_one:
            # Clés étrangères vers le doublon (ex. MoteurVoiture.boite) → fiche gardée
            rel.related_model._base_manager.filter(**{rel.field.name: doublon}).update(**{rel.field.name: garde})
        elif rel.many_to_many:
            # Plusieurs-à-plusieurs déclarées ailleurs (ex. VoitureEmbrayage.boites) : table de liaison
            through = rel.through
            champ_cible = next(f.name for f in through._meta.fields
                               if isinstance(f, models.ForeignKey) and f.related_model is modele)
            champ_autre = next(f.name for f in through._meta.fields
                               if isinstance(f, models.ForeignKey) and f.related_model is not modele)
            deja = set(through.objects.filter(**{champ_cible: garde}).values_list(champ_autre + "_id", flat=True))
            for lien in through.objects.filter(**{champ_cible: doublon}):
                if getattr(lien, champ_autre + "_id") in deja:
                    lien.delete()
                else:
                    setattr(lien, champ_cible, garde)
                    lien.save()
                    deja.add(getattr(lien, champ_autre + "_id"))
    # Champs vides de la fiche gardée complétés par le doublon
    maj = {}
    for f in modele._meta.concrete_fields:
        if f.primary_key or f.auto_created or isinstance(f, models.ForeignKey):
            continue
        if getattr(garde, f.attname) in (None, "", "CHOISIR") and getattr(doublon, f.attname) not in (None, "", "CHOISIR"):
            maj[f.attname] = getattr(doublon, f.attname)
    if maj:
        modele._base_manager.filter(pk=garde.pk).update(**maj)


def supprimer_doublons(queryset, cle, ordre="date_creation"):
    """
    queryset : fiches du référentiel ; cle(objet) → tuple. Garde la plus ancienne de chaque groupe.
    Retourne le nombre de doublons supprimés.
    """
    groupes = {}
    for obj in queryset.order_by(ordre, "pk"):
        groupes.setdefault(cle(obj), []).append(obj)
    supprimes = 0
    for objets in groupes.values():
        if len(objets) < 2:
            continue
        garde = objets[0]
        for doublon in objets[1:]:
            _transferer(garde, doublon)
            type(doublon)._base_manager.filter(pk=doublon.pk).delete()
            supprimes += 1
    return supprimes
