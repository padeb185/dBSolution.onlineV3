# -*- coding: utf-8 -*-
"""
Mitsubishi — bulletin Mitsubishi Motors North America TSB-19-33-006 (juillet 2019) « Correction to toe-in value of
front wheel alignment », déposé auprès de la NHTSA : tableau « Service Specifications » du train avant de l'Eclipse
Cross 2018-2019, relu sur la page du bulletin. Carrossage et chasse réglés en usine, non réglables.
Le bulletin SUPPRIME l'angle de pincement par roue du manuel et ne garde que la cote en millimètres
(1 ± 2 mm au centre de la bande de roulement) : aucun angle de pincement n'est donc repris ici.
"""
from . import Spec, pm

TSB_19_33_006 = "https://static.nhtsa.gov/odi/tsbs/2019/MC-10163700-9999.pdf"

SPECS = [
    Spec("Mitsubishi", "Eclipse Cross", "GK", TSB_19_33_006, phase="1",
         remarques="Bulletin Mitsubishi Motors North America TSB-19-33-006 (millésimes 2018-2019). Train avant "
                   "uniquement. Pincement avant : 1 ± 2 mm (total, au centre de la bande de roulement), sans angle publié.",
         carrossage_av=pm(0.25, 0.5), chasse=pm(2.5, 0.75), angle_pivot=pm(13.0, 1.5),
         ecart_carrossage_av="0.50", ecart_chasse="0.50",
         a_verifier=["Version européenne : valeurs du bulletin nord-américain, à confirmer.",
                     "Valeurs arrière non publiées par le bulletin."]),
]
