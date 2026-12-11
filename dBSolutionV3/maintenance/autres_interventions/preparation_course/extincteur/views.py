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
from maintenance.models import Maintenance
from utilisateurs.models import UserLog
from voiture.voiture_exemplaire.models import VoitureExemplaire
from django.db.models import Q
from django.utils.translation import gettext_lazy as _, gettext_noop
from maintenance.autres_interventions.preparation_course.extincteur.models import Extincteur
from maintenance.autres_interventions.preparation_course.extincteur.forms import ExtincteurForm
from weasyprint import HTML
from utils.securite import atelier_requis, q_intervention_tenant







@method_decorator([login_required, never_cache], name='dispatch')
class ExtincteurListView(ListView):
    model = Extincteur
    template_name = "pc_extincteur/pc_extincteur_list.html"
    context_object_name = "pc_extincteur_items"
    ordering = ["-id"]

    def get_queryset(self):
        queryset = Extincteur.objects.select_related(
            "voiture_exemplaire", "maintenance", "tech_societe"
        )

        societe = getattr(self.request.user, "societe", None)
        if societe:
            queryset = queryset.filter(
                models.Q(tech_societe=societe) | models.Q(tech_societe__isnull=True)
            )

        return queryset.order_by("-id")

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
def pc_extincteur_form_view(request, exemplaire_id):
    tenant = request.user.societe
    role = request.user.role

    maintenance = None



    # 🔎 Récupération exemplaire
    exemplaire = get_object_or_404(
        VoitureExemplaire.objects.filter(
            Q(client__societe=tenant) |
            Q(client__isnull=True, societe=tenant)
        ),
        id=exemplaire_id
    )

    # 🔐 rôles autorisés
    roles_autorises = [
        "mecanicien",
        "apprenti", "apprentis",
        "magasinier",
        "chef_mecanicien", "chef_atelier",
        "direction"
    ]

    if role not in roles_autorises:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    # =========================
    # POST
    # =========================
    if request.method == "POST":

        form = ExtincteurForm(
            request.POST,
            user=request.user,
            exemplaire=exemplaire
        )

        if form.is_valid():

            try:

                # ==================================================
                # KILOMÉTRAGE
                # ==================================================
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

                km = form.cleaned_data.get("kilometrage_pc_extincteur")


                if km is None:
                    form.add_error(
                        "kilometrage_pc_extincteur",
                        _("Le kilométrage est obligatoire."),
                    )

                else:
                    km = int(km)

                    if km < ancien_kilometrage:
                        form.add_error(
                            "kilometrage_pc_extincteur",
                            _(
                                "Le kilométrage du contrôle "
                                "ne peut pas être inférieur au "
                                "kilométrage actuel du véhicule."
                            ),
                        )

                    else:
                        kilometrage_variation = (
                                km - ancien_kilometrage
                        )



                        # ==================================================
                        # TRANSACTION
                        # ==================================================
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

                            # 🔴 maintenance unique
                            maintenance = Maintenance.objects.create(
                                societe=request.user.societe,
                                voiture_exemplaire=exemplaire,
                                immatriculation=exemplaire.immatriculation,
                                date_intervention=timezone.now().date(),
                                kilometres_chassis=exemplaire.kilometres_chassis,
                                kilometres_dernier_entretien=exemplaire.kilometres_dernier_entretien,
                                type_maintenance=Maintenance.TypeMaintenance.PC_EXTINCTEUR,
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

                            # ==================================================
                            # CONTRÔLE EXTINCTEUR
                            # ==================================================
                            pc_extincteur_obj = form.save(commit=False)


                            pc_extincteur_obj.voiture_exemplaire = (
                                exemplaire
                            )

                            pc_extincteur_obj.maintenance = (
                                maintenance
                            )

                            # ---------------------------------------------
                            # Kilométrage AVANT intervention
                            # ---------------------------------------------
                            pc_extincteur_obj.kilometres_chassis = (
                                ancien_kilometrage
                            )

                            pc_extincteur_obj.kilometres_boite = (
                                ancien_kilometrage_boite
                            )

                            pc_extincteur_obj.kilometres_moteur = (
                                ancien_kilometrage_moteur
                            )

                            pc_extincteur_obj.kilometres_embrayage = (
                                ancien_kilometrage_embrayage
                            )


                            # ---------------------------------------------
                            # Kilométrage pc_extincteur
                            # ---------------------------------------------
                            pc_extincteur_obj.kilometrage_pc_extincteur = km

                            # ---------------------------------------------
                            # Variation kilométrique
                            # ---------------------------------------------
                            pc_extincteur_obj.kilometrage_variation = (
                                kilometrage_variation
                            )

                            # =============================================
                            # TECHNICIEN
                            # =============================================
                            pc_extincteur_obj.assign_technicien(
                                request.user
                            )

                            pc_extincteur_obj.tech_last_maintained_by = (
                                request.user
                            )

                            # ==================================================
                            # MAIN-D'ŒUVRE
                            # ==================================================
                            heures = (
                                    form.cleaned_data.get("temps_heures")
                                    or 0
                            )

                            minutes = (
                                    form.cleaned_data.get("temps_minutes")
                                    or 0
                            )

                            total_minutes = (
                                    heures * 60 + minutes
                            )

                            taux_horaire = (
                                    form.cleaned_data.get("taux_horaire")
                                    or 0
                            )

                            # --------------------------------------------------
                            # Mise à jour main-d'œuvre existante
                            # --------------------------------------------------
                            if pc_extincteur_obj.main_oeuvre_id:

                                main_oeuvre = (
                                    pc_extincteur_obj.main_oeuvre
                                )

                                main_oeuvre.temps_minutes = (
                                    total_minutes
                                )

                                main_oeuvre.taux_horaire = (
                                    taux_horaire
                                )

                                main_oeuvre.save(
                                    update_fields=[
                                        "temps_minutes",
                                        "taux_horaire",
                                    ]
                                )

                            # --------------------------------------------------
                            # Création main-d'œuvre
                            # --------------------------------------------------
                            else:

                                main_oeuvre = (
                                    MainDoeuvre.objects.create(
                                        utilisateur=request.user,
                                        temps_minutes=total_minutes,
                                        taux_horaire=taux_horaire,
                                    )
                                )

                                pc_extincteur_obj.main_oeuvre = (
                                    main_oeuvre
                                )

                            # ==================================================
                            # SAUVEGARDE pc_extincteur_obj
                            # IMPORTANT :
                            # EN DEHORS DU IF/ELSE MAIN-D'ŒUVRE
                            # ==================================================
                            pc_extincteur_obj.save()

                            form.save_m2m()

                            # ==================================================
                            # MISE À JOUR DU VÉHICULE
                            # ==================================================
                            exemplaire.kilometres_chassis = km

                            exemplaire.save(
                                update_fields=[
                                    "kilometres_chassis",
                                    "kilometres_boite",
                                    "kilometres_moteur"
                                ]
                            )



                        ACTION_INTERVENTION = gettext_noop(
                            "Intervention : Extincteur"
                        )

                        UserLog.objects.create(
                            utilisateur=request.user,
                            action=f"{ACTION_INTERVENTION} - {exemplaire.immatriculation}"
                        )

                        messages.success(request, _("Intervention enregistrée avec succès."))


                        return redirect(
                            f"{reverse('pc_extincteur:pc_extincteur_list', kwargs={'exemplaire_id': exemplaire.id})}?saved=1"
                        )


            except Exception as e:
                messages.error(request, _("Erreur lors de l'enregistrement : %(erreur)s") % {"erreur": str(e)})

        else:
            messages.error(request, _("Le formulaire contient des erreurs."))
            print(form.errors)
    else:
        pc_extincteur_nouveau = Extincteur(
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
        pc_extincteur_nouveau.assign_technicien(request.user)

        form = ExtincteurForm(
            instance=pc_extincteur_nouveau,
            user=request.user,
            exemplaire=exemplaire
        )

    # --- Génération des champs par section ---
    sections = [
        {
            "title": _("Kilométrage"),
            "icon": "icons/compteur.png",
            "fields": [form[f.name] for f in form if "kilo" in f.name],
        },
        {
            "title": _("Caractéristiques"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name in {"type_extincteur", "norme_extincteur", "agent_extincteur", "capacite_extincteur", "declenchement", "numero_homologation", "date_fabrication", "date_validite"}],
        },
        {
            "title": _("Bouteille / réservoir"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "bouteille_extincteur" or f.name.startswith("bouteille_extincteur_")],
        },
        {
            "title": _("Tuyaux et buses"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "tuyaux_buses" or f.name.startswith("tuyaux_buses_")],
        },
        {
            "title": _("Déclencheur intérieur"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "declencheur_interieur" or f.name.startswith("declencheur_interieur_")],
        },
        {
            "title": _("Déclencheur extérieur"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "declencheur_exterieur" or f.name.startswith("declencheur_exterieur_")],
        },
        {
            "title": _("Supports de fixation (colliers métalliques)"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "fixations_extincteur" or f.name.startswith("fixations_extincteur_")],
        },
        {
            "title": _("Extincteur manuel"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "extincteur_manuel" or f.name.startswith("extincteur_manuel_")],
        },
        {
            "title": _("Pesée / contrôle de charge"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "pesee_charge" or f.name.startswith("pesee_charge_")],
        },
        {
            "title": _("Recharge / révision"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "revision_extincteur" or f.name.startswith("revision_extincteur_")],
        },
        {
            "title": _("Etiquette"),
            "icon": "icons/tag.png",
            "fields": [form[f.name] for f in form if "tag" in f.name],
        },
        {
            "title": _("Pays"),
            "icon": "icons/pays.png",
            "fields": [form[f.name] for f in form if "pays" in f.name],
        },
        {
            "title": _("Remarques"),
            "icon": "icons/notes.png",
            "fields": [form[f.name] for f in form if "remarques" in f.name],
        },
        {
            "title": _("Serrage des roues"),
            "icon": "icons/roue.png",
            "fields": [form[f.name] for f in form if "serrage" in f.name],
        },
        {
            "title": _("Technicien"),
            "icon": "icons/mecanicien.png",
            "fields": [form[f.name] for f in form if "tech" in f.name],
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

    return render(request, 'pc_extincteur/pc_extincteur_form.html', {
        "exemplaire": exemplaire,
        "immatriculation": exemplaire.immatriculation,
        "maintenance": maintenance,
        "form": form,
        "sections": sections,
        "now": timezone.now(),
    })






# ------------
# Vue détail pc_extincteur
# -----------------------------

@never_cache
@login_required
def pc_extincteur_detail_view(request, pc_extincteur_id):
    pc_extincteur = get_object_or_404(
        Extincteur.objects.select_related("voiture_exemplaire").filter(q_intervention_tenant(request.user)),
        id=pc_extincteur_id
    )

    context = {
        "pc_extincteur": pc_extincteur,
        "exemplaire": pc_extincteur.voiture_exemplaire,
    }
    return render(request, "pc_extincteur/pc_extincteur_detail.html", context)







@login_required
@atelier_requis
def modifier_pc_extincteur_view(request, pc_extincteur_id):
    tenant = request.user.societe

    pc_extincteur = get_object_or_404(
        Extincteur.objects.select_related("voiture_exemplaire"),
        id=pc_extincteur_id
    )
    exemplaire = pc_extincteur.voiture_exemplaire
    # -------------------------
    # POST
    # -------------------------
    if request.method == "POST":
        form = ExtincteurForm(
            request.POST,
            instance=pc_extincteur,
            user=request.user,
            exemplaire=pc_extincteur.voiture_exemplaire
        )

        if form.is_valid():

            try:
                with transaction.atomic():

                    # ==================================================
                    # NOUVEAU KILOMÉTRAGE SAISI
                    # ==================================================
                    km = form.cleaned_data.get(
                        "kilometrage_pc_extincteur"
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
                    pc_extincteur_obj = form.save(
                        commit=False
                    )

                    pc_extincteur_obj.voiture_exemplaire = (
                        exemplaire
                    )

                    # ==================================================
                    # ROLLBACK LOCAL
                    # ==================================================
                    pc_extincteur_obj.kilometres_chassis = (
                        rollback_chassis
                    )

                    pc_extincteur_obj.kilometres_moteur = (
                        rollback_moteur
                    )

                    pc_extincteur_obj.kilometres_boite = (
                        rollback_boite
                    )

                    pc_extincteur_obj.kilometres_embrayage = (
                        rollback_embrayage
                    )

                    # ==================================================
                    # NOUVEAU KILOMÉTRAGE
                    # ==================================================
                    pc_extincteur_obj.kilometrage_pc_extincteur = km

                    # ==================================================
                    # VARIATION
                    # ==================================================
                    if km is not None:
                        pc_extincteur_obj.kilometrage_variation = (
                                km - rollback_chassis
                        )
                    else:
                        pc_extincteur_obj.kilometrage_variation = 0

                    # ==================================================
                    # TECHNICIEN
                    # ==================================================
                    pc_extincteur_obj.assign_technicien(
                        request.user
                    )

                    pc_extincteur_obj.tech_last_maintained_by = (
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
                    pc_extincteur_obj.save()

                    form.save_m2m()



                    ACTION_MODIFICATION_INTERVENTION = gettext_noop(
                        "Modification intervention : Extincteur"
                    )

                    UserLog.objects.create(
                        utilisateur=request.user,
                        action=f"{ACTION_MODIFICATION_INTERVENTION} - {exemplaire.immatriculation}"
                    )

                    messages.success(
                        request,
                        _("Intervention modifiée avec succès !")
                    )

                    return redirect(
                        f"{reverse('pc_extincteur:pc_extincteur_detail', kwargs={'pc_extincteur_id': pc_extincteur.id})}?saved=1"
                    )

            except ValidationError as e:
                form.add_error(None, e)
                messages.error(request, _("Kilométrage invalide"))

        else:
            messages.error(request, _("Le formulaire contient des erreurs."))
            print(form.errors)

    # -------------------------
    # GET
    # -------------------------
    else:
        form = ExtincteurForm(
            instance=pc_extincteur,
            user=request.user,
            exemplaire=pc_extincteur.voiture_exemplaire
        )

    # -------------------------
    # Sections pour le template
    # -------------------------
    sections = [
        {
            "title": _("Kilométrage"),
            "icon": "icons/compteur.png",
            "fields": [form[f.name] for f in form if "kilo" in f.name],
        },
        {
            "title": _("Caractéristiques"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name in {"type_extincteur", "norme_extincteur", "agent_extincteur", "capacite_extincteur", "declenchement", "numero_homologation", "date_fabrication", "date_validite"}],
        },
        {
            "title": _("Bouteille / réservoir"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "bouteille_extincteur" or f.name.startswith("bouteille_extincteur_")],
        },
        {
            "title": _("Tuyaux et buses"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "tuyaux_buses" or f.name.startswith("tuyaux_buses_")],
        },
        {
            "title": _("Déclencheur intérieur"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "declencheur_interieur" or f.name.startswith("declencheur_interieur_")],
        },
        {
            "title": _("Déclencheur extérieur"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "declencheur_exterieur" or f.name.startswith("declencheur_exterieur_")],
        },
        {
            "title": _("Supports de fixation (colliers métalliques)"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "fixations_extincteur" or f.name.startswith("fixations_extincteur_")],
        },
        {
            "title": _("Extincteur manuel"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "extincteur_manuel" or f.name.startswith("extincteur_manuel_")],
        },
        {
            "title": _("Pesée / contrôle de charge"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "pesee_charge" or f.name.startswith("pesee_charge_")],
        },
        {
            "title": _("Recharge / révision"),
            "icon": "icons/pc_extincteur.png",
            "fields": [form[f.name] for f in form if f.name == "revision_extincteur" or f.name.startswith("revision_extincteur_")],
        },
        {
            "title": _("Etiquette"),
            "icon": "icons/tag.png",
            "fields": [form[f.name] for f in form if "tag" in f.name],
        },
        {
            "title": _("Pays"),
            "icon": "icons/pays.png",
            "fields": [form[f.name] for f in form if "pays" in f.name],
        },

        {
            "title": _("Remarques"),
            "icon": "icons/notes.png",
            "fields": [form[f.name] for f in form if "remarques" in f.name],
        },
        {
            "title": _("Serrage des roues"),
            "icon": "icons/roue.png",
            "fields": [form[f.name] for f in form if "serrage" in f.name],
        },
        {
            "title": _("Technicien"),
            "icon": "icons/mecanicien.png",
            "fields": [form[f.name] for f in form if "tech" in f.name],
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
        "pc_extincteur/modifier_pc_extincteur.html",
        {
            "form": form,
            "pc_extincteur": pc_extincteur,
            "sections": sections,
            "exemplaire": exemplaire,
        }
    )




@never_cache
@login_required
def delete_pc_extincteur_view(request, pc_extincteur_id):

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
    pc_extincteur = get_object_or_404(
        Extincteur.objects.select_related(
            "voiture_exemplaire",
            "maintenance",
        ),
        id=pc_extincteur_id,
    )

    exemplaire = pc_extincteur.voiture_exemplaire
    maintenance = pc_extincteur.maintenance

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
                        "kilometres_embrayage"
                    ]
                )



                # ==================================================
                # SUPPRESSION CHECKUP
                # ==================================================
                pc_extincteur.delete()

                # ==================================================
                # SUPPRESSION MAINTENANCE ASSOCIÉE
                # ==================================================
                if maintenance:
                    maintenance.delete()

                # ==================================================
                # USER LOG
                # ==================================================
                ACTION_SUPPRESSION_ATERNATEUR = gettext_noop(
                    "Suppression de l'intervention : Extincteur"
                )

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=(
                        f"{ACTION_SUPPRESSION_ATERNATEUR} - "
                        f"{immatriculation}"
                    )
                )

            messages.success(
                request,
                _("Intervention supprimée avec succès.")
            )

            return redirect(
                f"{reverse('pc_extincteur:pc_extincteur_list', kwargs={'exemplaire_id': exemplaire.id})}?deleted=1"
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
        "pc_extincteur/delete_pc_extincteur.html",
        {
            "pc_extincteur": pc_extincteur,
            "exemplaire": exemplaire,
        }
    )








@login_required
def pc_extincteur_detail_pdf_view(request, pk):
    pc_extincteur = get_object_or_404(Extincteur, pk=pk)

    rapport = pc_extincteur.generer_rapport_remplacement()

    html_string = render_to_string(
        "pc_extincteur/pc_extincteur_detail_pdf.html",
        {
            "pc_extincteur": pc_extincteur,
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
        pc_extincteur.voiture_exemplaire.immatriculation
        if pc_extincteur.voiture_exemplaire
        else "sans_immatriculation"
    )

    # =========================================================
    # TECHNICIEN
    # =========================================================

    technicien = (
            pc_extincteur.tech_nom_technicien
            or "technicien_inconnu"
    )

    # Nettoyage pour le nom du fichier
    technicien = str(technicien).replace(" ", "_")
    immatriculation = str(immatriculation).replace(" ", "_")

    # =========================================================
    # DATE
    # =========================================================

    date_pdf = (
        pc_extincteur.date.strftime("%Y-%m-%d")
        if pc_extincteur.date
        else timezone.now().strftime("%Y-%m-%d")
    )

    # =========================================================
    # TITRE / NOM DU PDF
    # =========================================================

    titre_pdf = str(_("Extincteur")).replace(" ", "_").replace("'", "")
    nom_fichier = (
        f"{titre_pdf}_{technicien}_{immatriculation}_{date_pdf}.pdf"
    )

    response = HttpResponse(
        pdf,
        content_type="application/pdf",
    )

    response["Content-Disposition"] = (
        f'inline; filename="{nom_fichier}"'
    )

    return response
