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
    t["brut_par_km"] = (t["montant_brut"] / t["km"]).quantize(Decimal("0.001")) if t["km"] else None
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


def manquants_detail(code_pays, cible, titulaires, documents):
    """[{"titulaire", "cible", "docs": [(code, libellé)]}] : documents obligatoires manquants, avec leur code
    (lien « Ajouter » prérempli)."""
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
        docs = [(code, lib) for code, _c, lib, _o in requis if code not in presents.get(cle, set())]
        if docs:
            resultat.append({"titulaire": titulaire, "cible": cible, "docs": docs})
    return resultat


def alertes(code_pays, societe, chauffeurs, vehicules, documents, aujourdhui=None):
    aujourdhui = aujourdhui or timezone.localdate()
    expires = [d for d in documents if d.etat(aujourdhui) == "expire"]
    bientot = [d for d in documents if d.etat(aujourdhui) == "bientot"]
    manquants = (documents_manquants(code_pays, reg.EXPLOITANT, [societe], documents)
                 + documents_manquants(code_pays, reg.CHAUFFEUR, chauffeurs, documents)
                 + documents_manquants(code_pays, reg.VEHICULE, vehicules, documents))
    detail = (manquants_detail(code_pays, reg.EXPLOITANT, [societe], documents)
              + manquants_detail(code_pays, reg.CHAUFFEUR, chauffeurs, documents)
              + manquants_detail(code_pays, reg.VEHICULE, vehicules, documents))
    return {"expires": expires, "bientot": bientot, "manquants": manquants, "manquants_detail": detail,
            "nombre": len(expires) + len(bientot) + sum(len(m) for _t, m in manquants)}


# ------------------------------------------------------------------
# Coûts d'un véhicule VTC par poste
# ------------------------------------------------------------------
# Types d'intervention (Maintenance.TypeMaintenance) regroupés par poste ; le reste = mécanique
POSTES_ENTRETIEN = {"checkup", "entretien", "niveaux", "LUBRIFICATION", "nettoyage_exterieur", "nettoyage_interieur",
                    "POLISH", "DECONTAMINATION", "CIRE", "CERAMIQUE", "ESSUYAGE"}
POSTES_PNEUS = {"pneus", "CREVAISON"}
POSTES_CARROSSERIE = {"CARROSSERIE_INTERNE", "CARROSSERIE_EXTERNE", "VITRAGE", "ACCIDENT"}


def poste_maintenance(code):
    if code in POSTES_PNEUS:
        return "pneus"
    if code in POSTES_ENTRETIEN:
        return "entretien"
    if code in POSTES_CARROSSERIE:
        return "carrosserie"
    return "mecanique"


def _normaliser_immat(v):
    return "".join(ch for ch in (v or "").upper() if ch.isalnum())


def amortissement_vehicule(ex, aujourdhui=None):
    """Immobilisation (Comptabilité) dont l'immatriculation est celle du véhicule : plan, dotation, cumul."""
    aujourdhui = aujourdhui or timezone.localdate()
    cle = _normaliser_immat(getattr(ex, "immatriculation", ""))
    if not cle:
        return None
    try:
        from compta.models import Immobilisation
        candidates = Immobilisation.objects.filter(societe_id=ex.societe_id).exclude(immatriculation="")
        immo = next((i for i in candidates if _normaliser_immat(i.immatriculation) == cle), None)
    except Exception:
        return None
    if immo is None:
        return None
    annee = aujourdhui.year
    return {
        "immobilisation": immo, "methode": immo.get_methode_display(), "duree": immo.duree_annees,
        "base": immo.base_amortissable, "dotation_annee": immo.dotation(annee),
        "cumul": immo.cumul_fin(annee), "vnc": immo.vnc_fin(annee), "annee": annee,
    }


def couts_vehicule(ex):
    """Postes de coût HTVA depuis l'achat : achat, énergie, entretien, pneus, mécanique, carrosserie,
    assurance et taxes, amortissement (si immobilisé en comptabilité), revente."""
    from voiture.voiture_exemplaire.rentabilite import rentabilite
    r = rentabilite(ex)
    en = r["energie"]
    carburant = r2(en["carburant"]["ht"] + (en.get("carburant_estime") or {}).get("ht", ZERO))
    postes_mt = {"entretien": ZERO, "pneus": ZERO, "mecanique": ZERO, "carrosserie": ZERO}
    for l in r["maintenances"]["lignes"]:
        postes_mt[poste_maintenance(l.get("code") or "")] += r2(l["total"])
    exploitation = {
        "carburant": carburant,
        "electricite": r2(en["electricite"]["ht"]),
        "adblue": r2(en["adblue"]["ht"]),
        **{k: r2(v) for k, v in postes_mt.items()},
        "annuels": r2(r["couts_annuels"]["total"]),
    }
    total_exploitation = r2(sum(exploitation.values(), ZERO))
    amort = amortissement_vehicule(ex)
    immo = amort["immobilisation"] if amort else None

    # Achat : fiche du véhicule ; à défaut, immobilisation comptable (valeur d'acquisition + frais accessoires HTVA)
    achat, source_achat = r["acquisition"]["total"], "vehicule"
    if not achat and immo is not None and immo.valeur_comptable_brute:
        achat, source_achat = r2(immo.valeur_comptable_brute), "immobilisation"

    # Revente : vente réelle > valeur saisie sur la fiche > valeur résiduelle saisie dans l'immobilisation
    # > estimation automatique (décote selon l'âge et les km ; prix de l'immobilisation si la fiche n'en a pas)
    valeur_revente, source_revente = r["valeur_revente"], ("estimation" if r["revente_auto"] else "vehicule")
    if r["vente"]:
        source_revente = "vente"
    elif (r["revente_auto"] or not valeur_revente) and immo is not None and immo.valeur_residuelle:
        valeur_revente, source_revente = r2(immo.valeur_residuelle), "residuelle"
    elif not valeur_revente and immo is not None:
        try:
            from core.decote import estimer
            modele = ex.voiture_modele
            marque = getattr(getattr(modele, "voiture_marque", None), "nom_marque", "") if modele else ""
            moteur = getattr(ex, "voiture_moteur", None)
            energie = getattr(moteur, "carburant", "") if moteur is not None else ""
            estimation = estimer(immo.valeur_acquisition, marque, energie, ex.date_mise_en_circulation,
                                 ex.date_achat or immo.date_acquisition, ex.kilometres_chassis, ex.kilometrage_achat)
        except Exception:
            estimation = None
        if estimation and estimation.get("valeur"):
            valeur_revente, source_revente = r2(estimation["valeur"]), "estimation"
    cout_net = r2(achat + total_exploitation + r2(r.get("frais_vente")) - valeur_revente)
    return {
        "achat": achat, "source_achat": source_achat, "source_revente": source_revente,
        "financement": bool(r["financement"]),
        "carburant_estime": r2((en.get("carburant_estime") or {}).get("ht", ZERO)),
        **exploitation,
        "total_exploitation": total_exploitation,
        "energie": r2(exploitation["carburant"] + exploitation["electricite"] + exploitation["adblue"]),
        "amortissement": amort,
        "valeur_revente": valeur_revente, "revente_auto": source_revente == "estimation",
        "cout_net": cout_net, "km": r["km"],
    }


def rentabilite_vehicule(vehicule, releves):
    """Revenus VTC de la société (relevés) face aux coûts du véhicule, poste par poste."""
    t = totaux(releves)
    ligne = {"vehicule": vehicule, "totaux": t, "couts": None, "erreur": False}
    try:
        c = couts_vehicule(vehicule.voiture_exemplaire)
    except Exception:
        ligne["erreur"] = True
        return ligne
    revenus = t["revenu_societe"]
    ligne["couts"] = c
    # 1) exploitation (sans le prix du véhicule) ; 2) après amortissement comptable ; 3) global : achat − revente
    ligne["resultat_utilisation"] = r2(revenus - c["total_exploitation"])
    ligne["resultat_amorti"] = (r2(revenus - c["total_exploitation"] - c["amortissement"]["cumul"])
                                if c["amortissement"] else None)
    ligne["resultat"] = r2(revenus - c["cout_net"])
    km = c["km"] or 0
    ligne["cout_km"] = (r2(c["total_exploitation"] / km) if km else None)
    return ligne
