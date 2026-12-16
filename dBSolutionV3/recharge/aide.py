# -*- coding: utf-8 -*-
"""Aide des pages Recharges électriques (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_RECH_FORM = {
    "but": _("Saisie d'une recharge électrique : le kilométrage du véhicule est mis à jour et le coût ajouté à ses finances."),
    "etapes": [
        _("Choisissez le véhicule, puis indiquez le kilométrage, la date, l'énergie chargée (kWh) et le montant TVAC."),
        _("Indiquez le niveau de batterie restant avant la recharge si vous le connaissez, et la carte utilisée le cas échéant."),
        _("Si le kilométrage s'écarte de plus de 2 000 km du précédent, une confirmation est demandée ; cliquez sur « Enregistrer »."),
    ],
}

AIDE = {
    "recharge:recharge_list": {
        "but": _("Liste des recharges électriques de la flotte, avec énergie, prix et kilométrage."),
        "etapes": [
            _("« Ajouter une recharge électrique » après chaque recharge ; cliquez sur une ligne pour son détail."),
            _("« Voir les statistiques » et « Totaux & comptabilité » donnent les coûts et la TVA."),
        ],
    },
    "recharge:ajouter_recharge_all": _RECH_FORM,
    "recharge:modifier_electricite": _RECH_FORM,
    "recharge:electricite_detail": {
        "but": _("Fiche d'une recharge : véhicule, kilométrage, énergie, batterie restante et montants."),
        "etapes": [_("Modifiez ou supprimez la recharge en cas d'erreur.")],
    },
    "recharge:electricite_delete": {
        "but": _("Confirmation de la suppression d'une recharge électrique."),
        "etapes": [_("Vérifiez le véhicule, la date et le prix, puis confirmez ou annulez.")],
    },
    "recharge:electricite_stat": {
        "but": _("Statistiques des recharges électriques de la flotte : énergie totale, coût, prix moyen par kWh et TVA."),
        "etapes": [_("Lisez les totaux et les graphiques par mois ou par année.")],
    },
    "recharge:electricite_exemplaire_stat": {
        "but": _("Statistiques des recharges d'un véhicule : énergie, coût, prix moyen et consommation."),
        "etapes": [_("Lisez les totaux et les graphiques par mois ou par année.")],
    },
}
