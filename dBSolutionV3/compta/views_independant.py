"""Indépendant (personne physique, Belgique) : livres de la comptabilité simplifiée, inventaire, résultat et estimations."""
import csv
from datetime import date, timedelta

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

from .independant import (estimations, journal_achats, journal_financier, journal_ventes, totaux,
                          SEUIL_COMPTABILITE_SIMPLIFIEE)
from .journal import SOURCES, ecritures_societe
from .views import _autorise, _refus


def _annee(request):
    try:
        return int(request.GET.get("annee") or timezone.localdate().year)
    except ValueError:
        return timezone.localdate().year


def _soldes_ouverture(societe, debut):
    """Solde des comptes de banque (55) et de caisse (57) au début de l'exercice."""
    soldes = {}
    for e in ecritures_societe(societe, None, debut - timedelta(days=1), list(SOURCES.keys())):
        c = str(e["compte"])
        if c.startswith("55") or c.startswith("57"):
            soldes[c] = soldes.get(c, 0) + e["debit"] - e["credit"]
    return soldes


def parametres_annee(societe, annee):
    """Fiche de l'année ; à défaut, la dernière fiche connue (sans les montants propres à l'année)."""
    from .models import ParametresIndependant
    p = ParametresIndependant.objects.filter(societe=societe, annee=annee).first()
    if p:
        return p
    precedent = ParametresIndependant.objects.filter(societe=societe, annee__lt=annee).order_by("-annee").first()
    p = ParametresIndependant(societe=societe, annee=annee)
    if precedent:
        for champ in ("debut_activite", "frais_gestion", "plci_sociale", "situation", "conjoints_66_ans",
                      "enfants", "taux_communal"):
            setattr(p, champ, getattr(precedent, champ))
    return p


def _benefice_n3(societe, annee):
    """Bénéfice de l'année N-3 tenu dans l'application (None s'il n'y a aucune écriture)."""
    from .bilan import comptes_annuels
    from .independant import resultat_independant
    try:
        res = resultat_independant(comptes_annuels(societe, annee - 3))
    except Exception:
        return None
    if not res["produits"] and not res["charges"]:
        return None
    return res["benefice"]


def contexte(societe, annee):
    from .bilan import comptes_annuels, presentation
    from .models import Immobilisation

    debut, fin = date(annee, 1, 1), date(annee, 12, 31)
    E = ecritures_societe(societe, debut, fin, list(SOURCES.keys()))
    ventes, achats = journal_ventes(E), journal_achats(E)
    ouverture = _soldes_ouverture(societe, debut)
    financier = journal_financier(E, ouverture)
    n, n1 = comptes_annuels(societe, annee), comptes_annuels(societe, annee - 1)
    actif, passif, _resultats = presentation(n, n1, "ABREGE")
    parametres = parametres_annee(societe, annee)
    est = estimations(n, parametres, annee, benefice_n3=_benefice_n3(societe, annee))
    tv = totaux(ventes, "htva", "tva", "tvac")
    return {
        "annee": annee, "societe": societe,
        "annees": range(timezone.localdate().year - 6, timezone.localdate().year + 1),
        "ventes": ventes, "total_ventes": tv,
        "achats": achats, "total_achats": totaux(achats, "htva", "tva", "total"),
        "financier": financier, "total_financier": totaux(financier, "recette", "depense"),
        "ouverture": sum(ouverture.values(), 0),
        "actif": actif, "passif": passif, "annee_precedente": annee - 1, "norme": "BNB",
        "immobilisations": Immobilisation.objects.filter(societe=societe).order_by("date_acquisition"),
        "est": est, "parametres": parametres,
        "seuil_depasse": tv["htva"] > SEUIL_COMPTABILITE_SIMPLIFIEE,
        "date_export": timezone.now(),
    }


def _csv(nom, entete, lignes):
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = f'attachment; filename="{nom}"'
    response.write("﻿")
    w = csv.writer(response, delimiter=";")
    w.writerow(entete)
    fmt = lambda x: f"{x:.2f}".replace(".", ",")  # noqa: E731
    for l in lignes:
        w.writerow([fmt(v) if hasattr(v, "quantize") else (v.strftime("%d/%m/%Y") if hasattr(v, "strftime") else v)
                    for v in l])
    return response


@never_cache
@login_required
def independant(request):
    if not _autorise(request.user):
        return _refus(request)
    societe = request.user.societe
    if not getattr(societe, "est_independant", False):
        return redirect("compta:bilan")
    annee = _annee(request)
    from .forms import ParametresIndependantForm
    if request.method == "POST":
        try:
            annee = int(request.POST.get("annee") or annee)
        except ValueError:
            pass
        instance = parametres_annee(societe, annee)
        form = ParametresIndependantForm(request.POST, instance=instance, annee=annee)
        if form.is_valid():
            p = form.save(commit=False)
            p.societe, p.annee = societe, annee
            p.save()
            messages.success(request, _("Paramètres de l'estimation enregistrés."))
            return redirect(f"{reverse('compta:independant')}?annee={annee}#parametres")
        ctx = contexte(societe, annee)
        ctx["form"], ctx["form_ouvert"] = form, True
        return render(request, "compta/independant/independant.html", ctx)
    ctx = contexte(societe, annee)
    ctx["form"] = ParametresIndependantForm(instance=ctx["parametres"], annee=annee)
    export = request.GET.get("export")
    if export == "ventes":
        return _csv(f"journal_ventes_{annee}.csv", [_("Date"), _("Pièce"), _("Libellé"), _("HTVA"), _("TVA"), _("TVAC")],
                    [(l["date"], l["piece"], l["libelle"], l["htva"], l["tva"], l["tvac"]) for l in ctx["ventes"]])
    if export == "achats":
        return _csv(f"journal_achats_{annee}.csv", [_("Date"), _("Pièce"), _("Libellé"), _("HTVA"), _("TVA déductible"), _("Total")],
                    [(l["date"], l["piece"], l["libelle"], l["htva"], l["tva"], l["total"]) for l in ctx["achats"]])
    if export == "financier":
        return _csv(f"journal_financier_{annee}.csv",
                    [_("Date"), _("Pièce"), _("Compte"), _("Libellé"), _("Recette"), _("Dépense"), _("Solde")],
                    [(l["date"], l["piece"], f"{l['compte']} {l['intitule']}", l["libelle"], l["recette"],
                      l["depense"], l["solde"]) for l in ctx["financier"]])
    return render(request, "compta/independant/independant.html", ctx)


@login_required
def independant_pdf(request):
    if not _autorise(request.user):
        return _refus(request)
    societe = request.user.societe
    if not getattr(societe, "est_independant", False):
        return redirect("compta:bilan")
    from weasyprint import HTML
    annee = _annee(request)
    html = render_to_string("compta/independant/independant_pdf.html", contexte(societe, annee), request=request)
    pdf = HTML(string=html, base_url=request.build_absolute_uri("/")).write_pdf()
    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = f'inline; filename="comptabilite_simplifiee_{annee}.pdf"'
    return response
