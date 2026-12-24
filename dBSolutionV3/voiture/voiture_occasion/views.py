from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

from voiture.voiture_exemplaire.models import VoitureExemplaire, filtre_vendus

from .calculs import synthese
from .forms import FraisOccasionForm, VehiculeOccasionForm
from .models import FraisOccasion, VehiculeOccasion
from .synchro import TYPE_REVENTE, synchroniser_vehicules


def _autorise(user):
    from voiture.voiture_exemplaire.views import _finance_autorise
    return _finance_autorise(user)


def _refuser(request):
    messages.error(request, _("Accès refusé"))
    return redirect("utilisateurs:dashboard")


def _taux():
    try:
        from core.pays import taux_tva_defaut
        return taux_tva_defaut()
    except Exception:
        return Decimal("0")


def _fiches(request):
    return (VehiculeOccasion.objects.filter(societe=request.user.societe)
            .select_related("exemplaire", "exemplaire__voiture_marque", "exemplaire__voiture_modele", "vendeur")
            .prefetch_related("frais"))


def _ligne(fiche, taux, aujourdhui):
    """Fiche + synthèse financière (coût de revient, profit, garantie) + vente émise."""
    from voiture.voiture_exemplaire.rentabilite import rentabilite
    ex = fiche.exemplaire
    rent = rentabilite(ex)
    vente = rent["vente"]["objet"] if rent.get("vente") else None
    s = synthese(fiche, rent, vente=vente, frais=list(fiche.frais.all()), taux_tva=taux, aujourdhui=aujourdhui)
    return {"fiche": fiche, "s": s, "vente": vente, "rent": rent,
            "etat": "VENDU" if vente else fiche.statut,
            "etat_libelle": _("Vendu") if vente else fiche.get_statut_display(),
            "marque": str(ex.voiture_marque or ""),
            "vendeur": str(fiche.vendeur) if fiche.vendeur_id else "", "vendeur_id": fiche.vendeur_id}


def _lignes(request):
    taux, aujourdhui = _taux(), timezone.localdate()
    return [_ligne(f, taux, aujourdhui) for f in _fiches(request)]


# ------------------------------------------------------------------
# Stock
# ------------------------------------------------------------------
@never_cache
@login_required
def accueil(request):
    if not _autorise(request.user):
        return _refuser(request)
    synchroniser_vehicules(request.user.societe)
    from .stats import statistiques as calculer
    lignes = _lignes(request)
    s = calculer(lignes)
    etat = request.GET.get("etat") or "stock"
    if etat == "vendus":
        visibles = [l for l in lignes if l["etat"] == "VENDU"]
        visibles.sort(key=lambda l: l["s"]["date_vente"], reverse=True)
    elif etat == "retires":
        visibles = [l for l in lignes if l["etat"] == "RETIRE"]
    elif etat == "tous":
        visibles = lignes
    else:
        etat = "stock"
        visibles = [l for l in lignes if l["etat"] not in ("VENDU", "RETIRE")]
    return render(request, "voiture_occasion/liste.html", {
        "lignes": visibles, "etat": etat, "stock": s["stock"], "totaux": s["totaux"], "garanties": s["garanties"],
        "filtres": [("stock", _("En stock")), ("vendus", _("Vendus")), ("retires", _("Retirés")), ("tous", _("Tous"))],
    })


# ------------------------------------------------------------------
# Basculer un véhicule existant dans le module
# ------------------------------------------------------------------
@never_cache
@login_required
def ajouter(request):
    if not _autorise(request.user):
        return _refuser(request)
    societe = request.user.societe
    candidats = filtre_vendus(
        VoitureExemplaire.objects.filter(societe=societe, client__isnull=True).exclude(type_utilisation=TYPE_REVENTE),
        vendus=False).select_related("voiture_marque", "voiture_modele").order_by("voiture_marque__nom_marque", "immatriculation")
    if request.method == "POST":
        try:
            ex = candidats.get(pk=request.POST.get("exemplaire"))
        except (VoitureExemplaire.DoesNotExist, ValueError, ValidationError):
            messages.error(request, _("Véhicule introuvable."))
            return redirect("voiture_occasion:ajouter")
        VoitureExemplaire.objects.filter(pk=ex.pk).update(type_utilisation=TYPE_REVENTE)
        fiche, _cree = VehiculeOccasion.objects.get_or_create(
            exemplaire=ex, defaults={"societe": societe, "origine": VehiculeOccasion.Origine.FLOTTE,
                                     "date_entree": timezone.localdate()})
        if fiche.statut == VehiculeOccasion.Statut.RETIRE:
            fiche.statut = VehiculeOccasion.Statut.PREPARATION
            fiche.save(update_fields=["statut", "updated_at"])
        messages.success(request, _("Véhicule basculé dans le module occasion."))
        return redirect("voiture_occasion:detail", pk=fiche.pk)
    return render(request, "voiture_occasion/ajouter.html", {"vehicules": candidats})


# ------------------------------------------------------------------
# Fiche d'un véhicule : coûts, prix de vente, profit, garantie
# ------------------------------------------------------------------
@never_cache
@login_required
def detail(request, pk):
    if not _autorise(request.user):
        return _refuser(request)
    fiche = get_object_or_404(_fiches(request), pk=pk)
    form = VehiculeOccasionForm(instance=fiche, societe=request.user.societe)
    frais_form = FraisOccasionForm(initial={"date": timezone.localdate()})
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "fiche":
            form = VehiculeOccasionForm(request.POST, instance=fiche, societe=request.user.societe)
            if form.is_valid():
                form.save()
                messages.success(request, _("Fiche enregistrée."))
                return redirect("voiture_occasion:detail", pk=pk)
        elif action == "frais":
            frais_form = FraisOccasionForm(request.POST)
            if frais_form.is_valid():
                f = frais_form.save(commit=False)
                f.occasion = fiche
                f.save()
                messages.success(request, _("Frais ajouté."))
                return redirect("voiture_occasion:detail", pk=pk)
        elif action == "frais_supprimer":
            FraisOccasion.objects.filter(occasion=fiche, pk=request.POST.get("frais")).delete()
            messages.success(request, _("Frais supprimé."))
            return redirect("voiture_occasion:detail", pk=pk)
    ligne = _ligne(fiche, _taux(), timezone.localdate())
    brouillon = None
    if not ligne["vente"]:
        brouillon = fiche.exemplaire.ventes.filter(statut="BROUILLON").first()
    return render(request, "voiture_occasion/detail.html", {
        **ligne, "exemplaire": fiche.exemplaire, "form": form, "frais_form": frais_form,
        "frais": list(fiche.frais.all()), "maintenances": ligne["rent"]["maintenances"]["lignes"],
        "brouillon": brouillon,
    })


# ------------------------------------------------------------------
# Statistiques : tout, par vendeur, par marque, par période, garanties
# ------------------------------------------------------------------
@never_cache
@login_required
def statistiques(request):
    if not _autorise(request.user):
        return _refuser(request)
    from voiture.voiture_vente.stats import MOIS
    from .stats import statistiques as calculer
    lignes = _lignes(request)
    annees = sorted({l["s"]["date_vente"].year for l in lignes if l["s"]["vendu"]}, reverse=True)
    annee = request.GET.get("annee", "")
    annee_int = int(annee) if annee.isdigit() else None
    vendeur = request.GET.get("vendeur", "")
    vendeurs = sorted({(str(l["vendeur_id"]), l["vendeur"]) for l in lignes if l["vendeur_id"]}, key=lambda v: v[1])
    s = calculer(lignes, annee=annee_int, vendeur_id=vendeur or None, mois=MOIS)
    return render(request, "voiture_occasion/statistiques.html", {
        **s, "annees": annees, "annee": annee if annee_int else "", "vendeurs": vendeurs, "vendeur": vendeur,
        "vendeur_nom": dict(vendeurs).get(vendeur, ""),
    })
