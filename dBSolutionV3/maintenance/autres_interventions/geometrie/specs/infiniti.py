# -*- coding: utf-8 -*-
"""
Infiniti — bulletin Infiniti ITB16-046a « Revised Wheel Alignment Specifications » (20 avril 2018), déposé auprès de
la NHTSA. Bulletin du marché nord-américain (millésimes 2016-2018), valeurs « à vide » (unladen : pleins faits,
roue de secours et outillage en place). Le bulletin publie le pincement TOTAL avant ; il est divisé par deux ici pour
obtenir la valeur par roue (positif = pincé). Carrossage, chasse et angle de pivot ne sont publiés que pour les Q50
à transmission intégrale du marché nord-américain (2.0 turbo et VR30DDTT), absentes de la gamme européenne : ils ne
sont donc pas repris. Les tableaux arrière (QX30) sont des images non lisibles dans la source.
"""
from decimal import Decimal

from . import Spec, plage

ITB16_046A = "https://static.nhtsa.gov/odi/tsbs/2018/MC-10138254-9999.pdf"
US = "Bulletin Infiniti ITB16-046a (marché nord-américain), valeurs à vide ; pincement total avant divisé par deux."
EUROPE = "Version européenne (moteurs Mercedes-Benz, diesel) : valeurs du bulletin nord-américain, à confirmer."


def _par_roue(mini, nominal, maxi):
    """Pincement total (min, nominal, max) → plage par roue."""
    d = Decimal(2)
    return plage(Decimal(str(mini)) / d, Decimal(str(maxi)) / d, Decimal(str(nominal)) / d)


PINC_V37 = _par_roue(-0.04, 0.17, 0.38)     # Q50 / Q60 : Out 0.04° … In 0.17° … In 0.38° (total)


def _i(modele, generation, phase, pincement_av, millesimes, a_verifier=(EUROPE,)):
    return Spec("Infiniti", modele, generation, ITB16_046A, phase=phase,
                remarques=f"{US} Millésimes {millesimes}.", pincement_av=pincement_av, a_verifier=list(a_verifier))


SPECS = [
    # Q50 (V37) : toutes versions 2016-2018 (2.0 turbo, VR30DDTT, hybride, propulsion et intégrale) même pincement
    _i("Q50", "V37", "1", PINC_V37, "2016-2017"),
    _i("Q50", "V37", "2", PINC_V37, "2018"),
    # Q60 coupé (CV37)
    _i("Q60", "CV37", "1", PINC_V37, "2017-2018"),
    # Q70 (Y51) : nominal total 0.13° en 2016-2017, 0.12° en 2018
    _i("Q70", "Y51", "2", _par_roue(-0.08, 0.13, 0.33), "2016-2017 (nominal total 0.12° en 2018)"),
    # QX50 (J50)
    _i("QX50", "J50", "2", _par_roue(-0.12, 0.08, 0.28), "2016-2017"),
    # QX30 (H15)
    _i("QX30", "H15", "1", _par_roue(0.02, 0.23, 0.44), "2017-2018",
       a_verifier=[EUROPE, "Valeurs arrière publiées en image dans le bulletin, non reprises."]),
]
