from datetime import datetime

from django.core.exceptions import ValidationError

from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.contrib import messages
from django.db import transaction, models
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.generic import ListView
from maindoeuvre.models import MainDoeuvre
from maintenance.autres_interventions.moteur.allumage.forms import AllumageForm
from maintenance.autres_interventions.moteur.allumage.models import Allumage
from maintenance.models import Maintenance
from utilisateurs.models import UserLog
from voiture.voiture_exemplaire.models import VoitureExemplaire
from django.db.models import Q
from django.utils.translation import gettext_lazy as _, gettext_noop
from weasyprint import HTML
from utils.securite import atelier_requis, q_intervention_tenant








@method_decorator([login_required, never_cache], name='dispatch')
class AllumageListView(ListView):
    model = Allumage
    template_name = "allumage/allumage_list.html"
    context_object_name = "allumages"
    ordering = ["-date"]

    def get_queryset(self):
        queryset = Allumage.objects.select_related(
            "voiture_exemplaire",
            "maintenance",
            "tech_societe",
            "main_oeuvre"
        )

        societe = getattr(self.request.user, "societe", None)
        if societe:
            queryset = queryset.filter(
                models.Q(tech_societe=societe) | models.Q(tech_societe__isnull=True)
            )

        return queryset.order_by("-date")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        exemplaire_id = self.kwargs.get("exemplaire_id")
        if exemplaire_id:
            context["exemplaire"] = VoitureExemplaire.objects.get(id=exemplaire_id)

        roles_autorises = [
            "mecanicien",
            "apprenti", "apprentis",
            "magasinier",
            "chef_mecanicien", "chef_atelier",
            "direction",
        ]

        context["is_checkup_allowed"] = self.request.user.role in roles_autorises

        return context



@never_cache
@login_required
def allumage_check_view(request, exemplaire_id):
    tenant = request.user.societe
    role = request.user.role

    roles_autorises = [
        "mecanicien",
        "apprenti", "apprentis",
        "magasinier",
        "chef_mecanicien", "chef_atelier",
        "direction",
    ]

    if role not in roles_autorises:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")



    exemplaire = get_object_or_404(
        VoitureExemplaire.objects.filter(
            Q(client__societe=tenant)
            | Q(client__isnull=True, societe=tenant)
        ),
        id=exemplaire_id,
    )

    maintenance = None

    # ==================================================
    # POST
    # ==================================================
    if request.method == "POST":
        form = AllumageForm(
            request.POST,
            user=request.user,
            exemplaire=exemplaire,
        )

        if form.is_valid():

            try:
                # =================================================
                # KILOMÉTRAGE
                # =================================================

                ancien_kilometrage = (
                        exemplaire.kilometres_chassis or 0
                )

                ancien_kilometrage_boite = (
                        exemplaire.kilometres_boite or 0
                )

                ancien_kilometrage_moteur = (
                        exemplaire.kilometres_moteur or 0
                )

                ancien_kilometrage_embrayage = (
                        exemplaire.kilometres_embrayage or 0
                )

                km = form.cleaned_data.get(
                    "kilometrage_allumage"
                )



                if km is None:
                    form.add_error(
                        "kilometrage_allumage",
                        _(
                            "Le kilométrage est obligatoire."
                        ),
                    )

                else:
                    km = int(km)

                    if km < ancien_kilometrage:
                        form.add_error(
                            "kilometrage_allumage",
                            _(
                                "Le kilométrage du contrôle "
                                "ne peut pas être "
                                "inférieur au kilométrage actuel "
                                "du véhicule."
                            ),
                        )

                    else:
                        kilometrage_variation = (
                                km - ancien_kilometrage
                        )


                        # =========================================
                        # TRANSACTION
                        # =========================================
                        with transaction.atomic():

                            # =============================================
                            # ROLLBACK VÉHICULE
                            # =============================================
                            exemplaire.kilometres_rollback = (
                                ancien_kilometrage
                            )

                            exemplaire.kilometres_boite_rollback = (
                                ancien_kilometrage_boite
                            )

                            exemplaire.kilometres_moteur_rollback = (
                                ancien_kilometrage_moteur
                            )

                            exemplaire.kilometres_embrayage_rollback = (
                                ancien_kilometrage_embrayage
                            )

                            # =============================================
                            # DATE INTERVENTION
                            # =============================================
                            exemplaire.date_derniere_intervention = (
                                timezone.localtime(
                                    timezone.now()
                                ).date()
                            )

                            # =============================================
                            # NOUVEAU KILOMÉTRAGE
                            # =============================================
                            exemplaire.kilometres_chassis = km

                            # Recalcule :
                            # - kilometres_moteur
                            # - kilometres_boite
                            # - variation_kilometres
                            exemplaire.update_kilometres()

                            # =============================================
                            # SAUVEGARDE VÉHICULE
                            # =============================================
                            exemplaire.save(
                                update_fields=[
                                    "kilometres_chassis",
                                    "date_derniere_intervention",

                                    # Rollback
                                    "kilometres_rollback",
                                    "kilometres_boite_rollback",
                                    "kilometres_moteur_rollback",
                                    "kilometres_embrayage_rollback",

                                    # Valeurs recalculées
                                    "kilometres_moteur",
                                    "kilometres_boite",
                                    "kilometres_embrayage",
                                    "variation_kilometres",
                                ]
                            )

                            # ==================================================
                            # MAINTENANCE
                            # ==================================================
                            # 🔴 maintenance unique
                            maintenance = Maintenance.objects.create(
                                societe=request.user.societe,
                                voiture_exemplaire=exemplaire,
                                immatriculation=exemplaire.immatriculation,
                                date_intervention=timezone.now().date(),
                                kilometres_chassis=exemplaire.kilometres_chassis,
                                kilometres_dernier_entretien=exemplaire.kilometres_dernier_entretien,
                                type_maintenance=Maintenance.TypeMaintenance.ALLUMAGE,
                                tag=Maintenance.Tag.JAUNE,
                            )

                            # 🔧 rôle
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

                            # =====================================
                            # ALLUMAGE
                            # =====================================
                            allumage = form.save(commit=False)

                            allumage.voiture_exemplaire = (
                                exemplaire
                            )

                            allumage.maintenance = (
                                maintenance
                            )

                            # ---------------------------------------------
                            # Kilométrage AVANT intervention
                            # ---------------------------------------------
                            allumage.kilometres_chassis = (
                                ancien_kilometrage
                            )

                            allumage.kilometres_boite = (
                                ancien_kilometrage_boite
                            )

                            allumage.kilometres_moteur = (
                                ancien_kilometrage_moteur
                            )

                            allumage.kilometres_embrayage = (
                                ancien_kilometrage_embrayage
                            )

                            # ---------------------------------------------
                            # Kilométrage allumage
                            # ---------------------------------------------
                            allumage.kilometrage_allumage = km

                            # ---------------------------------------------
                            # Variation kilométrique
                            # ---------------------------------------------
                            allumage.kilometrage_variation = (
                                kilometrage_variation
                            )

                            # =============================================
                            # TECHNICIEN
                            # =============================================
                            allumage.assign_technicien(
                                request.user
                            )

                            allumage.tech_last_maintained_by = (
                                request.user
                            )

                            # =====================================
                            # MAIN D'ŒUVRE
                            # =====================================
                            heures = (
                                    form.cleaned_data.get("temps_heures")
                                    or 0
                            )

                            minutes = (
                                    form.cleaned_data.get("temps_minutes")
                                    or 0
                            )

                            total_minutes = heures * 60 + minutes

                            taux_horaire = (
                                    form.cleaned_data.get("taux_horaire")
                                    or 0
                            )

                            if allumage.main_oeuvre_id:

                                main_oeuvre = allumage.main_oeuvre

                                main_oeuvre.temps_minutes = total_minutes
                                main_oeuvre.taux_horaire = taux_horaire

                                main_oeuvre.save(
                                    update_fields=[
                                        "temps_minutes",
                                        "taux_horaire",
                                    ]
                                )

                            else:

                                main_oeuvre = MainDoeuvre.objects.create(
                                    utilisateur=request.user,
                                    temps_minutes=total_minutes,
                                    taux_horaire=taux_horaire,
                                )

                                allumage.main_oeuvre = main_oeuvre

                            # =====================================
                            # SAUVEGARDE ALLUMAGE
                            # =====================================
                            allumage.save()

                            form.save_m2m()

                            # =====================================
                            # MISE À JOUR DU VÉHICULE
                            # =====================================
                            exemplaire.kilometres_chassis = km

                            exemplaire.save(
                                update_fields=[
                                    "kilometres_chassis",
                                    "kilometres_boite",
                                    "kilometres_moteur",
                                    "kilometres_embrayage",

                                ]
                            )


                        ACTION_CONTROLE_ALLUMAGE = gettext_noop(
                            "Contrôle de l'allumage"
                        )

                        UserLog.objects.create(
                            utilisateur=request.user,
                            action=f"{ACTION_CONTROLE_ALLUMAGE} - {exemplaire.immatriculation}"
                        )
                        messages.success(
                            request,
                            _(
                                "Check allumage enregistré avec succès."
                            ),
                        )

                        return redirect(
                            f"{reverse('allumage:allumage_list', kwargs={'exemplaire_id': exemplaire.id})}?saved=1"
                        )


            except ValueError as erreur:
                if str(erreur) != "kilometrage_invalide":
                    messages.error(
                        request,
                        _(
                            "Erreur lors de l'enregistrement : "
                            "%(erreur)s"
                        )
                        % {
                            "erreur": str(erreur),
                        },
                    )

            except Exception as erreur:
                messages.error(
                    request,
                    _(
                        "Erreur lors de l'enregistrement : "
                        "%(erreur)s"
                    )
                    % {
                        "erreur": str(erreur),
                    },
                )

        else:
            messages.error(
                request,
                _("Le formulaire contient des erreurs."),
            )

    # ==================================================
    # GET
    # ==================================================
    else:
        allumage_initial = Allumage(
            voiture_exemplaire=exemplaire,
            kilometres_chassis=(
                    exemplaire.kilometres_chassis or 0
            ),

            kilometres_moteur=(
                    exemplaire.kilometres_moteur or 0
            ),

            kilometres_boite=(
                    exemplaire.kilometres_boite or 0
            ),
            kilometres_embrayage=(
                    exemplaire.kilometres_embrayage or 0
            ),

        )

        allumage_initial.assign_technicien(
            request.user
        )

        form = AllumageForm(
            instance=allumage_initial,
            user=request.user,
            exemplaire=exemplaire,
        )
    # ==================================================
    # SECTIONS
    # ==================================================
    sections = [
        {
            "title": _("Kilométrage"),
            "icon": "icons/compteur.png",
            "fields": [
                field
                for field in form
                if "kilo" in field.name
            ],
        },
        {
            "title": _("Bougies"),
            "icon": "icons/bougies.png",
            "fields": [
                field
                for field in form
                if "bougies" in field.name
            ],
        },
        {
            "title": _("Bobines"),
            "icon": "icons/bobines.png",
            "fields": [
                field
                for field in form
                if "bobines" in field.name
            ],
        },
        {
            "title": _("Faisceau d'allumage"),
            "icon": "icons/faisceau-allumage.png",
            "fields": [
                field
                for field in form
                if "faisceau_allumage" in field.name
            ],
        },
        {
            "title": _("Tête d'allumeur"),
            "icon": "icons/tete-allumeur.png",
            "fields": [
                field
                for field in form
                if "tete_allumeur" in field.name
            ],
        },
        {
            "title": _("Rotor d'allumeur"),
            "icon": "icons/rotor-allumeur.png",
            "fields": [
                field
                for field in form
                if "rotor_allumeur" in field.name
            ],
        },
        {
            "title": _("Module d'allumage"),
            "icon": "icons/module-allumage.png",
            "fields": [
                field
                for field in form
                if "module_allumage" in field.name
            ],
        },
        {
            "title": _("Capteur de vilebrequin"),
            "icon": "icons/capteur-vil.png",
            "fields": [
                field
                for field in form
                if "capteur_vilebrequin" in field.name
            ],
        },
        {
            "title": _("Capteur d'arbre à cames"),
            "icon": "icons/capteur-arbre.png",
            "fields": [
                field
                for field in form
                if "capteur_arbre" in field.name
            ],
        },

        {
            "title": _("Étiquette"),
            "icon": "icons/tag.png",
            "fields": [
                field
                for field in form
                if "tag" in field.name
            ],
        },
        {
            "title": _("Pays"),
            "icon": "icons/pays.png",
            "fields": [
                field
                for field in form
                if "pays" in field.name
            ],
        },
        {
            "title": _("Remarques"),
            "icon": "icons/notes.png",
            "fields": [
                field
                for field in form
                if "remarques" in field.name
            ],
        },
        {
            "title": _("Serrage des roues"),
            "icon": "icons/roue.png",
            "fields": [form[f.name] for f in form if "serrage" in f.name],
        },
        {
            "title": _("Technicien"),
            "icon": "icons/mecanicien.png",
            "fields": [
                field
                for field in form
                if "tech_" in field.name
            ],
        },
        {
            "title": _("Main-d'œuvre"),
            "icon": "icons/taux.png",
            "fields": [
                field
                for field in form
                if field.name in {
                    "taux_horaire",
                }
            ],
        },
    ]

    return render(
        request,
        "allumage/allumage_check.html",
        {
            "exemplaire": exemplaire,
            "immatriculation": exemplaire.immatriculation,
            "maintenance": maintenance,
            "form": form,
            "sections": sections,
            "now": timezone.now(),
        },
    )





# ------------
# Vue détail boite
# -----------------------------
@never_cache
@login_required
def allumage_detail_view(request, allumage_id):
    allumage = get_object_or_404(
        Allumage.objects.select_related("voiture_exemplaire").filter(q_intervention_tenant(request.user)),
        id=allumage_id
    )

    context = {
        "allumage": allumage,
        "exemplaire": allumage.voiture_exemplaire,
    }
    return render(request, "allumage/allumage_detail.html", context)






@login_required
@atelier_requis
def modifier_allumage_view(request, allumage_id):
    tenant = request.user.societe


    # Récupération de l'allumage avec son exemplaire
    allumage = get_object_or_404(
        Allumage.objects.select_related("voiture_exemplaire"),
        id=allumage_id
    )
    exemplaire = allumage.voiture_exemplaire
    # -------------------------
    # POST
    # -------------------------
    if request.method == "POST":
        form = AllumageForm(
            request.POST,
            instance=allumage,
            user=request.user,
            exemplaire=allumage.voiture_exemplaire
        )
        if form.is_valid():

            try:
                with transaction.atomic():

                    # ==================================================
                    # NOUVEAU KILOMÉTRAGE SAISI
                    # ==================================================
                    km = form.cleaned_data.get(
                        "kilometrage_allumage"
                    )

                    if km is not None:
                        km = int(km)

                    # ==================================================
                    # VALEURS ACTUELLES = ROLLBACK LOCAL
                    # ==================================================
                    rollback_chassis = (
                            exemplaire.kilometres_chassis or 0
                    )

                    rollback_moteur = (
                            exemplaire.kilometres_moteur or 0
                    )

                    rollback_boite = (
                            exemplaire.kilometres_boite or 0
                    )

                    rollback_embrayage = (
                            exemplaire.kilometres_embrayage or 0
                    )

                    # ==================================================
                    # VALIDATION
                    # ==================================================
                    if km is not None:

                        if km < 0:
                            raise ValidationError(
                                _(
                                    "Le kilométrage ne peut pas "
                                    "être négatif."
                                )
                            )

                        if km < rollback_chassis:
                            raise ValidationError(
                                _(
                                    "Le kilométrage ne peut pas être "
                                    "inférieur à %(km)s km."
                                ) % {
                                    "km": rollback_chassis
                                }
                            )

                    # ==================================================
                    # ÉCHAPPEMENT
                    # ==================================================
                    allumage = form.save(
                        commit=False
                    )

                    allumage.voiture_exemplaire = (
                        exemplaire
                    )

                    # ==================================================
                    # ROLLBACK LOCAL
                    # ==================================================
                    allumage.kilometres_chassis = (
                        rollback_chassis
                    )

                    allumage.kilometres_moteur = (
                        rollback_moteur
                    )

                    allumage.kilometres_boite = (
                        rollback_boite
                    )

                    allumage.kilometres_embrayage = (
                        rollback_embrayage
                    )

                    # ==================================================
                    # NOUVEAU KILOMÉTRAGE
                    # ==================================================
                    allumage.kilometrage_allumage = km

                    # ==================================================
                    # VARIATION
                    # ==================================================
                    if km is not None:
                        allumage.kilometrage_variation = (
                                km - rollback_chassis
                        )
                    else:
                        allumage.kilometrage_variation = 0

                    # ==================================================
                    # TECHNICIEN
                    # ==================================================
                    allumage.assign_technicien(
                        request.user
                    )

                    allumage.tech_last_maintained_by = (
                        request.user
                    )

                    # ==================================================
                    # MISE À JOUR DU VÉHICULE
                    # ==================================================
                    if km is not None:
                        exemplaire.kilometres_chassis = km

                        exemplaire.date_derniere_intervention = (
                            timezone.localtime(
                                timezone.now()
                            ).date()
                        )

                        exemplaire.save()

                    # ==================================================
                    # SAUVEGARDE ÉCHAPPEMENT
                    # ==================================================
                    allumage.save()

                    form.save_m2m()



                    ACTION_MODIFICATION_CONTROLE_ALLUMAGE = gettext_noop(
                        "Modification du contrôle de l'allumage"
                    )

                    UserLog.objects.create(
                        utilisateur=request.user,
                        action=f"{ACTION_MODIFICATION_CONTROLE_ALLUMAGE} - {exemplaire.immatriculation}"
                    )

                    messages.success(request, _("Contrôle de l'allumage modifié avec succès !"))

                    return redirect(
                        f"{reverse('allumage:allumage_detail', kwargs={'allumage_id': allumage.id})}?saved=1"
                    )

            except Exception as e:

                messages.error(
                    request,
                    _(
                        "Erreur lors de la modification : "
                        "%(erreur)s"
                    ) % {
                        "erreur": str(e)
                    },
                )

        else:
            messages.error(request, _("Le formulaire contient des erreurs."))

    # -------------------------
    # GET
    # -------------------------
    else:
        form = AllumageForm(
            instance=allumage,
            user=request.user,
            exemplaire=allumage.voiture_exemplaire
        )

    # -------------------------
    # Sections pour le template
    # -------------------------
    # ==================================================
    # SECTIONS
    # ==================================================
    sections = [
        {
            "title": _("Kilométrage"),
            "icon": "icons/compteur.png",
            "fields": [
                field
                for field in form
                if "kilo" in field.name
            ],
        },
        {
            "title": _("Bougies"),
            "icon": "icons/bougies.png",
            "fields": [
                field
                for field in form
                if "bougies" in field.name
            ],
        },
        {
            "title": _("Bobines"),
            "icon": "icons/bobines.png",
            "fields": [
                field
                for field in form
                if "bobines" in field.name
            ],
        },
        {
            "title": _("Faisceau d'allumage"),
            "icon": "icons/faisceau-allumage.png",
            "fields": [
                field
                for field in form
                if "faisceau_allumage" in field.name
            ],
        },
        {
            "title": _("Tête d'allumeur"),
            "icon": "icons/tete-allumeur.png",
            "fields": [
                field
                for field in form
                if "tete_allumeur" in field.name
            ],
        },
        {
            "title": _("Rotor d'allumeur"),
            "icon": "icons/rotor-allumeur.png",
            "fields": [
                field
                for field in form
                if "rotor_allumeur" in field.name
            ],
        },
        {
            "title": _("Module d'allumage"),
            "icon": "icons/module-allumage.png",
            "fields": [
                field
                for field in form
                if "module_allumage" in field.name
            ],
        },
        {
            "title": _("Capteur de vilebrequin"),
            "icon": "icons/capteur-vil.png",
            "fields": [
                field
                for field in form
                if "capteur_vilebrequin" in field.name
            ],
        },
        {
            "title": _("Capteur d'arbre à cames"),
            "icon": "icons/capteur-arbre.png",
            "fields": [
                field
                for field in form
                if "capteur_arbre" in field.name
            ],
        },

        {
            "title": _("Étiquette"),
            "icon": "icons/tag.png",
            "fields": [
                field
                for field in form
                if "tag" in field.name
            ],
        },
        {
            "title": _("Pays"),
            "icon": "icons/pays.png",
            "fields": [
                field
                for field in form
                if "pays" in field.name
            ],
        },
        {
            "title": _("Remarques"),
            "icon": "icons/notes.png",
            "fields": [
                field
                for field in form
                if "remarques" in field.name
            ],
        },
        {
            "title": _("Serrage des roues"),
            "icon": "icons/roue.png",
            "fields": [form[f.name] for f in form if "serrage" in f.name],
        },
        {
            "title": _("Technicien"),
            "icon": "icons/mecanicien.png",
            "fields": [
                field
                for field in form
                if "tech_" in field.name
            ],
        },
        {
            "title": _("Main-d'œuvre"),
            "icon": "icons/taux.png",
            "fields": [
                field
                for field in form
                if field.name in {
                    "taux_horaire",
                }
            ],
        },
    ]

    return render(
        request,
        "allumage/modifier_allumage.html",
        {
            "form": form,
            "allumage": allumage,
            "sections": sections,
            "exemplaire": exemplaire,
        }
    )





@never_cache
@login_required
def delete_allumage_view(request, allumage_id):

    tenant = request.user.societe
    role = request.user.role

    # ==================================================
    # AUTORISATIONS
    # ==================================================
    roles_autorises = [
        "direction",
        "chef_atelier",
    ]

    if (
        role not in roles_autorises
        and not request.user.is_superuser
    ):
        messages.error(
            request,
            _("Accès refusé")
        )
        return redirect(
            "utilisateurs:dashboard"
        )

    # ==================================================
    # RÉCUPÉRATION CHECKUP
    # ==================================================
    allumage = get_object_or_404(
        Allumage.objects.select_related(
            "voiture_exemplaire",
            "maintenance",
        ),
        id=allumage_id,
    )

    exemplaire = allumage.voiture_exemplaire
    maintenance = allumage.maintenance

    # ==================================================
    # VÉRIFICATION TENANT
    # ==================================================
    if not (
        (
            exemplaire.client
            and exemplaire.client.societe == tenant
        )
        or
        (
            exemplaire.client is None
            and exemplaire.societe == tenant
        )
    ):
        messages.error(
            request,
            _("Accès refusé")
        )
        return redirect(
            "utilisateurs:dashboard"
        )

    # ==================================================
    # DELETE
    # ==================================================
    if request.method == "POST":

        try:
            with transaction.atomic():

                immatriculation = exemplaire.immatriculation

                # ==================================================
                # RESTAURATION DU KILOMÉTRAGE
                # ==================================================
                kilometrage_rollback = (
                        exemplaire.kilometres_rollback or 0
                )
                kilometrage_rollback_boite = (
                        exemplaire.kilometres_boite_rollback or 0
                )
                kilometrage_rollback_moteur = (
                        exemplaire.kilometres_moteur_rollback or 0
                )
                kilometrage_rollback_embrayage = (
                        exemplaire.kilometres_embrayage_rollback or 0
                )

                exemplaire.kilometres_chassis = (
                    kilometrage_rollback
                )
                exemplaire.kilometres_boite = (
                    kilometrage_rollback_boite
                )
                exemplaire.kilometres_moteur = (
                    kilometrage_rollback_moteur
                )
                exemplaire.kilometres_embrayage = (
                    kilometrage_rollback_embrayage
                )

                exemplaire.save(
                    update_fields=[
                        "kilometres_chassis",
                        "kilometres_boite",
                        "kilometres_moteur",
                        "kilometres_embrayage",
                    ]
                )

                # ==================================================
                # SUPPRESSION CHECKUP
                # ==================================================
                allumage.delete()

                # ==================================================
                # SUPPRESSION MAINTENANCE ASSOCIÉE
                # ==================================================
                if maintenance:
                    maintenance.delete()

                # ==================================================
                # USER LOG
                # ==================================================
                ACTION_SUPPRESSION_ALLUMAGE = gettext_noop(
                    "Suppression du contrôle de l'allumage"
                )

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=(
                        f"{ACTION_SUPPRESSION_ALLUMAGE} - "
                        f"{immatriculation}"
                    )
                )

            messages.success(
                request,
                _("Contrôle de l'allumage supprimé avec succès.")
            )

            return redirect(
                f"{reverse('allumage:allumage_list', kwargs={'exemplaire_id': exemplaire.id})}?deleted=1"
            )


        except Exception as e:

            messages.error(
                request,
                _("Erreur lors de la suppression : %(erreur)s")
                % {
                    "erreur": str(e)
                }
            )

    # ==================================================
    # GET → CONFIRMATION
    # ==================================================
    return render(
        request,
        "allumage/delete_allumage.html",
        {
            "allumage": allumage,
            "exemplaire": exemplaire,
        }
    )






@login_required
def allumage_detail_pdf_view(request, pk):
    allumage = get_object_or_404(Allumage, pk=pk)

    rapport = allumage.generer_rapport_remplacement()

    html_string = render_to_string(
        "allumage/allumage_detail_pdf.html",
        {
            "allumage": allumage,
            "rapport": rapport,
            "date_export": datetime.now(),
            "societe": request.user.societe,
        }
    )

    pdf = HTML(
        string=html_string,
        base_url=request.build_absolute_uri()
    ).write_pdf()

    # =========================================================
    # IMMATRICULATION
    # =========================================================

    immatriculation = (
        allumage.voiture_exemplaire.immatriculation
        if allumage.voiture_exemplaire
        else "sans_immatriculation"
    )

    # =========================================================
    # TECHNICIEN
    # =========================================================

    technicien = (
            allumage.tech_nom_technicien
            or "technicien_inconnu"
    )

    # Nettoyage pour le nom du fichier
    technicien = str(technicien).replace(" ", "_")
    immatriculation = str(immatriculation).replace(" ", "_")

    # =========================================================
    # DATE
    # =========================================================

    date_pdf = (
        allumage.date.strftime("%Y-%m-%d")
        if allumage.date
        else timezone.now().strftime("%Y-%m-%d")
    )

    # =========================================================
    # TITRE / NOM DU PDF
    # =========================================================

    nom_fichier = (
        f"{_('Allumage')}_{technicien}_{immatriculation}_{date_pdf}.pdf"
    )

    response = HttpResponse(
        pdf,
        content_type="application/pdf",
    )

    response["Content-Disposition"] = (
        f'inline; filename="{nom_fichier}"'
    )

    return response
