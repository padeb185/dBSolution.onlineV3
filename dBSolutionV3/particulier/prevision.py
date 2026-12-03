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
from datetime import date
from decimal import Decimal

from django.utils.translation import gettext as _g

from core import plan_entretien as pe

from . import rappels_auto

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
        "courroie": (pe.POSTES["courroie"][2], pe.POSTES["courroie"][3]),
    }
    res = {}
    for code in CODES:
        rappel = rappels.get(CODE_RAPPEL[code])
        km, mois = defauts[code]
        if rappel and code != "petit_entretien":
            km, mois = rappel.intervalle_km, rappel.intervalle_mois
        res[code] = {"actif": code != "courroie" or not rappels_auto.est_electrique(vehicule),
                     "rappel": rappel.pk if rappel else None, "rappel_actif": bool(rappel and rappel.actif),
                     "intervalle_km": km, "intervalle_mois": mois}
    return res


def postes(vehicule):
    evts = evenements(vehicule)
    regl = reglages(vehicule)
    orig = origine(vehicule)
    res = []
    for code in CODES:
        r = regl[code]
        res.append(pe.poste(
            code, r["intervalle_km"] or 0, r["intervalle_mois"] or 0, historique=evts[code], origine=orig,
            libelle=_g(pe.POSTES[code][0]), actif=r["actif"],
            remises=evts["gros_entretien"] if code == "petit_entretien" else None))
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

