# -*- coding: utf-8 -*-
"""
Kia — fiches « Pitstop » d'alignement publiées par Kia America et déposées auprès de la NHTSA (static.nhtsa.gov).
Bulletins du marché nord-américain : les versions européennes peuvent différer (le bulletin renvoie à KGIS pour la
mise à jour). Pincement par roue (positif = pincé) ; angle de pivot = « King-Pin Angle ».
"""
from . import Spec, limites, pm

EV6 = "https://static.nhtsa.gov/odi/tsbs/2022/MC-10208226-0001.pdf"        # PS722, février 2022, EV6 (CV) 2022MY
K5 = "https://static.nhtsa.gov/odi/tsbs/2020/MC-10177737-0001.pdf"         # PS670, juillet 2020, K5 (DL3A) 2021MY+
SORENTO = "https://static.nhtsa.gov/odi/tsbs/2020/MC-10183324-0001.pdf"    # PS681, novembre 2020, Sorento (MQ4a) 2021MY
TELLURIDE = "https://static.nhtsa.gov/odi/tsbs/2019/MC-10160614-0001.pdf"  # PS606, mai 2019, Telluride (ON) 2020MY
SORENTO_UM = "https://static.nhtsa.gov/odi/tsbs/2015/MC-10089907-5448.pdf" # PS378, janvier 2015, Sorento (UMa) 2016MY
OPTIMA_JF = "https://static.nhtsa.gov/odi/tsbs/2015/MC-10089042-5448.pdf"  # PS438, octobre 2015, Optima (JFa) 2016MY+
US = "Bulletin Kia America (marché nord-américain)."
EUROPE = "Version européenne : valeurs du bulletin nord-américain, à confirmer sur la documentation Kia (KGIS)."

SPECS = [
    Spec("Kia", "EV6", "CV", EV6, phase="1", remarques=US + " Bulletin pour le millésime 2022.",
         carrossage_av=pm(-0.5, 0.5), carrossage_ar=pm(-1.0, 0.5), chasse=pm(5.26, 0.5),
         pincement_av=pm(0.05, 0.1), pincement_ar=pm(0.1, 0.1), poussee=limites(0.1), angle_pivot=pm(13.59, 0.5),
         a_verifier=[EUROPE]),
    Spec("Kia", "K5 / Optima", "DL3", K5, phase="1", remarques=US + " Millésimes 2021 et suivants.",
         carrossage_av=pm(-0.5, 0.5), carrossage_ar=pm(-1.0, 0.5), chasse=pm(5.0, 0.5),
         pincement_av=pm(0.06, 0.1), pincement_ar=pm(0.085, 0.1), angle_pivot=pm(14.5, 0.5)),
    Spec("Kia", "Sorento", "MQ4", SORENTO, phase="1", remarques=US + " Millésime 2021 (Sorento MQ4a).",
         carrossage_av=pm(-0.5, 0.5), carrossage_ar=pm(-1.0, 0.5), chasse=pm(4.23, 0.5),
         pincement_av=pm(0.05, 0.1), pincement_ar=pm(0.1, 0.1), angle_pivot=pm(13.8, 0.5),
         a_verifier=[EUROPE, "Hybride (MQ4 KH) citée par le bulletin sans tableau propre."]),
    Spec("Kia", "Telluride", "ON", TELLURIDE, phase="1", remarques=US + " Millésime 2020.",
         carrossage_av=pm(-0.5, 0.5), carrossage_ar=pm(-1.2, 0.5), chasse=pm(4.26, 0.5),
         pincement_av=pm(0.05, 0.1), pincement_ar=pm(0.1, 0.1)),
    Spec("Kia", "Sorento", "UM", SORENTO_UM, phase="1", remarques=US + " Millésime 2016 (Sorento UMa). Angle de pivot et "
         "angle de poussée non publiés.",
         carrossage_av=pm(-0.5, 0.5), carrossage_ar=pm(-1.0, 0.5), chasse=pm(4.38, 0.5),
         pincement_av=pm(0.05, 0.1), pincement_ar=pm(0.1, 0.1), a_verifier=[EUROPE]),
    Spec("Kia", "Optima", "JF", OPTIMA_JF, phase="1", remarques=US + " Millésimes 2016 et suivants (Optima JFa) ; le bulletin "
         "corrige les valeurs alors erronées de KGIS. Angle de pivot et angle de poussée non publiés.",
         carrossage_av=pm(-0.5, 0.5), carrossage_ar=pm(-1.0, 0.5), chasse=pm(4.68, 0.5),
         pincement_av=pm(0.0, 0.1), pincement_ar=pm(0.085, 0.1),
         a_verifier=[EUROPE, "Hybride rechargeable et break non cités par le bulletin."]),
]
