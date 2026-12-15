# -*- coding: utf-8 -*-
"""Valeurs constructeur de géométrie : point d'accès JSON et enregistrement du choix sur la géométrie."""
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import JsonResponse
from django.http import Http404
from django.shortcuts import get_object_or_404, render
from django.utils.translation import gettext as _

from utils.securite import atelier_requis
from voiture.voiture_exemplaire.models import VoitureExemplaire
from voiture.voiture_modele.models import VoitureModele

from . import specs as referentiel


def specs_pour(exemplaire):
    if exemplaire is None:
        return []
    return referentiel.chercher(exemplaire.voiture_modele, exemplaire)


def appliquer_choix(request, geometrie, exemplaire):
    """
    Champ caché « specs_index » : vide = inchangé, « -1 » = retirer, N = valeurs n° N du référentiel (recalculées
    côté serveur, jamais reprises du navigateur).
    """
    choix = (request.POST.get("specs_index") or "").strip()
    if choix == "":
        return
    if choix == "-1":
        geometrie.specs_constructeur = {}
        return
    try:
        geometrie.specs_constructeur = referentiel.en_json(specs_pour(exemplaire)[int(choix)])
    except (ValueError, IndexError):
        pass


@login_required
def geometrie_specs_view(request, exemplaire_id):
    tenant = request.user.societe
    exemplaire = get_object_or_404(
        VoitureExemplaire.objects.select_related("voiture_modele__voiture_marque").filter(
            Q(client__societe=tenant) | Q(client__isnull=True, societe=tenant)),
        id=exemplaire_id,
    )
    modele = exemplaire.voiture_modele
    resultats = [referentiel.en_json(s) for s in specs_pour(exemplaire)]
    return JsonResponse({
        "vehicule": " ".join(str(x) for x in (
            getattr(getattr(modele, "voiture_marque", None), "nom_marque", ""),
            getattr(modele, "nom_modele", ""), getattr(modele, "nom_variante", "") or "") if x).strip(),
        "specs": resultats,
        "message": "" if resultats else _(
            "Aucune valeur constructeur publiée n'est disponible pour ce véhicule dans le référentiel "
            "(seules les données des manuels constructeurs publics sont intégrées)."),
    })


# ==================================================================
# RÉGLAGES D'ORIGINE : liste des véhicules couverts et fiche des valeurs
# ==================================================================
def _exemplaires_tenant(user):
    tenant = user.societe
    return VoitureExemplaire.objects.filter(Q(client__societe=tenant) | Q(client__isnull=True, societe=tenant))


def variantes_couvertes(spec):
    """Modèles du référentiel couverts par une fiche (variante, exclusion et phase comprises)."""
    qs = VoitureModele.objects.filter(voiture_marque__nom_marque__iexact=spec.marque,
                                      nom_modele__iexact=spec.modele, generation__iexact=spec.generation)
    if spec.phase:
        qs = qs.filter(phase__iexact=spec.phase)
    vus, res = set(), []
    for m in qs.select_related("voiture_marque").order_by("annee_debut", "nom_variante"):
        cle = (m.nom_variante or "", m.phase or "")
        if cle in vus or not referentiel.correspond(spec, m):
            continue
        vus.add(cle)
        res.append(m)
    return res


def _fiches():
    return list(enumerate(referentiel._toutes()))


def _type_source(spec):
    return "secondaire" if spec.a_verifier else "constructeur"


@login_required
@atelier_requis
def reglages_origine_liste_view(request):
    marque = (request.GET.get("marque") or "").strip()
    q = (request.GET.get("q") or "").strip().lower()
    atelier_seul = request.GET.get("atelier") == "1"
    exemplaires = list(_exemplaires_tenant(request.user).select_related("voiture_modele"))
    lignes = []
    for index, spec in _fiches():
        if marque and spec.marque.lower() != marque.lower():
            continue
        texte = " ".join((spec.marque, spec.modele, spec.generation, spec.phase, spec.libelle)).lower()
        variantes = variantes_couvertes(spec)
        noms = [v.nom_variante or "" for v in variantes]
        if q and q not in texte and not any(q in n.lower() for n in noms):
            continue
        ids = {v.pk for v in variantes}
        atelier = [e for e in exemplaires if e.voiture_modele_id in ids]
        if atelier_seul and not atelier:
            continue
        lignes.append({"index": index, "spec": spec, "variantes": noms, "nb_atelier": len(atelier),
                       "source": _type_source(spec)})
    marques = sorted({s.marque for _i, s in _fiches()})
    return render(request, "geometrie/reglages_origine_liste.html", {
        "lignes": lignes, "marques": marques, "marque": marque, "q": request.GET.get("q", ""),
        "atelier_seul": atelier_seul, "total": len(_fiches()),
    })


@login_required
@atelier_requis
def reglages_origine_detail_view(request, index):
    fiches = referentiel._toutes()
    if not 0 <= index < len(fiches):
        raise Http404
    spec = fiches[index]
    donnees = referentiel.en_json(spec)
    angles = []
    for cle, libelle, _champs in referentiel.ANGLES:
        p = donnees.get(cle)
        ecart = donnees.get({"carrossage_av": "ecart_carrossage_av", "carrossage_ar": "ecart_carrossage_ar",
                             "chasse": "ecart_chasse", "pincement_av": "ecart_pincement_av",
                             "pincement_ar": "ecart_pincement_ar"}.get(cle, ""), None)
        angles.append({"libelle": libelle, "min": p[0] if p else None, "nominal": p[1] if p else None,
                       "max": p[2] if p else None, "ecart": ecart})
    variantes = variantes_couvertes(spec)
    ids = {v.pk for v in variantes}
    atelier = list(_exemplaires_tenant(request.user).filter(voiture_modele_id__in=ids)
                   .select_related("voiture_modele", "voiture_marque").order_by("immatriculation"))
    autres = [(i, s) for i, s in enumerate(fiches) if i != index and (s.marque, s.modele, s.generation, s.phase)
              == (spec.marque, spec.modele, spec.generation, spec.phase)]
    return render(request, "geometrie/reglages_origine_detail.html", {
        "index": index, "spec": spec, "angles": angles, "variantes": variantes, "atelier": atelier,
        "autres": autres, "source": _type_source(spec),
    })
