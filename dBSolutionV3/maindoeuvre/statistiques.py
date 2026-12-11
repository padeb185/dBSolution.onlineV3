"""
Statistiques des mécaniciens : interventions (maintenances) et main-d'œuvre (temps, facturé, coût de revient).

- Direction : tous les mécaniciens + détail par mécanicien ;
- Mécanicien (et autres rôles d'atelier) : ses propres statistiques, sans coût de revient (salaires).

Une maintenance compte pour chaque technicien qui y figure (mécanicien, chef mécanicien, apprenti, technicien).
"""
import calendar
from collections import Counter, OrderedDict
from datetime import date
from decimal import Decimal

from django.db.models import Q
from django.utils import timezone
from django.utils.translation import gettext as _

ZERO = Decimal("0.00")
TYPES_PERIODE = ("mois", "trimestre", "annee", "tout")
CHAMPS_TECHNICIEN = ("mecanicien_id", "chef_mecanicien_id", "apprentis_id", "tech_technicien_id")


def periode(request):
    """Période demandée (mois / trimestre / année / tout) : dict avec bornes debut / fin."""
    aujourdhui = timezone.localdate()
    type_periode = request.GET.get("periode", "annee")
    if type_periode not in TYPES_PERIODE:
        type_periode = "annee"

    def entier(nom, defaut):
        try:
            return int(request.GET.get(nom, defaut))
        except (TypeError, ValueError):
            return defaut

    annee = entier("annee", aujourdhui.year)
    numero = entier("numero", aujourdhui.month if type_periode == "mois" else (aujourdhui.month - 1) // 3 + 1)
    debut = fin = None
    if type_periode == "mois":
        numero = min(max(numero, 1), 12)
        debut, fin = date(annee, numero, 1), date(annee, numero, calendar.monthrange(annee, numero)[1])
    elif type_periode == "trimestre":
        numero = min(max(numero, 1), 4)
        m = (numero - 1) * 3 + 1
        debut, fin = date(annee, m, 1), date(annee, m + 2, calendar.monthrange(annee, m + 2)[1])
    elif type_periode == "annee":
        debut, fin = date(annee, 1, 1), date(annee, 12, 31)
    return {"type_periode": type_periode, "annee": annee, "numero": numero, "debut": debut, "fin": fin,
            "annees": range(aujourdhui.year - 5, aujourdhui.year + 1), "mois": range(1, 13), "trimestres": range(1, 5)}


def _heures(minutes):
    return (Decimal(minutes or 0) / Decimal(60)).quantize(Decimal("0.01"))


def _q_technicien(uid):
    q = Q()
    for champ in CHAMPS_TECHNICIEN:
        q |= Q(**{champ: uid})
    return q


def parts_main_oeuvre(mains, utilisateur_id=None):
    """
    Mode multi-mécaniciens : chaque fiche est répartie entre ses intervenants (temps, facturé au prorata,
    coût de revient de chacun). Sans intervenant : la fiche entière revient à son technicien.
    """
    from types import SimpleNamespace
    res = []
    for mo in mains:
        for p in mo.parts():
            if utilisateur_id is not None and str(p["utilisateur_id"]) != str(utilisateur_id):
                continue
            res.append(SimpleNamespace(
                temps_minutes=p["minutes"], cout_total=p["facture"],
                cout_interne=p["cout"] if p["cout"] is not None else mo.cout_interne,
                voiture_exemplaire_id=mo.voiture_exemplaire_id, utilisateur_id=p["utilisateur_id"], date=mo.date))
    return res


def _techniciens(m):
    return {getattr(m, c) for c in CHAMPS_TECHNICIEN if getattr(m, c)}


def _cumul(maintenances, mains, avec_couts):
    minutes = sum((mo.temps_minutes or 0 for mo in mains), 0)
    heures = _heures(minutes)
    facture = sum((mo.cout_total for mo in mains), ZERO)
    res = {
        "nb_interventions": len(maintenances),
        "nb_vehicules": len({m.voiture_exemplaire_id for m in maintenances if m.voiture_exemplaire_id}
                            | {mo.voiture_exemplaire_id for mo in mains if mo.voiture_exemplaire_id}),
        "nb_fiches": len(mains),
        "heures": heures,
        "temps_display": f"{minutes // 60}h{minutes % 60:02d}",
        "facture": facture.quantize(Decimal("0.01")),
        "taux_moyen": (facture / heures).quantize(Decimal("0.01")) if heures else None,
        "heures_par_intervention": (heures / len(maintenances)).quantize(Decimal("0.01")) if maintenances and heures else None,
    }
    if avec_couts:
        cout = sum((mo.cout_interne for mo in mains), ZERO).quantize(Decimal("0.01"))
        res.update({"cout": cout, "marge": (facture - cout).quantize(Decimal("0.01")),
                    "marge_pct": ((facture - cout) * 100 / facture).quantize(Decimal("0.1")) if facture else None})
    return res


def statistiques(societe, per, utilisateur=None, avec_couts=False):
    """Statistiques de la période pour un mécanicien (utilisateur) ou pour tous (None)."""
    from maintenance.models import Maintenance
    from utilisateurs.models import Utilisateur
    from .models import MainDoeuvre

    maint_qs = Maintenance.objects.filter(societe=societe)
    mo_qs = MainDoeuvre.objects.filter(Q(societe=societe) | Q(societe__isnull=True, utilisateur__societe=societe))
    if per["debut"]:
        maint_qs = maint_qs.filter(date_intervention__range=(per["debut"], per["fin"]))
        mo_qs = mo_qs.filter(date__date__range=(per["debut"], per["fin"]))
    if utilisateur is not None:
        maint_qs = maint_qs.filter(_q_technicien(utilisateur.pk))
        mo_qs = mo_qs.filter(Q(utilisateur=utilisateur, intervenants__isnull=True)
                             | Q(intervenants__utilisateur=utilisateur)).distinct()
    maintenances = list(maint_qs.distinct().select_related(
        "voiture_exemplaire", "voiture_exemplaire__voiture_marque", "voiture_exemplaire__voiture_modele"))
    mains = list(mo_qs.select_related("utilisateur", "voiture_exemplaire").prefetch_related("intervenants__utilisateur"))
    if utilisateur is not None:
        # Mode multi-mécaniciens : seule la part du mécanicien
        mains = parts_main_oeuvre(mains, utilisateur.pk)

    res = {"totaux": _cumul(maintenances, mains, avec_couts)}

    # Types d'intervention les plus fréquents
    types = Counter(m.get_type_maintenance_display() or _("Autre") for m in maintenances)
    total = len(maintenances)
    res["par_type"] = [{"libelle": t, "nb": n, "part": (Decimal(n) * 100 / total).quantize(Decimal("0.1"))}
                       for t, n in types.most_common(10)]

    # Par mois (12 mois de l'année affichée ; « tout » : 12 derniers mois)
    if per["type_periode"] == "tout":
        auj = timezone.localdate()
        mois = [((auj.year * 12 + auj.month - 1 - i) // 12, (auj.year * 12 + auj.month - 1 - i) % 12 + 1) for i in range(11, -1, -1)]
    else:
        mois = [(per["annee"], m) for m in range(1, 13)]
    if per["type_periode"] != "annee" and per["type_periode"] != "tout":
        # mois / trimestre : on montre quand même l'année entière pour situer la période
        mois = [(per["annee"], m) for m in range(1, 13)]
    serie = OrderedDict(((a, m), {"annee": a, "mois": m, "nb": 0, "minutes": 0, "facture": ZERO}) for a, m in mois)
    if per["type_periode"] in ("mois", "trimestre"):
        # séries de l'année complète (requêtes sans borne de période)
        maint_annee = Maintenance.objects.filter(societe=societe, date_intervention__year=per["annee"])
        mo_annee = MainDoeuvre.objects.filter(Q(societe=societe) | Q(societe__isnull=True, utilisateur__societe=societe),
                                              date__year=per["annee"])
        if utilisateur is not None:
            maint_annee = maint_annee.filter(_q_technicien(utilisateur.pk))
            mo_annee = mo_annee.filter(Q(utilisateur=utilisateur, intervenants__isnull=True)
                                       | Q(intervenants__utilisateur=utilisateur)).distinct()
        maint_serie = list(maint_annee.distinct())
        mo_serie = list(mo_annee.prefetch_related("intervenants__utilisateur"))
        if utilisateur is not None:
            mo_serie = parts_main_oeuvre(mo_serie, utilisateur.pk)
    else:
        maint_serie, mo_serie = maintenances, mains
    for m in maint_serie:
        cle = (m.date_intervention.year, m.date_intervention.month)
        if cle in serie:
            serie[cle]["nb"] += 1
    for mo in mo_serie:
        d = timezone.localtime(mo.date) if mo.date and timezone.is_aware(mo.date) else mo.date
        if d and (d.year, d.month) in serie:
            serie[(d.year, d.month)]["minutes"] += mo.temps_minutes or 0
            serie[(d.year, d.month)]["facture"] += mo.cout_total
    res["par_mois"] = [{**v, "heures": _heures(v["minutes"]), "libelle": f"{v['mois']:02d}/{v['annee']}",
                        "dans_periode": per["debut"] is None or per["debut"] <= date(v["annee"], v["mois"], 1) <= per["fin"]}
                       for v in serie.values()]

    # Par mécanicien (vue direction)
    if utilisateur is None:
        par = {}
        for m in maintenances:
            for uid in _techniciens(m):
                par.setdefault(uid, {"maint": [], "mo": []})["maint"].append(m)
        for part in parts_main_oeuvre(mains):
            if part.utilisateur_id:
                par.setdefault(part.utilisateur_id, {"maint": [], "mo": []})["mo"].append(part)
        users = {u.pk: u for u in Utilisateur.objects.filter(pk__in=list(par))}
        total_h = res["totaux"]["heures"]
        lignes = []
        for uid, g in par.items():
            u = users.get(uid)
            if u is None:
                continue
            c = _cumul(g["maint"], g["mo"], avec_couts)
            c.update({"utilisateur": u, "nom": f"{u.prenom} {u.nom}".strip() or u.email,
                      "role": u.get_role_display(),
                      "part_heures": (c["heures"] * 100 / total_h).quantize(Decimal("0.1")) if total_h else None})
            lignes.append(c)
        lignes.sort(key=lambda l: (l["heures"], l["nb_interventions"]), reverse=True)
        res["par_mecanicien"] = lignes
    else:
        res["dernieres"] = sorted(maintenances, key=lambda m: m.date_intervention, reverse=True)[:15]
    return res


def graphiques(stats):
    """Données JSON du graphique mensuel (heures + interventions)."""
    return {
        "labels": [m["libelle"] for m in stats["par_mois"]],
        "heures": [float(m["heures"]) for m in stats["par_mois"]],
        "nb": [m["nb"] for m in stats["par_mois"]],
        "periode": [m["dans_periode"] for m in stats["par_mois"]],
        "mecaniciens": [{"nom": l["nom"], "heures": float(l["heures"]), "nb": l["nb_interventions"]}
                        for l in stats.get("par_mecanicien", [])][:15],
    }
