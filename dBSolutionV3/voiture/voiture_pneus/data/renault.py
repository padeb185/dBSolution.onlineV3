# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Renault (y compris Renault Sport) : uniquement les pneus dont le modèle d'origine est cité
par une source. Renault ne publie pas de liste de pneus d'origine.

Marquage « R » : les pneus d'origine Renault portent sur le flanc un « R » qui indique qu'ils ont été choisis et
homologués par Renault (communiqués Goodyear Mégane E-Tech 2022 et Continental Renault 5 E-Tech 2025). Le code R
est reconnu dans les homologations (conseil.py) ; il n'est indiqué ici que lorsque la source le cite.
Sources consultées en décembre 2026 :
- Renault 5 E-Tech Electric (2024) : communiqué Continental du 06/06/2025 « EcoContact 6 Q R, 195/55 R18 93H XL ».
- Scénic E-Tech (2024) : fiches techniques Renault (France, Irlande) « 19" Michelin e-primacy 205/55 R19 97 H »,
  « 20" Michelin e-primacy 235/45 R20 100 H ».
- Mégane E-Tech Electric (2022) : communiqué Goodyear (EfficientGrip Performance 2 en 195/60R18,
  EfficientGrip Performance en 215/45R20, marquage R) ; indices 96H XL et 95T XL du tableau des pressions Renault
  (allopneus) et de la fiche EPREL. Le Vector 4Seasons Gen-3 (option toutes saisons dans les deux tailles) n'est pas
  repris : la source ne donne pas ses indices.
- Captur II (2019) : communiqué Goodyear (Tyrepress, novembre 2019) : EfficientGrip Performance 215/55 R18 95H et
  215/60 R17 96H.
- Renault Sport Mégane R.S. (2018, jantes 19") et Mégane R.S. Trophy (2018) : Bridgestone Potenza S001 245/35 R19
  93Y (communiqués Bridgestone, Tyrepress mars 2018).
- Mégane R.S. Trophy (2019) et Trophy-R : Bridgestone Potenza S007 développé pour Renault Sport (logo R.S.), dimension
  de référence 245/35 R19 (brochure Renault Mégane R.S. Trophy-R) ; 93Y XL (fiche EPREL Potenza S007 245/35 R19).
- Mégane III R.S. Trophy (2011, 265 ch) : Bridgestone Potenza RE050A 235/35 R19 (communiqué Bridgestone, Journal de
  l'Automobile, juin 2011) ; 91Y XL (catalogue Bridgestone, réf. 004597).
Non repris faute d'indices de charge et de vitesse sourcés : Clio IV R.S. 220 Trophy (Michelin Pilot Super Sport
205/40 R18 d'après le communiqué Renault) et Clio R.S. 200 (Dunlop Sport Maxx 205/40 R18). Les autres Renault ne sont
pas repris tant qu'une source ne nomme pas le pneu d'origine.

Format d'une ligne : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison>"
"""
from .abarth import analyser_abarth

HOMOLOGATION = "Monte d'origine (Renault)"
HOMOLOGATION_R = "R (Renault)"

LISTE = """
Renault 5 E-Tech Electric (2024) | CONTINENTAL | EcoContact 6 Q | 195/55 R 18 93 H XL R | ete
Renault Scénic E-Tech (2024) | MICHELIN | e.Primacy | 205/55 R 19 97 H | ete
Renault Scénic E-Tech (2024) | MICHELIN | e.Primacy | 235/45 R 20 100 H | ete
Renault Mégane E-Tech Electric (2022) | GOODYEAR | EfficientGrip Performance 2 | 195/60 R 18 96 H XL R | ete
Renault Mégane E-Tech Electric (2022) | GOODYEAR | EfficientGrip Performance | 215/45 R 20 95 T XL R | ete
Renault Captur II (2019) | GOODYEAR | EfficientGrip Performance | 215/55 R 18 95 H | ete
Renault Captur II (2019) | GOODYEAR | EfficientGrip Performance | 215/60 R 17 96 H | ete
Renault Sport Mégane R.S. (2018, jantes 19") | BRIDGESTONE | Potenza S001 | 245/35 R 19 93 Y | ete
Renault Sport Mégane R.S. Trophy (2018) | BRIDGESTONE | Potenza S001 | 245/35 R 19 93 Y | ete
Renault Sport Mégane R.S. Trophy (2019) | BRIDGESTONE | Potenza S007 | 245/35 R 19 93 Y XL | ete
Renault Sport Mégane R.S. Trophy-R | BRIDGESTONE | Potenza S007 | 245/35 R 19 93 Y XL | ete
Renault Sport Mégane III R.S. Trophy (2011) | BRIDGESTONE | Potenza RE050A | 235/35 R 19 91 Y XL | ete
"""


def pneus_renault():
    """Pneus de monte d'origine Renault au format du référentiel (+ « vehicules » : modèles Renault)."""
    res = {}
    for ligne in LISTE.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 5:
            continue
        modele, manufacturier, gamme, dimension, saison = champs
        d = analyser_abarth(dimension)
        if not d:
            continue
        d["homologation"] = HOMOLOGATION_R if "R" in d["marquages"].split() else HOMOLOGATION
        cle = (manufacturier, gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"],
               d["indice_charge"], d["indice_vitesse"])
        if cle in res:
            if modele not in res[cle]["vehicules"].split(" ; "):
                res[cle]["vehicules"] += f" ; {modele}"
            continue
        res[cle] = {"manufacturier": manufacturier, "nom_type": gamme, "type_pneus": saison, **d,
                    "vehicules": modele}
    return list(res.values())
