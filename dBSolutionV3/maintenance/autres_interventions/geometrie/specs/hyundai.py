# -*- coding: utf-8 -*-
"""
Hyundai — bulletin technique Hyundai Motor America 13-SS-001 « Alignment Specifications – 2013 MY » (janvier 2013),
déposé auprès de la NHTSA. Bulletin du marché nord-américain (millésime 2013) : équivalences européennes indiquées
pour chaque fiche et à confirmer. Les modèles plus récents renvoient au manuel d'atelier (non public).
Pincement par roue (« Toe, individual »), positif = pincé.
"""
from . import Spec, plage, pm

TSB_2013 = "https://static.nhtsa.gov/odi/tsbs/2013/SB-10065908-0699.pdf"
US = "Bulletin Hyundai Motor America 13-SS-001 (millésime 2013, marché nord-américain)."
LECTURE = "Couche texte du PDF partiellement illisible : valeurs relues, à contrôler sur le bulletin original."


def _h(modele, generation, phase, equivalence, carr_av, chasse, pinc_av, carr_ar, pinc_ar):
    return Spec("Hyundai", modele, generation, TSB_2013, phase=phase, remarques=f"{US} {equivalence}",
                carrossage_av=pm(carr_av, 0.5), carrossage_ar=pm(carr_ar, 0.5), chasse=pm(chasse, 0.5),
                pincement_av=pm(pinc_av, 0.1), pincement_ar=pinc_ar,
                a_verifier=["Version européenne : valeurs du bulletin nord-américain.", LECTURE])


SPECS = [
    # Elantra berline (MD)
    _h("Elantra", "MD", "1", "Fiche « Elantra Sedan and Coupe (UD/MD/JK) ».",
       -0.5, 4.24, 0.0, -1.5, pm(0.25, 0.15)),
    # i30 (GD) = Elantra GT aux États-Unis (millésime 2013 = première phase)
    _h("i30", "GD", "1", "Fiche « Elantra GT (GD) », équivalent nord-américain de l'i30 GD.",
       -0.5, 4.24, 0.06, -1.5, plage(0.05, 0.50, 0.25)),
    # ix35 (LM) = Tucson LM aux États-Unis
    *[_h("ix35", "LM", ph, "Fiche « Tucson (LM) », équivalent nord-américain de l'ix35.",
         -0.5, 4.02, 0.0, -1.0, pm(0.1, 0.1)) for ph in ("1", "2")],
    # Santa Fe (DM) = Santa Fe Sport (AN) / Santa Fe (NC) aux États-Unis
    _h("Santa Fe", "DM", "1", "Fiche « Santa Fe (AN/NC) », équivalent nord-américain du Santa Fe DM.",
       -0.5, 4.14, 0.05, -1.0, pm(0.1, 0.1)),
    # Veloster (FS)
    _h("Veloster", "FS", "1", "Fiche « Veloster (FS) ».",
       -0.5, 4.22, 0.05, -1.5, plage(0.05, 0.50, 0.25)),
]
