# -*- coding: utf-8 -*-
"""
Pneus homologués PORSCHE (marquage N) des AUTRES manufacturiers que Michelin et Pirelli : Goodyear, et plus tard
Bridgestone, Continental, Yokohama.

Règle de saisie : le pneu, le marquage N et les modèles viennent des bulletins Porsche « Approved tires »
(static.nhtsa.gov, bulletins 67/21 Boxster / Cayman 987, 75/21 et suivants) ; les indices de charge et de vitesse
ne sont repris que s'ils sont confirmés chez le manufacturier (les bulletins les donnent par dimension, pas par
pneu). Consulté en décembre 2026.
  - Goodyear Eagle F1 Asymmetric N0 : dimensions et indices sur goodyear.eu.
Non repris faute d'indices confirmés chez le manufacturier : Bridgestone Potenza RE050A N0/N1 et S-02A N3/N4,
Continental SportContact 2 N0/N2 et SportContact 3 N1/N2, Yokohama Advan Sport V103S N0/N1.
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
