"""
Période choisie (mois, année ou dates libres) et statistiques des dépenses par carte carburant / recharge.

    periode = periode_demandee(request.GET)       # {"mode", "debut", "fin", "annee", "mois", "libelle", "precedente"}
    stats = statistiques(operations, periode, operations_periode_precedente)
"""
import calendar
from collections import OrderedDict
from datetime import date, timedelta
from decimal import Decimal

from django.utils import formats, timezone
from django.utils.translation import gettext as _

ZERO = Decimal("0.00")
MODES = ("mois", "annee", "libre")


def _entier(v, defaut):
    try:
        return int(v)
    except (TypeError, ValueError):
        return defaut


def _date(v, defaut):
    try:
        return date.fromisoformat(v) if v else defaut
    except ValueError:
        return defaut


def periode_demandee(get, mode_defaut="mois"):
    """Période d'après les paramètres GET : periode=mois&mois=AAAA-MM, periode=annee&annee=AAAA, ou debut/fin."""
    aujourdhui = timezone.localdate()
    mode = get.get("periode") or ("libre" if get.get("debut") or get.get("fin") else mode_defaut)
    mode = mode if mode in MODES else mode_defaut
    if mode == "annee":
        annee = min(max(_entier(get.get("annee"), aujourdhui.year), 2000), 2100)
        debut, fin = date(annee, 1, 1), date(annee, 12, 31)
        precedente = (date(annee - 1, 1, 1), date(annee - 1, 12, 31))
        libelle = str(annee)
        mois = ""
    elif mode == "mois":
        mois = get.get("mois") or aujourdhui.strftime("%Y-%m")
        try:
            a, m = (int(x) for x in mois.split("-")[:2])
            debut = date(a, m, 1)
        except (ValueError, TypeError):
            debut = aujourdhui.replace(day=1)
        fin = debut.replace(day=calendar.monthrange(debut.year, debut.month)[1])
        avant = debut - timedelta(days=1)
        precedente = (avant.replace(day=1), avant)
        mois = debut.strftime("%Y-%m")
        annee = debut.year
        libelle = formats.date_format(debut, "YEAR_MONTH_FORMAT")
    else:
        debut = _date(get.get("debut"), aujourdhui.replace(day=1))
        fin = _date(get.get("fin"), aujourdhui)
        if fin < debut:
            debut, fin = fin, debut
        duree = (fin - debut).days + 1
        precedente = (debut - timedelta(days=duree), debut - timedelta(days=1))
        annee, mois = debut.year, ""
        libelle = f"{formats.date_format(debut, 'SHORT_DATE_FORMAT')} – {formats.date_format(fin, 'SHORT_DATE_FORMAT')}"
    return {"mode": mode, "debut": debut, "fin": fin, "annee": annee, "mois": mois or debut.strftime("%Y-%m"),
            "libelle": libelle, "precedente": precedente,
            "annees": list(range(aujourdhui.year, aujourdhui.year - 8, -1))}


def _variation(actuel, avant):
    if not avant:
        return None
    return ((actuel - avant) * 100 / avant).quantize(Decimal("0.1"))


def statistiques(ops, periode, ops_precedentes=()):
    """Totaux, moyennes, prix moyens par unité, répartition par mois / énergie / véhicule / station."""
    total_ttc = sum((o["ttc"] for o in ops), ZERO)
    total_ht = sum((o["ht"] for o in ops), ZERO)
    nb = len(ops)
    avant_ttc = sum((o["ttc"] for o in ops_precedentes), ZERO)

    quantites = OrderedDict()
    for o in ops:
        q = quantites.setdefault(o["unite"], {"unite": o["unite"], "quantite": Decimal("0"), "ttc": ZERO})
        q["quantite"] += o["quantite"]
        q["ttc"] += o["ttc"]
    for q in quantites.values():
        q["prix_moyen"] = (q["ttc"] / q["quantite"]).quantize(Decimal("0.001")) if q["quantite"] else None

    # Par mois : tous les mois de la période (vides compris), barres relatives au mois le plus élevé
    mois = OrderedDict()
    d = periode["debut"].replace(day=1)
    while d <= periode["fin"]:
        mois[d.strftime("%Y-%m")] = {"date": d, "nb": 0, "ttc": ZERO}
        d = (d.replace(day=28) + timedelta(days=4)).replace(day=1)
    for o in ops:
        m = mois.get(o["date"].strftime("%Y-%m"))
        if m is not None:
            m["nb"] += 1
            m["ttc"] += o["ttc"]
    plus_haut = max((m["ttc"] for m in mois.values()), default=ZERO)
    for m in mois.values():
        m["pct"] = int(m["ttc"] * 100 / plus_haut) if plus_haut else 0
        m["libelle"] = formats.date_format(m["date"], "YEAR_MONTH_FORMAT")

    def groupe(cle, libelle):
        g = OrderedDict()
        for o in ops:
            k = cle(o)
            e = g.setdefault(k, {"libelle": libelle(o), "nb": 0, "ttc": ZERO})
            e["nb"] += 1
            e["ttc"] += o["ttc"]
        liste = sorted(g.values(), key=lambda e: e["ttc"], reverse=True)
        for e in liste:
            e["pct"] = (e["ttc"] * 100 / total_ttc).quantize(Decimal("0.1")) if total_ttc else Decimal("0")
        return liste

    jours = (min(periode["fin"], timezone.localdate()) - periode["debut"]).days + 1
    return {
        "nb": nb, "ttc": total_ttc, "ht": total_ht, "tva": total_ttc - total_ht,
        "moyenne": (total_ttc / nb).quantize(Decimal("0.01")) if nb else ZERO,
        "par_jour": (total_ttc / jours).quantize(Decimal("0.01")) if jours > 0 else ZERO,
        "precedent_ttc": avant_ttc, "variation": _variation(total_ttc, avant_ttc),
        "quantites": list(quantites.values()),
        "mois": list(mois.values()) if len(mois) > 1 else [],
        "energies": groupe(lambda o: o["categorie_label"], lambda o: o["categorie_label"]),
        "vehicules": groupe(lambda o: o["immatriculation"], lambda o: f'{o["immatriculation"]} – {o["vehicule"]}')[:8],
        "stations": [s for s in groupe(lambda o: (o.get("station") or "").strip().lower(),
                                       lambda o: (o.get("station") or "").strip() or _("Station non renseignée"))][:8],
        "cartes": groupe(lambda o: o["carte"].pk if o.get("carte") else 0,
                         lambda o: str(o["carte"]) if o.get("carte") else _("Sans carte")),
    }
