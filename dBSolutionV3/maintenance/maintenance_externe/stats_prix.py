"""
Statistiques de prix moyen d'entretien par marque, modèle, génération ou variante :

    • Garage officiel   : maintenances externes (MaintenanceExterne) – facture du garage de la marque, HTVA ;
    • Garage indépendant : maintenances réalisées dans l'atelier (Maintenance) – montant HTVA facturé
      (lignes de factures émises liées à la maintenance) ou, à défaut de facture, coût de revient
      (pièces au prix d'achat + main-d'œuvre), signalé dans le tableau.

Garantie : un véhicule est « sous garantie » si la maintenance a lieu moins de N années (paramètre,
2 ans par défaut) après sa mise en circulation (à défaut, le 1er janvier de l'année de production).
Sans date connue, la maintenance est classée « garantie inconnue » et exclue des filtres sous / hors garantie.
"""
from collections import defaultdict
from datetime import date
from decimal import Decimal

from django.db.models import Q

from maintenance.models import Maintenance

from .models import MaintenanceExterne

ZERO = Decimal("0.00")
NIVEAUX = ("marque", "modele", "generation", "variante")


def _cle(exemplaire, niveau):
    """(clé, libellé) du groupe d'un véhicule selon le niveau de regroupement."""
    marque = str(exemplaire.voiture_marque or "") if exemplaire.voiture_marque_id else "—"
    vm = exemplaire.voiture_modele if exemplaire.voiture_modele_id else None
    if niveau == "marque" or vm is None:
        return marque, marque
    morceaux = [marque, vm.nom_modele]
    if niveau in ("generation", "variante"):
        morceaux += [vm.generation or "", f"Ph.{vm.phase}" if vm.phase else ""]
    if niveau == "variante":
        morceaux.append(vm.nom_variante or "")
    libelle = " ".join(m for m in morceaux if m)
    return libelle.lower(), libelle


def _mise_en_circulation(exemplaire):
    if exemplaire.date_mise_en_circulation:
        return exemplaire.date_mise_en_circulation
    if exemplaire.annee_production:
        return date(exemplaire.annee_production, 1, 1)
    return None


def statut_garantie(exemplaire, jour, annees):
    """'sous', 'hors' ou 'inconnu' à la date de la maintenance."""
    debut = _mise_en_circulation(exemplaire)
    if not debut or not jour:
        return "inconnu"
    try:
        fin = debut.replace(year=debut.year + annees)
    except ValueError:  # 29 février
        fin = debut.replace(year=debut.year + annees, day=28)
    return "sous" if jour < fin else "hors"


def _montants_factures(maintenance_ids):
    """{maintenance_pk: {"pieces", "main_oeuvre", "autres", "total"}} des factures émises (HTVA)."""
    from facture.models import Facture, FactureLine
    res = defaultdict(lambda: {"pieces": ZERO, "main_oeuvre": ZERO, "autres": ZERO, "total": ZERO})
    lignes = (FactureLine.objects
              .filter(maintenance_id__in=maintenance_ids, facture__statut=Facture.Statut.EMISE,
                      facture__type_document=Facture.TypeDocument.FACTURE)
              .only("maintenance_id", "type_ligne", "quantity", "unit_price"))
    for l in lignes:
        r = res[l.maintenance_id]
        montant = l.total_ht
        if l.type_ligne == FactureLine.TypeLigne.PIECE:
            r["pieces"] += montant
        elif l.type_ligne == FactureLine.TypeLigne.MAIN_OEUVRE:
            r["main_oeuvre"] += montant
        else:
            r["autres"] += montant
        r["total"] += montant
    return res


def _groupe_vide():
    return {"n": 0, "total": ZERO, "pieces": ZERO, "main_oeuvre": ZERO, "min": None, "max": None,
            "estimes": 0, "km": 0, "n_km": 0}


def _ajouter(g, total, pieces, main_oeuvre, km=None, estime=False):
    g["n"] += 1
    g["total"] += total
    g["pieces"] += pieces
    g["main_oeuvre"] += main_oeuvre
    g["min"] = total if g["min"] is None else min(g["min"], total)
    g["max"] = total if g["max"] is None else max(g["max"], total)
    g["estimes"] += 1 if estime else 0
    if km:
        g["km"] += km
        g["n_km"] += 1


def _moyennes(g):
    n = g["n"]
    if not n:
        return None
    q = Decimal("0.01")
    return {
        "n": n, "moyenne": (g["total"] / n).quantize(q), "pieces": (g["pieces"] / n).quantize(q),
        "main_oeuvre": (g["main_oeuvre"] / n).quantize(q), "min": g["min"], "max": g["max"],
        "estimes": g["estimes"], "km": (g["km"] // g["n_km"]) if g["n_km"] else None,
    }


def stats_prix_entretien(societe, niveau="modele", type_maintenance="entretien", marque_id=None,
                         recherche="", annee_min=None, annee_max=None, garantie="tous", annees_garantie=2):
    niveau = niveau if niveau in NIVEAUX else "modele"
    groupes = defaultdict(lambda: {"libelle": "", "officiel": _groupe_vide(), "independant": _groupe_vide()})
    garde = {"sous": 0, "hors": 0, "inconnu": 0}

    def filtre_vehicule(prefixe):
        q = Q()
        if marque_id:
            q &= Q(**{f"{prefixe}voiture_marque_id": marque_id})
        if recherche:
            for mot in recherche.split():
                q &= (Q(**{f"{prefixe}voiture_modele__nom_modele__icontains": mot})
                      | Q(**{f"{prefixe}voiture_modele__generation__icontains": mot})
                      | Q(**{f"{prefixe}voiture_modele__nom_variante__icontains": mot})
                      | Q(**{f"{prefixe}voiture_marque__nom_marque__icontains": mot}))
        return q

    def garder(ex, jour):
        statut = statut_garantie(ex, jour, annees_garantie)
        if garantie != "tous" and statut != garantie:
            return False
        garde[statut] += 1
        return True

    # ---- Garage officiel : maintenances externes
    externes = (MaintenanceExterne.objects.filter(societe=societe)
                .filter(filtre_vehicule("voiture_exemplaire__"))
                .select_related("voiture_exemplaire__voiture_marque", "voiture_exemplaire__voiture_modele"))
    if type_maintenance:
        externes = externes.filter(type_maintenance=type_maintenance)
    if annee_min:
        externes = externes.filter(date_facture__year__gte=annee_min)
    if annee_max:
        externes = externes.filter(date_facture__year__lte=annee_max)
    for m in externes:
        ex = m.voiture_exemplaire
        if not garder(ex, m.date_facture):
            continue
        cle, libelle = _cle(ex, niveau)
        groupes[cle]["libelle"] = libelle
        _ajouter(groupes[cle]["officiel"], m.total_htva, m.pieces_htva, m.main_oeuvre_htva, m.kilometrage)

    # ---- Garage indépendant : maintenances de l'atelier
    internes = (Maintenance.objects.filter(societe=societe)
                .filter(filtre_vehicule("voiture_exemplaire__"))
                .select_related("voiture_exemplaire__voiture_marque", "voiture_exemplaire__voiture_modele"))
    if type_maintenance:
        internes = internes.filter(type_maintenance=type_maintenance)
    if annee_min:
        internes = internes.filter(date_intervention__year__gte=annee_min)
    if annee_max:
        internes = internes.filter(date_intervention__year__lte=annee_max)
    internes = [m for m in internes if m.voiture_exemplaire_id and garder(m.voiture_exemplaire, m.date_intervention)]
    factures = _montants_factures([m.pk for m in internes])
    sans_facture = [m for m in internes if factures.get(m.pk, {}).get("total", ZERO) <= 0]
    couts = {}
    if sans_facture:
        from facture.services import couts_revient_maintenances
        couts = couts_revient_maintenances(sans_facture)
    for m in internes:
        f = factures.get(m.pk)
        if f and f["total"] > 0:
            total, pieces, mo, estime = f["total"], f["pieces"], f["main_oeuvre"], False
        else:
            c = couts.get(m.pk) or {}
            total, pieces, mo, estime = c.get("total", ZERO), c.get("pieces", ZERO), c.get("main_oeuvre", ZERO), True
            if total <= 0:
                continue  # rien d'encodé : ne fausse pas la moyenne
        cle, libelle = _cle(m.voiture_exemplaire, niveau)
        groupes[cle]["libelle"] = libelle
        _ajouter(groupes[cle]["independant"], total, pieces, mo, m.kilometres_total, estime)

    lignes = []
    tot = {"officiel": _groupe_vide(), "independant": _groupe_vide()}
    for cle in sorted(groupes, key=lambda k: groupes[k]["libelle"].lower()):
        g = groupes[cle]
        for cote in ("officiel", "independant"):
            for k in ("n", "total", "pieces", "main_oeuvre", "estimes", "km", "n_km"):
                tot[cote][k] += g[cote][k]
            for k, f in (("min", min), ("max", max)):
                if g[cote][k] is not None:
                    tot[cote][k] = g[cote][k] if tot[cote][k] is None else f(tot[cote][k], g[cote][k])
        lignes.append(_ligne(g["libelle"], g["officiel"], g["independant"]))
    total = _ligne("Total", tot["officiel"], tot["independant"]) if lignes else None
    return {"lignes": lignes, "total": total, "garantie": garde}


def _ligne(libelle, officiel, independant):
    o, i = _moyennes(officiel), _moyennes(independant)
    ecart = economie = None
    if o and i and o["moyenne"]:
        ecart = ((i["moyenne"] - o["moyenne"]) / o["moyenne"] * 100).quantize(Decimal("0.1"))
        economie = (o["moyenne"] - i["moyenne"]).quantize(Decimal("0.01"))
    return {"libelle": libelle, "officiel": o, "independant": i, "ecart": ecart, "economie": economie}
