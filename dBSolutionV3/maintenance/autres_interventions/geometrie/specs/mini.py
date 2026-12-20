# -*- coding: utf-8 -*-
"""
Mini — tableaux « 32 00 Wheel alignment » des manuels d'atelier nord-américains (workshop-manuals.com), publiés en IMAGE et
relevés par lecture d'écran : source secondaire, « à vérifier ». Châssis identiques en Europe.
Valeurs en minutes d'angle ; le parallélisme publié est TOTAL, divisé par deux ici (valeur par roue).
Position normale : 2 x 68 kg aux places avant, 14 kg dans le coffre, réservoir plein.
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/mini/"
VERIF = ("Source secondaire : tableau en image d'un manuel d'atelier Mini nord-américain (workshop-manuals.com), relevé par "
         "lecture d'écran ; à contrôler sur la documentation BMW / Mini (ISTA).")
CHASSE = "Chasse non publiée dans le tableau source (cellule vide)."


def mn(degres=0, minutes=0):
    signe = -1 if (degres < 0 or (degres == 0 and minutes < 0)) else 1
    return signe * (abs(Decimal(str(degres))) + abs(Decimal(str(minutes))) / 60)


def a(nominal, tol_minutes):
    t = Decimal(str(tol_minutes)) / 60
    q = lambda v: v.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    return (q(nominal - t), q(nominal), q(nominal + t))


def _m(modele, generation, page, libelle, pinc_av, tol_pinc_av, tol_carr_av, pinc_ar, tol_pinc_ar, tol_carr_ar, tol_poussee,
       phases=("1", "2"), variantes="", verif=()):
    """Pincements TOTAUX en minutes (divisés par deux). Carrossage avant -30', arrière -1°45' sur toutes ces Mini."""
    return [Spec("Mini", modele, generation, WM + page, phase=ph, libelle=libelle, variantes=variantes,
                 remarques=f"Position normale (2 x 68 kg à l'avant, 14 kg dans le coffre, réservoir plein). Pincement total avant "
                           f"{pinc_av}' ± {tol_pinc_av}', arrière {pinc_ar}' ± {tol_pinc_ar}'. Écart gauche / droite maxi de "
                           "carrossage : 30'.",
                 carrossage_av=a(mn(0, -30), tol_carr_av), pincement_av=a(mn(0, Decimal(pinc_av) / 2), Decimal(tol_pinc_av) / 2),
                 carrossage_ar=a(mn(-1, 45), tol_carr_ar),
                 pincement_ar=a(mn(0, Decimal(pinc_ar) / 2), Decimal(tol_pinc_ar) / 2),
                 poussee=a(Decimal(0), tol_poussee) if tol_poussee else None,
                 ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF, CHASSE, *verif])
            for ph in phases]


SPEC = "/steering_and_suspension/alignment/system_information/specifications/"
FIXE = "Carrossage arrière non réglable (selon version) : -1°32' ± 30'."

SPECS = [
    *_m("Clubman", "R55", "cooper_clubman_(r55)/l4-1.6l_(n12)" + SPEC + "normal_position/page_1434/",
        "suspension de série et suspension sport (non surbaissée)", 12, 12, 25, 24, 12, 25, 12),
    *_m("Cooper", "R56", "cooper_s_(r56)/l4-1.6l_turbo_(n14)" + SPEC + "inspection_conditions/page_7508/",
        "suspension de série et suspension sport", 12, 10, 25, 24, 8, 20, 10),
    *_m("Convertible", "R57", "cooper_convertible_(r57)/l4-1.6l_(n12)" + SPEC + "alignment_settings/",
        "suspension de série", 12, 12, 30, 24, 12, 25, 12),
    *_m("Countryman", "R60", "cooper_countryman_(r60)/l4-1.6l_(n16)" + SPEC + "standard_suspension/",
        "suspension de série", 18, 12, 30, 20, 12, 25, None,
        verif=["Déviation de l'axe géométrique non relevée (bas du tableau masqué)."]),
    *_m("Cooper", "R50", "cooper_(r50)/l4-1.6l_(w10)" + SPEC + "inspection_conditions/page_10892/",
        "suspension de série", 18, 5, 25, 24, 8, 20, 10, verif=[FIXE]),
    *_m("Cooper", "R53", "cooper_s_(r53)/l4-1.6l_sc_(w11)" + SPEC + "inspection_conditions/page_10102/",
        "Cooper S, suspension de série", 18, 5, 25, 24, 8, 20, 10, verif=[FIXE]),
    *_m("Convertible", "R52", "cooper_s_(r53)/l4-1.6l_sc_(w11)" + SPEC + "inspection_conditions/page_10102/",
        "Cooper S (tableau commun R53 / R52)", 18, 5, 25, 24, 8, 20, 10, phases=("1",), variantes="Cooper S", verif=[FIXE]),
]

# ---------------- John Cooper Works (R55 / R56), manuel JCW Clubman 2011
JCW = "cooper_jcw_clubman_(r55)/l4-1.6l_turbo_(n18)" + SPEC + "normal_position/"
JCW_NOTE = ("Valeurs de réglage plus serrées : pincement total avant 12' ± 4', carrossage ± 5'. Tableau commun R55 / R56 "
            "John Cooper Works (manuel JCW Clubman) ; GP non couverte.")
for _modele in ("Clubman", "Cooper"):
    _gen = "R55" if _modele == "Clubman" else "R56"
    SPECS += _m(_modele, _gen, JCW + "page_869/", "John Cooper Works, suspension de série", 12, 12, 25, 24, 12, 25, 12,
                variantes="John Cooper Works", verif=[JCW_NOTE])
    for _s in _m(_modele, _gen, JCW + "page_870/", "John Cooper Works, suspension sport surbaissée", 12, 12, 25, 24, 12, 25,
                 12, variantes="John Cooper Works", verif=[JCW_NOTE]):
        object.__setattr__(_s, "carrossage_av", a(mn(0, -35), 25))
        object.__setattr__(_s, "carrossage_ar", a(mn(-2, 0), 25))
        SPECS.append(_s)

