# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Abarth : uniquement les pneus dont le modèle d'origine est cité par une source.

Abarth (Stellantis) ne publie pas de liste officielle de pneus comme BMW ou MINI, et ses pneus d'origine ne portent
pas de marquage d'homologation sur le flanc. Une ligne n'est donc reprise que si une source nomme le pneu monté
d'origine ; les indices de charge et de vitesse viennent du catalogue du manufacturier pour cette dimension.
Sources consultées en décembre 2026 :
- Abarth 600e (Turismo, Scorpionissima / Competizione) : fiche technique Stellantis Media
  (www.media.stellantis.com/it-it/download-model-document/198) « Michelin Tyres PILOT SPORT EV 225/40 R20 » ;
  Michelin Pilot Sport EV 225/40 R20 94V XL (EAN 3528705161170, EPREL 1501124). La fiche cite aussi des pneus
  « Eco » sans en donner la marque ni la dimension : non repris.
- Abarth 500e et 500e Turismo (type 332) : Bridgestone Potenza Sport 205/40 R18 86H XL, indiqué
  « OE: Fiat 500 Abarth (332) » (EAN 3286342854618) ; dimension et indices confirmés par le catalogue Michelin
  par véhicule (Abarth 500e Turismo : 205/40R18 86H).
- Abarth 595 Momento (série limitée Japon, 2021) : Pirelli P Zero Nero 205/40R17 (communiqué repris par
  Car Watch / Impress, mars 2021) ; Pirelli P Zero Nero 205/40 ZR17 84W XL (EAN 8019227142419).
Les autres Abarth (595 / 695, 124 Spider, Punto…) ne sont pas repris : les fiches Stellantis donnent seulement la
dimension (16" 195/45, 17" 205/40 pour la 595 de 2016), sans le pneu d'origine.

Format d'une ligne : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison>"
"""
import re

HOMOLOGATION = "Monte d'origine (Abarth)"

LISTE = """
Abarth 600e Turismo | MICHELIN | Pilot Sport EV | 225/40 R 20 94 V XL | ete
Abarth 600e Scorpionissima / Competizione | MICHELIN | Pilot Sport EV | 225/40 R 20 94 V XL | ete
Abarth 500e | BRIDGESTONE | Potenza Sport | 205/40 R 18 86 H XL | ete
Abarth 500e Turismo | BRIDGESTONE | Potenza Sport | 205/40 R 18 86 H XL | ete
Abarth 595 Momento (série limitée Japon 2021) | PIRELLI | P Zero Nero | 205/40 ZR 17 84 W XL | ete
"""

RE_PNEU = re.compile(r"^(\d{3})/(\d{2})\s*(Z?)R\s*(\d{2})\s+(\d{2,3})\s*([A-Z])\b\s*(.*)$")


def analyser_abarth(dimension):
    """'205/40 ZR 17 84 W XL' → champs du référentiel ; None si la dimension n'est pas reconnue."""
    m = RE_PNEU.match(dimension.strip())
    if not m:
        return None
    largeur, serie, zr, jante, charge, vitesse, reste = m.groups()
    marquages = reste.split() + (["ZR"] if zr else [])
    return {
        "pneus_largeur": largeur, "pneus_hauteur": serie, "pneus_jante": jante,
        "indice_charge": charge, "indice_vitesse": vitesse,
        "numero_oem": "", "homologation": HOMOLOGATION,
        "marquages": " ".join(dict.fromkeys(marquages)),
    }


def pneus_abarth():
    """Pneus de monte d'origine Abarth au format du référentiel (+ « vehicules » : modèles Abarth)."""
    res = {}
    for ligne in LISTE.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 5:
            continue
        modele, manufacturier, gamme, dimension, saison = champs
        d = analyser_abarth(dimension)
        if not d:
            continue
        cle = (manufacturier, gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"],
               d["indice_charge"], d["indice_vitesse"])
        if cle in res:
            res[cle]["vehicules"] += f" ; {modele}"
            continue
        res[cle] = {"manufacturier": manufacturier, "nom_type": gamme, "type_pneus": saison, **d,
                    "vehicules": modele}
    return list(res.values())
