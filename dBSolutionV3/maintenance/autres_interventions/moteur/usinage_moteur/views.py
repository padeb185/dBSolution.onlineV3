from datetime import datetime

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.utils.translation import gettext_lazy as _, gettext_noop
from django.views.decorators.cache import never_cache
from django.views.generic import ListView
from weasyprint import HTML

from maintenance.models import Maintenance
from utilisateurs.models import UserLog
from utils.securite import q_intervention_tenant
from voiture.voiture_exemplaire.models import VoitureExemplaire

from ..moteur_lie import moteur_actuel
from .forms import UsinageMoteurForm, formsets_operations
from .models import UsinageMoteur, ZoneUsinage

ROLES_AUTORISES = ["mecanicien", "apprenti", "apprentis", "magasinier", "chef_mecanicien", "chef_atelier", "direction"]
ROLES_SUPPRESSION = ["direction", "chef_atelier"]


def _exemplaires_tenant(user):
    tenant = user.societe
    return VoitureExemplaire.objects.filter(Q(client__societe=tenant) | Q(client__isnull=True, societe=tenant))


def _sections(form):
    def champs(*noms):
        return [form[n] for n in noms if n in form.fields]

    return {
        "kilometrage": champs("kilometres_chassis", "kilometrage_usinage", "kilometrage_variation"),
        "atelier": champs("motif", "casse_liee", "atelier_usinage", "reference_devis", "date_depot", "date_retour"),
        "cotes": champs("nombre_cylindres", "alesage_origine_mm", "alesage_final_mm", "course_mm"),
        "planages": champs("planage_culasse_mm", "planage_bloc_mm", "epaisseur_joint_culasse_mm", "cote_vilebrequin"),
        "divers": champs("tag", "pays", "remarques"),
        "technicien": champs("tech_technicien", "tech_nom_technicien", "tech_role_technicien", "tech_societe"),
        "main_oeuvre": champs("taux_horaire"),
    }


ICONES_ZONES = {ZoneUsinage.CULASSE: "culasse.png", ZoneUsinage.BAS_MOTEUR: "bm_bloc_moteur.png",
                ZoneUsinage.PISTON: "bm_pistons.png"}


def _contexte(form, zones, exemplaire, usinage=None):
    return {
        "form": form,
        "sections": _sections(form),
        "zones": [{"code": z, "libelle": lib, "fs": fs, "icone": ICONES_ZONES.get(z)} for z, lib, fs in zones],
        "exemplaire": exemplaire,
        "immatriculation": exemplaire.immatriculation if exemplaire else "",
        "usinage": usinage,
        "now": timezone.now(),
    }


def _valides(form, zones):
    ok = form.is_valid()
    for _z, _l, fs in zones:
        ok = fs.is_valid() and ok
    return ok


def _enregistrer_operations(obj, zones):
    for _z, _l, fs in zones:
        fs.instance = obj
        fs.save()


# ------------------------------------------------------------------
# LISTE
# ------------------------------------------------------------------
@method_decorator([login_required, never_cache], name="dispatch")
class UsinageMoteurListView(ListView):
    model = UsinageMoteur
    template_name = "usinage_moteur/usinage_list.html"
    context_object_name = "usinages"

    def get_queryset(self):
        qs = UsinageMoteur.objects.select_related(
            "voiture_exemplaire", "maintenance", "tech_societe", "main_oeuvre"
        ).filter(q_intervention_tenant(self.request.user))
        exemplaire_id = self.kwargs.get("exemplaire_id")
        if exemplaire_id:
            qs = qs.filter(voiture_exemplaire_id=exemplaire_id)
        return qs.order_by("-id")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["exemplaire"] = get_object_or_404(_exemplaires_tenant(self.request.user), id=self.kwargs.get("exemplaire_id"))
        context["is_checkup_allowed"] = self.request.user.role in ROLES_AUTORISES
        return context


# ------------------------------------------------------------------
# CRÉATION
# ------------------------------------------------------------------
@never_cache
@login_required
def usinage_form_view(request, exemplaire_id):
    role = request.user.role
    exemplaire = get_object_or_404(_exemplaires_tenant(request.user), id=exemplaire_id)

    if role not in ROLES_AUTORISES:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    if request.method == "POST":
        form = UsinageMoteurForm(request.POST, user=request.user, exemplaire=exemplaire)
        zones = formsets_operations(UsinageMoteur(), request.POST)

        if _valides(form, zones):
            try:
                ancien_km = exemplaire.kilometres_chassis or 0
                ancien_km_boite = exemplaire.kilometres_boite or 0
                ancien_km_moteur = exemplaire.kilometres_moteur or 0
                ancien_km_embrayage = exemplaire.kilometres_embrayage or 0
                km = int(form.cleaned_data["kilometrage_usinage"])

                with transaction.atomic():
                    exemplaire.kilometres_rollback = ancien_km
                    exemplaire.kilometres_boite_rollback = ancien_km_boite
                    exemplaire.kilometres_moteur_rollback = ancien_km_moteur
                    exemplaire.kilometres_embrayage_rollback = ancien_km_embrayage
                    exemplaire.date_derniere_intervention = timezone.localtime(timezone.now()).date()
                    exemplaire.kilometres_chassis = km
                    exemplaire.update_kilometres()
                    exemplaire.save(update_fields=[
                        "kilometres_chassis", "date_derniere_intervention",
                        "kilometres_rollback", "kilometres_boite_rollback",
                        "kilometres_moteur_rollback", "kilometres_embrayage_rollback",
                        "kilometres_moteur", "kilometres_boite", "kilometres_embrayage", "variation_kilometres",
                    ])

                    maintenance = Maintenance.objects.create(
                        societe=request.user.societe,
                        voiture_exemplaire=exemplaire,
                        immatriculation=exemplaire.immatriculation,
                        date_intervention=timezone.now().date(),
                        kilometres_chassis=exemplaire.kilometres_chassis,
                        kilometres_dernier_entretien=exemplaire.kilometres_dernier_entretien,
                        type_maintenance=Maintenance.TypeMaintenance.USINAGE_MOTEUR,
                        tag=Maintenance.Tag.JAUNE,
                    )
                    if role == "mecanicien":
                        maintenance.mecanicien = request.user
                    elif role in ("chef_mecanicien", "chef_atelier"):
                        maintenance.chef_mecanicien = request.user
                    elif role == "apprenti":
                        maintenance.apprentis.add(request.user)
                    elif role == "magasinier":
                        maintenance.magasinier = request.user
                    elif role == "direction":
                        maintenance.direction = request.user
                    maintenance.save()

                    obj = form.save(commit=False)
                    obj.voiture_exemplaire = exemplaire
                    obj.maintenance = maintenance
                    obj.kilometres_chassis = ancien_km
                    obj.kilometres_boite = ancien_km_boite
                    obj.kilometres_moteur = ancien_km_moteur
                    obj.kilometres_embrayage = ancien_km_embrayage
                    obj.kilometrage_usinage = km
                    obj.assign_technicien(request.user)
                    form.enregistrer_main_oeuvre(obj)
                    obj.save()
                    _enregistrer_operations(obj, zones)

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=f"{gettext_noop('Intervention usinage moteur')} - {exemplaire.immatriculation}",
                )
                messages.success(request, _("Intervention enregistrée avec succès."))
                return redirect(reverse("usinage_moteur:usinage_detail", kwargs={"usinage_id": obj.id}))

            except Exception as e:
                messages.error(request, _("Erreur lors de l'enregistrement : %(erreur)s") % {"erreur": str(e)})
        else:
            messages.error(request, _("Le formulaire contient des erreurs."))
    else:
        moteur = moteur_actuel(exemplaire)
        nouveau = UsinageMoteur(
            voiture_exemplaire=exemplaire,
            kilometres_chassis=exemplaire.kilometres_chassis or 0,
            kilometres_moteur=exemplaire.kilometres_moteur or 0,
            kilometres_boite=exemplaire.kilometres_boite or 0,
            kilometres_embrayage=exemplaire.kilometres_embrayage or 0,
            kilometrage_usinage=exemplaire.kilometres_chassis or 0,
            date_depot=timezone.localdate(),
        )
        if moteur:
            if moteur.nombre_cylindres:
                nouveau.nombre_cylindres = moteur.nombre_cylindres
            # cotes d'origine reprises de la fiche moteur si elles sont connues
            nouveau.alesage_origine_mm = getattr(moteur, "alesage_mm", None) or None
            nouveau.course_mm = getattr(moteur, "course_mm", None) or None
        # casse moteur la plus récente du véhicule, proposée par défaut
        derniere_casse = exemplaire.casse_moteur.order_by("-id").first() if hasattr(exemplaire, "casse_moteur") else None
        if derniere_casse:
            nouveau.casse_liee = derniere_casse
            nouveau.motif = "CASSE"
        nouveau.assign_technicien(request.user)

        form = UsinageMoteurForm(instance=nouveau, user=request.user, exemplaire=exemplaire)
        zones = formsets_operations(UsinageMoteur())

    return render(request, "usinage_moteur/usinage_form.html", _contexte(form, zones, exemplaire))


# ------------------------------------------------------------------
# DÉTAIL
# ------------------------------------------------------------------
@never_cache
@login_required
def usinage_detail_view(request, usinage_id):
    usinage = get_object_or_404(
        UsinageMoteur.objects.select_related("voiture_exemplaire", "casse_liee").filter(q_intervention_tenant(request.user)),
        id=usinage_id,
    )
    return render(request, "usinage_moteur/usinage_detail.html", {
        "usinage": usinage,
        "exemplaire": usinage.voiture_exemplaire,
    })


# ------------------------------------------------------------------
# MODIFICATION
# ------------------------------------------------------------------
@never_cache
@login_required
def modifier_usinage_view(request, usinage_id):
    usinage = get_object_or_404(
        UsinageMoteur.objects.select_related("voiture_exemplaire").filter(q_intervention_tenant(request.user)),
        id=usinage_id,
    )
    exemplaire = usinage.voiture_exemplaire

    if request.user.role not in ROLES_AUTORISES and not request.user.is_superuser:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    if request.method == "POST":
        km_avant = usinage.kilometres_chassis or 0
        form = UsinageMoteurForm(request.POST, instance=usinage, user=request.user, exemplaire=exemplaire)
        zones = formsets_operations(usinage, request.POST)

        if _valides(form, zones):
            try:
                with transaction.atomic():
                    km = form.cleaned_data.get("kilometrage_usinage")
                    km = int(km) if km is not None else None
                    if km is not None and km < 0:
                        raise ValidationError(_("Le kilométrage ne peut pas être négatif."))

                    obj = form.save(commit=False)
                    obj.voiture_exemplaire = exemplaire
                    obj.kilometrage_usinage = km
                    obj.assign_technicien(request.user)
                    form.enregistrer_main_oeuvre(obj)

                    if exemplaire and km is not None:
                        exemplaire.date_derniere_intervention = timezone.localtime(timezone.now()).date()
                        if km >= (exemplaire.kilometres_chassis or 0):
                            exemplaire.kilometres_chassis = km
                        exemplaire.save()

                    obj.kilometres_chassis = km_avant
                    obj.save()
                    _enregistrer_operations(obj, zones)

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=f"{gettext_noop('Modification intervention usinage moteur')} - {exemplaire.immatriculation if exemplaire else ''}",
                )
                messages.success(request, _("Intervention modifiée avec succès !"))
                return redirect(reverse("usinage_moteur:usinage_detail", kwargs={"usinage_id": usinage.id}))

            except ValidationError as e:
                form.add_error(None, e)
                messages.error(request, _("Kilométrage invalide"))
        else:
            messages.error(request, _("Le formulaire contient des erreurs."))
    else:
        form = UsinageMoteurForm(instance=usinage, user=request.user, exemplaire=exemplaire)
        zones = formsets_operations(usinage)

    return render(request, "usinage_moteur/usinage_form.html", _contexte(form, zones, exemplaire, usinage))


# ------------------------------------------------------------------
# SUPPRESSION
# ------------------------------------------------------------------
@never_cache
@login_required
def delete_usinage_view(request, usinage_id):
    if request.user.role not in ROLES_SUPPRESSION and not request.user.is_superuser:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    usinage = get_object_or_404(
        UsinageMoteur.objects.select_related("voiture_exemplaire", "maintenance").filter(
            q_intervention_tenant(request.user)),
        id=usinage_id,
    )
    exemplaire = usinage.voiture_exemplaire
    maintenance = usinage.maintenance

    if request.method == "POST":
        try:
            with transaction.atomic():
                immatriculation = exemplaire.immatriculation if exemplaire else ""
                if exemplaire:
                    exemplaire.kilometres_chassis = exemplaire.kilometres_rollback or 0
                    exemplaire.kilometres_boite = exemplaire.kilometres_boite_rollback or 0
                    exemplaire.kilometres_moteur = exemplaire.kilometres_moteur_rollback or 0
                    exemplaire.kilometres_embrayage = exemplaire.kilometres_embrayage_rollback or 0
                    exemplaire.save(update_fields=[
                        "kilometres_chassis", "kilometres_boite", "kilometres_moteur", "kilometres_embrayage",
                    ])
                usinage.delete()
                if maintenance:
                    maintenance.delete()
                UserLog.objects.create(
                    utilisateur=request.user,
                    action=f"{gettext_noop('Suppression de l’intervention usinage moteur')} - {immatriculation}",
                )
            messages.success(request, _("Intervention supprimée avec succès."))
            if exemplaire:
                return redirect(reverse("usinage_moteur:usinage_list", kwargs={"exemplaire_id": exemplaire.id}))
            return redirect("utilisateurs:dashboard")
        except Exception as e:
            messages.error(request, _("Erreur lors de la suppression : %(erreur)s") % {"erreur": str(e)})

    return render(request, "usinage_moteur/delete_usinage.html", {
        "usinage": usinage,
        "exemplaire": exemplaire,
    })


# ------------------------------------------------------------------
# PDF
# ------------------------------------------------------------------
@login_required
def usinage_detail_pdf_view(request, pk):
    usinage = get_object_or_404(
        UsinageMoteur.objects.select_related("voiture_exemplaire", "tech_societe").filter(
            q_intervention_tenant(request.user)),
        pk=pk,
    )
    html_string = render_to_string("usinage_moteur/usinage_detail_pdf.html", {
        "usinage": usinage,
        "rapport": usinage.generer_rapport_remplacement(),
        "date_export": datetime.now(),
        "societe": request.user.societe,
    }, request=request)
    pdf = HTML(string=html_string, base_url=request.build_absolute_uri()).write_pdf()

    immatriculation = usinage.voiture_exemplaire.immatriculation if usinage.voiture_exemplaire else "sans_immatriculation"
    technicien = str(usinage.tech_nom_technicien or "technicien_inconnu").replace(" ", "_")
    date_pdf = (usinage.date or timezone.now()).strftime("%Y-%m-%d")
    titre = str(_("Usinage moteur")).replace(" ", "_").replace("'", "")
    nom_fichier = f"{titre}_{technicien}_{str(immatriculation).replace(' ', '_')}_{date_pdf}.pdf"

    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = f'inline; filename="{nom_fichier}"'
    return response
