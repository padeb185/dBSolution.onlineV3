"""
Estimation du prix d'un remplacement de courroie de distribution, par constructeur.

Basée uniquement sur l'historique de l'atelier (fiches « Courroie de distribution » où la courroie a été
remplacée) : coût des pièces (prix d'achat HTVA × quantités, comme le rapport de remplacement), temps de
main-d'œuvre réellement passé et coût de main-d'œuvre. Aucune donnée constructeur inventée : sans
historique, pas d'estimation.

Regroupements : constructeur → modèle → moteur. Estimation = moyenne des pièces + temps moyen × taux horaire
choisi ; TVAC au taux du pays de la société.
"""
from decimal import ROUND_HALF_UP, Decimal as D

from django.db.models import Q

from .models import CourroieDistribution, EtatOKNotOK

ZERO = D("0.00")
REMPLACEMENTS = (EtatOKNotOK.NOT_OK, EtatOKNotOK.REMPLACE)


def r2(x):
    return D(x or 0).quantize(D("0.01"), rounding=ROUND_HALF_UP)


def remplacements(queryset):
    """Fiches où la courroie de distribution elle-même est remplacée (quantité > 0)."""
    return (queryset
            .filter(courroie_distribution__in=REMPLACEMENTS, courroie_distribution_quantite__gt=0)
            .select_related("voiture_exemplaire__voiture_modele__voiture_marque",
                            "voiture_exemplaire__voiture_moteur", "moteur_lie", "main_oeuvre"))


def _moteur(c):
    moteur = c.moteur_lie or getattr(c.voiture_exemplaire, "voiture_moteur", None)
    if moteur is None:
        return None, ""
    libelle = f"{moteur.motoriste} {moteur.code_moteur}".strip() if moteur.code_moteur else str(moteur)
    return moteur.pk, libelle


def ligne(c):
    """Chiffres d'une intervention : pièces HTVA, minutes et coût de main-d'œuvre, total HTVA."""
    ex = c.voiture_exemplaire
    modele = getattr(ex, "voiture_modele", None)
    marque = getattr(modele, "voiture_marque", None)
    moteur_id, moteur = _moteur(c)
    pieces = r2(c.generer_rapport_remplacement()["total_general"])
    minutes = (c.main_oeuvre.temps_minutes or 0) if c.main_oeuvre else 0
    mo = r2(c.cout_main_oeuvre)
    return {
        "id": c.pk,
        "marque": marque.nom_marque if marque else "",
        "modele_id": modele.pk if modele else None,
        "modele": " ".join(p for p in (modele.nom_modele, modele.nom_variante or "") if p) if modele else "",
        "moteur_id": moteur_id,
        "moteur": moteur,
        "pieces": pieces,
        "minutes": minutes,
        "main_oeuvre": mo,
        "taux": c.main_oeuvre.taux_horaire if c.main_oeuvre else None,
        "total": pieces + mo,
        "date": c.date,
    }


def statistiques(lignes, taux_horaire, taux_tva):
    """Moyennes d'un groupe et estimation au taux horaire donné (None si le groupe est vide)."""
    if not lignes:
        return None
    n = len(lignes)
    pieces = r2(sum(l["pieces"] for l in lignes) / n)
    avec_temps = [l["minutes"] for l in lignes if l["minutes"]]
    minutes = round(sum(avec_temps) / len(avec_temps)) if avec_temps else 0
    mo_estimee = r2(D(minutes) / D(60) * D(taux_horaire or 0))
    htva = pieces + mo_estimee
    totaux = [l["total"] for l in lignes]
    return {
        "nombre": n,
        "pieces": pieces,
        "minutes": minutes,
        "temps": f"{minutes // 60}h{minutes % 60:02d}",
        "main_oeuvre": mo_estimee,
        "htva": htva,
        "tvac": r2(htva * (1 + D(taux_tva or 0) / 100)),
        "total_min": min(totaux),
        "total_max": max(totaux),
        "fiabilite": "faible" if n < 3 else ("moyenne" if n < 10 else "bonne"),
    }


def par_constructeur(lignes, taux_horaire, taux_tva):
    """[{marque, stats, modeles: [{modele, moteur, stats}]}], trié par nombre d'interventions."""
    marques = {}
    for l in lignes:
        marques.setdefault(l["marque"] or "—", []).append(l)
    resultat = []
    for marque, lm in marques.items():
        groupes = {}
        for l in lm:
            groupes.setdefault((l["modele"] or "—", l["moteur"] or "—"), []).append(l)
        modeles = [{"modele": m, "moteur": mot, "stats": statistiques(g, taux_horaire, taux_tva)}
                   for (m, mot), g in sorted(groupes.items())]
        resultat.append({"marque": marque, "stats": statistiques(lm, taux_horaire, taux_tva), "modeles": modeles})
    resultat.sort(key=lambda b: (-b["stats"]["nombre"], b["marque"]))
    return resultat


def pour_vehicule(lignes, exemplaire, taux_horaire, taux_tva):
    """
    Estimation pour un véhicule, de la plus précise à la plus générale : même moteur, même modèle,
    même constructeur, puis tout l'atelier. None sans aucun historique.
    """
    if not lignes:
        return None
    modele = getattr(exemplaire, "voiture_modele", None)
    marque = getattr(getattr(modele, "voiture_marque", None), "nom_marque", "")
    moteur = getattr(exemplaire, "voiture_moteur", None)
    niveaux = [
        ("moteur", moteur and [l for l in lignes if l["moteur_id"] == moteur.pk]),
        ("modele", modele and [l for l in lignes if l["modele_id"] == modele.pk]),
        ("marque", marque and [l for l in lignes if l["marque"] == marque]),
        ("atelier", lignes),
    ]
    for base, groupe in niveaux:
        if groupe:
            return {"base": base, "stats": statistiques(groupe, taux_horaire, taux_tva)}
    return None


def taux_horaire_recent(lignes):
    """Taux horaire de la dernière intervention qui en a un (pour pré-remplir la page)."""
    for l in sorted(lignes, key=lambda l: l["id"], reverse=True):
        if l["taux"]:
            return l["taux"]
    return None
