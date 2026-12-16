# -*- coding: utf-8 -*-
"""Couleurs d'origine : référentiel consultable et proposition des couleurs d'un modèle (JSON)."""
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.utils.translation import get_language

from voiture.voiture_modele.models import VoitureModele

from . import couleurs as ref


@login_required
def couleurs_modele_json(request, modele_id):
    modele = get_object_or_404(VoitureModele.objects.select_related("voiture_marque"), pk=modele_id)
    return JsonResponse({"couleurs": [ref.en_json(c) for c in ref.chercher(modele)]})


def _cibles_texte(c):
    parts = []
    for t in c.cibles:
        s = f"{t.modele} {t.generation}".strip() if t.generation and t.generation != t.modele else t.modele
        if t.phase:
            s += f" – phase {t.phase}"
        parts.append(s)
    return " · ".join(parts)


@login_required
def couleurs_origine_view(request):
    marque = (request.GET.get("marque") or "").strip()
    modele = (request.GET.get("modele") or "").strip()
    teinte = (request.GET.get("teinte") or "").strip()
    q = (request.GET.get("q") or "").strip().lower()
    toutes = ref._toutes()
    langue = get_language()
    lignes = []
    for c in toutes:
        if marque and c.marque.lower() != marque.lower():
            continue
        if modele and not any(t.modele.lower() == modele.lower() for t in c.cibles):
            continue
        if teinte and c.teinte != teinte:
            continue
        if q and q not in " ".join((c.code, c.nom, c.autres_noms, ref.nom_traduit(c, langue))).lower():
            continue
        lignes.append({"c": c, "cibles": _cibles_texte(c), "traduit": ref.nom_traduit(c, langue)})
    ordre = list(ref.TEINTES)
    lignes.sort(key=lambda l: (l["c"].marque, l["cibles"], ordre.index(l["c"].teinte), l["c"].nom))
    modeles = sorted({t.modele for c in toutes if not marque or c.marque.lower() == marque.lower() for t in c.cibles})
    return render(request, "voiture_exemplaire/couleurs_origine.html", {
        "lignes": lignes, "total": len(toutes), "marques": sorted({c.marque for c in toutes}), "modeles": modeles,
        "teintes": ref.CHOIX_TEINTES, "marque": marque, "modele": modele, "teinte": teinte,
        "q": request.GET.get("q", ""),
    })
