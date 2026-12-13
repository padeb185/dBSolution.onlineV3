"""Alertes (documents expirés, à renouveler, manquants), synthèses des relevés et rentabilité VTC."""
from collections import OrderedDict
from decimal import Decimal

from django.utils import timezone

from . import reglementation as reg
from .models import ZERO, r2

CHAMPS = ("nb_courses", "km", "montant_brut", "commission", "pourboires", "net", "redevance", "revenu_societe")


def totaux(releves):
    t = {c: (0 if c in ("nb_courses", "km") else ZERO) for c in CHAMPS}
    for r in releves:
        for c in CHAMPS:
            v = getattr(r, c) or 0
            t[c] = t[c] + (int(v) if c in ("nb_courses", "km") else r2(v))
    t["nb_releves"] = len(releves)
    t["commission_pct"] = (r2(t["commission"] * 100 / t["montant_brut"]) if t["montant_brut"] else None)
    t["net_par_course"] = r2(t["net"] / t["nb_courses"]) if t["nb_courses"] else None
    t["net_par_km"] = (t["net"] / t["km"]).quantize(Decimal("0.001")) if t["km"] else None
    return t


def regrouper(releves, cle, libelle):
    """OrderedDict clé → {"libelle", "totaux"} ; `cle` / `libelle` : fonctions sur un relevé."""
    groupes = OrderedDict()
    for r in releves:
        k = cle(r)
        groupes.setdefault(k, {"libelle": libelle(r), "releves": []})["releves"].append(r)
    for g in groupes.values():
        g["totaux"] = totaux(g.pop("releves"))
    return groupes


def par_mois(releves):
    tries = sorted(releves, key=lambda r: r.date_reference)
    return regrouper(tries, lambda r: r.date_reference.strftime("%Y-%m"), lambda r: r.date_reference.replace(day=1))


def documents_manquants(code_pays, cible, titulaires, documents):
    """[(titulaire, [libellés manquants])] : documents obligatoires du pays non enregistrés."""
    requis = reg.obligatoires(code_pays, cible)
    presents = {}
    for d in documents:
        if d.cible != cible:
            continue
        t = d.chauffeur_id if cible == reg.CHAUFFEUR else d.vehicule_id if cible == reg.VEHICULE else "societe"
        presents.setdefault(t, set()).add(d.type_document)
    resultat = []
    for titulaire in titulaires:
        cle = "societe" if cible == reg.EXPLOITANT else titulaire.pk
        manque = [lib for code, _c, lib, _o in requis if code not in presents.get(cle, set())]
        if manque:
            resultat.append((titulaire, manque))
    return resultat


def alertes(code_pays, societe, chauffeurs, vehicules, documents, aujourdhui=None):
    aujourdhui = aujourdhui or timezone.localdate()
    expires = [d for d in documents if d.etat(aujourdhui) == "expire"]
    bientot = [d for d in documents if d.etat(aujourdhui) == "bientot"]
    manquants = (documents_manquants(code_pays, reg.EXPLOITANT, [societe], documents)
                 + documents_manquants(code_pays, reg.CHAUFFEUR, chauffeurs, documents)
                 + documents_manquants(code_pays, reg.VEHICULE, vehicules, documents))
    return {"expires": expires, "bientot": bientot, "manquants": manquants,
            "nombre": len(expires) + len(bientot) + sum(len(m) for _t, m in manquants)}


def rentabilite_vehicule(vehicule, releves):
    """Revenus VTC de la société (relevés) face aux coûts du véhicule (voiture_exemplaire.rentabilite)."""
    t = totaux(releves)
    ligne = {"vehicule": vehicule, "totaux": t, "couts": None, "erreur": False}
    try:
        from voiture.voiture_exemplaire.rentabilite import rentabilite
        r = rentabilite(vehicule.voiture_exemplaire)
        ligne["couts"] = {
            "energie": r["total_energie"], "maintenances": r["maintenances"]["total"],
            "annuels": r["couts_annuels"]["total"], "utilisation": r["utilisation"],
            "cout_net": r["cout_net"], "km": r["km"],
        }
        ligne["resultat_utilisation"] = r2(t["revenu_societe"] - r["utilisation"])
        ligne["resultat"] = r2(t["revenu_societe"] - r["cout_net"])
    except Exception:
        ligne["erreur"] = True
    return ligne
