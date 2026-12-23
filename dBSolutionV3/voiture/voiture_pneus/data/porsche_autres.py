# -*- coding: utf-8 -*-
"""
Pneus homologués PORSCHE (marquage N) des AUTRES manufacturiers que Michelin et Pirelli : Goodyear, et plus tard
Bridgestone, Continental, Yokohama.

Règle de saisie : le pneu, le marquage N et les modèles viennent des bulletins Porsche « Approved tires »
(static.nhtsa.gov, bulletins 67/21 Boxster / Cayman 987, 75/21 et suivants) ; les indices de charge et de vitesse
ne sont repris que s'ils sont confirmés chez le manufacturier (les bulletins les donnent par dimension, pas par
pneu). Consulté en décembre 2026.
  - Goodyear Eagle F1 Asymmetric N0 : dimensions et indices sur goodyear.eu.
  - Bridgestone Potenza RE050A N1, Continental SportContact 3 N1, Yokohama Advan Sport V103S N1 : pneu, marquage N,
    indices et modèles sur les fiches du revendeur spécialisé Porsche teile.com (source acceptée par l'utilisateur
    le 23/12/2026).
Non repris faute d'indices : Bridgestone S-02A N3/N4, Continental SportContact 2 N0/N2 (fiches teile.com sans indice),
RE050A 235/35 R 19 N1, V103S 295/35 R 18 N1, SportContact 3 N2.
Format d'une ligne : "<modèles Porsche> | <MANUFACTURIER> | <gamme> | <dimension> | <indices> | <N> | <XL o/n>".
"""
from .michelin import analyser

SAISONS = {}

LIGNES = """
Boxster / Cayman (987, 2005–2008, avant) | GOODYEAR | Eagle F1 Asymmetric | 205/55ZR17 | 91Y | N0 | n
Boxster / Cayman (987, 2005–2008, arrière) | GOODYEAR | Eagle F1 Asymmetric | 235/50ZR17 | 96Y | N0 | n
Boxster / Cayman, Boxster S / Cayman S (987, 2005–2008, avant) | GOODYEAR | Eagle F1 Asymmetric | 235/35ZR19 | 87Y | N0 | n
Cayman (987, dès 2009, avant) | GOODYEAR | Eagle F1 Asymmetric | 205/55ZR17 | 91Y | N0 | n
Cayman (987, dès 2009, arrière) | GOODYEAR | Eagle F1 Asymmetric | 235/50ZR17 | 96Y | N0 | n
Cayman, Cayman S, Cayman R (987, dès 2009, avant) | GOODYEAR | Eagle F1 Asymmetric | 235/35ZR19 | 87Y | N0 | n
911 (997) Carrera (avant) ; Boxster / Boxster S (987) (avant) ; Cayman / Cayman S / Cayman R (987) (avant) | CONTINENTAL | SportContact 3 | 235/40ZR18 | 91Y | N1 | n
911 (997) (arrière) ; Boxster (987) (arrière) ; Cayman (987) (arrière) | CONTINENTAL | SportContact 3 | 265/40ZR18 | 101Y | N1 | o
911 (997) (avant) ; Boxster (987) (avant) ; Cayman (987) (avant) | BRIDGESTONE | Potenza RE050A | 235/40ZR18 | 91Y | N1 | n
911 (997) Carrera (arrière) ; Boxster (987) (arrière) ; Cayman (987) (arrière) | BRIDGESTONE | Potenza RE050A | 265/40ZR18 | 101Y | N1 | o
Boxster (987) (arrière) ; Cayman (987) (arrière) | BRIDGESTONE | Potenza RE050A | 265/35ZR19 | 94Y | N1 | n
911 (997) Carrera 4, Targa 4 (avant) | YOKOHAMA | Advan Sport V103S | 235/40ZR18 | 91Y | N1 | n
Taycan (dès 2020, avant) | HANKOOK | Ventus S1 evo 3 ev | 225/55R19 | 103Y | NF0 | o
Taycan (dès 2020, arrière) | HANKOOK | Ventus S1 evo 3 ev | 275/45R19 | 108Y | NF0 | o
"""


def pneus_porsche_autres():
    """Pneus d'autres manufacturiers homologués Porsche, au format du référentiel (+ « vehicules »)."""
    res = {}
    for ligne in LIGNES.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 7:
            continue
        modeles, manufacturier, gamme, dim, indices, n, xl = champs
        d = analyser(f"{dim.replace('ZR', 'R')} {indices} {n} (Porsche){' XL' if xl == 'o' else ''}")
        if not d:
            continue
        cle = (manufacturier, gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"],
               d["indice_vitesse"], d["numero_oem"])
        if cle in res:
            if modeles not in res[cle]["vehicules"]:
                res[cle]["vehicules"] += f" ; {modeles}"
            continue
        res[cle] = {"manufacturier": manufacturier, "nom_type": gamme, "type_pneus": SAISONS.get(gamme, "ete"),
                    **d, "vehicules": f"Porsche {modeles}"}
    return list(res.values())
