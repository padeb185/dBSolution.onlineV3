"""Contexte du rapport PDF « visuel » de géométrie (schéma vue de dessus)."""
from django.utils.translation import gettext_lazy as _

from maintenance.rapport_pdf import TITRES_COINS, ecart, nombre, signe, somme, vue_dessus

CLASSE_PNEU = {"OK": "ok", "A_REMPLACER": "hors", "REMPLACE": "bleu"}
SUFFIXES = {"avg": ("avant_gauche", "gauche"), "avd": ("avant_droit", "droite"),
            "arg": ("arriere_gauche", None), "ard": ("arriere_droit", None)}


def contexte_pdf(g):
    coins = {}
    lignes_roues = []
    for coin, (cote, chasse) in SUFFIXES.items():
        lignes = [
            (_("Carrossage"), signe(getattr(g, f"carrossage_{cote}")), ""),
            (_("Pincement"), signe(getattr(g, f"pincement_{cote}")), ""),
        ]
        if chasse:
            lignes.append((_("Chasse"), nombre(getattr(g, f"chasse_{chasse}"), 2, "°"), ""))
        lignes += [
            (_("Hauteur de caisse"), nombre(getattr(g, f"hauteur_caisse_{coin}"), 0, "mm"), ""),
            (_("Pression"), nombre(getattr(g, f"pneu_pression_bar_{coin}"), 1, "bar"), ""),
        ]
        etat = getattr(g, f"pneu_bande_{coin}")
        lignes.append((_("Pneu"), getattr(g, f"get_pneu_bande_{coin}_display")() if etat else "—",
                       CLASSE_PNEU.get(etat, "gris")))
        coins[coin] = lignes
        lignes_roues.append({
            "coin": TITRES_COINS[coin],
            "carrossage": signe(getattr(g, f"carrossage_{cote}")),
            "pincement": signe(getattr(g, f"pincement_{cote}")),
            "chasse": nombre(getattr(g, f"chasse_{chasse}"), 2, "°") if chasse else "—",
            "hauteur": nombre(getattr(g, f"hauteur_caisse_{coin}"), 0, "mm"),
            "pression": nombre(getattr(g, f"pneu_pression_bar_{coin}"), 1, "bar"),
            "pneu": lignes[-1][1], "pneu_c": lignes[-1][2],
        })

    pinc_av = somme(g.pincement_avant_gauche, g.pincement_avant_droit)
    pinc_ar = somme(g.pincement_arriere_gauche, g.pincement_arriere_droit)
    centre_av = [str(_("Pincement total")) + " " + signe(pinc_av),
                 str(_("Carrossage G − D")) + " " + signe(ecart(g.carrossage_avant_gauche, g.carrossage_avant_droit)),
                 str(_("Chasse G − D")) + " " + signe(ecart(g.chasse_gauche, g.chasse_droite))]
    centre_ar = [str(_("Pincement total")) + " " + signe(pinc_ar),
                 str(_("Carrossage G − D")) + " " + signe(ecart(g.carrossage_arriere_gauche, g.carrossage_arriere_droit))]
    return {
        "vue": vue_dessus(coins, centre_av, centre_ar),
        "lignes_roues": lignes_roues,
        "pincement_total_av": signe(pinc_av),
        "pincement_total_ar": signe(pinc_ar),
        "poussee": signe(g.poussee_arriere),
        "pivot": nombre(g.angle_pivot, 2, "°"),
    }
