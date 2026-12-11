from django.core.exceptions import ValidationError

from django.shortcuts import redirect, render
from django.contrib import messages
from django.db import transaction, models
from django.urls import reverse
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.generic import ListView
from django.db.models import Q
from maintenance.models import Maintenance
from utilisateurs.models import UserLog
from voiture.voiture_exemplaire.models import VoitureExemplaire
from maintenance.esthetique.nettoyage_exterieur.models import NettoyageExterieur
from maintenance.esthetique.nettoyage_exterieur.forms import NettoyageExterieurForm
from django.utils.translation import gettext_lazy as _, gettext_noop
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.template.loader import render_to_string
from django.http import HttpResponse
from django.utils import timezone
from weasyprint import HTML
from utils.securite import atelier_requis, q_intervention_tenant




# -----------------------------
# Classe ListView pour NettoyageExterieur
# -----------------------------
@method_decorator([login_required, never_cache], name='dispatch')
class NettoyageExterieurListView(ListView):
    model = NettoyageExterieur
    template_name = "nettoyage_exterieur/nettoyage_ext_list.html"
    context_object_name = "nettoyages_exterieurs"
    ordering = ["-id"]

    def get_queryset(self):
        queryset = NettoyageExterieur.objects.select_related(
            "voiture_exemplaire", "maintenance", "tech_societe"
        )

        # Filtrer par société : inclure les objets NULL ou ceux de la société de l'utilisateur
        societe = getattr(self.request.user, "societe", None)
        if societe:
            queryset = queryset.filter(
                models.Q(tech_societe=societe) | models.Q(tech_societe__isnull=True)
            )

        return queryset.order_by(*self.ordering)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        exemplaire_id = self.kwargs.get("exemplaire_id")
        context["exemplaire"] = get_object_or_404(
            VoitureExemplaire,
            id=exemplaire_id
        )

        context["is_checkup_allowed"] = self.request.user.role in [
            "direction",
            "mecanicien",
            "chef_mecanicien", "chef_atelier",
            "magasinier",
        ]

        return context







@login_required
def nettoyage_exterieur_view(request, exemplaire_id):

    tenant = request.user.societe
    role = request.user.role
    maintenance = None

    exemplaire = get_object_or_404(
        VoitureExemplaire.objects.filter(
            Q(client__societe=tenant) |
            Q(client__isnull=True, societe=tenant)
        ),
        id=exemplaire_id
    )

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

        nettoyage_ext = NettoyageExterieur(
            voiture_exemplaire=exemplaire,
            kilometres_chassis=exemplaire.kilometres_chassis
        )

        nettoyage_ext.assign_technicien(request.user)

        # ✅ IL MANQUAIT request.POST
        form = NettoyageExterieurForm(
            request.POST,
            instance=nettoyage_ext,
            user=request.user,
            exemplaire=exemplaire
        )

        if form.is_valid():

            try:
                with transaction.atomic():

                    nettoyage_ext = form.save(commit=False)

                    nettoyage_ext.assign_technicien(request.user)
                    nettoyage_ext.voiture_exemplaire = exemplaire
                    nettoyage_ext.immatriculation = exemplaire.immatriculation
                    nettoyage_ext.societe = tenant
                    nettoyage_ext.kilometres_chassis = exemplaire.kilometres_chassis

                    km = form.cleaned_data.get("kilometrage_net_ext")

                    # ✅ On conserve le kilométrage précédent
                    # Kilométrage AVANT intervention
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

                    # ✅ Variation calculée dynamiquement
                    kilometrage_variation = 0

                    if km is not None:

                        # Validation
                        if km < ancien_kilometrage:
                            raise ValueError(
                                _("Le kilométrage du nettoyage extérieur ne peut pas être inférieur "
                                  "au kilométrage actuel du véhicule.")
                            )

                            # Calcul AVANT mise à jour du véhicule
                        kilometrage_variation = km - ancien_kilometrage

                        exemplaire.kilometres_rollback = ancien_kilometrage
                        # =========================
                        # ROLLBACK AVANT INTERVENTION
                        # =========================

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

                        # =========================
                        # DATE INTERVENTION
                        # =========================

                        exemplaire.date_derniere_intervention = (
                            timezone.localtime(
                                timezone.now()
                            ).date()
                        )

                        # =========================
                        # NOUVEAU KILOMÉTRAGE
                        # =========================

                        exemplaire.kilometres_chassis = km

                        # Recalcule :
                        # - kilometres_moteur
                        # - kilometres_boite
                        # - variation_kilometres
                        exemplaire.update_kilometres()

                        # =========================
                        # UNE SEULE SAUVEGARDE
                        # =========================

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
                        type_maintenance=Maintenance.TypeMaintenance.NETTOYAGE_EXTERIEUR,
                        tag=Maintenance.Tag.JAUNE,

                        # 👨‍🔧 utilisateur ayant réalisé la maintenance
                        tech_technicien=request.user,
                        tech_societe=request.user.societe,
                        tech_nom_technicien=f"{request.user.prenom} {request.user.nom}",
                        tech_role_technicien=request.user.role,
                    )

                    # 🔧 Affectation spécifique selon le rôle
                    if role == "mecanicien":
                        maintenance.mecanicien = request.user

                    elif role in ("chef_mecanicien", "chef_atelier"):
                        maintenance.chef_mecanicien = request.user

                    elif role == "apprenti":
                        maintenance.apprentis = request.user

                    maintenance.save()


                    nettoyage_ext = form.save(commit=False)

                    nettoyage_ext.voiture_exemplaire = exemplaire
                    nettoyage_ext.maintenance = maintenance

                    # ✅ kilométrage saisi lors du nettoyage_ext
                    nettoyage_ext.kilometrage_net_ext = km

                    # ✅ ancien kilométrage avant le nettoyage_ext
                    nettoyage_ext.kilometres_chassis = ancien_kilometrage

                    # # kilométrage AVANT le nettoyage_ext
                    nettoyage_ext.kilometres_chassis = (
                        ancien_kilometrage
                    )
                    nettoyage_ext.kilometres_boite = (
                        ancien_kilometrage_boite
                    )
                    nettoyage_ext.kilometres_moteur = (
                        ancien_kilometrage_moteur
                    )
                    nettoyage_ext.kilometres_embrayage = (
                        ancien_kilometrage_embrayage
                    )

                    # différence entre ancien et nouveau kilométrage
                    nettoyage_ext.kilometrage_variation = (
                        kilometrage_variation
                    )

                    # 👨‍🔧 technicien
                    nettoyage_ext.assign_technicien(request.user)

                    # 👨‍🔧 dernier technicien maintenance
                    nettoyage_ext.tech_last_maintained_by = request.user

                    nettoyage_ext.save()



                ACTION_NETTOYAGE_EXTERIEUR = gettext_noop(
                    "Nettoyage extérieur"
                )

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=f"{ACTION_NETTOYAGE_EXTERIEUR} - {exemplaire.immatriculation}"
                )

                messages.success(
                    request,
                    _("Nettoyage extérieur enregistré avec succès.")
                )

                return redirect(
                    f"{reverse('nettoyage_exterieur:nettoyage_ext_list', kwargs={'exemplaire_id': exemplaire.id})}?saved=1"
                )


            except Exception as e:
                messages.error(
                    request,
                    _("Erreur lors de l'enregistrement : %(erreur)s") % {"erreur": str(e)}
                )

        else:
            messages.error(request, form.errors.as_text())

    # =========================
    # GET
    # =========================
    else:

        nettoyage_ext = NettoyageExterieur(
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

        nettoyage_ext.assign_technicien(request.user)

        form = NettoyageExterieurForm(
            instance=nettoyage_ext,
            user=request.user,
            exemplaire=exemplaire
        )

    return render(
        request,
        "nettoyage_exterieur/simple.html",
        {
            "exemplaire": exemplaire,
            "immatriculation": exemplaire.immatriculation,
            "maintenance": maintenance,
            "form": form,
            "now": timezone.now(),
        }
    )


#------------
# Vue détail NettoyageExterieur
# -----------------------------


@never_cache
@login_required
def nettoyage_ext_detail(request, nettoyage_id):
   
    nettoyage_ext = get_object_or_404(
        NettoyageExterieur.objects.select_related("voiture_exemplaire").filter(q_intervention_tenant(request.user)),
        id=nettoyage_id
    )

    context = {
        "nettoyage_ext": nettoyage_ext,  # nom uniforme pour le template
        "exemplaire": nettoyage_ext.voiture_exemplaire,
    }
    return render(request, "nettoyage_exterieur/nettoyage_ext_detail.html", context)






@login_required
@atelier_requis
def modifier_nettoyage_ext_view(request, nettoyage_ext_id):
    tenant = request.user.societe


    # Récupération du nettoyage avec son exemplaire
    nettoyage_exterieur = get_object_or_404(
        NettoyageExterieur.objects.select_related("voiture_exemplaire"),
        id=nettoyage_ext_id,
        tech_technicien__societe=tenant
    )

    exemplaire = nettoyage_exterieur.voiture_exemplaire

    if request.method == "POST":
        form = NettoyageExterieurForm(request.POST, instance=nettoyage_exterieur, user=request.user)
        if form.is_valid():

            try:
                with transaction.atomic():

                    # ==================================================
                    # NOUVEAU KILOMÉTRAGE SAISI
                    # ==================================================
                    km = form.cleaned_data.get("kilometrage_net_ext")

                    # Si le champ n'est pas présent dans le formulaire
                    # ou n'a pas été envoyé, on conserve la valeur existante
                    if km is None:
                        km = nettoyage_exterieur.kilometrage_net_ext

                    # Sécurité supplémentaire pour les anciennes données
                    if km is None:
                        km = exemplaire.kilometres_chassis or 0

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
                    # ESSUYAGE
                    # ==================================================
                    nettoyage_ext = form.save(
                        commit=False
                    )

                    nettoyage_ext.voiture_exemplaire = (
                        exemplaire
                    )

                    # ==================================================
                    # ROLLBACK LOCAL
                    # ==================================================
                    nettoyage_ext.kilometres_chassis = (
                        rollback_chassis
                    )

                    nettoyage_ext.kilometres_moteur = (
                        rollback_moteur
                    )

                    nettoyage_ext.kilometres_boite = (
                        rollback_boite
                    )

                    nettoyage_ext.kilometres_embrayage = (
                        rollback_embrayage
                    )

                    # ==================================================
                    # NOUVEAU KILOMÉTRAGE
                    # ==================================================
                    nettoyage_ext.kilometrage_net_ext = km

                    # ==================================================
                    # VARIATION
                    # ==================================================
                    if km is not None:
                        nettoyage_ext.kilometrage_variation = (
                                km - rollback_chassis
                        )
                    else:
                        nettoyage_ext.kilometrage_variation = 0

                    # ==================================================
                    # TECHNICIEN
                    # ==================================================
                    nettoyage_ext.assign_technicien(
                        request.user
                    )

                    nettoyage_ext.tech_last_maintained_by = (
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

                        # Le save() du modèle VoitureExemplaire
                        # doit gérer update_kilometres()
                        exemplaire.save()

                    # ==================================================
                    # SAUVEGARDE Freins
                    # ==================================================
                    nettoyage_ext.save()

                    form.save_m2m()


                ACTION_MODIFICATION_NETTOYAGE_EXTERIEUR = gettext_noop(
                    "Modification du nettoyage extérieur"
                )

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=f"{ACTION_MODIFICATION_NETTOYAGE_EXTERIEUR} - {exemplaire.immatriculation}"
                )

                messages.success(request, _("Nettoyage extérieur modifié avec succès !"))

                return redirect(
                    f"{reverse('nettoyage_exterieur:nettoyage_ext_detail', kwargs={'nettoyage_id': nettoyage_exterieur.id})}?saved=1"
                )

            except ValidationError as e:
                form.add_error(None, e)
                messages.error(request, _("Kilométrage invalide"))
        else:
            messages.error(request, _("Le formulaire contient des erreurs."))

    else:
        form = NettoyageExterieurForm(instance=nettoyage_exterieur, user=request.user)

    return render(
        request,
        "nettoyage_exterieur/modifier_nettoyage_ext.html",
        {
            "form": form,
            "nettoyage_exterieur": nettoyage_exterieur,
            "exemplaire": nettoyage_exterieur.voiture_exemplaire,
        }
    )


@never_cache
@login_required
def delete_nettoyage_exterieur_view(request, nettoyage_id):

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
    nettoyage_exterieur = get_object_or_404(
        NettoyageExterieur.objects.select_related(
            "voiture_exemplaire",
            "maintenance",
        ),
        id=nettoyage_id,
    )

    exemplaire = nettoyage_exterieur.voiture_exemplaire
    maintenance = nettoyage_exterieur.maintenance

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
                        "kilometres_embrayage",
                        "kilometres_moteur"
                    ]
                )

                # ==================================================
                # SUPPRESSION CHECKUP
                # ==================================================
                nettoyage_exterieur.delete()

                # ==================================================
                # SUPPRESSION MAINTENANCE ASSOCIÉE
                # ==================================================
                if maintenance:
                    maintenance.delete()

                # ==================================================
                # USER LOG
                # ==================================================
                ACTION_SUPPRESSION_NETTOYAGE_EXT = gettext_noop(
                    "Suppression du nettoyage extérieur"
                )

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=(
                        f"{ACTION_SUPPRESSION_NETTOYAGE_EXT} - "
                        f"{immatriculation}"
                    )
                )

            messages.success(
                request,
                _("Nettoyage extérieur supprimé avec succès.")
            )

            return redirect(
                f"{reverse('nettoyage_exterieur:nettoyage_ext_list', kwargs={'exemplaire_id': exemplaire.id})}?deleted=1"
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
        "nettoyage_exterieur/delete_nettoyage_ext.html",
        {
            "nettoyage_exterieur": nettoyage_exterieur,
            "exemplaire": exemplaire,
        }
    )







@login_required
def nettoyage_exterieur_pdf_view(request, nettoyage_id):
    tenant = request.user.societe


    nettoyage = get_object_or_404(
        NettoyageExterieur.objects.select_related(
            "maintenance",
            "voiture_exemplaire",
            "main_oeuvre",
            "tech_technicien",
            "tech_societe",
        ),
        id=nettoyage_id
    )

    rapport_remplacement = (
        nettoyage.generer_rapport_remplacement()
    )

    html_string = render_to_string(
        "nettoyage_exterieur/nettoyage_exterieur_detail_pdf.html",
        {
            "nettoyage": nettoyage,
            "rapport_remplacement": rapport_remplacement,
            "pieces_utilisees": rapport_remplacement["pieces"],
            "total_pieces": rapport_remplacement["total_general"],
            "date_export": timezone.now(),
            "societe": tenant,
        },
        request=request
    )

    pdf = HTML(
        string=html_string,
        base_url=request.build_absolute_uri("/")
    ).write_pdf()

    # =========================================================
    # IMMATRICULATION
    # =========================================================

    immatriculation = (
        nettoyage.voiture_exemplaire.immatriculation
        if nettoyage.voiture_exemplaire
        else "sans_immatriculation"
    )

    # =========================================================
    # TECHNICIEN
    # =========================================================

    technicien = (
            nettoyage.tech_nom_technicien
            or "technicien_inconnu"
    )

    # Nettoyage pour le nom du fichier
    technicien = str(technicien).replace(" ", "_")
    immatriculation = str(immatriculation).replace(" ", "_")

    # =========================================================
    # DATE
    # =========================================================

    date_pdf = (
        nettoyage.date.strftime("%Y-%m-%d")
        if nettoyage.date
        else timezone.now().strftime("%Y-%m-%d")
    )

    # =========================================================
    # TITRE / NOM DU PDF
    # =========================================================

    nom_fichier = (
        f"{_('Nettoyage extérieur')}_{technicien}_{immatriculation}_{date_pdf}.pdf"
    )

    response = HttpResponse(
        pdf,
        content_type="application/pdf",
    )

    response["Content-Disposition"] = (
        f'inline; filename="{nom_fichier}"'
    )

    return response
