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
    from particulier.taxes_pays import REGION_DEFAUT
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
            "pays": pays, "region": REGION_DEFAUT.get(pays, "")})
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


def _donnees_moteur(modele, moteurs):
    """
    Énergie, puissance, cylindrée… d'une variante pour un moteur, ou pour un ensemble hybride décrit par un moteur
    thermique et un moteur électrique (la puissance thermique seule est alors connue : taxes belges).
    """
    from particulier.referentiel import energie_variante
    thermiques = [m for m in moteurs if m.carburant != "ELEC"]
    principal = (thermiques or moteurs)[0]
    energie = energie_variante(modele, moteurs)
    electriques = [m.puissance_ch for m in moteurs if m.carburant == "ELEC" and m.puissance_ch]
    ch = principal.puissance_ch if thermiques else (sum(electriques) or None)
    kw = int(round(ch * 0.7355)) if ch else None
    return {
        "id": str(principal.pk), "energie": energie, "ch": ch, "kw": kw,
        "kw_thermique": kw if thermiques and electriques else None,
        "cylindree": int(round(principal.cylindree_l * 1000)) if principal.cylindree_l else None,
        "courroie": {"COURROIE": True, "CHAINE": False, "AUCUNE": False}.get(principal.distribution),
        "intervalle_entretien": principal.intervalle_km_entretien or None,
        "libelle": " ".join(str(x) for x in (principal.code_moteur, f"{ch} ch" if ch else "") if x),
    }


def moteurs_variante(modele, moteurs):
    """Choix de moteurs d'une variante : un par moteur, ou un seul pour un ensemble thermique + électrique."""
    thermiques = [m for m in moteurs if m.carburant != "ELEC"]
    electriques = [m for m in moteurs if m.carburant == "ELEC"]
    if thermiques and electriques:
        return [_donnees_moteur(modele, [t] + electriques) for t in thermiques]
    return [_donnees_moteur(modele, [m]) for m in moteurs]


@never_cache
@login_required
def simulateur_achat_modeles(request):
    """Modèles, générations et variantes d'une marque (JSON) : poids, places, CO2 et norme, moteurs (énergie,
    chevaux, kW, cylindrée)."""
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
        ligne = {
            "id": str(m.pk), "modele": (m.nom_modele or "").strip(), "generation": (m.generation or "").strip(),
            "phase": (m.phase or "").strip(), "variante": (m.nom_variante or "").strip(),
            "annee_debut": m.annee_debut, "annee_fin": m.annee_fin, "poids": m.poids_kg,
            "places": m.nbre_places,
            # Cycle américain (EPA) : pas comparable au WLTP, donc jamais proposé pour le calcul des taxes.
            "co2": None if m.co2_norme == "EPA" else m.co2_g_km,
            "norme": m.co2_norme if m.co2_norme in ("WLTP", "NEDC") else "",
            "batterie": m.capacite_batterie, "moteurs": moteurs_variante(m, moteurs),
        }
        res.append(ligne)
    return JsonResponse({"modeles": res})
