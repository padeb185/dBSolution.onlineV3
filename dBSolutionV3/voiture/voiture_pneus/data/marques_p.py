# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine des marques en P à S non couvertes ailleurs : uniquement les pneus dont le manufacturier, la
gamme et la dimension avec indices sont cités par une source (communiqué du manufacturier, presse spécialisée, catalogue
du manufacturier avec marquage constructeur).
Sources consultées en décembre 2026 :
- Pagani Utopia (2022 →) : Pirelli P Zero Corsa spécifique (silhouette de la voiture sur le flanc), 265/35ZR21 avant et
  325/30ZR22 arrière (communiqué Pirelli, 13/09/2022 ; Tyrepress) ; indices 101Y XL / (108Y) XL et marquage « PAGANI HP »
  du catalogue Pirelli par dimension.
- Subaru Impreza (Amérique du Nord, 2024) : Yokohama Avid S34 P225/40R18 88V (communiqué Yokohama, 21/04/2023).
- Subaru Crosstrek Wilderness (Amérique du Nord, 2023) : Yokohama Geolandar A/T G015 225/60R17 99T (communiqué
  Yokohama Europe).
Non repris : Rolls-Royce Spectre / Cullinan (catalogue sans dimension d'origine), Subaru WRX STI 2014 (Advan Sport V105,
dimension non relevée), Outback 2026 (Dunlop GrandTrek PT20) et WRX tS (Potenza S007) sans dimension publiée ;
autres Subaru déjà dans marques_diverses.py ; Peugeot, Polestar, Porsche, Renault, Rivian, SEAT, Skoda, smart, Suzuki
(fichiers dédiés ou marques_diverses.py).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"PAG": "PAGANI HP (Pagani)", "": "Monte d'origine (Subaru)"}

LISTE = """
Pagani Utopia (avant) | PIRELLI | P Zero Corsa | 265/35 ZR 21 101 Y XL | ete | PAG
Pagani Utopia (arrière) | PIRELLI | P Zero Corsa | 325/30 ZR 22 108 Y XL | ete | PAG
Subaru Impreza (2024, Amérique du Nord) | YOKOHAMA | Avid S34 | 225/40 R 18 88 V | 4saisons |
Subaru Crosstrek Wilderness (2023, Amérique du Nord) | YOKOHAMA | Geolandar A/T G015 | 225/60 R 17 99 T | 4saisons |
"""


def pneus_marques_p():
    res = construire(LISTE, HOMOLOGATIONS)
    for d in res:
        d["marquages"] = " ".join(m for m in d["marquages"].split() if m != "PAG")
        if d["homologation"].startswith("PAGANI"):
            d["marquages"] = (d["marquages"] + " PAGANI HP").strip()
    return res
