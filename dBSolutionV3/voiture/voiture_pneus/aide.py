# -*- coding: utf-8 -*-
"""Aide des pages Pneus (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_PNEU_FORM = {
    "but": _("Fiche d'une monte de pneus du catalogue : manufacturier, type, nom et dimensions."),
    "etapes": [
        _("Choisissez le manufacturier et le type (été, hiver, toutes saisons, piste…)."),
        _("Saisissez la largeur, la hauteur, le diamètre et les indices de charge et de vitesse lus sur le flanc."),
        _("Enregistrez, puis montez les pneus sur un véhicule depuis sa fiche (« Remplacer le train »)."),
    ],
}

AIDE = {
    "voiture_pneus:list": {
        "but": _("Catalogue des pneus : manufacturier, type et dimensions."),
        "etapes": [_("« Ajouter des pneus » complète le catalogue ; « Manufacturiers » liste les fabricants et leurs groupes.")],
    },
    "voiture_pneus:manufacturiers": {
        "but": _("Manufacturiers de pneus avec leur groupe, leur pays et le nombre de pneus enregistrés."),
        "etapes": [_("Consultez la liste ; elle sert de choix dans la fiche d'un pneu.")],
    },
    "voiture_pneus:ajouter_pneus_simple": _PNEU_FORM,
    "voiture_pneus:modifier_pneus": _PNEU_FORM,
    "voiture_pneus:pneus_detail": {
        "but": _("Fiche d'un pneu : manufacturier, type, nom, taille et équivalence en dimension US."),
        "etapes": [_("« Modifier » corrige la fiche ; les véhicules équipés sont listés.")],
    },
    "voiture_pneus:lier_pneus": {
        "but": _("Liaison d'une monte de pneus à un véhicule ou à un modèle."),
        "etapes": [_("Vérifiez la fiche du pneu, puis confirmez la liaison.")],
    },
    "voiture_pneus:delete_pneus": {
        "but": _("Suppression d'une monte de pneus du catalogue."),
        "etapes": [_("Les véhicules et modèles concernés sont listés ; confirmez ou annulez.")],
    },
}
