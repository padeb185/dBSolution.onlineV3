"""Consultation d'un compte (extrait du grand livre) : écran, CSV et PDF."""
import csv
from datetime import date, datetime

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render
from django.utils import timezone
from django.utils.dateparse import parse_date
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

from .consultation_compte import comptes_disponibles, consulter, ecritures_converties
from .views import _autorise, _refus


def _contexte(request):
    aujourdhui = timezone.localdate()
    # Période : du / au, sinon année (et mois) venant du journal général, sinon l'année en cours
    import calendar
    try:
        annee = int(request.GET.get("annee") or aujourdhui.year)
        mois = int(request.GET.get("mois") or 0)
    except ValueError:
        annee, mois = aujourdhui.year, 0
    mois = mois if 1 <= mois <= 12 else 0
    du = parse_date(request.GET.get("du") or "") or date(annee, mois or 1, 1)
    au = parse_date(request.GET.get("au") or "") or (
        date(annee, mois, calendar.monthrange(annee, mois)[1]) if mois else date(annee, 12, 31))
    if au < du:
        du, au = au, du
    compte = (request.GET.get("compte") or "").strip()
    recherche = (request.GET.get("q") or "").strip()
    E, plan = ecritures_converties(request.user.societe, None, au)
    return {
        "du": du, "au": au, "compte": compte, "q": recherche, "plan": plan,
        "comptes": comptes_disponibles([e for e in E if e["date"] and du <= e["date"] <= au] or E),
        "consultation": consulter(E, compte, du, au, recherche) if compte else None,
        "query": request.GET.urlencode(),
    }


@never_cache
@login_required
def consultation_compte(request):
    if not _autorise(request.user):
        return _refus(request)
    ctx = _contexte(request)
    c = ctx["consultation"]
    export = request.GET.get("export")
    if c and export == "csv":
        response = HttpResponse(content_type="text/csv; charset=utf-8")
        response["Content-Disposition"] = f'attachment; filename="compte_{c["compte"]}_{c["du"]:%Y%m%d}_{c["au"]:%Y%m%d}.csv"'
        response.write("\ufeff")
        w = csv.writer(response, delimiter=";")
        fmt = lambda x: f"{x:.2f}".replace(".", ",") if x else ""
        w.writerow([_("Date"), _("Journal"), _("Pièce"), _("Compte"), _("Libellé"), _("Contrepartie"),
                    _("Débit"), _("Crédit"), _("Solde")])
        w.writerow([c["du"].strftime("%d/%m/%Y"), "", "", c["compte"], _("Report à nouveau"), "", "", "", fmt(c["report"])])
        for l in c["lignes"]:
            w.writerow([l["date"].strftime("%d/%m/%Y"), l["journal"], l["piece"], l["compte"], l["libelle"],
                        ", ".join(x[0] for x in l["contreparties"]), fmt(l["debit"]), fmt(l["credit"]), fmt(l["solde"])])
        w.writerow(["", "", "", "", _("Total"), "", fmt(c["total_debit"]), fmt(c["total_credit"]), fmt(c["solde_final"])])
        return response
    if c and export == "pdf":
        from django.template.loader import render_to_string
        from weasyprint import HTML
        ctx.update({"societe": request.user.societe, "date_export": datetime.now()})
        html = render_to_string("compta/consultation_compte_pdf.html", ctx, request=request)
        pdf = HTML(string=html, base_url=request.build_absolute_uri()).write_pdf()
        response = HttpResponse(pdf, content_type="application/pdf")
        response["Content-Disposition"] = f'inline; filename="compte_{c["compte"]}_{c["du"]:%Y%m%d}_{c["au"]:%Y%m%d}.pdf"'
        return response
    return render(request, "compta/consultation_compte.html", ctx)
