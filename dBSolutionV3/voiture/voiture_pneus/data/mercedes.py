# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Mercedes-Benz et sous-marques (Mercedes-AMG, Mercedes-EQ ; Mercedes-Maybach via le code MO) :
uniquement les pneus dont l'homologation d'origine est publiée par le manufacturier. Mercedes-Benz ne publie pas de
liste de pneus par modèle ; les pneus homologués portent le marquage MO (Mercedes-Benz Original), MO1 / MO1A
(Mercedes-AMG), MOE (runflat), déjà reconnus dans conseil.py.
Sources consultées en décembre 2026 (communiqués de presse des manufacturiers) :
- Continental, 31/01/2024 : Classe E (W214), EcoContact 6 Q * MO (7 tailles) et WinterContact TS 860 S * MO (5 tailles).
- Continental, 02/10/2025 : GLE et GLS, EcoContact 6 Q MO (9 tailles, sans répartition entre les deux modèles).
- Continental, 09/02/2023 : GLC (X254), EcoContact 6 Q (5 tailles), WinterContact TS 850 P (3 tailles) ; le ProContact GX
  (toutes saisons, États-Unis uniquement) n'est pas repris.
- Continental, 19/05/2022 : Classe C (W206), PremiumContact 6 (18") et EcoContact 6 (17").
- Continental, 16/02/2022 : EQA, EcoContact 6 (3 tailles) et WinterContact TS 850 P.
- Continental, 23/06/2022 : EQB, EcoContact 6 et WinterContact TS 850 P SSR (runflat).
- Continental, 22/08/2022 : Mercedes-AMG C 43, SportContact 7 245/45 ZR 18 FR 100Y XL.
- Continental, 19/11/2026 : Mercedes-AMG CLA électrique, SportContact 7 MO1 / MO1A (6 tailles, ContiSilent).
- Michelin (page partenariat Mercedes-AMG) : Mercedes-AMG GT 63 Coupé (C192), Pilot Sport S 5 MO1,
  avant 295/30 ZR 21 (102Y) XL, arrière HL 305/30 ZR 21 (107Y) XL.
- Hankook, 12/04/2022 (« Hankook tires as original equipment for the luxury class of a premium car manufacturer ») :
  Classe S (W223), Ventus S1 evo 3 (K127) MO 255/50 R18 106Y XL, 255/45 R19 104Y XL, 285/40 R19 107Y XL (essieu arrière
  seulement) ; Winter i*cept evo 2 (W320) MO 255/50 R18 106V XL et 255/45 R19 104V XL. Non repris : versions runflat MOE
  (K127B, W320B), les deux tailles été 255/50 R18 et 255/45 R19 déjà présentes au catalogue Hankook du référentiel
  avec leur marquage MO (une ligne ici créerait un doublon), et Ventus S1 noble 2 toutes saisons (Amérique du Nord seulement).
Le marquage MO n'est indiqué que lorsque le communiqué le cite ; sinon l'homologation est « Monte d'origine ».

Format d'une ligne : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <homologation>"
(<homologation> : MO, MO1, MO1A, *MO (étoile BMW + MO) ou vide ; position avant / arrière entre parenthèses dans le modèle).
"""
import re

HOMOLOGATIONS = {
    "": "Monte d'origine (Mercedes-Benz)",
    "MO": "MO (Mercedes-Benz)",
    "*MO": "* (BMW, Mini), MO (Mercedes-Benz)",
    "MO1": "MO1 (AMG, Mercedes-Benz)",
    "MO1A": "MO1A (AMG, Mercedes-Benz)",
}

LISTE = """
Mercedes-Benz Classe E (W214) | CONTINENTAL | EcoContact 6 Q | 225/55 R 18 102 Y XL | ete | *MO
Mercedes-Benz Classe E (W214) | CONTINENTAL | EcoContact 6 Q | 245/45 R 19 102 Y XL | ete | *MO
Mercedes-Benz Classe E (W214) | CONTINENTAL | EcoContact 6 Q | 275/40 R 19 105 Y XL | ete | *MO
Mercedes-Benz Classe E (W214) | CONTINENTAL | EcoContact 6 Q | 245/40 R 20 99 Y XL | ete | *MO
Mercedes-Benz Classe E (W214) | CONTINENTAL | EcoContact 6 Q | 275/35 R 20 102 Y XL | ete | *MO
Mercedes-Benz Classe E (W214) | CONTINENTAL | EcoContact 6 Q | 245/35 R 21 96 Y XL ContiSilent | ete | *MO
Mercedes-Benz Classe E (W214) | CONTINENTAL | EcoContact 6 Q | 275/30 R 21 98 Y XL ContiSilent | ete | *MO
Mercedes-Benz Classe E (W214) | CONTINENTAL | WinterContact TS 860 S | 225/55 R 18 102 H XL | hiver | *MO
Mercedes-Benz Classe E (W214) | CONTINENTAL | WinterContact TS 860 S | 245/45 R 19 102 H XL | hiver | *MO
Mercedes-Benz Classe E (W214) | CONTINENTAL | WinterContact TS 860 S | 275/40 R 19 105 H XL | hiver | *MO
Mercedes-Benz Classe E (W214) | CONTINENTAL | WinterContact TS 860 S | 245/40 R 20 99 V XL | hiver | *MO
Mercedes-Benz Classe E (W214) | CONTINENTAL | WinterContact TS 860 S | 275/35 R 20 102 V XL | hiver | *MO
Mercedes-Benz GLE / GLS | CONTINENTAL | EcoContact 6 Q | 275/50 R 20 113 W XL | ete | MO
Mercedes-Benz GLE / GLS | CONTINENTAL | EcoContact 6 Q | 275/45 R 21 107 Y | ete | MO
Mercedes-Benz GLE / GLS | CONTINENTAL | EcoContact 6 Q | 315/40 R 21 111 Y | ete | MO
Mercedes-Benz GLE / GLS | CONTINENTAL | EcoContact 6 Q | 285/40 R 22 106 Y | ete | MO
Mercedes-Benz GLE / GLS | CONTINENTAL | EcoContact 6 Q | 325/35 R 22 110 Y | ete | MO
Mercedes-Benz GLE / GLS | CONTINENTAL | EcoContact 6 Q | 285/45 R 22 114 Y | ete | MO
Mercedes-Benz GLE / GLS | CONTINENTAL | EcoContact 6 Q | 325/40 R 22 114 Y | ete | MO
Mercedes-Benz GLE / GLS | CONTINENTAL | EcoContact 6 Q | 285/40 R 23 107 Y | ete | MO
Mercedes-Benz GLE / GLS | CONTINENTAL | EcoContact 6 Q | 325/35 R 23 111 Y | ete | MO
Mercedes-Benz GLC (X254) | CONTINENTAL | EcoContact 6 Q | 235/60 R 18 103 W | ete |
Mercedes-Benz GLC (X254) | CONTINENTAL | EcoContact 6 Q | 235/55 R 19 105 W XL | ete |
Mercedes-Benz GLC (X254) | CONTINENTAL | EcoContact 6 Q | 255/50 R 19 107 W XL | ete |
Mercedes-Benz GLC (X254) | CONTINENTAL | EcoContact 6 Q | 255/45 R 20 105 W XL | ete |
Mercedes-Benz GLC (X254) | CONTINENTAL | EcoContact 6 Q | 285/40 R 20 108 W XL | ete |
Mercedes-Benz GLC (X254) | CONTINENTAL | WinterContact TS 850 P | 235/55 R 19 105 H XL | hiver |
Mercedes-Benz GLC (X254) | CONTINENTAL | WinterContact TS 850 P | 255/55 R 18 109 H XL | hiver |
Mercedes-Benz GLC (X254) | CONTINENTAL | WinterContact TS 850 P | 235/60 R 18 103 H | hiver |
Mercedes-Benz Classe C (W206) | CONTINENTAL | PremiumContact 6 | 255/40 R 18 99 Y XL | ete |
Mercedes-Benz Classe C (W206) | CONTINENTAL | PremiumContact 6 | 245/40 R 18 97 Y XL | ete |
Mercedes-Benz Classe C (W206) | CONTINENTAL | PremiumContact 6 | 225/45 R 18 95 Y XL | ete |
Mercedes-Benz Classe C (W206) | CONTINENTAL | EcoContact 6 | 225/50 R 17 94 Y | ete |
Mercedes-EQ EQA | CONTINENTAL | EcoContact 6 | 235/55 R 18 104 T | ete |
Mercedes-EQ EQA | CONTINENTAL | EcoContact 6 | 235/50 R 19 103 T | ete |
Mercedes-EQ EQA | CONTINENTAL | EcoContact 6 | 235/45 R 20 100 T | ete |
Mercedes-EQ EQA | CONTINENTAL | WinterContact TS 850 P | 215/60 R 18 102 T | hiver |
Mercedes-EQ EQB | CONTINENTAL | EcoContact 6 | 235/50 R 19 103 T XL | ete |
Mercedes-EQ EQB | CONTINENTAL | WinterContact TS 850 P SSR | 215/60 R 18 102 T XL | hiver |
Mercedes-AMG C 43 (W206) | CONTINENTAL | SportContact 7 | 245/45 ZR 18 100 Y XL FR | ete |
Mercedes-AMG CLA électrique (2026) | CONTINENTAL | SportContact 7 | 245/40 ZR 19 98 Y XL ContiSilent | ete | MO1A
Mercedes-AMG CLA électrique (2026) | CONTINENTAL | SportContact 7 | 265/40 ZR 19 102 Y XL ContiSilent | ete | MO1A
Mercedes-AMG CLA électrique (2026) | CONTINENTAL | SportContact 7 | 255/35 ZR 20 97 Y XL ContiSilent | ete | MO1A
Mercedes-AMG CLA électrique (2026) | CONTINENTAL | SportContact 7 | HL 275/35 ZR 20 104 Y XL ContiSilent | ete | MO1A
Mercedes-AMG CLA électrique (2026) | CONTINENTAL | SportContact 7 | 255/35 ZR 20 97 Y XL ContiSilent | ete | MO1
Mercedes-AMG CLA électrique (2026) | CONTINENTAL | SportContact 7 | HL 275/35 ZR 20 104 Y XL ContiSilent | ete | MO1
Mercedes-AMG GT 63 Coupé (C192) (avant) | MICHELIN | Pilot Sport S 5 | 295/30 ZR 21 102 Y XL | ete | MO1
Mercedes-AMG GT 63 Coupé (C192) (arrière) | MICHELIN | Pilot Sport S 5 | HL 305/30 ZR 21 107 Y XL | ete | MO1
Mercedes-Benz Classe S (W223) (arrière) | HANKOOK | Ventus S1 evo3 K127 | 285/40 R 19 107 Y XL | ete | MO
Mercedes-Benz Classe S (W223) | HANKOOK | Winter i*cept evo2 W320 | 255/50 R 18 106 V XL | hiver | MO
Mercedes-Benz Classe S (W223) | HANKOOK | Winter i*cept evo2 W320 | 255/45 R 19 104 V XL | hiver | MO
"""

RE_PNEU = re.compile(r"^(HL\s+)?(\d{3})/(\d{2})\s*(Z?)R\s*(\d{2})\s+(\d{2,3})\s*([A-Z])\b\s*(.*)$")


def analyser_mercedes(dimension):
    """'HL 275/35 ZR 20 104 Y XL ContiSilent' → champs du référentiel ; None si la dimension n'est pas reconnue."""
    m = RE_PNEU.match(dimension.strip())
    if not m:
        return None
    hl, largeur, serie, zr, jante, charge, vitesse, reste = m.groups()
    marquages = (["HL"] if hl else []) + reste.split() + (["ZR"] if zr else [])
    return {
        "pneus_largeur": largeur, "pneus_hauteur": serie, "pneus_jante": jante,
        "indice_charge": charge, "indice_vitesse": vitesse, "numero_oem": "",
        "marquages": " ".join(dict.fromkeys(marquages)),
    }


def pneus_mercedes():
    """Pneus de monte d'origine Mercedes-Benz / AMG / EQ au format du référentiel (+ « vehicules »)."""
    res = {}
    for ligne in LISTE.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 6:
            continue
        modele, manufacturier, gamme, dimension, saison, code = champs
        d = analyser_mercedes(dimension)
        if not d:
            continue
        d["homologation"] = HOMOLOGATIONS[code]
        if code:
            d["marquages"] = " ".join(dict.fromkeys(d["marquages"].split() + [code.replace("*", "* ")]))
        cle = (manufacturier, gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"],
               d["indice_charge"], d["indice_vitesse"], code)
        if cle in res:
            if modele not in res[cle]["vehicules"].split(" ; "):
                res[cle]["vehicules"] += f" ; {modele}"
            continue
        res[cle] = {"manufacturier": manufacturier, "nom_type": gamme, "type_pneus": saison, **d,
                    "vehicules": modele}
    return list(res.values())
