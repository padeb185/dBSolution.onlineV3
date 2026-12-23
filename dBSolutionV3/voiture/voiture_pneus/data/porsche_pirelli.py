# -*- coding: utf-8 -*-
"""
Pneus PIRELLI homologués PORSCHE (marquage N sur le flanc) : gamme, dimension, indices, marquage N et modèles.

Marquage N : N = homologué par Porsche ; 2e lettre = gamme (A 911, B 718, C Cayenne, D Panamera, E Macan,
F Taycan, G Cayenne électrique) ; chiffre = version. N0, N1, N2… sans 2e lettre : modèles GT ou générations
précédentes.

Sources (consultées en décembre 2026) :
  - catalogue Pirelli, pages par dimension filtrées « Porsche » (pirelli.com, tailles des Porsche actuelles) ;
  - liste des pneus homologués Porsche (files.porsche.com) pour les anciennes Porsche et le Cayenne 2003–2010.
Les pneus des anciennes Porsche sans indice de charge dans la liste Porsche ne sont pas repris.
Format d'une ligne : "<modèles Porsche ou *> | <gamme> | <dimension> | <indices> | <N> | <XL o/n>"
(* : modèles déduits du marquage).
"""
from .michelin import analyser

SAISONS = {
    "P Zero Winter": "hiver", "P Zero Winter 2": "hiver", "Winter Sottozero Serie II": "hiver",
    "Winter Sottozero 3": "hiver", "Scorpion Winter": "hiver", "Scorpion Winter 2": "hiver",
    "Scorpion Verde All Season": "4saisons", "Scorpion Zero All Season": "4saisons", "Scorpion MS": "4saisons",
}

PAR_MARQUAGE = {
    "NA": "911 (992)", "NB": "718 Boxster / Cayman", "NC": "Cayenne (depuis 2018)", "ND": "Panamera",
    "NE": "Macan", "NF": "Taycan", "NG": "Cayenne électrique",
}

LIGNES = """
* | Winter Sottozero Serie II | 245/35R20 | 91V | N0 | n
* | P Zero (PZ4) | 245/35ZR20 | 91Y | NA1 | n
* | P Zero R | 245/35ZR20 | 95Y | NA2 | o
* | P Zero | 245/35ZR20 | 91Y | N0 | n
* | P Zero | 245/35ZR20 | 91Y | N1 | n
* | P Zero (PZ4) | 305/30ZR21 | 104Y | NF0 | o
* | P Zero (PZ4) | 305/30ZR21 | 104Y | NF1 | o
* | P Zero R | 305/30ZR21 | 104Y | NF0 | o
* | P Zero (PZ4) | 305/30ZR21 | 100Y | NA1 | n
* | P Zero (PZ4) | 255/35ZR20 | 93Y | NA1 | n
* | P Zero R | 255/35ZR20 | 97Y | NA2 | o
911 (992) GT3 | P Zero R | 255/35ZR20 | 97Y | N1 | o
* | P Zero Corsa (PZC4) | 255/35ZR20 | 93Y | N0 | n
* | Winter Sottozero 3 | 315/30R21 | 105V | N0 | o
* | P Zero (PZ4) | 315/30ZR21 | 105Y | N0 | o
* | P Zero (PZ4) | 315/30ZR21 | 105Y | ND0 | o
* | P Zero R | 315/30ZR21 | 105Y | NA2 | o
911 (992) GT3 | P Zero R | 315/30ZR21 | 105Y | N1 | o
* | P Zero (PZ4) | 315/30ZR21 | 105Y | NA1 | o
* | P Zero Corsa (PZC4) | 315/30ZR21 | 105Y | N0 | o
* | Winter Sottozero Serie II | 295/30R20 | 97V | N0 | n
* | P Zero | 295/30ZR20 | 101Y | N0 | o
* | P Zero Winter | 235/40R19 | 92V | NA0 | n
* | P Zero Winter 2 | 235/40R19 | 96V | NA2 | o
* | P Zero (PZ4) | 235/40ZR19 | 92Y | N1 | n
* | P Zero (PZ4) | 235/40ZR19 | 92Y | NA0 | n
* | P Zero (PZ4) | 235/40ZR19 | 96Y | NA2 | o
* | P Zero Winter 2 | 295/35R20 | 105V | NA2 | o
* | P Zero Winter | 295/35R20 | 101V | NA0 | n
* | P Zero (PZ4) | 295/35ZR20 | 105Y | NF0 | o
* | P Zero | 295/35ZR20 | 105Y | N1 | o
* | P Zero (PZ4) | 295/35ZR20 | 101Y | NA0 | n
* | P Zero (PZ4) | 295/35ZR20 | 105Y | NA2 | o
* | P Zero | 305/30ZR20 | 103Y | N0 | o
* | P Zero | 305/30ZR20 | 103Y | N1 | o
911 Carrera, Carrera S (991, 2012–2016, avant) | P Zero | 245/35ZR20 | 91Y | N0 | n
911 Carrera, Carrera S (991, 2012–2016, arrière) | P Zero | 305/30ZR20 | 103Y | N0 | o
* | P Zero (PZ4) | 235/35ZR20 | 88Y | N1 | n
* | P Zero (PZ4) | 265/35ZR20 | 95Y | N1 | n
911 (992) GT3 RS | P Zero Corsa (PZC4) | 275/35ZR20 | 102Y | N0 | o
911 (992) GT3 RS | P Zero Corsa (PZC4) | 335/30ZR21 | 109Y | N0 | o
* | P Zero (PZ4) | 325/30ZR21 | 108Y | ND0 | o
* | P Zero (PZ4) | 325/30ZR21 | 108Y | N0 | o
* | P Zero R | 325/30ZR21 | 108Y | NA2 | o
* | P Zero R | 325/30ZR21 | 108Y | ND0 | o
* | P Zero Corsa (PZC4) | 325/30ZR21 | 108Y | ND0 | o
* | Winter Sottozero 3 | 275/35R21 | 103V | N0 | o
* | P Zero (PZ4) | 275/35R21 | 103Y | N0 | o
* | P Zero (PZ4) | 275/35R21 | 103Y | ND0 | o
* | P Zero R | 275/35R21 | 103Y | ND0 | o
* | P Zero Corsa (PZC4) | 275/35R21 | 103Y | ND0 | o
Panamera (971) | P Zero (PZ4) | 265/45ZR19 | 105Y | N0 | o
Panamera (971) | P Zero (PZ4) | 295/40ZR19 | 108Y | N0 | o
* | P Zero (PZ4) | 275/40ZR20 | 106Y | ND0 | o
Panamera (971) | P Zero (PZ4) | 275/40ZR20 | 106Y | N0 | o
* | P Zero (PZ4) | 315/35ZR20 | 110Y | ND0 | o
Panamera (971) | P Zero (PZ4) | 315/35ZR20 | 110Y | N0 | o
* | Scorpion Winter 2 | 285/45R21 | 113V | NC0 | o
* | Scorpion Zero All Season | 285/45R21 | 113V | NC0 | o
* | P Zero (PZ4) | 285/45ZR21 | 113Y | NC0 | o
* | Scorpion Zero All Season | 315/40R21 | 115V | NC0 | o
* | P Zero (PZ5) | 315/40R21 | 115Y | NG0 | o
* | P Zero (PZ4) | 315/40ZR21 | 115Y | NC0 | o
Cayenne (2018–2022) | Scorpion Winter | 255/55R19 | 111V | N0 | o
Cayenne (2018–2022) | Scorpion Verde All Season | 255/55R19 | 111V | N0 | o
Cayenne (2018–2022) | Scorpion Winter | 275/50R19 | 112V | N0 | o
Cayenne (2018–2022) | Scorpion Verde All Season | 275/50R19 | 112V | N0 | o
Cayenne (2018–2022) | P Zero | 285/35ZR22 | 106Y | N0 | o
Cayenne (2018–2022) | P Zero Corsa (PZC4) | 285/35ZR22 | 106Y | N0 | o
Cayenne (2018–2022) | P Zero | 315/30ZR22 | 107Y | N0 | o
Cayenne (2018–2022) | P Zero Corsa (PZC4) | 315/30ZR22 | 107Y | N0 | o
Cayenne (2011–2022) | Scorpion Winter | 275/45R20 | 110V | N0 | o
Cayenne (2011–2022) | Scorpion Verde All Season | 275/45R20 | 110V | N0 | o
Cayenne (2011–2017) | Scorpion Verde All Season | 275/45R20 | 110V | N1 | o
Cayenne (2011–2022) | P Zero | 275/45ZR20 | 110Y | N0 | o
Cayenne (2018–2022) | Scorpion Winter | 305/40R20 | 112V | N0 | o
Cayenne (2018–2022) | Scorpion Verde All Season | 305/40R20 | 112V | N1 | o
Cayenne (2018–2022) | P Zero | 305/40ZR20 | 112Y | N0 | o
Cayenne (2018–2022) | Scorpion Winter | 275/40R21 | 107V | N0 | o
Cayenne (2018–2022) | Scorpion Winter | 305/35R21 | 109V | N0 | o
* | Scorpion Winter 2 | 255/55R20 | 110V | NG0 | o
* | Scorpion Winter 2 | 255/55R20 | 110V | NC0 | o
* | Scorpion MS | 255/55R20 | 110V | NG0 | o
* | Scorpion Zero All Season | 255/55R20 | 110V | NC0 | o
* | P Zero (PZ4) | 255/55ZR20 | 110Y | NC0 | o
* | Scorpion Winter 2 | 295/45R20 | 114V | NC0 | o
* | Scorpion Zero All Season | 295/45R20 | 114V | NC0 | o
* | P Zero (PZ4) | 295/45ZR20 | 114Y | NC0 | o
* | Scorpion Winter 2 | 305/40R21 | 113V | NC0 | o
Cayenne (2003–2017) | P Zero | 295/35R21 | 107Y | N1 | o
Macan (2014–2023) | P Zero | 295/35R21 | 103Y | N0 | n
* | Scorpion Verde All Season | 295/35R21 | 103V | NE0 | n
Macan (2014–2023) | Scorpion Winter | 235/55R19 | 101V | N0 | n
Macan (2014–2023) | Scorpion Verde All Season | 235/55R19 | 101V | N0 | n
Macan (2014–2023) | P Zero | 235/55R19 | 101Y | N1 | n
Macan (2014–2023) | Scorpion Winter | 255/50R19 | 103V | N0 | n
Macan (2014–2023) | Scorpion Verde All Season | 255/50R19 | 103V | N0 | n
Macan (2014–2023) | P Zero | 255/50R19 | 103Y | N1 | n
Macan (2014–2023) | Scorpion Winter | 265/45R20 | 104V | N0 | n
Macan (2014–2023) | Scorpion Verde All Season | 265/45R20 | 104V | N0 | n
Macan (2014–2023) | P Zero | 265/45R20 | 104Y | N0 | n
* | P Zero Winter | 295/40R20 | 110V | NA0 | o
Macan (2014–2023) | Scorpion Winter | 295/40R20 | 106V | N0 | n
Macan (2014–2023) | Scorpion Verde All Season | 295/40R20 | 106V | N0 | n
Macan (2014–2023) | P Zero | 295/40R20 | 106Y | N0 | n
* | P Zero (PZ4) | 295/40ZR20 | 110Y | NA0 | o
* | Scorpion Verde All Season | 265/40R21 | 101V | NE0 | n
Macan (2014–2023) | P Zero | 265/40R21 | 101Y | N0 | n
* | P Zero Corsa (PZC4) | 265/40R21 | 101Y | NE0 | n
Macan (2014–2023) | Scorpion Winter | 235/60R18 | 103V | N0 | n
Macan (2014–2023) | Scorpion Verde All Season | 235/60R18 | 103V | N0 | n
Macan (2014–2023) | Scorpion Verde | 235/60R18 | 103W | N0 | n
Macan (2014–2023) | Scorpion Winter | 255/55R18 | 105V | N0 | n
Macan (2014–2023) | Scorpion Verde All Season | 255/55R18 | 105V | N0 | n
Macan (2014–2023) | Scorpion Verde | 255/55R18 | 105W | N0 | n
Macan électrique (depuis 2024) | Scorpion Winter 2 | 235/55R20 | 105V | NE0 | o
Macan électrique (depuis 2024) | Scorpion MS | 235/55R20 | 105V | NE0 | o
Macan électrique (depuis 2024) | P Zero (PZ4) | 235/55R20 | 105Y | NE0 | o
Macan électrique (depuis 2024) | P Zero (PZ4) | 285/45R20 | 112Y | NE0 | o
Macan électrique (depuis 2024) | Scorpion MS | 285/45R20 | 112V | NE0 | o
Macan électrique (depuis 2024) | Scorpion Winter 2 | 285/45R20 | 112V | NE0 | o
Macan électrique (depuis 2024) | Scorpion Winter 2 | 255/45R21 | 106V | NE0 | o
Macan électrique (depuis 2024) | Scorpion MS | 255/45R21 | 106V | NE0 | o
Macan électrique (depuis 2024) | P Zero (PZ4) | 255/45R21 | 106Y | NE0 | o
Macan électrique (depuis 2024) | Scorpion MS | 295/40R21 | 111V | NE0 | o
Macan électrique (depuis 2024) | P Zero (PZ4) | 295/40R21 | 111Y | NE0 | o
Macan électrique (depuis 2024) | Scorpion Winter 2 | 285/40R21 | 109V | NE0 | o
* | Scorpion Verde All Season | 285/40R21 | 109V | N0 | o
* | P Zero | 285/40ZR21 | 109Y | N0 | o
* | P Zero Corsa (PZC4) | 285/40ZR21 | 109Y | N0 | o
* | P Zero Winter | 225/55R19 | 103V | NF0 | o
* | P Zero Winter | 275/45R19 | 108V | NF0 | o
* | P Zero Winter | 245/45R20 | 103V | NF0 | o
* | Cinturato P7 Blue | 245/45R20 | 103Y | NF0 | o
* | P Zero Winter | 285/40R20 | 108V | NF0 | o
* | Cinturato P7 Blue | 285/40R20 | 108Y | NF0 | o
* | P Zero (PZ4) | 265/35ZR21 | 101Y | NF0 | o
* | P Zero (PZ4) | 265/35ZR21 | 101Y | NF1 | o
* | P Zero R | 265/35ZR21 | 101Y | NF0 | o
911 (997), Boxster / Cayman (987) | Winter Sottozero Serie II | 235/35R19 | 87V | N1 | n
911 (997), Boxster / Cayman (987) | P Zero | 235/35ZR19 | 87Y | N2 | n
911 (997) | Winter Sottozero Serie II | 295/30R19 | 100V | N1 | o
911 (997) | P Zero | 295/30ZR19 | 100Y | N2 | o
911 (997) | P Zero | 305/30ZR19 | 102Y | N2 | o
911 (997), Boxster (987) | Winter Sottozero Serie II | 235/40R18 | 91V | N2 | n
Cayenne (2003–2006) | P Zero Rosso | 255/55R18 | 109Y | N0 | o
Cayenne (2003–2010) | P Zero Rosso | 275/45R19 | 108Y | N1 | o
Cayenne (2003–2010) | P Zero Rosso | 275/40R20 | 106Y | N1 | o
Cayenne (2003–2010) | P Zero Rosso | 295/35R21 | 107Y | N0 | o
911 (996) Carrera, Carrera 4, Targa (avant) | P Zero Rosso | 225/40ZR18 | 88Y | N4 | n
Boxster (986) dès 1998, Boxster S (986) (avant) | P Zero Rosso | 225/40ZR18 | 88Y | N4 | n
911 (996) Turbo, Turbo S (2001–2005, avant) | P Zero Rosso | 225/40ZR18 | 88Y | N4 | n
Boxster (986) (avant) | P Zero Rosso Asimmetrico | 205/55ZR16 | 91Y | N5 | n
911 Carrera « Turbo-Look » (1984–1989) | P Zero Rosso Asimmetrico | 205/55ZR16 | 91Y | N5 | n
911 (964) Carrera 2 / Carrera 4 version étroite (avant) | P Zero Rosso Asimmetrico | 205/55ZR16 | 91Y | N5 | n
911 (996) Carrera, Carrera 4, Targa (jusqu'à 2001, avant) | P Zero Trofeo R | 225/40ZR18 | 92Y | N0 | o
Boxster (986) dès 1998, Boxster S (986) (avant) | P Zero Trofeo R | 225/40ZR18 | 92Y | N0 | o
911 (996) Carrera, Carrera 4, Targa (jusqu'à 2001, arrière) | P Zero Trofeo R | 265/35ZR18 | 93Y | N0 | n
Boxster (986) dès 1998, Boxster S (986) (arrière) | P Zero Trofeo R | 265/35ZR18 | 93Y | N0 | n
356 C, 911 / 912, 914, 924, 944 | P6000 | 185/70R15 | 89W | N3 | n
911 / 912, 914, 924, 944 | P6000 | 195/65R15 | 91W | N3 | n
911 / 912, 914, 924, 944 | P6000 | 215/60R15 | 94W | N3 | n
"""


def pneus_porsche_pirelli():
    """Pneus Pirelli homologués Porsche au format du référentiel (+ « vehicules » : modèles Porsche)."""
    res = {}
    for ligne in LIGNES.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 6:
            continue
        modeles, gamme, dim, indices, n, xl = champs
        if modeles == "*":
            modeles = PAR_MARQUAGE.get(n[:2], "modèles GT ou génération précédente")
        d = analyser(f"{dim.replace('ZR', 'R')} {indices} {n} (Porsche){' XL' if xl == 'o' else ''}")
        if not d:
            continue
        cle = (gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"],
               d["indice_vitesse"], d["numero_oem"])
        if cle in res:
            if modeles not in res[cle]["vehicules"]:
                res[cle]["vehicules"] += f" ; {modeles}"
            continue
        res[cle] = {"manufacturier": "PIRELLI", "nom_type": gamme, "type_pneus": SAISONS.get(gamme, "ete"),
                    **d, "vehicules": f"Porsche {modeles}"}
    return list(res.values())
