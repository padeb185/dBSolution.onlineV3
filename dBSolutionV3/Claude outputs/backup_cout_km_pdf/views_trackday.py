"""Trackday : événement circuit regroupant des locations (1 véhicule = 1 location)."""
from collections import OrderedDict
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.translation import gettext as _, gettext_noop
from django.views.decorators.cache import never_cache

from .forms import TrackdayCoutFormSet, TrackdayForm
from .models import CircuitEuropeen, Trackday
from .views import ROLES_SUPPRESSION, _autorise, _voit_tout

ZERO = Decimal("0.00")


def _refus(request):
    messages.error(request, _("Accès refusé"))
    return redirect("utilisateurs:dashboard")


def _trackdays(request):
    return Trackday.objects.filter(societe=request.user.societe).prefetch_related("couts")


def _log(user, action, trackday):
    from utilisateurs.models import UserLog
    UserLog.objects.create(utilisateur=user, action=f"{action} - {trackday}"[:255])


def _annee(request):
    try:
        return int(request.GET.get("annee") or timezone.localdate().year)
    except ValueError:
        return timezone.localdate().year


# ------------------------------------------------------------------ liste
@never_cache
@login_required
def trackday_liste(request):
    if not _autorise(request.user):
        return _refus(request)
    annee = request.GET.get("annee") or ""
    trackdays = _trackdays(request)
    if annee.isdigit():
        trackdays = trackdays.filter(date_debut__year=int(annee))
    lignes = [{"t": t, **t.rentabilite()} for t in trackdays]
    if not _voit_tout(request.user):
        # Vendeurs : ni chiffre d'affaires, ni coûts, ni marge (statistiques réservées à la direction)
        lignes = [{"t": l["t"], "nb_vehicules": l["nb_vehicules"], "nb_box": l["nb_box"], "nombre_box": l["nombre_box"]}
                  for l in lignes]
    return render(request, "voiture_location/trackday/liste.html", {
        "lignes": lignes, "annee": annee,
        "annees": range(timezone.localdate().year - 5, timezone.localdate().year + 2),
        "voit_rentabilite": _voit_tout(request.user),
        "aujourdhui": timezone.localdate(),
    })


# ------------------------------------------------------------------ création / modification
def _trackday_form(request, trackday=None):
    instance = trackday or Trackday(societe=request.user.societe)
    form = TrackdayForm(request.POST or None, instance=instance)
    # Prix d'achat (location du circuit…) : direction uniquement — ni affiché ni modifiable par les vendeurs
    voit_couts = _voit_tout(request.user)
    couts_fs = TrackdayCoutFormSet(request.POST or None, instance=instance, prefix="cout") if voit_couts else None
    if request.method == "POST":
        if form.is_valid() and (couts_fs is None or couts_fs.is_valid()):
            with transaction.atomic():
                obj = form.save(commit=False)
                obj.societe = request.user.societe
                if not obj.cree_par_id:
                    obj.cree_par = request.user
                obj.save()
                if couts_fs is not None:
                    couts_fs.instance = obj
                    couts_fs.save()
            _log(request.user, gettext_noop("Trackday") if trackday is None else gettext_noop("Modification du Trackday"), obj)
            messages.success(request, _("Trackday « %(t)s » enregistré.") % {"t": obj})
            return redirect("voiture_location:trackday_detail", pk=obj.pk)
        messages.error(request, _("Le formulaire contient des erreurs."))
    return render(request, "voiture_location/trackday/form.html", {
        "form": form, "couts_fs": couts_fs, "trackday": trackday,
        "voit_couts": voit_couts,
    })


@never_cache
@login_required
def trackday_ajouter(request):
    if not _autorise(request.user):
        return _refus(request)
    return _trackday_form(request)


@never_cache
@login_required
def trackday_modifier(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    return _trackday_form(request, get_object_or_404(_trackdays(request), pk=pk))


@login_required
def trackday_supprimer(request, pk):
    if not (request.user.is_superuser or getattr(request.user, "role", None) in ROLES_SUPPRESSION):
        return _refus(request)
    trackday = get_object_or_404(_trackdays(request), pk=pk)
    if request.method == "POST":
        libelle = str(trackday)
        trackday.locations.update(numero_course=None)
        trackday.delete()  # les locations sont conservées (ventes), sans Trackday
        from utilisateurs.models import UserLog
        UserLog.objects.create(utilisateur=request.user, action=f"Suppression du Trackday - {libelle}"[:255])
        messages.success(request, _("Trackday supprimé. Les locations sont conservées."))
        return redirect("voiture_location:trackday_liste")
    return render(request, "voiture_location/trackday/supprimer.html", {"trackday": trackday})


# ------------------------------------------------------------------ détail
def _ligne_vehicule(loc):
    """Infos d'un véhicule engagé : pilotes, box, km départ, km / tours réservés."""
    try:
        agenda = loc.agenda_location
    except Exception:
        agenda = None
    km_depart = agenda.kilometrage_avant if agenda and agenda.kilometrage_avant is not None else None
    pilote1 = loc.locataire
    if getattr(pilote1, "client_particulier", None) is not None:
        pilote1 = pilote1.client_particulier
    return {
        "loc": loc,
        "exemplaire": loc.voiture_exemplaire,
        "pilote1": pilote1,
        "pilote2": loc.deuxieme_pilote_nom if loc.deuxieme_pilote else "",
        "boxes": list(loc.boxes.all()),
        "km_depart": km_depart,
        "km_actuel": loc.voiture_exemplaire.kilometres_chassis,
        "sortie": bool(agenda and agenda.sortie_effectuee),
        "retour": bool(agenda and agenda.retour_effectue),
    }


@never_cache
@login_required
def trackday_detail(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    trackday = get_object_or_404(_trackdays(request), pk=pk)
    lignes = [_ligne_vehicule(l) for l in trackday.locations_liste()]
    sans_numero = [l for l in lignes if not l["loc"].numero_course]

    voit_rentabilite = _voit_tout(request.user)
    r = trackday.rentabilite()
    if not voit_rentabilite:
        # Vendeurs : seulement les informations d'organisation (véhicules, box, tours, km)
        r = {k: r[k] for k in ("nb_vehicules", "nb_box", "nombre_box", "tours", "km") if k in r}

    # Ventes par vendeur sur ce Trackday (statistiques : direction uniquement)
    vendeurs = OrderedDict()
    for l in (trackday.locations_liste() if voit_rentabilite else []):
        v = vendeurs.setdefault(l.vendeur_id, {"vendeur": l.vendeur, "nb": 0, "htva": ZERO, "tvac": ZERO})
        v["nb"] += 1
        v["htva"] += l.prix_htva
        v["tvac"] += l.prix_tvac

    return render(request, "voiture_location/trackday/detail.html", {
        "trackday": trackday, "lignes": lignes, "sans_numero": sans_numero,
        "r": r, "plan_box": trackday.plan_box(),
        "vendeurs": sorted(vendeurs.values(), key=lambda v: v["tvac"], reverse=True),
        "voit_rentabilite": voit_rentabilite,
        "peut_supprimer": request.user.is_superuser or getattr(request.user, "role", None) in ROLES_SUPPRESSION,
    })


@never_cache
@login_required
def trackday_affichage(request, pk):
    """Liste des véhicules par numéro, en grand (écran du paddock / impression)."""
    if not _autorise(request.user):
        return _refus(request)
    trackday = get_object_or_404(_trackdays(request), pk=pk)
    lignes = [_ligne_vehicule(l) for l in trackday.locations_liste()]
    lignes.sort(key=lambda l: (l["loc"].numero_course is None, l["loc"].numero_course or 0))
    return render(request, "voiture_location/trackday/affichage.html", {"trackday": trackday, "lignes": lignes})


# ------------------------------------------------------------------ pit lane
def _resume_usages(trackday):
    """Nombre de box par utilisation (équipes, catering, sécurité, organisation…) + box libres."""
    from .models import UsageBox
    comptes = {u: 0 for u in UsageBox.values}
    pris = set()
    for b in trackday.boxes_pit_lane.all():
        comptes[b.usage] = comptes.get(b.usage, 0) + 1
        pris.add((b.pit_lane, b.numero))
    locations = {(b.pit_lane, b.numero) for loc in trackday.locations_liste() for b in loc.boxes.all()}
    nb_loc = len(locations - pris)
    total = trackday.nombre_box or 0
    return {"usages": [(UsageBox(u).label, u, n) for u, n in comptes.items() if n],
            "locations": nb_loc, "libres": max(0, total - len(pris | locations)), "total": total}


@never_cache
@login_required
def trackday_pit_lane(request, pk):
    """
    Plan de la pit lane : box en colonne (numérotés de haut en bas ou de bas en haut), voie des stands
    (pit walk), mur des stands et piste, flèches selon le sens du circuit. Chaque box : société, team.
    """
    from .models import MAX_BOX, BoxPitLane, NumerotationPitLane, OrientationPitLane, PitLane, SensCircuit, UsageBox
    if not _autorise(request.user):
        return _refus(request)
    trackday = get_object_or_404(_trackdays(request), pk=pk)
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "reglages":
            num, sens = request.POST.get("pit_numerotation"), request.POST.get("sens_circuit")
            orientation = request.POST.get("pit_orientation")
            if num in NumerotationPitLane.values:
                trackday.pit_numerotation = num
            if sens in SensCircuit.values:
                trackday.sens_circuit = sens
            if orientation in OrientationPitLane.values:
                trackday.pit_orientation = orientation
            trackday.save(update_fields=["pit_numerotation", "sens_circuit", "pit_orientation", "updated_at"])
            return redirect("voiture_location:trackday_pit_lane", pk=trackday.pk)
        if action == "nombre_box":
            from .models import LocationBox, MAX_BOX
            try:
                n = int(request.POST.get("nombre_box") or 0)
            except ValueError:
                n = -1
            if not 0 <= n <= MAX_BOX:
                messages.error(request, _("Le nombre de box doit être compris entre 0 et %(max)s.") % {"max": MAX_BOX})
                return redirect("voiture_location:trackday_pit_lane", pk=trackday.pk)
            # Réduction : pas en dessous d'un box occupé (pit lane ou location)
            occupes = sorted(set(BoxPitLane.objects.filter(trackday=trackday, numero__gt=n).values_list("numero", flat=True))
                             | set(LocationBox.objects.filter(location__trackday=trackday, numero__gt=n)
                                   .values_list("numero", flat=True)))
            if occupes:
                messages.error(request, _("Impossible de passer à %(n)s box : box occupé(s) n° %(liste)s. "
                                          "Libérez-les d'abord.") % {"n": n, "liste": ", ".join(map(str, occupes))})
                return redirect("voiture_location:trackday_pit_lane", pk=trackday.pk)
            ancien = trackday.nombre_box or 0
            trackday.nombre_box = n
            trackday.save(update_fields=["nombre_box", "updated_at"])
            messages.success(request, _("Nombre de box : %(a)s → %(n)s.") % {"a": ancien, "n": n})
            return redirect("voiture_location:trackday_pit_lane", pk=trackday.pk)
        try:
            numero = int(request.POST.get("numero") or 0)
            lane = int(request.POST.get("pit_lane") or PitLane.PIT_LANE_1)
        except ValueError:
            numero, lane = 0, 0
        if not (1 <= numero <= (trackday.nombre_box or 0)) or lane not in PitLane.values:
            messages.error(request, _("Box inconnu."))
            return redirect("voiture_location:trackday_pit_lane", pk=trackday.pk)
        if action == "liberer":
            BoxPitLane.objects.filter(trackday=trackday, pit_lane=lane, numero=numero).delete()
            messages.success(request, _("Box %(n)s libéré.") % {"n": numero})
        else:
            from .models import UsageBox
            societe = (request.POST.get("societe") or "").strip()[:120]
            team = (request.POST.get("team") or "").strip()[:120]
            remarque = (request.POST.get("remarque") or "").strip()[:120]
            usage = request.POST.get("usage") or UsageBox.EQUIPE
            if usage not in UsageBox.values:
                usage = UsageBox.EQUIPE
            if usage != UsageBox.EQUIPE:
                team = ""          # catering, sécurité, organisation : entreprise (pas de team)
            if societe or team or remarque or usage != UsageBox.EQUIPE:
                BoxPitLane.objects.update_or_create(trackday=trackday, pit_lane=lane, numero=numero, defaults={
                    "usage": usage, "societe": societe, "team": team, "remarque": remarque})
                messages.success(request, _("Box %(n)s enregistré.") % {"n": numero})
            else:
                BoxPitLane.objects.filter(trackday=trackday, pit_lane=lane, numero=numero).delete()
        return redirect(f"{request.path}#box-{lane}-{numero}")
    return render(request, "voiture_location/trackday/pit_lane.html", {
        "trackday": trackday, "lanes": trackday.pit_lane_plan(),
        "descendent": trackday.voitures_descendent,
        "numerotations": NumerotationPitLane.choices, "sens": SensCircuit.choices,
        "orientations": OrientationPitLane.choices,
        "horizontale": trackday.pit_orientation == "horizontale",
        "usages": UsageBox.choices, "resume_usages": _resume_usages(trackday),
        "max_box": MAX_BOX,
        "ecran": request.GET.get("ecran") == "1",
    })


# ------------------------------------------------------------------ statistiques
def _contexte_statistiques(request):
    annee = _annee(request)
    trackdays = list(_trackdays(request).filter(date_debut__year=annee))
    lignes = [{"t": t, **t.rentabilite()} for t in trackdays]

    cles = ("nb_vehicules", "nb_box", "ventes_htva", "ventes_tvac", "couts_htva", "marge", "tours", "km")
    totaux = {k: sum((l[k] for l in lignes), ZERO if k in ("ventes_htva", "ventes_tvac", "couts_htva", "marge") else 0)
              for k in cles}
    totaux["nb"] = len(lignes)
    totaux["marge_pct"] = (totaux["marge"] * 100 / totaux["ventes_htva"]).quantize(Decimal("0.1")) if totaux["ventes_htva"] else None
    totaux["vehicules_moyen"] = (Decimal(totaux["nb_vehicules"]) / len(lignes)).quantize(Decimal("0.1")) if lignes else 0

    # Par circuit
    circuits = OrderedDict()
    for l in lignes:
        c = circuits.setdefault(l["t"].circuit, {"circuit": l["t"].get_circuit_display(), "nb": 0, "nb_vehicules": 0,
                                                 "ventes_htva": ZERO, "couts_htva": ZERO, "marge": ZERO})
        c["nb"] += 1
        for k in ("nb_vehicules", "ventes_htva", "couts_htva", "marge"):
            c[k] += l[k]
    par_circuit = sorted(circuits.values(), key=lambda c: c["marge"], reverse=True)
    for c in par_circuit:
        c["marge_pct"] = (c["marge"] * 100 / c["ventes_htva"]).quantize(Decimal("0.1")) if c["ventes_htva"] else None

    # Par mois
    mois = OrderedDict()
    for l in sorted(lignes, key=lambda x: x["t"].date_debut):
        m = mois.setdefault(l["t"].date_debut.month, {"date": l["t"].date_debut.replace(day=1), "nb": 0,
                                                       "nb_vehicules": 0, "ventes_htva": ZERO, "marge": ZERO})
        m["nb"] += 1
        m["nb_vehicules"] += l["nb_vehicules"]
        m["ventes_htva"] += l["ventes_htva"]
        m["marge"] += l["marge"]
    max_mois = max((m["ventes_htva"] for m in mois.values()), default=ZERO)
    for m in mois.values():
        m["largeur"] = int(m["ventes_htva"] * 100 / max_mois) if max_mois else 0

    # Recettes par type et coûts par catégorie (camemberts 3D)
    from .models import CategorieCoutTrackday, TYPES_RECETTE_TRACKDAY
    recettes = OrderedDict((k, ZERO) for k in TYPES_RECETTE_TRACKDAY)
    couts = OrderedDict()
    for l in lignes:
        for k, v in l["t"].recettes_detail().items():
            recettes[k] += v
        for k, v in l["t"].couts_detail().items():
            couts[k] = couts.get(k, ZERO) + v
    libelles_couts = dict(CategorieCoutTrackday.choices)
    recettes_liste = [{"label": str(TYPES_RECETTE_TRACKDAY[k]), "valeur": v} for k, v in recettes.items() if v]
    couts_liste = sorted(({"label": str(libelles_couts.get(k, k)), "valeur": v} for k, v in couts.items() if v),
                         key=lambda x: x["valeur"], reverse=True)
    graphiques = {
        "recettes": [{"label": x["label"], "valeur": float(x["valeur"])} for x in recettes_liste],
        "couts": [{"label": x["label"], "valeur": float(x["valeur"])} for x in couts_liste],
        "circuits": [{"label": c["circuit"], "valeur": float(c["ventes_htva"])} for c in par_circuit if c["ventes_htva"]],
        "resultat": ([{"label": str(_("Coûts")), "valeur": float(totaux["couts_htva"]), "couleur": "#ef4444"},
                      {"label": str(_("Marge")), "valeur": float(totaux["marge"]), "couleur": "#16a34a"}]
                     if totaux["marge"] > 0 else []),
    }

    return {
        "recettes_liste": recettes_liste, "couts_liste": couts_liste, "graphiques": graphiques,
        "annee": annee, "annees": range(timezone.localdate().year - 5, timezone.localdate().year + 2),
        "lignes": sorted(lignes, key=lambda l: l["t"].date_debut), "totaux": totaux,
        "par_circuit": par_circuit, "par_mois": list(mois.values()),
    }


@never_cache
@login_required
def trackday_statistiques(request):
    if not _voit_tout(request.user):
        return _refus(request)
    return render(request, "voiture_location/trackday/statistiques.html", _contexte_statistiques(request))


# Palettes identiques à celles des camemberts 3D de l'écran (theme/static/js/camembert3d.js)
COULEURS_CAMEMBERT = ["#2563eb", "#f59e0b", "#10b981", "#ef4444", "#8b5cf6", "#06b6d4", "#ec4899", "#84cc16", "#64748b"]
COULEURS_COUTS = ["#ef4444", "#f59e0b", "#8b5cf6", "#06b6d4", "#ec4899", "#84cc16", "#64748b", "#2563eb", "#10b981",
                  "#a16207", "#0f766e"]


def _camembert_svg(parts, couleurs=COULEURS_CAMEMBERT, rayon=70):
    """Camembert SVG statique (le PDF n'exécute pas de JavaScript) + légende ; None si aucune donnée."""
    import math
    from django.utils.html import escape
    from django.utils.safestring import mark_safe

    parts = [p for p in parts if p["valeur"] > 0]
    total = sum(p["valeur"] for p in parts)
    if not total:
        return None
    c = rayon + 2
    formes, legende, angle = [], [], -math.pi / 2
    for i, p in enumerate(parts):
        couleur = p.get("couleur") or couleurs[i % len(couleurs)]
        part = p["valeur"] / total
        if part >= 0.9999:
            formes.append(f'<circle cx="{c}" cy="{c}" r="{rayon}" fill="{couleur}"/>')
        else:
            fin = angle + part * 2 * math.pi
            x1, y1 = c + rayon * math.cos(angle), c + rayon * math.sin(angle)
            x2, y2 = c + rayon * math.cos(fin), c + rayon * math.sin(fin)
            grand = 1 if part > 0.5 else 0
            formes.append(f'<path d="M{c},{c} L{x1:.2f},{y1:.2f} A{rayon},{rayon} 0 {grand},1 {x2:.2f},{y2:.2f} Z" '
                          f'fill="{couleur}" stroke="#fff" stroke-width="1"/>')
            angle = fin
        montant = f"{p['valeur']:,.2f}".replace(",", " ").replace(".", ",")
        legende.append(f'<tr><td><span class="pastille" style="background:{couleur}"></span>{escape(p["label"])}</td>'
                       f'<td class="r">{montant} €</td><td class="r">{part * 100:.1f} %</td></tr>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{2 * c}" height="{2 * c}" '
           f'viewBox="0 0 {2 * c} {2 * c}">{"".join(formes)}</svg>')
    return mark_safe(f'<table class="camembert"><tr><td class="dessin">{svg}</td><td>'
                     f'<table class="legende">{"".join(legende)}</table></td></tr></table>')


@never_cache
@login_required
def trackday_statistiques_pdf(request):
    """Statistiques Trackday de l'année en PDF (même contenu que l'écran, camemberts en SVG)."""
    if not _voit_tout(request.user):
        return _refus(request)
    from django.http import HttpResponse
    from django.template.loader import render_to_string
    from weasyprint import HTML

    ctx = _contexte_statistiques(request)
    g = ctx["graphiques"]
    ctx.update({
        "societe": request.user.societe,
        "date_export": timezone.localtime(),
        "svg_recettes": _camembert_svg(g["recettes"]),
        "svg_couts": _camembert_svg(g["couts"], COULEURS_COUTS),
        "svg_circuits": _camembert_svg(g["circuits"]),
        "svg_resultat": _camembert_svg(g["resultat"]),
    })
    html = render_to_string("voiture_location/trackday/statistiques_pdf.html", ctx, request=request)
    pdf = HTML(string=html, base_url=request.build_absolute_uri()).write_pdf()
    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = f'inline; filename="statistiques_trackday_{ctx["annee"]}.pdf"'
    return response
