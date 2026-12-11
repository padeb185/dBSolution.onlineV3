"""
Rappels d'entretien et prévision des frais d'un véhicule de particulier (moteur commun : core/plan_entretien.py).

Postes : petit entretien (vidange), gros entretien (grande révision), disques et plaquettes avant (60 000 km)
et arrière (80 000 km), courroie de distribution (thermique). Les réglages sont les rappels automatiques
du véhicule (codes « entretien », « gros_entretien », « freins_avant », « freins_arriere », « courroie ») :
leurs intervalles servent à la prévision et leurs échéances aux notifications.

Interventions reconnues :
  • petit entretien : entretien Révision / Vidange, maintenance Entretien / Check-up ;
  • gros entretien  : les mêmes, cochées « Gros entretien (grande révision) » (remettent aussi le petit à zéro) ;
  • freins          : entretien Freins ou maintenance Freins, avec l'essieu avant / arrière / les deux
                      (sans essieu : non compté) ; « les deux » : montant réparti selon les prix indicatifs ;
  • courroie        : entretien Distribution, maintenance Courroie de distribution.
"""
import math
from collections import OrderedDict
from datetime import date, timedelta
from decimal import Decimal

from django.utils.translation import gettext as _g

from core import plan_entretien as pe

from . import rappels_auto

ZERO = Decimal("0.00")

TYPES_PETIT_ENTRETIEN = rappels_auto.TYPES_ENTRETIEN_PERIODIQUE                 # revision, vidange
TYPES_PETITE_MAINTENANCE = rappels_auto.TYPES_MAINTENANCE_PERIODIQUE                # entretien, checkup
TYPES_FREINS = ("freins",)
CODES = ("petit_entretien", "gros_entretien", "freins_avant", "freins_arriere", "courroie")
# code du poste → code du rappel automatique
CODE_RAPPEL = {"petit_entretien": "entretien", "gros_entretien": "gros_entretien",
               "freins_avant": "freins_avant", "freins_arriere": "freins_arriere", "courroie": "courroie"}
TYPE_RAPPEL = {"gros_entretien": "revision", "freins_avant": "freins", "freins_arriere": "freins"}


def _evt(jour, km, montant):
    return {"date": jour, "km": km, "montant": Decimal(montant) if montant else None}


def evenements(vehicule):
    """{poste: [{"date", "km", "montant"}]} des interventions encodées."""
    res = {c: [] for c in CODES}
    part_av = pe.POSTES["freins_avant"][4] / (pe.POSTES["freins_avant"][4] + pe.POSTES["freins_arriere"][4])

    def freins(jour, km, montant, essieu):
        if essieu == "avant":
            res["freins_avant"].append(_evt(jour, km, montant))
        elif essieu == "arriere":
            res["freins_arriere"].append(_evt(jour, km, montant))
        elif essieu == "les_deux":
            m = Decimal(montant or 0)
            res["freins_avant"].append(_evt(jour, km, pe.arrondi(m * part_av) if m else None))
            res["freins_arriere"].append(_evt(jour, km, pe.arrondi(m - m * part_av) if m else None))

    for e in vehicule.entretiens.all():
        if e.type in TYPES_PETIT_ENTRETIEN:
            res["gros_entretien" if e.gros_entretien else "petit_entretien"].append(_evt(e.date, e.kilometrage, e.montant))
        elif e.type in TYPES_FREINS:
            freins(e.date, e.kilometrage, e.montant, e.essieu)
        elif e.type in rappels_auto.TYPES_ENTRETIEN_COURROIE:
            res["courroie"].append(_evt(e.date, e.kilometrage, e.montant))
    for m in vehicule.maintenances.all():
        if m.type_maintenance in TYPES_PETITE_MAINTENANCE:
            res["gros_entretien" if m.gros_entretien else "petit_entretien"].append(
                _evt(m.date, m.kilometrage, m.total_tvac))
        elif m.type_maintenance in TYPES_FREINS:
            freins(m.date, m.kilometrage, m.total_tvac, m.essieu)
        elif m.type_maintenance in rappels_auto.TYPES_MAINTENANCE_COURROIE:
            res["courroie"].append(_evt(m.date, m.kilometrage, m.total_tvac))
    for liste in res.values():
        liste.sort(key=lambda x: (x["date"], x["km"] or 0))
    return res


def origine(vehicule):
    """Point de départ sans intervention : mise en circulation (0 km), sinon l'achat."""
    mec = rappels_auto.mise_en_circulation(vehicule)
    if mec:
        return {"date": mec, "km": 0}
    if vehicule.date_achat:
        return {"date": vehicule.date_achat, "km": vehicule.kilometrage_achat or 0}
    return None


def points_km(vehicule):
    pts = [(r.date, r.kilometrage) for r in vehicule.releves.all()]
    pts += [(p.date, p.kilometrage) for p in vehicule.pleins.all() if p.kilometrage]
    pts += [(e.date, e.kilometrage) for e in vehicule.entretiens.all() if e.kilometrage]
    pts += [(m.date, m.kilometrage) for m in vehicule.maintenances.all() if m.kilometrage]
    if vehicule.date_achat and vehicule.kilometrage_achat is not None:
        pts.append((vehicule.date_achat, vehicule.kilometrage_achat))
    return pts


def reglages(vehicule):
    """{poste: {"actif", "rappel", "intervalle_km", "intervalle_mois"}} : rappels, sinon valeurs par défaut."""
    rappels = {r.code: r for r in vehicule.rappels.filter(code__in=CODE_RAPPEL.values())}
    r_petit = rappels.get("entretien")
    long_life = bool(r_petit and (r_petit.intervalle_mois or 12) >= 24)
    km_petit = r_petit.intervalle_km if r_petit and r_petit.intervalle_km else \
        rappels_auto.km_par_defaut(vehicule, long_life)
    mois_petit = r_petit.intervalle_mois if r_petit and r_petit.intervalle_mois else 12
    defauts = {
        "petit_entretien": (km_petit, mois_petit),
        "gros_entretien": (km_petit * 2, mois_petit * 2),
        "freins_avant": (pe.POSTES["freins_avant"][2], None),
        "freins_arriere": (pe.POSTES["freins_arriere"][2], None),
        "courroie": (lambda c: (c[0], c[1] * 12 if c[1] else None))(rappels_auto.courroie_constructeur(vehicule)),
    }
    res = {}
    for code in CODES:
        rappel = rappels.get(CODE_RAPPEL[code])
        km, mois = defauts[code]
        if rappel and code != "petit_entretien":
            km, mois = rappel.intervalle_km, rappel.intervalle_mois
        res[code] = {"actif": code != "courroie" or not rappels_auto.sans_courroie(vehicule),
                     "rappel": rappel.pk if rappel else None, "rappel_actif": bool(rappel and rappel.actif),
                     "intervalle_km": km, "intervalle_mois": mois}
    return res


# Confidentialité : une moyenne d'autres utilisateurs n'est utilisée qu'avec au moins 3 véhicules différents
MIN_VEHICULES_REFERENCE = 3


def references(vehicule):
    """{poste: {"modele": (moyenne TVAC, n), "marque": (moyenne TVAC, n)}} des petits et gros entretiens
    payés par les autres utilisateurs pour la même marque / le même modèle (moyennes anonymes, au moins
    MIN_VEHICULES_REFERENCE véhicules différents)."""
    from .models import Entretien, MaintenanceParticulier
    marque = (vehicule.marque or "").strip()
    if not marque:
        return {}
    modele = (vehicule.modele or "").strip()
    res = {}
    for code, gros in (("petit_entretien", False), ("gros_entretien", True)):
        res[code] = {}
        niveaux = [("marque", {"vehicule__marque__iexact": marque})]
        if modele:
            niveaux.insert(0, ("modele", {"vehicule__marque__iexact": marque, "vehicule__modele__iexact": modele}))
        for niveau, filtre in niveaux:
            total, nombre, vehicules = Decimal(0), 0, set()
            for qs, champ in (
                    (Entretien.objects.filter(type__in=TYPES_PETIT_ENTRETIEN), "montant"),
                    (MaintenanceParticulier.objects.filter(type_maintenance__in=TYPES_PETITE_MAINTENANCE),
                     "total_tvac")):
                lignes = (qs.filter(gros_entretien=gros, **{f"{champ}__gt": 0}, **filtre)
                          .exclude(vehicule=vehicule).values_list("vehicule_id", champ))
                for vid, montant in lignes:
                    total += Decimal(montant)
                    nombre += 1
                    vehicules.add(vid)
            if nombre and len(vehicules) >= MIN_VEHICULES_REFERENCE:
                res[code][niveau] = (total / nombre, nombre)
    return res


def postes(vehicule):
    evts = evenements(vehicule)
    regl = reglages(vehicule)
    orig = origine(vehicule)
    refs = references(vehicule)
    res = []
    for code in CODES:
        r = regl[code]
        res.append(pe.poste(
            code, r["intervalle_km"] or 0, r["intervalle_mois"] or 0, historique=evts[code], origine=orig,
            libelle=_g(pe.POSTES[code][0]), actif=r["actif"],
            remises=evts["gros_entretien"] if code == "petit_entretien" else None,
            marque=vehicule.marque, references=refs.get(code)))
    return res, regl


def _json(valeur):
    """Dates en ISO, Decimal en texte (comme le reste de l'API)."""
    if isinstance(valeur, dict):
        return {k: _json(v) for k, v in valeur.items()}
    if isinstance(valeur, (list, tuple)):
        return [_json(v) for v in valeur]
    if isinstance(valeur, date):
        return valeur.isoformat()
    if isinstance(valeur, Decimal):
        return str(valeur)
    return valeur


def prevision(vehicule, horizon_mois=36, simuler_km=None, simuler_date=None):
    """Plan complet du véhicule ; simuler_km / simuler_date : « si je fais l'entretien à ce moment-là »."""
    liste, regl = postes(vehicule)
    km = vehicule.kilometrage_actuel
    res = pe.plan_complet(liste, km, points_km(vehicule), horizon_mois=horizon_mois)
    completer(vehicule, res["prevision"], km, res["km_par_an"] / 365.0)
    for d in res["postes"]:
        d["reglage"] = regl[d["code"]]
    if simuler_km is not None or simuler_date is not None:
        jour = simuler_date or date.today()
        km_sim = simuler_km if simuler_km is not None else \
            pe.km_pour_date(jour, km, res["km_par_an"] / 365.0, date.today())
        res["simulation"] = {"date": jour, "km": km_sim, "postes": [
            {"code": p["code"], "libelle": p["libelle"], **pe.simulation(p, jour, km_sim)}
            for p in liste if p["actif"] and pe.base(p)]}
    res["vehicule"] = {"id": vehicule.pk, "libelle": str(vehicule)}
    return _json(res)


# ------------------------------------------------------------------
# Pneus et énergie (carburant, recharges) : ajoutés aux frais prévus
# ------------------------------------------------------------------
DUREE_PNEUS_KM = 40000                   # durée de vie d'un train sans historique de remplacement
PRIX_TRAIN_PNEUS = Decimal("250")        # prix indicatif d'un train (2 pneus) monté, TVAC
COULEURS_PNEUS = {"avant": "#16a34a", "arriere": "#65a30d"}
COULEURS_ENERGIE = {"L": "#ea580c", "kWh": "#0ea5e9", "kg": "#a16207"}


def _date_dans(jours, aujourdhui):
    return aujourdhui + timedelta(days=max(0, math.ceil(jours)))


def lignes_pneus(vehicule, km_actuel, kmj, aujourdhui, fin):
    """
    Remplacements prévus des trains de pneus en service : durée de vie = kilométrage moyen des trains
    remplacés de l'essieu, sinon 40 000 km ; deux montes (été / hiver) sur un essieu : chacune roule la
    moitié du temps. Coût : prix du train, sinon dernier prix connu de l'essieu, sinon prix indicatif.
    Sans train encodé : poste « pneus » classique (jeu complet tous les 40 000 km depuis le dernier
    entretien Pneus, sinon depuis l'achat / la mise en circulation).
    """
    from .calculs import statistiques_pneus
    from .models import TrainPneus
    tous = list(vehicule.trains_pneus.all())
    if not tous:
        evts = [_evt(e.date, e.kilometrage, e.montant) for e in vehicule.entretiens.all() if e.type == "pneus"]
        evts += [_evt(m.date, m.kilometrage, m.total_tvac) for m in vehicule.maintenances.all()
                 if m.type_maintenance == "pneus"]
        p = pe.poste("pneus", historique=evts, origine=origine(vehicule), libelle=_g(pe.POSTES["pneus"][0]))
        return pe.occurrences(p, km_actuel, kmj, aujourdhui, fin)
    if kmj <= 0:
        return []
    stats = {s["position"]: s for s in statistiques_pneus(tous)["par_position"]}
    types = dict(TrainPneus.TypePneus.choices)
    res = []
    for pos, lib_pos in TrainPneus.Position.choices:
        actifs = [t for t in tous if t.actif and t.position == pos]
        if not actifs:
            continue
        duree = stats.get(pos, {}).get("km_moyen_remplacement") or DUREE_PNEUS_KM
        part = 1.0 / len({t.monte for t in actifs})
        prix_connus = [t.prix for t in sorted(tous, key=lambda t: t.numero) if t.position == pos and t.prix]
        for t in actifs:
            prix = Decimal(t.prix or (prix_connus[-1] if prix_connus else PRIX_TRAIN_PNEUS))
            km_train = max(0, duree - t.km_effectues(km_actuel))      # km encore à faire avec ce train
            for _i in range(20):
                jours = km_train / (kmj * part)
                jour = _date_dans(jours, aujourdhui)
                if jour > fin:
                    break
                res.append({"code": f"pneus_{pos}", "libelle": f"{_g('Pneus')} {lib_pos.lower()} ({types[t.type_pneus]})",
                            "couleur": COULEURS_PNEUS[pos], "date": jour,
                            "km": int(round(km_actuel + (jour - aujourdhui).days * kmj)), "cout": pe.arrondi(prix),
                            "inclus": False})
                km_train += duree
    return res


def _libelle_energie(unite):
    from .calculs import POSTES_COUT_KM
    from .models import Carburant
    noms = dict(POSTES_COUT_KM)
    return {"L": str(noms["carburant"]), "kWh": str(noms["recharge"])}.get(unite, str(Carburant.GNC.label))


def energie(vehicule, km_actuel, kmj, aujourdhui, fin):
    """
    Carburant et recharges prévus : kilomètres de l'horizon × consommation × prix moyen.
    Consommation : moyenne entre pleins complets, sinon consommation globale (quantités depuis le premier
    plein ÷ kilomètres parcourus). Prix : moyenne pondérée des 12 derniers mois, sinon de tout l'historique.
    Hybride rechargeable : carburant et électricité sont prévus séparément, chacun sur tous les kilomètres.
    """
    from .calculs import consommation, famille_carburant, famille_principale
    pleins = [p for p in vehicule.pleins.all() if p.quantite and p.kilometrage]
    familles = sorted({famille_carburant(p.carburant) for p in pleins}) or [famille_principale(vehicule)]
    jours_total = (fin - aujourdhui).days
    res = []
    for unite in familles:
        ps = sorted((p for p in pleins if famille_carburant(p.carburant) == unite), key=lambda p: (p.kilometrage, p.date))
        conso, source = consommation(vehicule, unite)["moyenne"], "pleins_complets"
        if conso is None and len(ps) >= 2 and ps[-1].kilometrage > ps[0].kilometrage:
            q = sum((Decimal(p.quantite) for p in ps[1:]), ZERO)
            conso, source = (q / (ps[-1].kilometrage - ps[0].kilometrage) * 100).quantize(Decimal("0.01")), "globale"
        recents = [p for p in ps if p.montant and (aujourdhui - p.date).days <= 365] or [p for p in ps if p.montant]
        quantite_prix = sum((Decimal(p.quantite) for p in recents), ZERO)
        prix = (sum((Decimal(p.montant) for p in recents), ZERO) / quantite_prix).quantize(Decimal("0.001")) \
            if quantite_prix else None
        if conso is None or prix is None or kmj <= 0:
            continue
        km_horizon = jours_total * kmj
        quantite = Decimal(str(km_horizon)) * conso / 100
        par_annee, jour = OrderedDict(), aujourdhui
        while jour < fin:
            fin_annee = min(date(jour.year + 1, 1, 1), fin)
            km_annee = Decimal(str((fin_annee - jour).days * kmj))
            par_annee[jour.year] = pe.arrondi(km_annee * conso / 100 * prix)
            jour = fin_annee
        res.append({
            "code": {"L": "carburant", "kWh": "recharge"}.get(unite, "gnc"), "libelle": _libelle_energie(unite),
            "couleur": COULEURS_ENERGIE.get(unite, "#a16207"), "unite": unite, "conso": conso, "source_conso": source,
            "prix_unitaire": prix, "km": int(round(km_horizon)), "quantite": pe.arrondi(quantite),
            "total": pe.arrondi(quantite * prix), "par_annee": [{"annee": a, "total": v} for a, v in par_annee.items()],
        })
    return res


def completer(vehicule, prev, km_actuel, kmj, aujourdhui=None):
    """Ajoute pneus (lignes) et énergie à la prévision ; totaux : entretien, énergie et ensemble."""
    aujourdhui = aujourdhui or date.today()
    fin = prev["fin"]
    pneus = lignes_pneus(vehicule, km_actuel, kmj, aujourdhui, fin)
    prev["lignes"] = sorted(prev["lignes"] + pneus, key=lambda l: (l["date"], l["code"]))
    total_entretien = sum((l["cout"] for l in prev["lignes"]), ZERO)
    par_annee = OrderedDict()
    for l in prev["lignes"]:
        par_annee.setdefault(l["date"].year, {"entretien": ZERO, "energie": ZERO})["entretien"] += l["cout"]
    par_poste = OrderedDict((p["code"], p) for p in prev["par_poste"])
    for l in pneus:
        p = par_poste.setdefault(l["code"], {"code": l["code"], "libelle": l["libelle"].split(" (")[0],
                                               "couleur": l["couleur"], "total": ZERO})
        p["total"] = pe.arrondi(p["total"] + l["cout"])
    nrj = energie(vehicule, km_actuel, kmj, aujourdhui, fin)
    total_energie = sum((e["total"] for e in nrj), ZERO)
    for e in nrj:
        for a in e["par_annee"]:
            par_annee.setdefault(a["annee"], {"entretien": ZERO, "energie": ZERO})["energie"] += a["total"]
        par_poste[e["code"]] = {"code": e["code"], "libelle": e["libelle"], "couleur": e["couleur"], "total": e["total"]}
    total = total_entretien + total_energie
    km_horizon = prev["km_horizon"]
    horizon = prev["horizon_mois"]
    prev.update({
        "total": pe.arrondi(total), "total_entretien": pe.arrondi(total_entretien),
        "total_energie": pe.arrondi(total_energie), "energie": nrj,
        "par_annee": [{"annee": a, "entretien": pe.arrondi(v["entretien"]), "energie": pe.arrondi(v["energie"]),
                       "total": pe.arrondi(v["entretien"] + v["energie"])} for a, v in sorted(par_annee.items())],
        "par_poste": list(par_poste.values()),
        "provision_mensuelle": pe.arrondi(total / horizon) if horizon else ZERO,
        "cout_km": (total_entretien / km_horizon).quantize(Decimal("0.001")) if km_horizon else None,
        "cout_km_energie": (total_energie / km_horizon).quantize(Decimal("0.001")) if km_horizon else None,
        "cout_km_total": (total / km_horizon).quantize(Decimal("0.001")) if km_horizon else None,
    })
    return prev


def appliquer(vehicule, donnees):
    """
    Réglages : {poste: {"rappel": bool, "intervalle_km": int|None, "intervalle_mois": int|None}}.
    Rappel activé : rappel automatique créé ou mis à jour, échéance calculée depuis la dernière intervention ;
    désactivé : rappel supprimé. Le petit entretien et la courroie restent réglés par le plan d'entretien.
    """
    from .models import Rappel
    liste, _regl = postes(vehicule)
    par_code = {p["code"]: p for p in liste}
    for code in ("gros_entretien", "freins_avant", "freins_arriere"):
        if code not in (donnees or {}):
            continue
        d = donnees[code] or {}
        rappel = vehicule.rappels.filter(code=CODE_RAPPEL[code]).first()
        if not d.get("rappel", True):
            if rappel:
                rappel.delete()
            continue
        p = par_code[code]
        km = d.get("intervalle_km", p["intervalle_km"])
        mois = d.get("intervalle_mois", p["intervalle_mois"])
        p["intervalle_km"] = int(km) if km not in (None, "", 0, "0") else None
        p["intervalle_mois"] = int(mois) if mois not in (None, "", 0, "0") else None
        ech_date, ech_km = pe.echeances(p)
        rappel = rappel or Rappel(vehicule=vehicule, code=CODE_RAPPEL[code])
        rappel.libelle = str(p["libelle"])[:120]
        rappel.type_entretien = TYPE_RAPPEL[code]
        rappel.intervalle_km, rappel.intervalle_mois = p["intervalle_km"], p["intervalle_mois"]
        rappel.echeance_date, rappel.echeance_km = ech_date, ech_km
        rappel.actif = True
        rappel.save()
    return prevision(vehicule)


def apres_intervention(vehicule, jour, km, gros=False, essieu=""):
    """Gros entretien ou freins encodés : les rappels correspondants repartent de cette date / ce kilométrage."""
    from .calculs import marquer_fait
    codes = []
    if gros:
        codes.append("gros_entretien")        # le petit entretien : rappels_auto.apres_entretien
    if essieu in ("avant", "les_deux"):
        codes.append("freins_avant")
    if essieu in ("arriere", "les_deux"):
        codes.append("freins_arriere")
    for rappel in vehicule.rappels.filter(code__in=codes):
        marquer_fait(rappel, jour, km if km is not None else vehicule.kilometrage_actuel)


def resume_rappels(vehicule):
    """Prochaines échéances (pour l'accueil) : [{code, libelle, statut, date_prevue, km_restants}]."""
    liste, _regl = postes(vehicule)
    km = vehicule.kilometrage_actuel
    kmj, _s = pe.km_par_jour(points_km(vehicule) + [(date.today(), km)])
    return _json([{"code": p["code"], "libelle": p["libelle"], **pe.prochaine(p, km, kmj)}
                  for p in liste if p["actif"] and pe.base(p)])

