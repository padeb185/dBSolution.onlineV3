# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Peugeot : uniquement les pneus dont le modèle d'origine est cité par une source.

Peugeot ne publie pas de liste de pneus d'origine (pas d'équivalent des listes BMW / MINI). Goodyear indique que ses
pneus d'origine Peugeot portent le marquage « PE » sur le flanc (goodyear.eu, page Peugeot OE Tyres), sans publier
la liste des dimensions : le code PE est donc reconnu dans les homologations (conseil.py), sans ligne ici.
Sources consultées en décembre 2026 :
- Peugeot 3008 / E-3008 (2024, Europe) : communiqué Michelin du 15/03/2024 « Michelin fournisseur exclusif des
  nouveaux Peugeot 3008 et E-3008 pour le marché européen » : MICHELIN e.Primacy 235/50 R 20 104V,
  235/55 R 19 105V, 225/55 R 19 103V ; MICHELIN CrossClimate 2 SUV (toutes saisons) 225/55 R 19 103V,
  235/55 R 19 105V. Le Pilot Sport 4 SUV n'équipe que les véhicules vendus hors d'Europe : non repris.
- Peugeot 508 / 508 SW Peugeot Sport Engineered (PSE, 2020-2023) : communiqué Stellantis Media (lancement de la
  508 PSE) « 20-inch alloy wheels fitted with Michelin Pilot Sport 4S tyres » ; dimension 245/35 R 20 95Y du
  catalogue Michelin par véhicule (508 II PSE) ; Michelin Pilot Sport 4 S 245/35 ZR20 (95Y) XL (fiche EPREL).
- Peugeot E-208 GTi (2026) : communiqués Stellantis Media du 12/06/2026 (ouverture des commandes) et peugeot.co.uk :
  jantes 18" et pneus 215/40 R18, Michelin Pilot Sport 4S de série, Hankook Ventus S1 evo3 en option sans
  supplément ; Michelin Pilot Sport 4 S 215/40 ZR18 (89Y) XL (fiche EPREL 1850113), Hankook Ventus S1 evo3 K127
  215/40 R18 89Y XL (catalogue Hankook, réf. 1035240). Les Michelin Pilot Sport Cup 2 annoncés à la présentation de
  juin 2025 ne sont pas repris : les communiqués de commercialisation citent le Pilot Sport 4S.
- Peugeot 308 GTi 270 by Peugeot Sport (2015) : communiqué Stellantis Media « 308 GTi by PEUGEOT SPORT, the ultimate
  hot hatch » : jantes 19" Carbone et Michelin Pilot Super Sport 235/35 R19 ; indices 91Y d'après le catalogue
  Michelin par véhicule (michelin.com.au, 308 GTi 235/35R19 91Y, dimension XL). Consulté le 23/12/2026.
- Peugeot 208 GTi 30th (2014) : communiqué Stellantis Media « 208 GTi 30th anniversary special edition » : Michelin
  Pilot Super Sport 205/40 ZR 18 ; indices 86Y XL d'après le catalogue Michelin par véhicule (michelin.co.uk,
  208 GTi 1.6 THP 208, 205/40 R 18 86Y). Consulté le 23/12/2026.
Les autres Peugeot ne sont pas repris tant qu'une source ne nomme pas le pneu d'origine.

Format d'une ligne : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison>"
"""
from .abarth import analyser_abarth

HOMOLOGATION = "Monte d'origine (Peugeot)"

LISTE = """
Peugeot 3008 / E-3008 (2024) | MICHELIN | e.Primacy | 235/50 R 20 104 V | ete
Peugeot 3008 / E-3008 (2024) | MICHELIN | e.Primacy | 235/55 R 19 105 V | ete
Peugeot 3008 / E-3008 (2024) | MICHELIN | e.Primacy | 225/55 R 19 103 V | ete
Peugeot 3008 / E-3008 (2024) | MICHELIN | CrossClimate 2 SUV | 225/55 R 19 103 V | 4saisons
Peugeot 3008 / E-3008 (2024) | MICHELIN | CrossClimate 2 SUV | 235/55 R 19 105 V | 4saisons
Peugeot 508 / 508 SW PSE | MICHELIN | Pilot Sport 4 S | 245/35 ZR 20 95 Y XL | ete
Peugeot E-208 GTi (2026) | MICHELIN | Pilot Sport 4 S | 215/40 ZR 18 89 Y XL | ete
Peugeot E-208 GTi (2026, option) | HANKOOK | Ventus S1 evo3 | 215/40 R 18 89 Y XL | ete
Peugeot 308 GTi 270 by Peugeot Sport (2015-2020) | MICHELIN | Pilot Super Sport | 235/35 ZR 19 91 Y XL | ete
Peugeot 208 GTi 30th (2014) | MICHELIN | Pilot Super Sport | 205/40 ZR 18 86 Y XL | ete
"""


def pneus_peugeot():
    """Pneus de monte d'origine Peugeot au format du référentiel (+ « vehicules » : modèles Peugeot)."""
    res = {}
    for ligne in LISTE.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 5:
            continue
        modele, manufacturier, gamme, dimension, saison = champs
        d = analyser_abarth(dimension)
        if not d:
            continue
        d["homologation"] = HOMOLOGATION
        cle = (manufacturier, gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"],
               d["indice_charge"], d["indice_vitesse"])
        if cle in res:
            if modele not in res[cle]["vehicules"].split(" ; "):
                res[cle]["vehicules"] += f" ; {modele}"
            continue
        res[cle] = {"manufacturier": manufacturier, "nom_type": gamme, "type_pneus": saison, **d,
                    "vehicules": modele}
    return list(res.values())
