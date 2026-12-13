"""
Contrat de fourniture (CGV) :
- administration (superadministrateurs) : versions, texte, données du fournisseur, mise en vigueur, aperçu, PDF,
  acceptations par société ;
- société cliente (direction) : lecture, acceptation électronique, PDF.
"""
from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import render_to_string
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST

from . import contrat as C
from .contrat_texte import TEXTE_DEFAUT, VARIABLES
from .models import AcceptationContrat, ContratFourniture
from .views_admin import _societes, superadmin

CHAMPS = ["version", "titre", "date_vigueur", "contenu", "fournisseur_nom", "fournisseur_forme", "fournisseur_bce",
          "fournisseur_tva", "fournisseur_adresse", "fournisseur_email", "fournisseur_site", "tribunal",
          "delai_paiement_jours", "preavis_modification_jours", "restitution_donnees_jours", "remarques"]


def _formulaire():
    from django import forms

    class ContratForm(forms.ModelForm):
        class Meta:
            model = ContratFourniture
            fields = CHAMPS
            widgets = {
                "date_vigueur": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
                "contenu": forms.Textarea(attrs={"rows": 30, "class": "font-mono text-sm"}),
                "remarques": forms.Textarea(attrs={"rows": 3}),
            }
    return ContratForm


def _pdf(contrat, societe, nom_fichier, acceptation=None):
    from weasyprint import HTML
    texte = acceptation.texte if acceptation else C.texte_final(contrat, societe)
    html = render_to_string("licence/contrat/contrat_pdf.html", {
        "contrat": contrat, "societe": societe, "corps": C.en_html(texte), "acceptation": acceptation,
        "empreinte": acceptation.empreinte if acceptation else C.empreinte(texte),
    })
    reponse = HttpResponse(HTML(string=html).write_pdf(), content_type="application/pdf")
    reponse["Content-Disposition"] = f'inline; filename="{nom_fichier}"'
    return reponse


# ==================================================================
# ADMINISTRATION
# ==================================================================
@superadmin
def contrats_liste(request):
    contrats = ContratFourniture.objects.all()
    en_vigueur = ContratFourniture.en_vigueur()
    societes = list(_societes())
    acceptees = {}
    if en_vigueur:
        for a in AcceptationContrat.objects.filter(contrat=en_vigueur).order_by("societe_id", "-date"):
            acceptees.setdefault(a.societe_id, a)
    lignes = [{"societe": s, "acceptation": acceptees.get(s.pk)} for s in societes]
    return render(request, "licence/contrat/admin_liste.html", {
        "contrats": contrats, "en_vigueur": en_vigueur, "lignes": lignes,
        "nb_acceptees": sum(1 for l in lignes if l["acceptation"]), "nb_societes": len(lignes),
    })


@superadmin
def contrat_modifier(request, pk=None):
    ContratForm = _formulaire()
    contrat = get_object_or_404(ContratFourniture, pk=pk) if pk else None
    if contrat and not contrat.modifiable:
        messages.warning(request, _("Cette version a déjà été acceptée par des clients : créez une nouvelle version "
                                    "pour modifier le texte."))
        return redirect("licence:contrat_admin_voir", pk=contrat.pk)
    if request.method == "POST":
        form = ContratForm(request.POST, instance=contrat)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.modifie_par = str(request.user)
            obj.save()
            messages.success(request, _("Contrat enregistré."))
            return redirect("licence:contrat_admin_voir", pk=obj.pk)
    else:
        base = ContratFourniture.en_vigueur() or ContratFourniture.objects.first()
        if contrat:
            form = ContratForm(instance=contrat)
        elif base and request.GET.get("vierge") != "1":
            # Nouvelle version à partir de la version en vigueur (ou de la dernière)
            initial = {c: getattr(base, c) for c in CHAMPS}
            initial.update(version="", date_vigueur=date.today())
            form = ContratForm(initial=initial)
        else:
            form = ContratForm(initial={"version": "1.0", "date_vigueur": date.today(), "contenu": TEXTE_DEFAUT,
                                        "tribunal": ""})
    return render(request, "licence/contrat/admin_form.html", {
        "form": form, "contrat": contrat, "variables": VARIABLES,
    })


@superadmin
def contrat_voir(request, pk):
    contrat = get_object_or_404(ContratFourniture, pk=pk)
    societes = list(_societes())
    societe = None
    if request.GET.get("societe"):
        societe = next((s for s in societes if str(s.pk) == request.GET["societe"]), None)
    texte = C.texte_final(contrat, societe)
    obligatoires = ("fournisseur_nom", "fournisseur_forme", "fournisseur_bce", "fournisseur_tva",
                    "fournisseur_adresse", "fournisseur_email", "tribunal")
    manquants = [VARIABLES[k] for k, v in C.contexte(contrat, societe).items()
                 if k in obligatoires and not (v or "").strip()]
    return render(request, "licence/contrat/admin_voir.html", {
        "contrat": contrat, "corps": C.en_html(texte), "societes": societes, "societe": societe,
        "acceptations": contrat.acceptations.select_related("societe")[:200], "manquants": manquants,
    })


@superadmin
@require_POST
def contrat_mettre_en_vigueur(request, pk):
    contrat = get_object_or_404(ContratFourniture, pk=pk)
    with transaction.atomic():
        ContratFourniture.objects.exclude(pk=contrat.pk).update(en_vigueur_flag=False)
        contrat.en_vigueur_flag = True
        contrat.save(update_fields=["en_vigueur_flag", "modifie_le"])
    messages.success(request, _("La version %(v)s est en vigueur : les sociétés devront l'accepter avant leur "
                                "prochain paiement.") % {"v": contrat.version})
    return redirect("licence:contrat_admin_voir", pk=contrat.pk)


@superadmin
@require_POST
def contrat_supprimer(request, pk):
    contrat = get_object_or_404(ContratFourniture, pk=pk)
    if not contrat.modifiable or contrat.en_vigueur_flag:
        messages.error(request, _("Impossible de supprimer une version en vigueur ou déjà acceptée."))
        return redirect("licence:contrat_admin_voir", pk=contrat.pk)
    contrat.delete()
    messages.success(request, _("Version supprimée."))
    return redirect("licence:contrat_admin")


@superadmin
def contrat_pdf_admin(request, pk):
    contrat = get_object_or_404(ContratFourniture, pk=pk)
    societe = None
    if request.GET.get("societe"):
        societe = next((s for s in _societes() if str(s.pk) == request.GET["societe"]), None)
    return _pdf(contrat, societe, f"contrat_v{contrat.version}.pdf")


@superadmin
def acceptation_pdf_admin(request, pk):
    a = get_object_or_404(AcceptationContrat.objects.select_related("contrat", "societe"), pk=pk)
    return _pdf(a.contrat, a.societe, f"contrat_v{a.contrat.version}_{a.societe.slug}.pdf", acceptation=a)


# ==================================================================
# SOCIÉTÉ CLIENTE
# ==================================================================
def _societe_direction(request):
    from .views import _societe
    societe = _societe(request)
    u = request.user
    if societe is None or not (u.is_superuser or getattr(u, "role", "") in ("direction", "comptable")):
        return None, False
    return societe, (u.is_superuser or getattr(u, "role", "") == "direction")


def _ip(request):
    ip = (request.META.get("HTTP_X_FORWARDED_FOR") or "").split(",")[0].strip() or request.META.get("REMOTE_ADDR")
    return ip or None


@login_required
def contrat_client(request):
    societe, peut_accepter = _societe_direction(request)
    if societe is None:
        return HttpResponseForbidden(_("Page réservée à la direction."))
    contrat = ContratFourniture.en_vigueur()
    acceptation = C.acceptation_societe(societe, contrat) if contrat else None
    if request.method == "POST":
        if not contrat or not peut_accepter:
            return HttpResponseForbidden(_("Seule la direction peut accepter le contrat."))
        if request.POST.get("accepte") != "1":
            messages.error(request, _("Cochez la case pour accepter le contrat."))
        elif not acceptation:
            texte = C.texte_final(contrat, societe)
            u = request.user
            AcceptationContrat.objects.create(
                contrat=contrat, societe=societe,
                utilisateur_nom=(f"{getattr(u, 'prenom', '')} {getattr(u, 'nom', '')}".strip() or str(u))[:200],
                utilisateur_email=getattr(u, "email", "") or "", utilisateur_id_ref=str(u.pk),
                adresse_ip=_ip(request), navigateur=(request.META.get("HTTP_USER_AGENT") or "")[:300],
                texte=texte, empreinte=C.empreinte(texte),
            )
            messages.success(request, _("Merci : le contrat est accepté. Une copie est disponible en PDF."))
            suite = request.POST.get("suite")
            return redirect(suite if suite in ("licence:page", "licence:configurer") else "licence:contrat")
        return redirect("licence:contrat")
    texte = acceptation.texte if acceptation else (C.texte_final(contrat, societe) if contrat else "")
    return render(request, "licence/contrat/client.html", {
        "contrat": contrat, "acceptation": acceptation, "corps": C.en_html(texte) if contrat else "",
        "peut_accepter": peut_accepter, "societe": societe, "suite": request.GET.get("suite", ""),
    })


@login_required
def contrat_client_pdf(request):
    societe, _peut = _societe_direction(request)
    contrat = ContratFourniture.en_vigueur()
    if societe is None or not contrat:
        return HttpResponseForbidden(_("Page réservée à la direction."))
    acceptation = C.acceptation_societe(societe, contrat)
    return _pdf(contrat, societe, f"contrat_v{contrat.version}.pdf", acceptation=acceptation)
