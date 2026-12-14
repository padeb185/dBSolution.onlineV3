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
from django.utils.translation import gettext_lazy as _, gettext_noop, ngettext
from django.views.decorators.cache import never_cache
from django.views.generic import ListView
from weasyprint import HTML

from maintenance.models import Maintenance
from utilisateurs.models import UserLog
from voiture.voiture_exemplaire.models import VoitureExemplaire

from .forms import EtapeFormSet, GeometrieCourseForm
from .models import GeometrieCourse
from .reglages import geos_du_vehicule, numero_geo, tableau_reglages


ROLES_AUTORISES = [
    "mecanicien",
    "apprenti", "apprentis",
    "magasinier",
    "chef_mecanicien", "chef_atelier",
    "direction",
]

ROLES_SUPPRESSION = [
    "direction",
    "chef_atelier",
]


# ==================================================
# HELPERS TENANT
# ==================================================
def _filtre_tenant_exemplaire(tenant, prefix=""):
    """Q() limitant aux véhicules de la société (via client ou en direct)."""
    return (
        Q(**{f"{prefix}client__societe": tenant})
        | Q(**{f"{prefix}client__isnull": True, f"{prefix}societe": tenant})
    )


def _geos_du_tenant(request):
    return GeometrieCourse.objects.filter(
        _filtre_tenant_exemplaire(request.user.societe, "voiture_exemplaire__")
    )


# -----------------------------
# Liste des contrôles geo
# -----------------------------
@method_decorator([login_required, never_cache], name="dispatch")
class GeometrieCourseListView(ListView):
    model = GeometrieCourse
    template_name = "geometrie_course/geocourse_list.html"
    context_object_name = "geos"

    def get_queryset(self):
        queryset = _geos_du_tenant(self.request).select_related(
            "voiture_exemplaire", "maintenance", "tech_societe"
        )

        exemplaire_id = self.kwargs.get("exemplaire_id")
        if exemplaire_id:
            queryset = queryset.filter(voiture_exemplaire_id=exemplaire_id)

        return queryset.order_by("-id")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        exemplaire_id = self.kwargs.get("exemplaire_id")
        if exemplaire_id:
            context["exemplaire"] = get_object_or_404(
                VoitureExemplaire.objects.filter(
                    _filtre_tenant_exemplaire(self.request.user.societe)
                ),
                id=exemplaire_id,
            )

        context["is_checkup_allowed"] = self.request.user.role in ROLES_AUTORISES

        # Numéro « Géo n » : rang chronologique (la liste est triée par -id)
        geos = list(context["geos"])
        total = len(geos)
        for index, geo in enumerate(geos):
            geo.numero = total - index
        context["geos"] = geos
        return context


# -----------------------------
# Nouveau géométrie course
# -----------------------------
@never_cache
@login_required
def geocourse_check_view(request, exemplaire_id):
    tenant = request.user.societe
    role = request.user.role

    maintenance = None

    exemplaire = get_object_or_404(
        VoitureExemplaire.objects.filter(_filtre_tenant_exemplaire(tenant)),
        id=exemplaire_id,
    )

    if role not in ROLES_AUTORISES:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    # =========================
    # POST
    # =========================
    if request.method == "POST":
        form = GeometrieCourseForm(request.POST, user=request.user, exemplaire=exemplaire)
        etapes = EtapeFormSet(request.POST, instance=GeometrieCourse(), prefix="etapes")

        if form.is_valid() and etapes.is_valid():
            try:
                with transaction.atomic():
                    km = form.cleaned_data.get("kilometrage_geometrie")

                    # Kilométrages AVANT intervention
                    ancien_kilometrage = exemplaire.kilometres_chassis or 0
                    ancien_kilometrage_boite = exemplaire.kilometres_boite or 0
                    ancien_kilometrage_moteur = exemplaire.kilometres_moteur or 0
                    ancien_kilometrage_embrayage = exemplaire.kilometres_embrayage or 0

                    kilometrage_variation = 0

                    if km is not None:
                        km = int(km)

                        if km < ancien_kilometrage:
                            raise ValidationError(
                                _(
                                    "Le kilométrage du contrôle ne peut pas être "
                                    "inférieur au kilométrage actuel du véhicule."
                                )
                            )

                        kilometrage_variation = km - ancien_kilometrage

                    # 🔴 Maintenance associée
                    maintenance = Maintenance.objects.create(
                        societe=tenant,
                        voiture_exemplaire=exemplaire,
                        immatriculation=exemplaire.immatriculation,
                        date_intervention=timezone.now().date(),
                        kilometres_chassis=km if km is not None else ancien_kilometrage,
                        kilometres_dernier_entretien=exemplaire.kilometres_dernier_entretien,
                        type_maintenance=Maintenance.TypeMaintenance.GEOMETRIE_COURSE,
                        tag=Maintenance.Tag.JAUNE,
                        tech_technicien=request.user,
                        tech_societe=tenant,
                        tech_nom_technicien=f"{request.user.prenom} {request.user.nom}",
                        tech_role_technicien=role,
                    )

                    if role == "mecanicien":
                        maintenance.mecanicien = request.user
                    elif role in ("chef_mecanicien", "chef_atelier"):
                        maintenance.chef_mecanicien = request.user
                    elif role == "apprenti":
                        maintenance.apprentis = request.user

                    maintenance.save()

                    # 🔗 Géométrie course
                    geo = form.save(commit=False)
                    geo.voiture_exemplaire = exemplaire
                    geo.maintenance = maintenance
                    geo.assign_technicien(request.user)

                    geo.kilometrage_geometrie = km
                    geo.kilometres_boite = ancien_kilometrage_boite
                    geo.kilometres_moteur = ancien_kilometrage_moteur
                    geo.kilometres_embrayage = ancien_kilometrage_embrayage
                    geo.kilometrage_variation = kilometrage_variation

                    # Le save() du modèle fige kilometres_chassis (kilométrage
                    # AVANT intervention) : on enregistre donc AVANT de mettre
                    # à jour le véhicule.
                    geo.kilometres_chassis = ancien_kilometrage
                    geo.save()

                    # Étapes de réglage / pesée
                    etapes.instance = geo
                    etapes.save()

                    if km is not None:

                        # ROLLBACK AVANT INTERVENTION
                        exemplaire.kilometres_rollback = ancien_kilometrage
                        exemplaire.kilometres_boite_rollback = ancien_kilometrage_boite
                        exemplaire.kilometres_moteur_rollback = ancien_kilometrage_moteur
                        exemplaire.kilometres_embrayage_rollback = ancien_kilometrage_embrayage

                        exemplaire.date_derniere_intervention = (
                            timezone.localtime(timezone.now()).date()
                        )

                        # NOUVEAU KILOMÉTRAGE + recalcul moteur/boîte/embrayage
                        exemplaire.kilometres_chassis = km
                        exemplaire.update_kilometres()

                        exemplaire.save(
                            update_fields=[
                                "kilometres_chassis",
                                "date_derniere_intervention",
                                "kilometres_rollback",
                                "kilometres_boite_rollback",
                                "kilometres_moteur_rollback",
                                "kilometres_embrayage_rollback",
                                "kilometres_moteur",
                                "kilometres_boite",
                                "kilometres_embrayage",
                                "variation_kilometres",
                            ]
                        )

                    ACTION_GEO_COURSE = gettext_noop("Géométrie course")
                    UserLog.objects.create(
                        utilisateur=request.user,
                        action=f"{ACTION_GEO_COURSE} - {exemplaire.immatriculation}",
                    )

                messages.success(request, _("Géométrie course enregistrée avec succès."))
                return redirect(
                    f"{reverse('geometrie_course:geocourse_list', kwargs={'exemplaire_id': exemplaire.id})}?saved=1"
                )

            except ValidationError as e:
                form.add_error("kilometrage_geometrie", e)
                messages.error(request, _("Kilométrage invalide."))

            except Exception as e:
                messages.error(
                    request,
                    _("Erreur lors de l'enregistrement : %(erreur)s") % {"erreur": str(e)},
                )

        else:
            messages.error(request, _("Le formulaire contient des erreurs."))

    # =========================
    # GET
    # =========================
    else:
        geo = GeometrieCourse(
            voiture_exemplaire=exemplaire,
            kilometres_chassis=exemplaire.kilometres_chassis or 0,
            kilometres_moteur=exemplaire.kilometres_moteur or 0,
            kilometres_boite=exemplaire.kilometres_boite or 0,
            kilometres_embrayage=exemplaire.kilometres_embrayage or 0,
        )
        geo.assign_technicien(request.user)

        form = GeometrieCourseForm(instance=geo, user=request.user, exemplaire=exemplaire)
        etapes = EtapeFormSet(instance=GeometrieCourse(), prefix="etapes")

    return render(request, "geometrie_course/geocourse_check.html", {
        "exemplaire": exemplaire,
        "immatriculation": exemplaire.immatriculation,
        "maintenance": maintenance,
        "form": form,
        "etapes": etapes,
        "now": timezone.now(),
    })


# -----------------------------
# Détail
# -----------------------------
@never_cache
@login_required
def geocourse_detail_view(request, geo_id):
    geo = get_object_or_404(
        _geos_du_tenant(request).select_related("voiture_exemplaire", "main_oeuvre").prefetch_related("etapes"),
        id=geo_id,
    )

    numero = numero_geo(geo)
    voisins = _geos_du_tenant(request).filter(voiture_exemplaire_id=geo.voiture_exemplaire_id)
    precedente = voisins.filter(id__lt=geo.id).order_by("-id").values_list("id", flat=True).first()
    suivante = voisins.filter(id__gt=geo.id).order_by("id").values_list("id", flat=True).first()

    return render(request, "geometrie_course/geocourse_detail.html", {
        "geo": geo,
        "exemplaire": geo.voiture_exemplaire,
        "rapport": geo.generer_rapport_remplacement(),
        "numero": numero,
        "geo_precedente": precedente,
        "geo_suivante": suivante,
    })


# -----------------------------
# Réglages ingénieur : toutes les fiches du véhicule sur une même page
# -----------------------------
@never_cache
@login_required
def reglages_ingenieur_view(request, exemplaire_id):
    exemplaire = get_object_or_404(
        VoitureExemplaire.objects.filter(_filtre_tenant_exemplaire(request.user.societe)),
        id=exemplaire_id,
    )
    from .reglages import cle_lieu, lieux_des_reglages
    geos = list(geos_du_vehicule(_geos_du_tenant(request), exemplaire.id))
    lieux = lieux_des_reglages(geos)
    lieu = request.GET.get("lieu", "")
    # Le numéro « Géo n » reste celui de la chronologie complète, même filtrée par lieu
    colonnes = [{"numero": i, "geo": g} for i, g in enumerate(geos, start=1) if not lieu or cle_lieu(g) == lieu]
    geos_affiches = [c["geo"] for c in colonnes]

    return render(request, "geometrie_course/reglages_ingenieur.html", {
        "exemplaire": exemplaire,
        "colonnes": colonnes,
        "sections": tableau_reglages(geos_affiches),
        "lieux": lieux,
        "lieu": lieu,
    })


def _derniere_pesee(geo):
    """Dernière pesée disponible d'un réglage (après géométrie, sinon la plus récente)."""
    if not geo:
        return None
    pesees = [p for _titre, p in geo.pesees_affichage if p]
    return pesees[-1] if pesees else None


def _nb_modifications(geos):
    """Nombre de valeurs du dernier réglage qui diffèrent du réglage précédent."""
    from .reglages import tableau_reglages
    if len(geos) < 2:
        return 0
    return sum(1 for s in tableau_reglages(geos) for l in s["lignes"] if l["cellules"][-1]["change"])


@login_required
def reglages_ingenieur_pdf_view(request, exemplaire_id):
    """PDF « réglages ingénieur » : schéma du dernier réglage et comparaison de tous les réglages."""
    from .reglages import pages_reglages, vue_reglage

    exemplaire = get_object_or_404(
        VoitureExemplaire.objects.filter(_filtre_tenant_exemplaire(request.user.societe)),
        id=exemplaire_id,
    )
    geos = list(geos_du_vehicule(_geos_du_tenant(request), exemplaire.id).select_related("tech_societe"))
    dernier = geos[-1] if geos else None
    html_string = render_to_string("geometrie_course/reglages_ingenieur_pdf.html", {
        "exemplaire": exemplaire,
        "geos": geos,
        "dernier": dernier,
        "numero_dernier": len(geos),
        "vue": vue_reglage(dernier) if dernier else None,
        "blocs": pages_reglages(geos),
        "pesee_dernier": _derniere_pesee(dernier),
        "nb_modifications": _nb_modifications(geos),
        "sous_titre": ngettext("%(n)s réglage enregistré", "%(n)s réglages enregistrés", len(geos)) % {"n": len(geos)},
        "societe": (dernier.tech_societe if dernier else None) or request.user.societe,
        "date_export": datetime.now(),
    }, request=request)
    pdf = HTML(string=html_string, base_url=request.build_absolute_uri()).write_pdf()
    immat = str(exemplaire.immatriculation or "sans_immatriculation").replace(" ", "_")
    nom_fichier = f"{str(_('Reglages_ingenieur'))}_{immat}_{timezone.now():%Y-%m-%d}.pdf"
    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = f'inline; filename="{nom_fichier}"'
    return response


# -----------------------------
# Modification
# -----------------------------
@never_cache
@login_required
def modifier_geocourse_view(request, geo_id):
    if request.user.role not in ROLES_AUTORISES:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    geo = get_object_or_404(
        _geos_du_tenant(request).select_related("voiture_exemplaire"),
        id=geo_id,
    )
    exemplaire = geo.voiture_exemplaire

    if request.method == "POST":
        form = GeometrieCourseForm(
            request.POST,
            instance=geo,
            user=request.user,
            exemplaire=exemplaire,
        )
        etapes = EtapeFormSet(request.POST, instance=geo, prefix="etapes")

        if form.is_valid() and etapes.is_valid():
            try:
                with transaction.atomic():
                    km = form.cleaned_data.get("kilometrage_geometrie")
                    if km is not None:
                        km = int(km)

                    # Kilométrage AVANT ce contrôle (figé à la création)
                    km_avant = geo.kilometres_chassis or 0

                    if km is not None:
                        if km < km_avant:
                            raise ValidationError(
                                _("Le kilométrage ne peut pas être inférieur à %(km)s km.")
                                % {"km": km_avant}
                            )

                    geo = form.save(commit=False)
                    geo.voiture_exemplaire = exemplaire
                    geo.kilometrage_geometrie = km
                    geo.kilometrage_variation = (km - km_avant) if km is not None else 0
                    geo.assign_technicien(request.user)

                    # Mise à jour du véhicule : seulement si le kilométrage du contrôle dépasse celui du
                    # véhicule (modifier un ancien contrôle ne doit pas faire reculer le compteur)
                    if km is not None and km > (exemplaire.kilometres_chassis or 0):
                        exemplaire.kilometres_chassis = km
                        exemplaire.date_derniere_intervention = (
                            timezone.localtime(timezone.now()).date()
                        )
                        # Le save() de VoitureExemplaire gère update_kilometres()
                        exemplaire.save()

                    geo.save()
                    form.save_m2m()
                    etapes.instance = geo
                    etapes.save()

                    ACTION_MODIFICATION_GEO_COURSE = gettext_noop("Modification de la géométrie course")
                    UserLog.objects.create(
                        utilisateur=request.user,
                        action=f"{ACTION_MODIFICATION_GEO_COURSE} - {exemplaire.immatriculation}",
                    )

                messages.success(request, _("Géométrie course modifiée avec succès !"))
                return redirect(
                    f"{reverse('geometrie_course:geocourse_detail', kwargs={'geo_id': geo.id})}?saved=1"
                )

            except ValidationError as e:
                form.add_error("kilometrage_geometrie", e)
                messages.error(request, _("Kilométrage invalide."))

        else:
            messages.error(request, _("Le formulaire contient des erreurs."))

    else:
        form = GeometrieCourseForm(instance=geo, user=request.user, exemplaire=exemplaire)
        etapes = EtapeFormSet(instance=geo, prefix="etapes")

    return render(request, "geometrie_course/modifier_geocourse.html", {
        "form": form,
        "etapes": etapes,
        "geo": geo,
        "exemplaire": exemplaire,
    })


# -----------------------------
# Suppression
# -----------------------------
@never_cache
@login_required
def delete_geocourse_view(request, geo_id):
    if (
        request.user.role not in ROLES_SUPPRESSION
        and not request.user.is_superuser
    ):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    geo = get_object_or_404(
        _geos_du_tenant(request).select_related("voiture_exemplaire", "maintenance"),
        id=geo_id,
    )
    exemplaire = geo.voiture_exemplaire
    maintenance = geo.maintenance

    if request.method == "POST":
        try:
            with transaction.atomic():
                immatriculation = exemplaire.immatriculation

                # RESTAURATION DU KILOMÉTRAGE
                exemplaire.kilometres_chassis = exemplaire.kilometres_rollback or 0
                exemplaire.kilometres_boite = exemplaire.kilometres_boite_rollback or 0
                exemplaire.kilometres_moteur = exemplaire.kilometres_moteur_rollback or 0
                exemplaire.kilometres_embrayage = exemplaire.kilometres_embrayage_rollback or 0

                exemplaire.save(
                    update_fields=[
                        "kilometres_chassis",
                        "kilometres_boite",
                        "kilometres_moteur",
                        "kilometres_embrayage",
                    ]
                )

                geo.delete()

                if maintenance:
                    maintenance.delete()

                ACTION_SUPPRESSION_GEO_COURSE = gettext_noop("Suppression de la géométrie course")
                UserLog.objects.create(
                    utilisateur=request.user,
                    action=f"{ACTION_SUPPRESSION_GEO_COURSE} - {immatriculation}",
                )

            messages.success(request, _("Géométrie course supprimée avec succès."))
            return redirect(
                f"{reverse('geometrie_course:geocourse_list', kwargs={'exemplaire_id': exemplaire.id})}?deleted=1"
            )

        except Exception as e:
            messages.error(
                request,
                _("Erreur lors de la suppression : %(erreur)s") % {"erreur": str(e)},
            )

    return render(request, "geometrie_course/delete_geocourse.html", {
        "geo": geo,
        "exemplaire": exemplaire,
    })


# -----------------------------
# PDF
# -----------------------------
@login_required
def geocourse_pdf_view(request, geo_id):
    tenant = request.user.societe

    geo = get_object_or_404(
        _geos_du_tenant(request).select_related(
            "voiture_exemplaire",
            "tech_technicien",
            "tech_societe",
            "main_oeuvre",
        ).prefetch_related("etapes"),
        id=geo_id,
    )
    rapport = geo.generer_rapport_remplacement()
    from .reglages import vue_reglage
    pesees = [(titre, p) for titre, p in geo.pesees_affichage if p]

    html_string = render_to_string(
        "geometrie_course/geocourse_detail_pdf.html",
        {
            "geo": geo,
            "date_export": datetime.now(),
            "rapport": rapport,
            "societe": geo.tech_societe or tenant,
            "vue": vue_reglage(geo),
            "pesees": pesees,
            "pesee_finale": pesees[-1][1] if pesees else None,
        },
        request=request,
    )

    pdf = HTML(string=html_string, base_url=request.build_absolute_uri()).write_pdf()

    immatriculation = (
        geo.voiture_exemplaire.immatriculation
        if geo.voiture_exemplaire
        else "sans_immatriculation"
    )
    technicien = geo.tech_nom_technicien or "technicien_inconnu"

    technicien = str(technicien).replace(" ", "_")
    immatriculation = str(immatriculation).replace(" ", "_")

    date_pdf = (
        geo.date.strftime("%Y-%m-%d")
        if geo.date
        else timezone.now().strftime("%Y-%m-%d")
    )

    nom_fichier = f"{_('GeometrieCourse')}_{technicien}_{immatriculation}_{date_pdf}.pdf"

    response = HttpResponse(pdf, content_type="application/pdf")
    response["Content-Disposition"] = f'inline; filename="{nom_fichier}"'
    return response
