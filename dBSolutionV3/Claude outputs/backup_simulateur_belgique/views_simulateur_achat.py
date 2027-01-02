"""Simulateur d'achat d'un véhicule : espace Direction (direction et super administrateur)."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

ROLES = ("direction",)


def _autorise(user):
    return bool(getattr(user, "is_superuser", False) or getattr(user, "role", None) in ROLES)


@never_cache
@login_required
def simulateur_achat(request):
    """Achat d'un véhicule : taxes, prêt, amortissement, entretien et freins, dévaluation, coût au km."""
    if not _autorise(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    from core.pays import pays_societe
    from voiture.voiture_marque.models import VoitureMarque
    from .forms_simulateur_achat import AUTRE_PAYS, SimulateurAchatForm, choix_pays
    from .simulateur_achat import simuler_achat

    marques = list(VoitureMarque.objects.order_by("nom_marque").values_list("nom_marque", flat=True).distinct())
    calculer = "calculer" in request.GET
    if calculer:
        form = SimulateurAchatForm(request.GET, marques=marques)
    else:
        pays = (pays_societe(getattr(request.user, "societe", None)) or "").upper()
        pays = pays if pays in dict(choix_pays()) else AUTRE_PAYS
        form = SimulateurAchatForm(marques=marques, initial={
            "pays": pays, "region": {"BE": "wallonie", "FR": "IDF"}.get(pays, "")})
    sim = simuler_achat(form.cleaned_data) if calculer and form.is_valid() else None
    vehicule = ""
    if sim:
        vehicule = _libelle_vehicule(form.cleaned_data)
    # Simulation enregistrée ouverte (investissements.SimulationAchat) : proposée à la mise à jour
    simulation = None
    if (request.GET.get("simulation") or "").isdigit():
        from investissements.models import SimulationAchat
        simulation = SimulationAchat.objects.filter(societe=getattr(request.user, "societe", None),
                                                    pk=int(request.GET["simulation"])).first()
    return render(request, "core/simulateur_achat.html", {"form": form, "sim": sim, "submitted": calculer,
                                                          "vehicule": vehicule, "simulation": simulation,
                                                          "requete": request.GET.urlencode()})


def _libelle_vehicule(d):
    """« Marque Modèle Génération Variante » du véhicule simulé (variante lue dans le référentiel)."""
    from voiture.voiture_modele.models import VoitureModele
    from .forms_simulateur_achat import AUTRE_MARQUE
    marque = "" if d.get("marque") == AUTRE_MARQUE else (d.get("marque") or "")
    try:
        variante = VoitureModele.objects.filter(pk=d.get("variante")).first() if d.get("variante") else None
    except Exception:                                  # identifiant invalide
        variante = None
    if variante is not None:
        parties = [marque, variante.nom_modele, variante.generation, variante.nom_variante]
    else:
        parties = [marque, d.get("modele"), (d.get("generation") or "").split("|")[0]]
    return " ".join(str(p).strip() for p in parties if p and str(p).strip())


CARBURANTS = {"ESS": "essence", "DSL": "diesel", "ELEC": "electrique", "LPG": "gpl"}


@never_cache
@login_required
def simulateur_achat_modeles(request):
    """Modèles, générations et variantes d'une marque (JSON) : poids et taux de CO2 de la variante (taxes),
    moteur s'il est unique."""
    from django.http import JsonResponse
    from voiture.voiture_modele.models import VoitureModele
    if not _autorise(request.user):
        return JsonResponse({"modeles": []}, status=403)
    marque = (request.GET.get("marque") or "").strip()
    if not marque:
        return JsonResponse({"modeles": []})
    res = []
    for m in VoitureModele.objects.filter(voiture_marque__nom_marque=marque).prefetch_related("moteurs"):
        moteurs = list(m.moteurs.all())
        moteur = moteurs[0] if len(moteurs) == 1 else None
        ligne = {
            "id": str(m.pk), "modele": (m.nom_modele or "").strip(), "generation": (m.generation or "").strip(),
            "phase": (m.phase or "").strip(), "variante": (m.nom_variante or "").strip(),
            "annee_debut": m.annee_debut, "annee_fin": m.annee_fin, "poids": m.poids_kg,
            # Cycle américain (EPA) : pas comparable au WLTP, donc jamais proposé pour le calcul des taxes.
            "co2": None if m.co2_norme == "EPA" else m.co2_g_km,
            "batterie": m.capacite_batterie, "nb_moteurs": len(moteurs),
        }
        if moteur is not None:
            ligne.update({
                "energie": CARBURANTS.get(moteur.carburant),
                "cylindree": int(round(moteur.cylindree_l * 1000)) if moteur.cylindree_l else None,
                "kw": int(round(moteur.puissance_ch * 0.7355)) if moteur.puissance_ch else None,
                "courroie": {"COURROIE": True, "CHAINE": False, "AUCUNE": False}.get(moteur.distribution),
                "intervalle_entretien": moteur.intervalle_km_entretien or None,
                "moteur": " ".join(str(x) for x in (moteur.code_moteur,
                                                    f"{moteur.puissance_ch} ch" if moteur.puissance_ch else "") if x),
            })
        res.append(ligne)
    return JsonResponse({"modeles": res})
