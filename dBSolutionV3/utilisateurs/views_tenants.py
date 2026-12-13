"""
Administration des tenants (sociétés) depuis le tableau de bord admin :
liste, création (schéma + domaine + premier utilisateur), détail,
modification et création des utilisateurs d'un tenant.
Réservé aux superadministrateurs (is_staff + is_superuser).
"""
from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db import transaction
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache
from django_tenants.utils import get_public_schema_name, schema_context

from adresse.models import Adresse
from societe.models import Domain, Societe
from .forms_tenants import TenantCreationForm, TenantModificationForm
from .forms import UtilisateurCreationForm
from .models import UserLog, Utilisateur


# Administrateur d'un tenant = rôle Direction + is_staff + is_superuser (comme « Admin Campus »)
ROLE_ADMIN_TENANT = "direction"


def is_admin(user):
    return user.is_staff and user.is_superuser


def _log(request, action):
    try:
        UserLog.objects.create(utilisateur=request.user, action=action)
    except Exception:
        pass


def _tenants():
    return (
        Societe.objects.exclude(schema_name=get_public_schema_name())
        .select_related("adresse")
        .annotate(
            nb_utilisateurs=Count("utilisateurs", distinct=True),
            nb_actifs=Count("utilisateurs", filter=Q(utilisateurs__is_active=True), distinct=True),
        )
        .order_by("nom")
    )


# ==================================================================
# LISTE
# ==================================================================
@never_cache
@login_required
@user_passes_test(is_admin)
def tenants_liste(request):
    return render(request, "utilisateurs/tenants/tenants_liste.html", {
        "tenants": _tenants(),
    })


# ==================================================================
# CRÉATION D'UN TENANT
# ==================================================================
@never_cache
@login_required
@user_passes_test(is_admin)
def tenant_creer(request):
    form = TenantCreationForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        d = form.cleaned_data
        try:
            # Les sociétés, domaines et utilisateurs vivent dans le schéma public.
            # La création du schéma lance les migrations du nouveau tenant (peut prendre du temps).
            with schema_context(get_public_schema_name()):
                adresse = Adresse.objects.create(
                    rue=d["rue"], numero=d["numero"], boite=d["boite"] or None,
                    code_postal=d["code_postal"], ville=d["ville"],
                    pays=d["pays_nom"], code_pays=d["code_pays"],
                )

                societe = Societe(
                    pays=d["code_pays"],
                    etat=d.get("etat") or "",
                    statut=d.get("statut") or Societe.Statut.SOCIETE,
                    nom=d["nom"],
                    schema_name=d["schema_name"],
                    slug=d["slug"],
                    directeur=d["directeur"],
                    numero_tva=d["numero_tva"],
                    numero_tel=d["numero_tel"] or None,
                    iban=d["iban"] or "",
                    site=d["site"] or None,
                    max_utilisateurs=d["max_utilisateurs"],
                    paid_until=d["paid_until"],
                    on_trial=d["on_trial"],
                    adresse=adresse,
                    modules=form.modules_choisis(),
                )
                societe.save()   # crée le schéma PostgreSQL + migrations

                # En mode sous-dossier (/tenant/<schema>/), le domaine = nom du schéma
                Domain.objects.get_or_create(domain=societe.schema_name,
                                             defaults={"tenant": societe, "is_primary": True})

                # Premier utilisateur (direction) du tenant
                if d.get("admin_email"):
                    with transaction.atomic():
                        adresse_user = Adresse.objects.create(
                            rue=d["rue"], numero=d["numero"], boite=d["boite"] or None,
                            code_postal=d["code_postal"], ville=d["ville"],
                            pays=d["pays_nom"], code_pays=d["code_pays"],
                        )
                        Utilisateur.objects.create_user(
                            email=d["admin_email"],
                            password=d["admin_password"],
                            nom=d["admin_nom"],
                            prenom=d["admin_prenom"],
                            role="direction",
                            societe=societe,
                            schema_name=societe.schema_name,
                            adresse=adresse_user,
                        )

            _log(request, f"Création du tenant {societe.nom} ({societe.schema_name})")
            messages.success(request, _("Le tenant « %(nom)s » a été créé.") % {"nom": societe.nom})
            # Référentiel véhicules (moteurs, boîtes, marques, modèles) : toujours chargé, en arrière-plan
            from .referentiel_tenant import lancer
            try:
                lancer(societe)
                _log(request, f"Chargement du référentiel véhicules du tenant {societe.schema_name}")
                messages.info(request, _(
                    "Chargement du référentiel véhicules en cours (marques, modèles, moteurs, boîtes de "
                    "vitesses) : quelques minutes. Suivi sur cette page."))
            except Exception as e:
                messages.warning(request, _(
                    "Le référentiel véhicules n'a pas pu être lancé : %(erreur)s") % {"erreur": e})
            return redirect("utilisateurs:tenant_detail", pk=societe.pk)

        except Exception as e:
            messages.error(request, _("Erreur lors de la création du tenant : %(erreur)s") % {"erreur": e})

    return render(request, "utilisateurs/tenants/tenant_form.html", {"form": form, "societe": None})


# ==================================================================
# DÉTAIL
# ==================================================================
@never_cache
@login_required
@user_passes_test(is_admin)
def tenant_detail(request, pk):
    from societe.modules import MODULES
    societe = get_object_or_404(_tenants(), pk=pk)
    utilisateurs = (
        Utilisateur.objects.filter(societe=societe)
        .order_by("-is_active", "nom", "prenom")
    )
    # ?filtre=administrateurs : seulement les administrateurs (superutilisateurs) du tenant
    filtre = request.GET.get("filtre") if request.GET.get("filtre") == "administrateurs" else ""
    if filtre:
        utilisateurs = utilisateurs.filter(is_superuser=True)
    from .blocage import blocage_temporaire
    utilisateurs = list(utilisateurs)
    for u in utilisateurs:
        u.blocage_temporaire = blocage_temporaire(u)
    return render(request, "utilisateurs/tenants/tenant_detail.html", {
        "societe": societe,
        "utilisateurs": utilisateurs,
        "filtre": filtre,
        "domaines": Domain.objects.filter(tenant=societe),
        "modules_libelles": [str(MODULES[c][0]) for c in (societe.modules or []) if c in MODULES],
        "places_restantes": max(0, societe.max_utilisateurs - societe.nb_actifs),
        "referentiel": _etat_referentiel(societe),
    })


def _etat_referentiel(societe):
    from .referentiel_tenant import etat
    try:
        return etat(societe)
    except Exception:
        return None


@never_cache
@login_required
@user_passes_test(is_admin)
def tenant_referentiel(request, pk):
    """(Re)lance le chargement du référentiel véhicules du tenant (POST)."""
    from .referentiel_tenant import lancer
    societe = get_object_or_404(_tenants(), pk=pk)
    if request.method == "POST":
        try:
            if lancer(societe):
                _log(request, f"Chargement du référentiel véhicules du tenant {societe.schema_name}")
                messages.success(request, _("Chargement du référentiel véhicules lancé (quelques minutes)."))
            else:
                messages.info(request, _("Le chargement du référentiel véhicules est déjà en cours."))
        except Exception as e:
            messages.error(request, _("Le référentiel véhicules n'a pas pu être lancé : %(erreur)s") % {"erreur": e})
    return redirect("utilisateurs:tenant_detail", pk=societe.pk)


# ==================================================================
# MODIFICATION
# ==================================================================
@never_cache
@login_required
@user_passes_test(is_admin)
def tenant_modifier(request, pk):
    societe = get_object_or_404(_tenants(), pk=pk)
    ancien_pays = societe.pays
    form = TenantModificationForm(request.POST or None, instance=societe)

    if request.method == "POST" and form.is_valid():
        try:
            # Un tenant ne peut être modifié que depuis le schéma public (django-tenants)
            with schema_context(get_public_schema_name()), transaction.atomic():
                societe = form.save()
                pays_change = societe.pays != ancien_pays
                # Changement de pays : l'adresse de la société suit (code pays + nom)
                if pays_change and societe.adresse_id:
                    from maintenance.choices import TVAConfig
                    adresse = societe.adresse
                    adresse.code_pays = societe.pays
                    adresse.pays = str(dict(TVAConfig.PAYS_SOCIETE_CHOICES).get(societe.pays, societe.pays))
                    adresse.save(update_fields=["code_pays", "pays", "updated_at"])
            if pays_change:
                _log(request, f"Changement de pays du tenant {societe.nom} : {ancien_pays} → {societe.pays}")
                messages.info(request, _(
                    "Pays changé : %(ancien)s → %(nouveau)s. La TVA, les factures et Peppol utilisent désormais "
                    "ce pays ; les documents déjà émis ne sont pas modifiés."
                ) % {"ancien": ancien_pays, "nouveau": societe.pays})
            _log(request, f"Modification du tenant {societe.nom}")
            messages.success(request, _("Le tenant a été mis à jour."))
            return redirect("utilisateurs:tenant_detail", pk=societe.pk)
        except Exception as e:
            messages.error(request, _("Erreur lors de la mise à jour : %(erreur)s") % {"erreur": e})

    return render(request, "utilisateurs/tenants/tenant_form.html", {"form": form, "societe": societe})


# ==================================================================
# CRÉATION D'UN UTILISATEUR POUR UN TENANT
# ==================================================================
@never_cache
@login_required
@user_passes_test(is_admin)
def tenant_utilisateur_creer(request, pk):
    societe = get_object_or_404(_tenants(), pk=pk)

    # Mode administrateur (?admin=1 ou champ caché) : rôle Direction imposé
    mode_admin = (request.POST.get("admin") or request.GET.get("admin")) == "1"
    initial = {"societe": societe.nom, "schema_name": societe.schema_name}
    if mode_admin:
        initial["role"] = ROLE_ADMIN_TENANT
    form = UtilisateurCreationForm(request.POST or None, initial=initial)
    if mode_admin:
        form.fields["role"].disabled = True
        form.fields["role"].help_text = _("Administrateur : rôle Direction avec les droits d'administration (superutilisateur).")
        # Case is_superuser visible et cochée par défaut
        form.fields["is_superuser"] = forms.BooleanField(
            label=_("Droits d'administration (superutilisateur)"),
            required=False,
            initial=True,
            help_text=_("Administrateur du tenant : accès à toutes les fonctions et à l'administration."),
        )
        # Juste sous le rôle
        ordre = [n for n in form.fields if n != "is_superuser"]
        ordre.insert(ordre.index("role") + 1, "is_superuser")
        form.order_fields(ordre)

    if request.method == "POST" and form.is_valid():
        if societe.nb_actifs >= societe.max_utilisateurs:
            messages.error(request, _(
                "Le nombre maximum d'utilisateurs de ce tenant est atteint (%(max)s). "
                "Augmentez la limite avant d'ajouter un utilisateur."
            ) % {"max": societe.max_utilisateurs})
        else:
            d = form.cleaned_data
            try:
                with schema_context(get_public_schema_name()), transaction.atomic():
                    adresse = Adresse.objects.create(
                        rue=d["rue"], numero=d["numero"], code_postal=d["code_postal"],
                        ville=d["ville"], pays=d["pays"],
                    )
                    utilisateur = Utilisateur.objects.create_user(
                        email=d["email"],
                        password=d["password"],
                        nom=d["nom"],
                        prenom=d["prenom"],
                        role=d["role"],
                        est_instructeur=d.get("est_instructeur", False),
                        telephone=d.get("telephone") or None,
                        email_entreprise=d.get("email_entreprise") or None,
                        date_naissance=d.get("date_naissance") or None,
                        numero_compte_bancaire=d.get("numero_compte_bancaire") or None,
                        societe=societe,
                        schema_name=societe.schema_name,
                        adresse=adresse,
                    )
                    if mode_admin and d.get("is_superuser"):
                        # Administrateur du tenant : Direction + superutilisateur (case cochée)
                        utilisateur.is_staff = True
                        utilisateur.is_superuser = True
                        utilisateur.save(update_fields=["is_staff", "is_superuser"])
                if mode_admin:
                    _log(request, f"Création administrateur {utilisateur.email} – tenant {societe.nom}")
                    messages.success(request, _("Administrateur créé pour %(nom)s.") % {"nom": societe.nom})
                else:
                    _log(request, f"Création utilisateur {utilisateur.email} – tenant {societe.nom}")
                    messages.success(request, _("Utilisateur créé pour %(nom)s.") % {"nom": societe.nom})
                if "ajouter_autre" in request.POST:
                    url = reverse("utilisateurs:tenant_utilisateur_creer", args=[societe.pk])
                    return redirect(f"{url}?admin=1" if mode_admin else url)
                return redirect("utilisateurs:tenant_detail", pk=societe.pk)
            except Exception as e:
                messages.error(request, _("Erreur : %(erreur)s") % {"erreur": e})

    return render(request, "utilisateurs/tenants/tenant_utilisateur_form.html", {
        "form": form,
        "societe": societe,
        "mode_admin": mode_admin,
    })


# ==================================================================
# ADMINISTRATEUR D'UN TENANT (rôle Direction)
# ==================================================================
@never_cache
@login_required
@user_passes_test(is_admin)
def tenant_admin_choisir(request):
    """Depuis le tableau de bord : choix du tenant, puis formulaire de création de son administrateur."""
    tenants = _tenants()
    pk = request.GET.get("tenant") or request.POST.get("tenant")
    if pk:
        societe = get_object_or_404(tenants, pk=pk)
        url = reverse("utilisateurs:tenant_utilisateur_creer", args=[societe.pk])
        return redirect(f"{url}?admin=1")
    return render(request, "utilisateurs/tenants/tenant_admin_choisir.html", {"tenants": tenants})


@login_required
@user_passes_test(is_admin)
def tenant_utilisateur_admin(request, pk, utilisateur_id):
    """Nomme un utilisateur existant administrateur de son tenant (Direction + superutilisateur) – POST."""
    societe = get_object_or_404(_tenants(), pk=pk)
    if request.method == "POST":
        utilisateur = get_object_or_404(Utilisateur, pk=utilisateur_id, societe=societe)
        if utilisateur.is_superuser:
            messages.info(request, _("%(email)s est déjà administrateur du tenant.") % {"email": utilisateur.email})
        else:
            ancien = utilisateur.get_role_display()
            # Administrateur = Direction + superutilisateur (comme « Admin Campus »).
            # est_instructeur est conservé : un directeur peut garder l'option instructeur.
            Utilisateur.objects.filter(pk=utilisateur.pk).update(
                role=ROLE_ADMIN_TENANT, is_staff=True, is_superuser=True)
            _log(request, f"Utilisateur {utilisateur.email} nommé administrateur ({ancien} → Direction + superutilisateur) – tenant {societe.nom}")
            messages.success(request, _("%(email)s est maintenant administrateur du tenant.")
                             % {"email": utilisateur.email})
    return redirect("utilisateurs:tenant_detail", pk=societe.pk)


# ==================================================================
# ACTIVER / DÉSACTIVER UN UTILISATEUR
# ==================================================================
@login_required
@user_passes_test(is_admin)
def tenant_utilisateur_activer(request, pk, utilisateur_id):
    societe = get_object_or_404(_tenants(), pk=pk)
    if request.method == "POST":
        utilisateur = get_object_or_404(Utilisateur, pk=utilisateur_id, societe=societe)
        if not utilisateur.is_active and societe.nb_actifs >= societe.max_utilisateurs:
            messages.error(request, _("Le nombre maximum d'utilisateurs de ce tenant est atteint (%(max)s).")
                           % {"max": societe.max_utilisateurs})
        elif utilisateur.pk == request.user.pk:
            messages.error(request, _("Vous ne pouvez pas désactiver votre propre compte."))
        else:
            Utilisateur.objects.filter(pk=utilisateur.pk).update(is_active=not utilisateur.is_active)
            etat = _("activé") if not utilisateur.is_active else _("désactivé")
            _log(request, f"Utilisateur {utilisateur.email} {etat} – tenant {societe.nom}")
            messages.success(request, _("Utilisateur %(email)s %(etat)s.") % {"email": utilisateur.email, "etat": etat})
    return redirect("utilisateurs:tenant_detail", pk=societe.pk)
