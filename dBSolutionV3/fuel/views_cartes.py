"""
Cartes carburant / recharge électrique : liste, ajout, modification, détail (transactions et relevés).
Accès : direction, comptable et superutilisateurs (informations financières).
"""
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

from .cartes import CarteCarburantForm
from .models import CarteCarburant

ROLES_CARTES = {"direction", "comptable"}
ZERO = Decimal("0.00")


def _autorise(user):
    return bool(getattr(user, "is_superuser", False) or getattr(user, "role", None) in ROLES_CARTES)


def _refus(request):
    messages.error(request, _("Accès refusé"))
    return redirect("utilisateurs:dashboard")


def _cartes(request):
    return (CarteCarburant.objects.filter(societe=request.user.societe)
            .select_related("fournisseur", "voiture_exemplaire", "titulaire", "compte_tresorerie"))


@never_cache
@login_required
def cartes_liste(request):
    if not _autorise(request.user):
        return _refus(request)
    from . import totaux_energie as te

    cartes = list(_cartes(request))
    ops = te.operations_entre(request.user.societe)
    aujourdhui = timezone.localdate()
    debut_mois = aujourdhui.replace(day=1)
    for c in cartes:
        les_ops = [o for o in ops if o.get("carte") and o["carte"].pk == c.pk]
        c.nb_transactions = len(les_ops)
        c.total_mois = sum((o["ttc"] for o in les_ops if o["date"] >= debut_mois), ZERO)
        releves = te.releves_carte(c, les_ops) if c.est_periodique else []
        c.a_payer = sum((r["ttc"] for r in releves if not r["paye"]), ZERO)
        c.prochain_prelevement = min((r["prelevement"] for r in releves if not r["paye"]), default=None)
    sans_carte = sum(1 for o in ops if not o.get("carte"))
    return render(request, "fuel/cartes/liste.html", {
        "cartes": cartes,
        "total_a_payer": sum((c.a_payer for c in cartes), ZERO),
        "total_mois": sum((c.total_mois for c in cartes), ZERO),
        "sans_carte": sans_carte,
    })


def _formulaire(request, carte=None):
    if not _autorise(request.user):
        return _refus(request)
    societe = request.user.societe
    form = CarteCarburantForm(request.POST or None, instance=carte, societe=societe)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        obj.societe = societe
        obj.save()
        messages.success(request, _("Carte enregistrée."))
        return redirect("fuel:carte_detail", pk=obj.pk)
    return render(request, "fuel/cartes/form.html", {"form": form, "carte": carte})


@never_cache
@login_required
def carte_ajouter(request):
    return _formulaire(request)


@never_cache
@login_required
def carte_modifier(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    return _formulaire(request, get_object_or_404(_cartes(request), pk=pk))


@never_cache
@login_required
def carte_detail(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    from . import totaux_energie as te

    carte = get_object_or_404(_cartes(request), pk=pk)
    ops = [o for o in te.operations_entre(request.user.societe) if o.get("carte") and o["carte"].pk == carte.pk]
    ops.sort(key=lambda o: o["date"], reverse=True)
    releves = te.releves_carte(carte, ops) if carte.est_periodique else []
    aujourdhui = timezone.localdate()
    debut_mois = aujourdhui.replace(day=1)
    total_mois = sum((o["ttc"] for o in ops if o["date"] >= debut_mois), ZERO)
    jour = sum((o["ttc"] for o in ops if o["date"] == aujourdhui), ZERO)
    par_famille = {}
    for o in ops:
        f = par_famille.setdefault(o["famille_label"], {"nb": 0, "ttc": ZERO, "quantite": ZERO, "unite": o["unite"]})
        f["nb"] += 1
        f["ttc"] += o["ttc"]
        f["quantite"] += o["quantite"]
    return render(request, "fuel/cartes/detail.html", {
        "carte": carte,
        "ops": ops,
        "releves": releves,
        "par_famille": par_famille,
        "total": sum((o["ttc"] for o in ops), ZERO),
        "total_mois": total_mois,
        "total_jour": jour,
        "a_payer": sum((r["ttc"] for r in releves if not r["paye"]), ZERO),
        "depasse_mois": bool(carte.plafond_mensuel and total_mois > carte.plafond_mensuel),
        "depasse_jour": bool(carte.plafond_journalier and jour > carte.plafond_journalier),
        "ecritures": te.ecritures(ops[0]) if ops else [],
    })


# ==================================================================
# MES CARTES / UTILISER UNE CARTE (conducteurs)
# ==================================================================
FAMILLES_UTILISATION = (
    ("carburant", "fuel:ajouter_fuel_all"),
    ("electricite", "recharge:ajouter_recharge_all"),
    ("adblue", "adblue:ajouter_adblue_all"),
)


def _cartes_utilisables(request):
    """Cartes actives non expirées de l'utilisateur connecté : celles dont il est titulaire, ou sans titulaire
    (cartes partagées). Vaut pour tous les rôles, direction comprise : la gestion de toutes les cartes
    se fait dans « Cartes carburant / recharge » (cartes_liste)."""
    from django.db.models import Q
    qs = _cartes(request).filter(actif=True)
    qs = qs.filter(Q(titulaire=request.user) | Q(titulaire__isnull=True))
    aujourdhui = timezone.localdate()
    return qs.filter(Q(date_expiration__isnull=True) | Q(date_expiration__gte=aujourdhui))


@never_cache
@login_required
def mes_cartes(request):
    from . import totaux_energie as te
    cartes = list(_cartes_utilisables(request))
    aujourdhui = timezone.localdate()
    debut_mois = aujourdhui.replace(day=1)
    ops = te.operations_entre(request.user.societe, debut_mois, aujourdhui) if cartes else []
    for c in cartes:
        les_ops = [o for o in ops if o.get("carte") and o["carte"].pk == c.pk]
        c.total_mois = sum((o["ttc"] for o in les_ops), ZERO)
        c.total_jour = sum((o["ttc"] for o in les_ops if o["date"] == aujourdhui), ZERO)
        c.reste_mois = (c.plafond_mensuel - c.total_mois) if c.plafond_mensuel else None
        c.reste_jour = (c.plafond_journalier - c.total_jour) if c.plafond_journalier else None
        c.dernieres = sorted(les_ops, key=lambda o: o["date"], reverse=True)[:3]
    # Données des cartes de l'utilisateur sur le mois / l'année / la période choisis
    from .stats_cartes import periode_demandee, statistiques
    periode = periode_demandee(request.GET)
    ids = {c.pk for c in cartes}
    ops_p = _ops_cartes(request.user.societe, periode["debut"], periode["fin"], ids) if ids else []
    ops_a = _ops_cartes(request.user.societe, *periode["precedente"], ids) if ids else []
    stats = statistiques(ops_p, periode, ops_a)
    return render(request, "fuel/cartes/mes_cartes.html", {
        "cartes": cartes, "gestion": _autorise(request.user), "periode": periode, "stats": stats,
        "modes": MODES_PERIODE(), "extra": [], "blocs": _blocs(stats),
        "operations_periode": sorted(ops_p, key=lambda o: o["date"], reverse=True)[:50],
    })


def MODES_PERIODE():
    return [("mois", _("Mois")), ("annee", _("Année")), ("libre", _("Dates"))]


def _blocs(stats):
    return [(_("Par énergie"), stats["energies"]), (_("Par carte"), stats["cartes"]),
            (_("Par véhicule"), stats["vehicules"]), (_("Par station"), stats["stations"])]


def _ops_cartes(societe, debut, fin, ids):
    """Opérations faites avec les cartes `ids` entre deux dates."""
    from . import totaux_energie as te
    return [o for o in te.operations_entre(societe, debut, fin) if o.get("carte") and o["carte"].pk in ids]


@never_cache
@login_required
def carte_utiliser(request, pk):
    """Choix de l'énergie (et du véhicule si la carte n'est pas attribuée), puis saisie pré-remplie."""
    from django.urls import reverse
    from voiture.voiture_exemplaire.models import VoitureExemplaire
    from django.db.models import Q

    carte = get_object_or_404(_cartes_utilisables(request), pk=pk)
    familles = [(f, url) for f, url in FAMILLES_UTILISATION if carte.accepte(f)]
    societe = request.user.societe
    vehicules = VoitureExemplaire.objects.filter(
        Q(client__societe=societe) | Q(client__isnull=True, societe=societe)
    ).select_related("voiture_marque", "voiture_modele").order_by("immatriculation")

    if request.method == "POST":
        famille = request.POST.get("famille")
        url = dict(familles).get(famille)
        vehicule_id = request.POST.get("exemplaire") or (carte.voiture_exemplaire_id and str(carte.voiture_exemplaire_id))
        if not url:
            messages.error(request, _("Choisissez le type de dépense."))
        elif not vehicule_id:
            messages.error(request, _("Choisissez le véhicule."))
        else:
            return redirect(f"{reverse(url)}?carte={carte.pk}&exemplaire={vehicule_id}")
    from .totaux_energie import FAMILLES
    return render(request, "fuel/cartes/utiliser.html", {
        "carte": carte,
        "familles": [(f, _(FAMILLES[f]["label"])) for f, _u in familles],
        "vehicules": vehicules if not carte.voiture_exemplaire_id else [],
    })


# ==================================================================
# RAPPORT DES CARTES
# ==================================================================
def _date_param(valeur, defaut):
    from datetime import date
    try:
        return date.fromisoformat(valeur) if valeur else defaut
    except ValueError:
        return defaut


def rapport_cartes(societe, debut, fin, carte_id=None, type_carte=None):
    """Synthèse des cartes sur une période : par carte, par véhicule, par énergie, par mois,
    plafonds dépassés, relevés à payer, cartes expirées / expirant bientôt, dépenses sans carte."""
    from collections import OrderedDict
    from datetime import timedelta
    from . import totaux_energie as te

    cartes = list(CarteCarburant.objects.filter(societe=societe)
                  .select_related("fournisseur", "voiture_exemplaire", "titulaire"))
    if carte_id:
        cartes = [c for c in cartes if str(c.pk) == str(carte_id)]
    if type_carte:
        cartes = [c for c in cartes if c.type_carte == type_carte]
    ids = {c.pk for c in cartes}
    tout = te.operations_entre(societe)
    ops = [o for o in tout if debut <= o["date"] <= fin]
    ops_cartes = [o for o in ops if o.get("carte") and o["carte"].pk in ids]
    sans_carte = [o for o in ops if not o.get("carte")]

    def vide():
        return {"nb": 0, "quantite": OrderedDict(), "ht": ZERO, "tva": ZERO, "ttc": ZERO}

    def cumul(t, o):
        t["nb"] += 1
        t["ht"] += o["ht"]
        t["tva"] += o["tva"]
        t["ttc"] += o["ttc"]
        t["quantite"][o["unite"]] = t["quantite"].get(o["unite"], Decimal("0")) + o["quantite"]

    par_carte = OrderedDict((c.pk, dict(vide(), carte=c, depassements_jour=[], depassements_mois=[],
                                        a_payer=ZERO, releves=[])) for c in cartes)
    par_vehicule, par_energie, par_mois = OrderedDict(), OrderedDict(), OrderedDict()
    total = vide()
    for o in ops_cartes:
        cumul(total, o)
        cumul(par_carte[o["carte"].pk], o)
        v = par_vehicule.setdefault(o["immatriculation"], dict(vide(), vehicule=o["vehicule"],
                                                               immatriculation=o["immatriculation"],
                                                               pays=o["pays_vehicule"]))
        cumul(v, o)
        cumul(par_energie.setdefault(o["categorie_label"], dict(vide(), famille=o["famille_label"])), o)
        cumul(par_mois.setdefault(o["date"].strftime("%Y-%m"), vide()), o)

    # Plafonds : jours et mois dépassés pendant la période
    for pk, l in par_carte.items():
        c = l["carte"]
        les_ops = [o for o in ops_cartes if o["carte"].pk == pk]
        if c.plafond_journalier:
            jours = OrderedDict()
            for o in les_ops:
                jours[o["date"]] = jours.get(o["date"], ZERO) + o["ttc"]
            l["depassements_jour"] = [(j, m) for j, m in sorted(jours.items()) if m > c.plafond_journalier]
        if c.plafond_mensuel:
            mois = OrderedDict()
            for o in les_ops:
                k = o["date"].replace(day=1)
                mois[k] = mois.get(k, ZERO) + o["ttc"]
            l["depassements_mois"] = [(m, v) for m, v in sorted(mois.items()) if v > c.plafond_mensuel]
        if c.est_periodique:
            toutes = [o for o in tout if o.get("carte") and o["carte"].pk == pk]
            releves = te.releves_carte(c, toutes)
            l["releves"] = [r for r in releves if not r["paye"]]
            l["a_payer"] = sum((r["ttc"] for r in l["releves"]), ZERO)

    aujourdhui = timezone.localdate()
    bientot = aujourdhui + timedelta(days=60)
    return {
        "debut": debut, "fin": fin, "cartes": cartes,
        "par_carte": list(par_carte.values()),
        "par_vehicule": sorted(par_vehicule.values(), key=lambda v: v["ttc"], reverse=True),
        "par_energie": list(par_energie.items()),
        "par_mois": list(par_mois.items()),
        "total": total,
        "a_payer": sum((l["a_payer"] for l in par_carte.values()), ZERO),
        "expirees": [c for c in cartes if c.actif and c.date_expiration and c.date_expiration < aujourdhui],
        "expirent": [c for c in cartes if c.actif and c.date_expiration and aujourdhui <= c.date_expiration <= bientot],
        "sans_carte": {"nb": len(sans_carte), "ttc": sum((o["ttc"] for o in sans_carte), ZERO)},
        "operations": sorted(ops_cartes, key=lambda o: o["date"]),
    }


def _csv_rapport(r):
    import csv
    from django.http import HttpResponse
    reponse = HttpResponse(content_type="text/csv; charset=utf-8")
    reponse["Content-Disposition"] = f'attachment; filename="cartes_{r["debut"]:%Y%m%d}_{r["fin"]:%Y%m%d}.csv"'
    reponse.write("﻿")
    w = csv.writer(reponse, delimiter=";")
    w.writerow([_("Date"), _("Carte"), _("Fournisseur"), _("Énergie"), _("Véhicule"), _("Station"), _("Pays"),
                _("Quantité"), _("Unité"), _("HTVA"), _("TVA"), _("TVAC")])
    for o in r["operations"]:
        c = o["carte"]
        w.writerow([o["date"].strftime("%d/%m/%Y"), str(c), c.fournisseur.nom if c.fournisseur_id else "",
                    o["categorie_label"], o["immatriculation"], o["station"], o["pays"],
                    str(o["quantite"]).replace(".", ","), o["unite"],
                    str(o["ht"]).replace(".", ","), str(o["tva"]).replace(".", ","), str(o["ttc"]).replace(".", ",")])
    return reponse


@never_cache
@login_required
def cartes_rapport(request):
    if not _autorise(request.user):
        return _refus(request)
    from .stats_cartes import periode_demandee, statistiques
    periode = periode_demandee(request.GET)
    debut, fin = periode["debut"], periode["fin"]
    type_carte = request.GET.get("type") if request.GET.get("type") in CarteCarburant.Type.values else ""
    r = rapport_cartes(request.user.societe, debut, fin, request.GET.get("carte") or None, type_carte or None)
    ids = {c.pk for c in r["cartes"]}
    stats = statistiques(r["operations"], periode, _ops_cartes(request.user.societe, *periode["precedente"], ids))
    carte_id = request.GET.get("carte") or ""
    contexte = {**r, "type_carte": type_carte, "carte_id": carte_id,
                "toutes_cartes": _cartes(request), "types": CarteCarburant.Type.choices,
                "societe": request.user.societe, "date_export": timezone.now(),
                "periode": periode, "stats": stats, "modes": MODES_PERIODE(), "blocs": _blocs(stats),
                "extra": [("carte", carte_id), ("type", type_carte)],
                "params_periode": [(k, v) for k, v in (("periode", periode["mode"]), ("mois", periode["mois"]),
                                                       ("annee", periode["annee"]),
                                                       ("debut", debut.isoformat()), ("fin", fin.isoformat()))]}
    export = request.GET.get("export")
    if export == "csv":
        return _csv_rapport(r)
    if export == "pdf":
        from django.http import HttpResponse
        from django.template.loader import render_to_string
        from weasyprint import HTML
        html = render_to_string("fuel/cartes/rapport_pdf.html", contexte, request=request)
        pdf = HTML(string=html, base_url=request.build_absolute_uri()).write_pdf()
        reponse = HttpResponse(pdf, content_type="application/pdf")
        reponse["Content-Disposition"] = f'inline; filename="rapport_cartes_{debut:%Y%m%d}_{fin:%Y%m%d}.pdf"'
        return reponse
    return render(request, "fuel/cartes/rapport.html", contexte)
