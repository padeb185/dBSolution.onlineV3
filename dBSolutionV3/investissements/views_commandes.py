"""
Commandes de véhicules neufs (espace Direction : direction et super administrateur).

Simulation (modèle, variante, moteur, boîte, couleur, options, prix) → commande passée (date, numéro, acompte,
livraison prévue) → véhicule livré. Une commande peut être annulée ; seule une simulation peut être supprimée.
"""
from decimal import Decimal, InvalidOperation

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST

from core.views_simulateur_achat import _autorise
from .forms_commandes import CommandeVehiculeForm, LivraisonForm, PasserCommandeForm
from .models import CommandeVehicule

Statut = CommandeVehicule.Statut


def _refus(request):
    messages.error(request, _("Accès refusé"))
    return redirect("utilisateurs:dashboard")


def _commandes(request):
    return CommandeVehicule.objects.filter(societe=request.user.societe)


def _marques():
    from voiture.voiture_marque.models import VoitureMarque
    return list(VoitureMarque.objects.order_by("nom_marque").values_list("nom_marque", flat=True).distinct())


@never_cache
@login_required
def commandes_liste(request):
    if not _autorise(request.user):
        return _refus(request)
    commandes = _commandes(request).select_related("fournisseur")
    statut = request.GET.get("statut") or ""
    if statut in Statut.values:
        commandes = commandes.filter(statut=statut)
    en_cours = _commandes(request).filter(statut=Statut.COMMANDEE).aggregate(total=Sum("prix_total"), acomptes=Sum("acompte"))
    total, acomptes = en_cours["total"] or Decimal("0"), en_cours["acomptes"] or Decimal("0")
    return render(request, "investissements/commandes/liste.html", {
        "commandes": commandes, "statut": statut, "statuts": Statut.choices,
        "en_cours": {"total": total, "acomptes": acomptes, "solde": total - acomptes},
    })


def _initial_depuis_simulateur(request):
    """Valeurs reprises du simulateur d'achat (?marque=&modele=&generation=&variante=<id>&prix=&energie=)."""
    from voiture.voiture_modele.models import VoitureModele
    g = request.GET
    initial = {"marque": g.get("marque", ""), "modele": g.get("modele", ""),
               "generation": (g.get("generation") or "").split("|")[0]}
    try:
        initial["prix_base"] = Decimal((g.get("prix") or "").replace(",", "."))
    except InvalidOperation:
        pass
    energie = {"essence": "ESSENCE", "diesel": "DIESEL", "electrique": "ELECTRIQUE", "gpl": "GPL",
               "hybride": "HYBRIDE"}.get(g.get("energie") or "")
    if energie:
        initial["energie"] = energie
    try:
        variante = VoitureModele.objects.filter(pk=g.get("variante")).first() if g.get("variante") else None
    except Exception:                                  # identifiant invalide
        variante = None
    if variante is not None:
        initial.update({"variante": variante.pk, "modele": variante.nom_modele or initial["modele"],
                        "generation": variante.generation or "", "variante_libelle": variante.nom_variante or ""})
    try:
        kw = Decimal(g.get("kw") or "")
        initial["puissance_ch"] = int(round(kw / Decimal("0.7355")))
    except (InvalidOperation, ValueError):
        pass
    return initial


def _formulaire(request, commande=None):
    creation = commande is None
    if request.method == "POST":
        form = CommandeVehiculeForm(request.POST, instance=commande, societe=request.user.societe)
        if form.is_valid():
            commande = form.save(commit=False)
            if creation:
                commande.societe = request.user.societe
                commande.cree_par = request.user
            commande.save()
            messages.success(request, _("Simulation enregistrée.") if creation else _("Commande mise à jour."))
            return redirect("commande_vehicule_detail", pk=commande.pk)
    else:
        form = CommandeVehiculeForm(instance=commande, societe=request.user.societe,
                                    initial=_initial_depuis_simulateur(request) if creation else None)
    return render(request, "investissements/commandes/form.html", {
        "form": form, "commande": commande, "marques": _marques(),
        "champs_vehicule": [form[n] for n in ("marque", "modele", "generation", "variante_libelle")],
        "champs_configuration": [form[n] for n in ("moteur", "puissance_ch", "energie", "boite", "couleur",
                                                   "code_couleur", "interieur", "options_texte")],
        "champs_prix": [form[n] for n in ("prix_base", "remise", "frais", "fournisseur", "vendeur", "remarques")],
        "valeurs": {n: (form[n].value() or "") for n in ("marque", "modele", "generation", "variante")},
    })


@never_cache
@login_required
def commande_creer(request):
    if not _autorise(request.user):
        return _refus(request)
    return _formulaire(request)


@never_cache
@login_required
def commande_modifier(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    commande = get_object_or_404(_commandes(request), pk=pk)
    if commande.statut in (Statut.LIVREE, Statut.ANNULEE):
        messages.error(request, _("Une commande livrée ou annulée ne peut plus être modifiée."))
        return redirect("commande_vehicule_detail", pk=commande.pk)
    return _formulaire(request, commande)


@never_cache
@login_required
def commande_detail(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    commande = get_object_or_404(_commandes(request).select_related("fournisseur", "variante"), pk=pk)
    return render(request, "investissements/commandes/detail.html", {
        "commande": commande,
        "form_commande": PasserCommandeForm(instance=commande) if commande.statut in (Statut.SIMULATION, Statut.COMMANDEE) else None,
        "form_livraison": LivraisonForm(instance=commande) if commande.est_commandee else None,
    })


@login_required
@require_POST
def commande_passer(request, pk):
    """Concrétiser : la commande est passée (ou ses dates et son acompte sont corrigés)."""
    if not _autorise(request.user):
        return _refus(request)
    commande = get_object_or_404(_commandes(request), pk=pk)
    if commande.statut not in (Statut.SIMULATION, Statut.COMMANDEE):
        messages.error(request, _("Cette commande ne peut plus être modifiée."))
        return redirect("commande_vehicule_detail", pk=commande.pk)
    form = PasserCommandeForm(request.POST, instance=commande)
    if form.is_valid():
        commande = form.save(commit=False)
        commande.statut = Statut.COMMANDEE
        commande.save()
        messages.success(request, _("Commande passée."))
        return redirect("commande_vehicule_detail", pk=commande.pk)
    return render(request, "investissements/commandes/detail.html", {
        "commande": get_object_or_404(_commandes(request), pk=pk), "form_commande": form, "form_livraison": None})


@login_required
@require_POST
def commande_livrer(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    commande = get_object_or_404(_commandes(request), pk=pk)
    if not commande.est_commandee:
        messages.error(request, _("Seule une commande passée peut être marquée comme livrée."))
        return redirect("commande_vehicule_detail", pk=commande.pk)
    form = LivraisonForm(request.POST, instance=commande)
    if form.is_valid():
        commande = form.save(commit=False)
        commande.statut = Statut.LIVREE
        commande.save()
        messages.success(request, _("Véhicule livré."))
    else:
        messages.error(request, _("Date de livraison invalide."))
    return redirect("commande_vehicule_detail", pk=commande.pk)


@login_required
@require_POST
def commande_annuler(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    commande = get_object_or_404(_commandes(request), pk=pk)
    if commande.statut == Statut.LIVREE:
        messages.error(request, _("Un véhicule livré ne peut pas être annulé."))
    else:
        commande.statut = Statut.ANNULEE
        commande.save()
        messages.success(request, _("Commande annulée."))
    return redirect("commande_vehicule_detail", pk=commande.pk)


@login_required
@require_POST
def commande_supprimer(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    commande = get_object_or_404(_commandes(request), pk=pk)
    if not commande.est_simulation:
        messages.error(request, _("Seule une simulation peut être supprimée ; une commande s'annule."))
        return redirect("commande_vehicule_detail", pk=commande.pk)
    commande.delete()
    messages.success(request, _("Simulation supprimée."))
    return redirect("commandes_vehicules")
