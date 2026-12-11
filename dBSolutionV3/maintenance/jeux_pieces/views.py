from decimal import Decimal

from django.core.exceptions import ValidationError

from django.shortcuts import redirect, render
from django.contrib import messages
from django.db import transaction, models
from django.urls import reverse
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.views.generic import ListView
from maintenance.models import Maintenance
from maintenance.jeux_pieces.models import ControleJeuxPieces
from maintenance.jeux_pieces.forms import ControleJeuxPiecesForm
from utilisateurs.models import UserLog
from voiture.voiture_exemplaire.models import VoitureExemplaire
from django.db.models import Q
from django.utils.translation import gettext_lazy as _, gettext_noop
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.template.loader import render_to_string
from django.http import HttpResponse
from django.utils import timezone
from weasyprint import HTML
from utils.securite import q_intervention_tenant



# -----------------------------
# Classe ListView pour checkup
# -----------------------------
@method_decorator([login_required, never_cache], name='dispatch')
class JeuListView(ListView):
    model = ControleJeuxPieces
    template_name = "jeux_pieces/jeux_pieces_list.html"
    context_object_name = "jeux_pieces"
    ordering = ["-id"]

    def get_queryset(self):
        queryset = ControleJeuxPieces.objects.select_related(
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







@never_cache
@login_required
def controle_jeux_pieces_view(request, exemplaire_id):

    tenant = request.user.societe
    role = request.user.role

    maintenance = None  # 👈 important pour éviter UnboundLocalError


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

        form = ControleJeuxPiecesForm(
            request.POST,
            user=request.user,
            exemplaire=exemplaire
        )

        if form.is_valid():

            try:
                with transaction.atomic():

                    controle = form.save(commit=False)

                    controle.assign_technicien(request.user)
                    controle.voiture_exemplaire = exemplaire
                    controle.immatriculation = exemplaire.immatriculation
                    controle.societe = tenant
                    controle.kilometres_chassis = exemplaire.kilometres_chassis

                    km = form.cleaned_data.get("kilometrage_jeu")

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
                                _("Le kilométrage du Checkup-Freins ne peut pas être inférieur "
                                  "au kilométrage actuel du véhicule.")
                            )

                        # Calcul AVANT mise à jour du véhicule
                        kilometrage_variation = km - ancien_kilometrage

                        # =========================
                        # VÉHICULE
                        # =========================
                        if km is not None:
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
                                    "variation_kilometres"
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
                        type_maintenance=Maintenance.TypeMaintenance.JEUX_PIECES,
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


                    controle = form.save(commit=False)

                    controle.voiture_exemplaire = exemplaire
                    controle.maintenance = maintenance

                    # ✅ kilométrage saisi lors du controle
                    controle.kilometrage_jeu = km

                    # # kilométrage AVANT le controle
                    controle.kilometres_chassis = (
                        ancien_kilometrage
                    )
                    controle.kilometres_boite = (
                        ancien_kilometrage_boite
                    )
                    controle.kilometres_moteur = (
                        ancien_kilometrage_moteur
                    )
                    controle.kilometres_embrayage = (
                        ancien_kilometrage_embrayage
                    )

                    # différence entre ancien et nouveau kilométrage
                    controle.kilometrage_variation = (
                        kilometrage_variation
                    )

                    # 👨‍🔧 technicien
                    controle.assign_technicien(
                        request.user
                    )

                    # 👨‍🔧 dernier technicien maintenance
                    controle.tech_last_maintained_by = (
                        request.user
                    )

                    controle.maintenance = maintenance

                    controle.save()

                    ACTION_CONTROLE_JEUX = gettext_noop(
                        "Contrôle des jeux"
                    )

                    UserLog.objects.create(
                        utilisateur=request.user,
                        action=f"{ACTION_CONTROLE_JEUX} - {exemplaire.immatriculation}"
                    )


                messages.success(request, _("Contrôle des jeux enregistré avec succès."))

                return redirect(
                    f"{reverse('jeux_pieces:jeux_pieces_list', kwargs={'exemplaire_id': exemplaire.id})}?saved=1"
                )


            except Exception as e:
                messages.error(request, _("Erreur lors de l'enregistrement : %(erreur)s") % {"erreur": str(e)})
        else:
            messages.error(request, _("Le formulaire contient des erreurs."))

    else:
        controle = ControleJeuxPieces(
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

        controle.assign_technicien(request.user)

        form = ControleJeuxPiecesForm(
            instance=controle,
            user=request.user,
            exemplaire=exemplaire
        )

    return render(request, "jeux_pieces/controle_jeux.html", {
        "exemplaire": exemplaire,
        "immatriculation": exemplaire.immatriculation,
        "maintenance": maintenance,
        "form": form,
        "now": timezone.now(),
    })




# ------------
# Vue détail checkup
# -----------------------------

@never_cache
@login_required
def jeux_pieces_detail_view(request, jeu_id):
    jeu = get_object_or_404(
        ControleJeuxPieces.objects.select_related("voiture_exemplaire").filter(q_intervention_tenant(request.user)),
        id=jeu_id
    )

    context = {
        "jeu": jeu,
        "exemplaire": jeu.voiture_exemplaire,
    }
    return render(request, "jeux_pieces/jeux_pieces_detail.html", context)






@login_required
def modifier_jeux_pieces_view(request, jeu_id):
    tenant = request.user.societe

    # Récupération du checkup avec son exemplaire
    jeu = get_object_or_404(
        ControleJeuxPieces.objects.select_related("voiture_exemplaire"),
        id=jeu_id
    )
    exemplaire = jeu.voiture_exemplaire
    # -------------------------
    # POST
    # -------------------------
    if request.method == "POST":
        form = ControleJeuxPiecesForm(
            request.POST,
            instance=jeu,
            user=request.user,
            exemplaire=jeu.voiture_exemplaire
        )
        if form.is_valid():

            try:
                with transaction.atomic():

                    # ==================================================
                    # NOUVEAU KILOMÉTRAGE SAISI
                    # ==================================================
                    km = form.cleaned_data.get(
                        "kilometrage_controle_brake"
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
                    # ESSUYAGE
                    # ==================================================
                    controle = form.save(
                        commit=False
                    )

                    controle.voiture_exemplaire = (
                        exemplaire
                    )

                    # ==================================================
                    # ROLLBACK LOCAL
                    # ==================================================
                    controle.kilometres_chassis = (
                        rollback_chassis
                    )

                    controle.kilometres_moteur = (
                        rollback_moteur
                    )

                    controle.kilometres_boite = (
                        rollback_boite
                    )

                    controle.kilometres_embrayage = (
                        rollback_embrayage
                    )

                    # ==================================================
                    # NOUVEAU KILOMÉTRAGE
                    # ==================================================
                    controle.kilometrage_controle_brake = km

                    # ==================================================
                    # VARIATION
                    # ==================================================
                    if km is not None:
                        controle.kilometrage_variation = (
                                km - rollback_chassis
                        )
                    else:
                        controle.kilometrage_variation = 0

                    # ==================================================
                    # TECHNICIEN
                    # ==================================================
                    controle.assign_technicien(
                        request.user
                    )

                    controle.tech_last_maintained_by = (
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
                    controle.save()

                    form.save_m2m()



                ACTION_MODIFICATION_CONTROLE_JEUX = gettext_noop(
                    "Modification du contrôle des jeux"
                )

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=f"{ACTION_MODIFICATION_CONTROLE_JEUX} - {exemplaire.immatriculation}"
                )
                messages.success(request, _("Contrôle des jeux modifié avec succès !"))

                return redirect(
                    f"{reverse('jeux_pieces:jeux_pieces_detail', kwargs={'jeu_id': jeu.id})}?saved=1"
                )

            except ValidationError as e:
                form.add_error(None, e)
                messages.error(request, _("Kilométrage invalide"))
        else:
            messages.error(request, _("Le formulaire contient des erreurs."))

    # -------------------------
    # GET
    # -------------------------
    else:
        form = ControleJeuxPiecesForm(
            instance=jeu,
            user=request.user,
            exemplaire=jeu.voiture_exemplaire
        )

    return render(
        request,
        "jeux_pieces/modifier_jeux_pieces.html",
        {
            "form": form,
            "jeu": jeu,
            "exemplaire": exemplaire,
        }
    )



@never_cache
@login_required
def delete_jeu_view(request, jeu_id):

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
    jeu = get_object_or_404(
        ControleJeuxPieces.objects.select_related(
            "voiture_exemplaire",
            "maintenance",
        ),
        id=jeu_id,
    )

    exemplaire = jeu.voiture_exemplaire
    maintenance = jeu.maintenance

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
                jeu.delete()

                # ==================================================
                # SUPPRESSION MAINTENANCE ASSOCIÉE
                # ==================================================
                if maintenance:
                    maintenance.delete()

                # ==================================================
                # USER LOG
                # ==================================================
                ACTION_SUPPRESSION_JEUX = gettext_noop(
                    "Suppression du contrôle des jeux"
                )

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=(
                        f"{ACTION_SUPPRESSION_JEUX} - "
                        f"{immatriculation}"
                    )
                )

            messages.success(
                request,
                _("Contrôle des jeux supprimé avec succès.")
            )

            return redirect(
                "jeux_pieces:jeux_pieces_list",
                exemplaire_id=exemplaire.id
            )

        except Exception as e:

            messages.error(
                request,
                _("Erreur lors de la suppression : %(erreur)s")
                % {
                    "erreur": str(e)
                }
            )

            return redirect(
                "jeux_pieces:jeux_pieces_detail",
                 jeu_id=jeu.id,
            )

    # ==================================================
    # GET → CONFIRMATION
    # ==================================================
    return render(
        request,
        "jeux_pieces/delete_jeux.html",
        {
            "jeu": jeu,
            "exemplaire": exemplaire,
        }
    )








@login_required
def controle_jeux_pdf_view(request, controle_id):
    tenant = request.user.societe

    controle = get_object_or_404(
        ControleJeuxPieces.objects.select_related(
            "voiture_exemplaire",
            "maintenance",
            "main_oeuvre",
            "tech_technicien",
            "tech_societe",
        ),
        id=controle_id
    )

    # Génération du rapport des pièces
    rapport = controle.generer_rapport_remplacement()

    html_string = render_to_string(
        "jeux_pieces/controle_jeux_pdf.html",
        {
            "controle": controle,
            "objet": controle,
            "rapport": rapport,
            "pieces_utilisees": rapport.get("lignes", []),
            "total_pieces": rapport.get(
                "total_general",
                Decimal("0.00"),
            ),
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
        controle.voiture_exemplaire.immatriculation
        if controle.voiture_exemplaire
        else "sans_immatriculation"
    )

    # =========================================================
    # TECHNICIEN
    # =========================================================

    technicien = (
            controle.tech_nom_technicien
            or "technicien_inconnu"
    )

    # Nettoyage pour le nom du fichier
    technicien = str(technicien).replace(" ", "_")
    immatriculation = str(immatriculation).replace(" ", "_")

    # =========================================================
    # DATE
    # =========================================================

    date_pdf = (
        controle.date.strftime("%Y-%m-%d")
        if controle.date
        else timezone.now().strftime("%Y-%m-%d")
    )

    # =========================================================
    # TITRE / NOM DU PDF
    # =========================================================

    nom_fichier = (
        f"{_('Jeux')}_{technicien}_{immatriculation}_{date_pdf}.pdf"
    )

    response = HttpResponse(
        pdf,
        content_type="application/pdf",
    )

    response["Content-Disposition"] = (
        f'inline; filename="{nom_fichier}"'
    )

    return response
