# -*- coding: utf-8 -*-
"""
Daewoo — valeurs des manuels d'atelier Daewoo nord-américains (texte) publiés par workshop-manuals.com : source
secondaire, « à vérifier ». Pincement « at each wheel » (par roue), mesuré avec deux personnes à bord.
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/daewoo/"
VERIF = ("Source secondaire : manuel d'atelier Daewoo nord-américain (workshop-manuals.com) ; à contrôler sur la "
         "documentation constructeur pour les versions européennes.")
_AL = "/steering_and_suspension/alignment/system_information/specifications/"
_E = dict(ecart_carrossage_av="1.00", ecart_carrossage_ar="0.50", ecart_chasse="1.00", ecart_pincement_ar="0.25")


def mn(minutes):
    return (Decimal(str(minutes)) / 60).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal_min, tol_min):
    n, t = Decimal(str(nominal_min)), Decimal(str(tol_min))
    return (mn(n - t), mn(n), mn(n + t))


def r(mini, maxi):
    """Plage publiée « de … à … » en minutes ; nominal au milieu."""
    mi, ma = Decimal(str(mini)), Decimal(str(maxi))
    return (mn(mi), mn((mi + ma) / 2), mn(ma))


SPECS = [
    Spec("Daewoo", "Lanos", "KLAT", WM + "lanos_s_sedan/l4-1.6l_dohc_d-tec_mfi" + _AL, libelle="direction assistée",
         carrossage_av=r(-70, 20), carrossage_ar=r(-130, -70), chasse=r(105, 225), pincement_av=r(-10, 10),
         pincement_ar=r(-10, 40), **_E,
         remarques="Plages publiées (nominal = milieu) : carrossage avant -1°10' à +20', arrière -2°10' à -1°10', chasse "
                   "1°45' à 3°45' (direction manuelle : 30' à 2°30'), pincement par roue avant -10' à +10', arrière -10' "
                   "à +40'. Mesuré avec deux personnes à bord.",
         a_verifier=[VERIF, "Nominal pris au milieu de la plage publiée ; direction manuelle : chasse en remarques."]),
    Spec("Daewoo", "Nubira", "J150", WM + "nubira_se_sedan/l4-2.0l_dohc_d-tec_mfi" + _AL, libelle="berline, break",
         carrossage_av=a(-24, 45), carrossage_ar=a(-50, 45), chasse=a(180, 45), pincement_av=a(0, 10),
         pincement_ar=a(7, 10), **_E,
         remarques="Pincement par roue avant 0° ± 10', arrière 0°07' ± 10'. Mesuré avec deux personnes à bord.",
         a_verifier=[VERIF]),
    Spec("Daewoo", "Leganza", "V100", WM + "leganza_se/l4-2.2l_dohc_d-tec_mfi" + _AL, libelle="berline",
         carrossage_av=a(-12, 60), carrossage_ar=a(-48, 60), chasse=a(180, 60), pincement_av=a(-6, 4.8),
         pincement_ar=a(9.6, 4.8), **_E,
         remarques="Pincement par roue avant -6' ± 4,8' (ouverture), arrière 9,6' ± 4,8'. Mesuré avec deux personnes à "
                   "bord.",
         a_verifier=[VERIF]),
]
