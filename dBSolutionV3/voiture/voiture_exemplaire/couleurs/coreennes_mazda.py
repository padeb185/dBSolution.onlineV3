# -*- coding: utf-8 -*-
"""
Hyundai, Kia et Mazda — listes PARTIELLES : seules les teintes citées dans des bulletins officiels publiés par la
NHTSA (extensions de garantie ou campagnes de reprise de peinture) ou dans une déclaration de Mazda.
  • Hyundai : bulletin TSB 26-BD-002H (extension de garantie Z05, peinture blanche), tableau « Applicable Vehicles » ;
    rapprochement des plateformes nord-américaines : Elantra UD → MD, Elantra ADA → AD, Santa Fe Sport AN → DM
    (à vérifier), Santa Fe TMA (2019) → TM phase 1, Santa Fe Hybrid TM HEV → TM phase 2 (versions hybrides),
    Tucson TL → TL, Palisade LX2 → LX2 ; Sonata LFA absente du référentiel.
  • Kia : campagne SC166 (juillet 2018), Stinger CK 2018 Sunset Yellow, code S7Y.
  • Mazda : code 46V de la Soul Red Crystal, cité par Mazda (Jacob Brown, Repairer Driven News, 9 juin 2017), teinte
    lancée sur le CX-5 2017 ; disponibilité sur les autres modèles non couverte.
Ces bulletins ne listent pas toutes les teintes des modèles : les autres couleurs restent à relever sur l'étiquette.
"""
from . import Cible, Couleur

HY = "https://static.nhtsa.gov/odi/tsbs/2026/MC-11032529-0001.pdf"
KIA = "https://static.nhtsa.gov/odi/tsbs/2018/MC-10143480-9999.pdf"
MAZDA = "https://www.repairerdrivennews.com/2017/06/09/mazdas-slick-new-soul-red-crystal-color-might-be-trickier-for-painters/"
PARTIEL = "Liste partielle : teinte citée dans un bulletin d'extension de garantie peinture (NHTSA)."


def _h(code, nom, teinte, finition, cible, annees, autres="", verif=None, rem=""):
    return Couleur("Hyundai", code, nom, teinte, finition, [cible], HY, annees=annees, autres_noms=autres,
                   remarques=(rem + " " if rem else "") + PARTIEL, a_verifier=verif or [])


COULEURS = [
    _h("W8", "Quartz White Pearl", "blanc_nacre", "nacree", Cible("Elantra", "MD"), (2015, 2016), "WW8",
       rem="Code publié « W8 ou WW8 ». Millésimes US 2015-2016 (UD)."),
    _h("W8", "Quartz White Pearl", "blanc_nacre", "nacree", Cible("Elantra", "AD"), (2017, 2018), "WW8",
       rem="Code publié « W8 ou WW8 ». Millésimes US 2017-2018 (ADA, usine HMMA)."),
    _h("W8", "Quartz White Pearl", "blanc_nacre", "nacree", Cible("Santa Fe", "TM", "1"), (2019, 2019), "WW8",
       rem="Code publié « W8 ou WW8 ». Millésime US 2019 (TMA)."),
    _h("SWP", "Frost White Pearl", "blanc_nacre", "nacree", Cible("Santa Fe", "DM"), (2017, 2018),
       verif=["Santa Fe Sport (AN, marché nord-américain) rapproché du Santa Fe DM."],
       rem="Millésimes US 2017-2018 (Santa Fe Sport)."),
    _h("PDW", "Dazzling White", "blanc", "non_precisee", Cible("Tucson", "TL"), (2017, 2021),
       rem="Millésimes US 2017-2021."),
    _h("WW2", "Cream White", "creme", "non_precisee", Cible("Tucson", "TL"), (2017, 2021),
       rem="Millésimes US 2017-2021."),
    _h("WW2", "Cream White", "creme", "non_precisee", Cible("Santa Fe", "TM", "2", r"[Hh]ybrid|HEV"), (2021, 2023),
       rem="Millésimes US 2021-2023 (Santa Fe Hybrid)."),
    _h("WC9", "Hyper White", "blanc", "non_precisee", Cible("Palisade", "LX2"), (2020, 2023),
       rem="Millésimes US 2020-2023."),
    Couleur("Kia", "S7Y", "Sunset Yellow", "jaune", "non_precisee", [Cible("Stinger", "CK", "1")], KIA,
            annees=(2018, 2018), remarques="Millésime US 2018. Liste partielle : teinte citée dans la campagne "
            "de reprise de peinture SC166 (NHTSA)."),
    Couleur("Mazda", "46V", "Soul Red Crystal Metallic", "rouge", "metallisee", [Cible("Mazda CX-5", "KF")], MAZDA,
            annees=(2017, None), remarques="Liste partielle : code cité par Mazda pour la Soul Red Crystal, lancée "
            "sur le CX-5 2017.", a_verifier=["Source : déclaration de Mazda rapportée par la presse spécialisée."]),
]
