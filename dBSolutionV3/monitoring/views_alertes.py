# -*- coding: utf-8 -*-
"""Alertes du référentiel : créations des tenants, pour les seuls administrateurs de la plateforme."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST
from django_tenants.utils import get_public_schema_name, schema_context

from .alertes_referentiel import est_admin_plateforme
from .models import AlerteReferentiel


def nombre_non_lues():
    try:
        with schema_context(get_public_schema_name()):
            return AlerteReferentiel.objects.filter(lu=False).count()
    except Exception:
        return None


def _filtrer(qs, params):
    if params.get("tenant"):
        qs = qs.filter(schema_name=params["tenant"])
    if params.get("type"):
        qs = qs.filter(type=params["type"])
    statut = params.get("statut", "a_lire")
    if statut == "a_lire":
        qs = qs.filter(lu=False)
    elif statut == "lues":
        qs = qs.filter(lu=True)
    return qs


@never_cache
@login_required
@user_passes_test(est_admin_plateforme)
def liste(request):
    with schema_context(get_public_schema_name()):
        base = AlerteReferentiel.objects.all()
        qs = _filtrer(base, request.GET)
        page = Paginator(qs, 100).get_page(request.GET.get("page"))
        alertes = list(page.object_list)
        tenants = list(base.order_by("tenant_nom").values_list("schema_name", "tenant_nom").distinct())
        non_lues = base.filter(lu=False).count()
    return render(request, "monitoring/alertes.html", {
        "alertes": alertes, "page": page, "non_lues": non_lues,
        "types": AlerteReferentiel.Type.choices, "tenants": sorted(set(tenants), key=lambda t: (t[1] or t[0]).lower()),
        "f_tenant": request.GET.get("tenant", ""), "f_type": request.GET.get("type", ""),
        "f_statut": request.GET.get("statut", "a_lire"),
        "query": request.GET.urlencode(),
    })


@login_required
@user_passes_test(est_admin_plateforme)
@require_POST
def marquer(request):
    lu = request.POST.get("lu", "1") == "1"
    with schema_context(get_public_schema_name()):
        if request.POST.get("toutes"):
            qs = _filtrer(AlerteReferentiel.objects.all(), request.POST)
        else:
            ids = [i for i in request.POST.getlist("ids") if i.isdigit()]
            qs = AlerteReferentiel.objects.filter(pk__in=ids)
        n = qs.filter(lu=not lu).update(
            lu=lu, lu_le=timezone.now() if lu else None, lu_par=request.user.email if lu else "")
    messages.success(request, _("%(n)s alerte(s) mise(s) à jour.") % {"n": n})
    retour = request.POST.get("retour", "")
    url = reverse("monitoring:alertes")
    return redirect(f"{url}?{retour}" if retour else url)
