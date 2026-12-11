# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Aston Martin, modèles récents et anciens.

Récents : uniquement les pneus publiés par le manufacturier (tableau « OE » de Michelin, catalogue Pirelli avec
marquage Aston Martin, communiqués Aston Martin) :
- Michelin (michelin.co.uk, partenariat Aston Martin, consulté en décembre 2026) :
  DB12 (2023) Pilot Sport S 5 AML 275/35ZR21 103 avant, 325/30ZR21 108 arrière ;
  Vantage (2024) Pilot Sport S 5 AML 275/35ZR21 103 avant, 325/30ZR21 108 arrière ;
  V12 Vantage (2022-2023) Pilot Sport 4S 275/35ZR21 103 avant, 315/30ZR21 105 arrière (AML en 2023) ;
  Valkyrie (2021) Pilot Sport Cup 2 N2 265/35ZR20 99Y avant, 325/30ZR21 108Y arrière.
- Pirelli (catalogue, marquages Aston Martin A8A / A8B) : DBX / DBX707 P Zero (PZ4) 285/40ZR22 (110Y) XL A8A et
  325/35ZR22 (114Y) XL A8B ; Scorpion Zero All Season 325/35ZR22 (114Y) XL A8B. Pirelli indique développer pour la
  DBX707 un P Zero et un Scorpion Zero All Season spécifiques.
Anciens (montes d'origine d'après le spécialiste Longstone Tyres, CODE « ORI ») :
- DB Mk III et premières DB4 : Avon Turbospeed 6.00-16 H (diagonal) ;
- DB4 (fin), DB5 et premières DB6 : Avon Turbospeed 6.70-15 H (diagonal) ; en option radiale, Pirelli Cinturato
  CA67 185VR15 (voir ancetres.py, Pirelli Collezione) ;
- DBS V8 (1971 →), V8 et V8 Vantage (jusqu'aux roues de 16") : Avon ACR3 225/70 VR 15, après les premières DBS V8 en
  Pirelli Cinturato CN12 225/70VR15 (pneu non fabriqué actuellement, non repris).
Pneus diagonaux et « VR » d'époque : pas d'indice de charge (vitesse dans les marquages pour les diagonaux).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from .ancetres import analyser_ancien
from .mercedes import analyser_mercedes

HOMOLOGATIONS = {"": "Monte d'origine (Aston Martin)", "AML": "AML (Aston Martin Lagonda)",
                 "A8A": "A8A (Aston Martin)", "A8B": "A8B (Aston Martin)", "N2": "N2 (Porsche, monté par Aston Martin)",
                 "ORI": "Monte d'origine (Aston Martin, véhicule d'époque)"}

LISTE = """
Aston Martin DB12 (avant) ; Aston Martin Vantage (2024-) (avant) | MICHELIN | Pilot Sport S 5 | 275/35 ZR 21 103 Y XL | ete | AML
Aston Martin DB12 (arrière) ; Aston Martin Vantage (2024-) (arrière) | MICHELIN | Pilot Sport S 5 | 325/30 ZR 21 108 Y XL | ete | AML
Aston Martin V12 Vantage (2022) (avant) | MICHELIN | Pilot Sport 4S | 275/35 ZR 21 103 Y XL | ete |
Aston Martin V12 Vantage (2022) (arrière) | MICHELIN | Pilot Sport 4S | 315/30 ZR 21 105 Y XL | ete |
Aston Martin V12 Vantage (2023) (avant) | MICHELIN | Pilot Sport 4S | 275/35 ZR 21 103 Y XL | ete | AML
Aston Martin V12 Vantage (2023) (arrière) | MICHELIN | Pilot Sport 4S | 315/30 ZR 21 105 Y XL | ete | AML
Aston Martin Valkyrie (avant) | MICHELIN | Pilot Sport Cup 2 | 265/35 ZR 20 99 Y XL | ete | N2
Aston Martin Valkyrie (arrière) | MICHELIN | Pilot Sport Cup 2 | 325/30 ZR 21 108 Y XL | ete | N2
Aston Martin DBX / DBX707 (avant) | PIRELLI | P Zero (PZ4) | 285/40 ZR 22 110 Y XL | ete | A8A
Aston Martin DBX / DBX707 (arrière) | PIRELLI | P Zero (PZ4) | 325/35 ZR 22 114 Y XL | ete | A8B
Aston Martin DBX / DBX707 (arrière) | PIRELLI | Scorpion Zero All Season | 325/35 ZR 22 114 Y XL | 4saisons | A8B
Aston Martin DB Mk III ; Aston Martin DB4 (premières) | AVON | Turbospeed | 6.00-16 H | ete | ORI
Aston Martin DB4 (fin) ; Aston Martin DB5 ; Aston Martin DB6 (premières) | AVON | Turbospeed | 6.70-15 H | ete | ORI
Aston Martin DBS V8 (1971-) ; Aston Martin V8 ; Aston Martin V8 Vantage (roues 15") | AVON | ACR3 | 225/70 VR 15 | ete | ORI
"""

RE_VR = __import__("re").compile(r"^(\d{3})/(\d{2})\s*([HVW])R\s*(\d{2})\s*$")


def _analyser(dimension):
    m = RE_VR.match(dimension.strip())
    if m:   # « 225/70 VR 15 » d'époque : vitesse sans indice de charge
        l, h, v, j = m.groups()
        return {"pneus_largeur": l, "pneus_hauteur": h, "pneus_jante": j, "indice_charge": "", "indice_vitesse": v,
                "numero_oem": "", "marquages": ""}
    return analyser_mercedes(dimension) or analyser_ancien(dimension)


def pneus_aston_martin():
    res = {}
    for ligne in LISTE.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 6:
            continue
        vehicules, manufacturier, gamme, dimension, saison, code = champs
        d = _analyser(dimension)
        if not d:
            continue
        d = {**d, "numero_oem": d.get("numero_oem", "")}
        if code and code != "ORI" and code not in d["marquages"].split():
            d["marquages"] = " ".join(d["marquages"].split() + [code])
        cle = (manufacturier, gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"],
               d["indice_charge"], d["indice_vitesse"], code)
        liste = [v.strip() for v in vehicules.split(";") if v.strip()]
        if cle in res:
            deja = res[cle]["vehicules"].split(" ; ")
            res[cle]["vehicules"] = " ; ".join(deja + [v for v in liste if v not in deja])
            continue
        res[cle] = {"manufacturier": manufacturier, "nom_type": gamme, "type_pneus": saison, **d,
                    "homologation": HOMOLOGATIONS[code], "vehicules": " ; ".join(liste)}
    return list(res.values())
