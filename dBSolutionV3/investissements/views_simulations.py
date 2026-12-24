"""
Simulations du simulateur d'achat enregistrées (espace Direction : direction et super administrateur).

Le simulateur calcule à partir de l'adresse (hypothèses en paramètres). « Enregistrer » conserve ces hypothèses
et les chiffres clés ; la liste permet de rouvrir une simulation (elle est recalculée), de la comparer aux
autres et de la supprimer.
"""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import QueryDict
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST

from core.views_simulateur_achat import _autorise, _libelle_vehicule
from .models import SimulationAchat
from .simulation_calcul import chiffres_cles, extraire_parametres, nom_par_defaut, requete

TRIS = {"date": "-updated_at", "nom": "nom", "prix": "prix", "cout_mois": "cout_mois", "cout_km": "cout_km"}


def _refus(request):
    messages.error(request, _("Accès refusé"))
    return redirect("utilisateurs:dashboard")


def _simulations(request):
    return SimulationAchat.objects.filter(societe=request.user.societe).select_related("cree_par")


def _adresse(simulation):
    return f"{reverse('simulateur_achat')}?{requete(simulation.parametres, simulation.pk)}"


@never_cache
@login_required
def simulations_liste(request):
    if not _autorise(request.user):
        return _refus(request)
    tri = request.GET.get("tri") if request.GET.get("tri") in TRIS else "date"
    simulations = list(_simulations(request).order_by(TRIS[tri], "-updated_at"))
    moins_cher = min((s.cout_km for s in simulations if s.cout_km), default=None)
    for s in simulations:
        s.adresse = _adresse(s)
        s.moins_cher = len(simulations) > 1 and moins_cher is not None and s.cout_km == moins_cher
    return render(request, "investissements/simulations/liste.html", {
        "simulations": simulations, "tri": tri,
        "tris": [("date", _("Date")), ("nom", _("Nom")), ("prix", _("Prix d'achat")),
                 ("cout_mois", _("Coût net par mois")), ("cout_km", _("Coût au kilomètre"))],
    })


@login_required
@require_POST
def simulation_enregistrer(request):
    """Enregistre la simulation affichée (hypothèses de l'adresse) : nouvelle, ou mise à jour de celle ouverte."""
    if not _autorise(request.user):
        return _refus(request)
    from core.forms_simulateur_achat import SimulateurAchatForm
    from core.simulateur_achat import simuler_achat
    from voiture.voiture_marque.models import VoitureMarque

    donnees = QueryDict(request.POST.get("qs", ""))
    marques = list(VoitureMarque.objects.order_by("nom_marque").values_list("nom_marque", flat=True).distinct())
    form = SimulateurAchatForm(donnees, marques=marques)
    if not form.is_valid():
        messages.error(request, _("Simulation non enregistrée : corrigez les hypothèses puis recalculez."))
        return redirect(f"{reverse('simulateur_achat')}?{donnees.urlencode()}")
    chiffres = chiffres_cles(simuler_achat(form.cleaned_data))
    vehicule = _libelle_vehicule(form.cleaned_data)
    parametres = extraire_parametres(donnees, form.fields)

    simulation = None
    if request.POST.get("mode") == "maj" and (request.POST.get("simulation") or "").isdigit():
        simulation = _simulations(request).filter(pk=int(request.POST["simulation"])).first()
    nom = (request.POST.get("nom") or "").strip()[:150]
    if simulation is None:
        simulation = SimulationAchat(societe=request.user.societe, cree_par=request.user)
        message = _("Simulation enregistrée.")
    else:
        message = _("Simulation mise à jour.")
    simulation.nom = nom or simulation.nom or nom_par_defaut(vehicule, chiffres) or _("Simulation")
    simulation.vehicule = vehicule[:250]
    simulation.parametres = parametres
    for champ, valeur in chiffres.items():
        setattr(simulation, champ, valeur)
    simulation.save()
    messages.success(request, message)
    return redirect(_adresse(simulation))


@never_cache
@login_required
def simulation_ouvrir(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    return redirect(_adresse(get_object_or_404(_simulations(request), pk=pk)))


@login_required
@require_POST
def simulation_supprimer(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    get_object_or_404(_simulations(request), pk=pk).delete()
    messages.success(request, _("Simulation supprimée."))
    return redirect("simulations_achat")
