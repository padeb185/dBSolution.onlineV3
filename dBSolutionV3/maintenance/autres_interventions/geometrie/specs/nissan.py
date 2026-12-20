# -*- coding: utf-8 -*-
"""
Nissan — bulletins Nissan North America « Revised Wheel Alignment Specifications » déposés auprès de la NHTSA :
  • NTB17-040b (24 septembre 2018) : LEAF (ZE0), Rogue (T32 = X-Trail T32), Versa Note (E12 = Note E12) ;
  • NTB16-115a (20 avril 2018) : 370Z (Z34), Juke (F15), Rogue Sport (J11 = Qashqai J11).
Tableaux relus sur les pages du bulletin (images). Valeurs « à vide » (unladen : pleins faits, roue de secours,
cric et outillage en place). Le bulletin donne le pincement TOTAL (« Total toe-in ») ; il est divisé par deux ici pour
obtenir la valeur par roue (positif = pincé). Écart G/D : « LH and RH difference ».
"""
from decimal import Decimal

from . import Spec, plage

NTB17_040B = "https://static.nhtsa.gov/odi/tsbs/2018/MC-10145551-9999.pdf"
NTB16_115A = "https://static.nhtsa.gov/odi/tsbs/2018/MC-10138225-9999.pdf"
US = "Bulletin Nissan North America (marché nord-américain), valeurs à vide ; pincement total divisé par deux."
EUROPE = "Version européenne : valeurs du bulletin nord-américain, à confirmer sur la documentation Nissan."


def p(mini, nominal, maxi):
    return plage(mini, maxi, nominal)


def roue(mini, nominal, maxi):
    """Pincement total → par roue."""
    d = Decimal(2)
    return plage(Decimal(str(mini)) / d, Decimal(str(maxi)) / d, Decimal(str(nominal)) / d)


def _n(modele, generation, phase, source, remarques, a_verifier=(EUROPE,), **kw):
    return Spec("Nissan", modele, generation, source, phase=phase, remarques=f"{US} {remarques}",
                a_verifier=list(a_verifier), **kw)


# Rogue / X-Trail T32 : avant (2 rangs, jante 17") et arrière, traction ou 4x4
_T32_AV_CARR_2WD = p(-1.45, -0.62, 0.21)
_T32_AV_CARR_4WD = p(-1.31, -0.48, 0.35)
_T32_PINC_AV = roue(-0.08, 0.12, 0.32)
_T32_PINC_AR = roue(0.03, 0.33, 0.63)
_T32_KPI_2WD = p(11.10, 11.85, 12.60)
_T32_KPI_4WD = p(10.91, 11.66, 12.41)
_T32_NOTE = ("Millésimes 2016-2017. Chasse pour jante 17\" (18\" : nominal 5,77° en traction, 19\" : 5,80° ; 4x4 19\" : 5,68°). "
             "Pincement arrière non réglable.")

SPECS = [
    # ---------------- LEAF ZE0 (bulletin 2016-2017 = Leaf 30 kWh)
    _n("Leaf", "ZE0", "1", NTB17_040B, "Millésimes 2016-2017 (30 kWh) ; carrossage arrière identique en 205/55 R16 et 215/50 R17.",
       carrossage_av=p(-1.325, -0.50, 0.325), chasse=p(4.18, 5.08, 5.98), angle_pivot=p(11.42, 12.17, 12.92),
       pincement_av=roue(-0.20, 0.00, 0.20), carrossage_ar=p(-2.17, -1.42, -0.67), pincement_ar=roue(0.17, 0.50, 0.83),
       ecart_carrossage_av="0.80", ecart_chasse="0.80",
       a_verifier=[EUROPE, "Leaf 24 kWh (2011-2015) : valeurs du bulletin 2016-2017, à confirmer."]),

    # ---------------- X-Trail T32 (Rogue T32 aux États-Unis)
    _n("X-Trail", "T32", "1", NTB17_040B, _T32_NOTE, libelle="traction (2WD)",
       carrossage_av=_T32_AV_CARR_2WD, chasse=p(4.86, 5.76, 6.66), angle_pivot=_T32_KPI_2WD, pincement_av=_T32_PINC_AV,
       carrossage_ar=p(-1.82, -0.92, -0.02), pincement_ar=_T32_PINC_AR, ecart_carrossage_av="0.60", ecart_chasse="0.60",
       a_verifier=[EUROPE, "Rogue T32 nord-américain (moteur 2.5 essence) : X-Trail européen à confirmer."]),
    _n("X-Trail", "T32", "1", NTB17_040B, _T32_NOTE, libelle="4x4 (AWD)",
       carrossage_av=_T32_AV_CARR_4WD, chasse=p(4.70, 5.60, 6.50), angle_pivot=_T32_KPI_4WD, pincement_av=_T32_PINC_AV,
       carrossage_ar=p(-1.48, -0.58, 0.32), pincement_ar=_T32_PINC_AR, ecart_carrossage_av="0.60", ecart_chasse="0.60",
       a_verifier=[EUROPE, "Rogue T32 nord-américain (moteur 2.5 essence) : X-Trail européen à confirmer."]),

    # ---------------- Note E12 (Versa Note aux États-Unis)
    _n("Note", "E12", "1", NTB17_040B, "Millésimes 2016-2018. Pincement arrière non réglable.",
       carrossage_av=p(-0.90, -0.08, 0.74), chasse=p(2.85, 3.75, 4.65), angle_pivot=p(11.00, 11.75, 12.50),
       pincement_av=roue(-0.20, 0.08, 0.36), carrossage_ar=p(-1.92, -1.42, -0.92), pincement_ar=roue(-0.25, 0.17, 0.58),
       ecart_carrossage_av="0.825", ecart_chasse="0.825",
       a_verifier=[EUROPE, "Versa Note produite au Mexique ; Note E12 européenne produite à Sunderland."]),

    # ---------------- Qashqai J11 (Rogue Sport aux États-Unis) — avant uniquement
    *[_n("Qashqai", "J11", ph, NTB16_115A, "Rogue Sport millésimes 2017-2018 ; valeurs arrière non publiées par le bulletin.",
         carrossage_av=p(-1.25, -0.50, 0.25), chasse=p(4.84, 5.58, 6.33), angle_pivot=p(10.84, 11.58, 12.33),
         pincement_av=roue(-0.08, 0.13, 0.34), ecart_carrossage_av="0.58", ecart_chasse="0.58",
         a_verifier=[EUROPE, "Rogue Sport nord-américain (2.0 essence) : Qashqai européen à confirmer."])
      for ph in ("1", "2")],

    # ---------------- Juke F15 (bulletin 2017, Nismo compris) — avant uniquement
    *[_n("Juke", "F15", ph, NTB16_115A, "Millésime 2017 (Nismo compris) ; valeurs arrière non publiées par le bulletin.",
         libelle=lib, carrossage_av=p(-1.16, -0.42, 0.33), chasse=chasse, angle_pivot=p(10.67, 11.42, 12.16),
         pincement_av=roue(-0.05, 0.17, 0.38), ecart_carrossage_av="0.75", ecart_chasse="0.75",
         a_verifier=[EUROPE] + (["Phase 1 (2010-2014) : valeurs du bulletin 2017, à confirmer."] if ph == "1" else []))
      for ph in ("1", "2")
      for lib, chasse in (("traction (2WD)", p(3.75, 4.50, 5.25)), ("4x4 (AWD)", p(3.84, 4.58, 5.33)))],

    # ---------------- 370Z Z34 (bulletin 2016) — avant uniquement
    _n("370Z", "Z34", "1", NTB16_115A, "Millésime 2016, version normale ; valeurs arrière non publiées par le bulletin.",
       exclure=r"\b344\b",
       carrossage_av=p(-1.41, -0.67, 0.08), chasse=p(4.42, 5.17, 5.91), angle_pivot=p(6.92, 7.67, 8.41),
       pincement_av=roue(0.00, 0.17, 0.33), ecart_carrossage_av="0.55", ecart_chasse="0.65",
       a_verifier=[EUROPE, "Pincement intitulé « par roue » dans le bulletin mais correspondant au pincement total "
                           "(2 mm) : retenu comme total."]),
    _n("370Z", "Z34", "1", NTB16_115A, "Millésime 2016, version NISMO ; valeurs arrière non publiées par le bulletin.",
       libelle="NISMO", variantes=r"\b344\b",
       carrossage_av=p(-1.50, -0.75, 0.00), chasse=p(4.50, 5.25, 6.00), angle_pivot=p(7.00, 7.75, 8.50),
       pincement_av=roue(0.00, 0.17, 0.33), ecart_carrossage_av="0.55", ecart_chasse="0.65",
       a_verifier=[EUROPE, "Pincement intitulé « par roue » dans le bulletin mais correspondant au pincement total "
                           "(2 mm) : retenu comme total."]),
]
