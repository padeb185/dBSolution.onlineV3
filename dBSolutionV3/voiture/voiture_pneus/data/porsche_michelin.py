# -*- coding: utf-8 -*-
"""
Pneus MICHELIN homologués PORSCHE (marquage N sur le flanc) : gamme, dimension, indices, marquage N et modèles
Porsche concernés.

Marquage N : N = homologué par Porsche ; 2e lettre = gamme de véhicule (A 911, B 718 Boxster / Cayman,
C Cayenne, D Panamera, E Macan, F Taycan, G Cayenne électrique) ; chiffre = version. Les modèles GT
(911 GT2 / GT3, 718 Spyder / GT4) et les anciennes Porsche gardent le marquage N0, N1, N2…

Source : guide de montage Michelin pour Porsche 2025 (Michelin Porsche Fitment Guide), consulté en
décembre 2026. Format d'une ligne : "<modèles Porsche> | <gamme> | <dimension> | <indices> | <N> | <XL o/n>".
"""
from .michelin import analyser

SAISONS = {
    "Pilot Sport Cup 2": "semi_slick", "Pilot Sport Cup 2 R": "semi_slick", "Pilot Sport Cup 2 Connect": "semi_slick",
    "Pilot Sport Cup 2 R Connect": "semi_slick",
    "Pilot Alpin 5": "hiver", "Pilot Alpin 5 SUV": "hiver", "Pilot Alpin P": "hiver", "Pilot Alpin PA4": "hiver",
    "Latitude Alpin": "hiver", "Latitude Alpin LA2": "hiver",
}

LIGNES = """
911 (991) GT2 RS, GT3 RS, GT3 | Pilot Sport Cup 2 | 265/35ZR20 | 99Y | N2 | o
911 (991) GT2 RS, GT3 RS | Pilot Sport Cup 2 | 325/30ZR21 | 108Y | N2 | o
911 (991) GT2 RS, GT3 RS | Pilot Sport Cup 2 R | 265/35ZR20 | 99Y | N0 | o
911 (991) GT2 RS, GT3 RS | Pilot Sport Cup 2 R | 325/30ZR21 | 108Y | N0 | o
911 (991) GT3, Carrera R, Carrera T | Pilot Sport Cup 2 | 245/35ZR20 | 95Y | N1 | o
911 (991) GT3, Carrera R | Pilot Sport Cup 2 | 305/30ZR20 | 103Y | N1 | o
911 (991) GT3 | Pilot Sport Cup 2 R Connect | 245/35ZR20 | 95Y | N0 | o
911 (991) GT3 | Pilot Sport Cup 2 R Connect | 305/30ZR20 | 103Y | N0 | o
911 (992) S/T, GT3 | Pilot Sport Cup 2 | 255/35ZR20 | 97Y | N0 | o
911 (992) S/T, GT3 | Pilot Sport Cup 2 | 315/30ZR21 | 105Y | N0 | o
911 (992) GT3 RS | Pilot Sport Cup 2 Connect | 275/35ZR20 | 102Y | N0 | o
911 (992) GT3 RS | Pilot Sport Cup 2 Connect | 335/30ZR21 | 109Y | N0 | o
911 (992) GT3 RS | Pilot Sport Cup 2 R Connect | 275/35ZR20 | 102Y | N0 | o
911 (992) GT3 RS | Pilot Sport Cup 2 R Connect | 335/30ZR21 | 108Y | N0 | o
911 (997) GT3, GT2 | Pilot Sport Cup 2 | 235/35ZR19 | 91Y | N0 | o
911 (997) GT3 RS, GT2 RS | Pilot Sport Cup 2 | 245/35ZR19 | 93Y | N0 | o
911 (997) GT3 | Pilot Sport Cup 2 | 305/30ZR19 | 102Y | N0 | o
911 (997) GT3 RS, GT2 RS | Pilot Sport Cup 2 | 325/30ZR19 | 105Y | N0 | o
718 Cayman GT4 RS, Spyder RS | Pilot Sport Cup 2 | 245/35ZR20 | 95Y | N1 | o
718 Cayman GT4 RS, Spyder RS | Pilot Sport Cup 2 | 295/30ZR20 | 101Y | N1 | o
718 Cayman GT4 RS | Pilot Sport Cup 2 R Connect | 245/35ZR20 | 95Y | N0 | o
718 Cayman GT4 RS | Pilot Sport Cup 2 R Connect | 295/30ZR20 | 101Y | N0 | o
918 Spyder | Pilot Sport Cup 2 | 265/35ZR20 | 95Y | N0 | n
918 Spyder | Pilot Sport Cup 2 | 325/30ZR21 | 104Y | N0 | n
Carrera GT | Pilot Sport Cup 2 | 265/35ZR19 | 98Y | N0 | o
Carrera GT | Pilot Sport Cup 2 | 335/30ZR20 | 108Y | N0 | o
911 (992) Carrera | Pilot Sport 4S | 235/40ZR19 | 96Y | NA0 | o
911 (992) Carrera, S, 4S, Targa | Pilot Sport 4S | 245/35ZR20 | 95Y | NA0 | o
911 (992) Carrera | Pilot Sport 4S | 295/35ZR20 | 105Y | NA0 | o
911 (992) Carrera, S, 4S, Targa | Pilot Sport 4S | 305/30ZR21 | 104Y | NA0 | o
911 (991) Carrera, S, 4S, GTS, Turbo | Pilot Sport 4S | 245/35ZR20 | 95Y | N0 | o
911 (991) Carrera, S, 4S, GTS, Turbo | Pilot Sport 4S | 305/30ZR20 | 103Y | N0 | o
718 Boxster / Cayman (982, 981) | Pilot Sport 4S | 235/35ZR20 | 92Y | N0 | o
718 Boxster T / Cayman T | Pilot Sport 4S | 265/35ZR20 | 99Y | N0 | o
718 Boxster S / Cayman S | Pilot Sport 4S | 245/35ZR20 | 95Y | N0 | o
718 Boxster GTS, GTS 4.0, T, 25 ans / Cayman GTS, GTS 4.0, T (982, dès 2017, avant) | Pilot Sport 4S | 235/35ZR20 | 92Y | N0 | o
718 Boxster GTS, GTS 4.0, T, 25 ans / Cayman GTS, GTS 4.0, T (982, dès 2017, arrière) | Pilot Sport 4S | 265/35ZR20 | 99Y | N0 | o
718 Boxster S / Cayman S | Pilot Sport 4S | 295/30ZR20 | 101Y | N0 | o
911 (997) Carrera, S, 4S, Turbo ; Boxster (981) | Pilot Sport PS2 | 235/40ZR18 | 95Y | N4 | o
911 (997) Carrera ; Boxster (981) | Pilot Sport PS2 | 265/40ZR18 | 101Y | N4 | o
911 (997) Carrera, S, 4S ; Boxster / Cayman (987) | Pilot Sport PS2 | 235/35ZR19 | 91Y | N2 | o
911 (997) Carrera, S, 4S | Pilot Sport PS2 | 295/30ZR19 | 100Y | N2 | n
911 (997) Carrera, S, 4S | Pilot Sport PS2 | 305/30ZR19 | 102Y | N2 | o
911 (997) Targa 4 | Pilot Sport PS2 | 295/35ZR18 | 99Y | N4 | n
911 (997) Carrera 4, Cabriolet 4 (2006–2008, arrière) | Pilot Sport PS2 | 295/35ZR18 | 99Y | N4 | n
Boxster / Cayman (987, 2005–2008, arrière) | Pilot Sport PS2 | 265/40ZR18 | 101Y | N4 | o
Boxster / Cayman (987, 2005–2008, arrière) | Pilot Sport PS2 | 235/50ZR17 | 96Y | N1 | n
911 (964), 968, 928, 944, 924 | Pilot Sport PS2 | 225/40ZR18 | 92Y | N3 | o
911 (964, 993) Turbo | Pilot Sport PS2 | 265/35ZR18 | 97Y | N3 | o
911 (993) Carrera | Pilot Sport PS2 | 285/30ZR18 | 93Y | N3 | n
911 (964), 968, 928, 944 | Pilot Sport PS2 | 225/45ZR17 | 94Y | N3 | o
911 (964), 968, 928, 944 | Pilot Sport PS2 | 255/40ZR17 | 94Y | N3 | n
911 (996) Carrera, Carrera 4, Targa (avant) | Pilot Sport PS2 | 225/40ZR18 | 92Y | N3 | o
911 (996) Carrera, Carrera 4, Targa (jusqu'à 2001, arrière) | Pilot Sport PS2 | 265/35ZR18 | 97Y | N3 | o
911 (996) Carrera, Carrera 4, Targa (dès 2002, arrière) | Pilot Sport PS2 | 285/30ZR18 | 93Y | N3 | n
911 (996) Carrera, Carrera 4, Targa (arrière, 17 pouces) | Pilot Sport PS2 | 255/40ZR17 | 94Y | N3 | n
Boxster / Boxster S (986) (arrière, 17 pouces) | Pilot Sport PS2 | 255/40ZR17 | 94Y | N3 | n
911 (996) Turbo, Turbo S (2001–2005, avant) | Pilot Sport PS2 | 225/40ZR18 | 92Y | N3 | o
911 (996) GT3, GT3 RS (2004–2005, avant) | Pilot Sport PS2 | 235/40ZR18 | 95Y | N4 | o
Cayman, Cayman S, Cayman R (987, dès 2009, arrière) | Pilot Sport PS2 | 265/40ZR18 | 101Y | N4 | o
Cayman (987, dès 2009, arrière) | Pilot Sport PS2 | 235/50ZR17 | 96Y | N1 | n
Boxster (981) | Pilot Sport PS2 | 205/55ZR17 | 95Y | N1 | o
Cayman (981) | Pilot Sport PS2 | 235/50ZR17 | 96Y | N1 | n
Boxster / Cayman (987) | Pilot Sport PS2 | 265/35ZR19 | 94Y | N2 | n
911 classique (1969–1994), 964 Carrera 2/4 | Pilot Exalto 2 | 205/55ZR16 | 91Y | N0 | n
911 classique (1969–1994), 964 Carrera 2/4 | Pilot Exalto 2 | 225/50ZR16 | 92Y | N0 | n
Boxster (986), sauf Boxster S (avant) | Pilot Exalto 2 | 205/55ZR16 | 91Y | N0 | n
Boxster (986), sauf Boxster S (arrière) | Pilot Exalto 2 | 225/50ZR16 | 92Y | N0 | n
Panamera (971) Turbo, 4S, GTS, Turbo S | Pilot Sport 4 Acoustic | 275/40ZR20 | 106Y | N0 | o
Panamera (971) Turbo, Sport Turismo | Pilot Sport 4 Acoustic | 315/35ZR20 | 110Y | N0 | o
Panamera (971) Turbo Executive, 4S Executive | Pilot Sport 4 Acoustic | 275/35ZR21 | 103Y | N0 | o
Panamera (971) Turbo Executive, 4S Executive | Pilot Sport 4 Acoustic | 315/30ZR21 | 105Y | N0 | o
Panamera (971) Turbo S E-Hybrid | Pilot Sport 4 Acoustic | 325/30ZR21 | 108Y | N0 | o
Panamera (971) 4S E-Hybrid, Turbo S | Pilot Sport 4S | 275/35ZR21 | 103Y | ND0 | o
Panamera (971) 4S E-Hybrid, Turbo S | Pilot Sport 4S | 325/30ZR21 | 108Y | ND0 | o
Panamera (971) GTS, 4, 4S | Pilot Sport 4S | 275/40ZR20 | 106Y | ND0 | o
Panamera (971) GTS Sport Turismo, Turbo | Pilot Sport 4S | 315/35ZR20 | 110Y | ND0 | o
Panamera (971, 2017–2022) | Pilot Sport 4 | 265/45ZR19 | 105Y | ND1 | o
Panamera (971, 2017–2022) | Pilot Sport 4 | 295/40ZR19 | 108Y | ND1 | o
Panamera (972, depuis 2023) | Pilot Sport 4 | 265/45ZR19 | 105Y | ND0 | o
Panamera (972, depuis 2023) | Pilot Sport 4 | 295/40ZR19 | 108Y | ND0 | o
Panamera (972) E-Hybrid, Turbo | Pilot Sport S 5 | 275/35ZR21 | 103Y | ND0 | o
Panamera (972) E-Hybrid, Turbo | Pilot Sport S 5 | 325/30ZR21 | 108Y | ND0 | o
Panamera (972) Turbo S E-Hybrid | Pilot Sport Cup 2 | 275/35ZR21 | 103Y | ND1 | o
Panamera (972) Turbo S E-Hybrid | Pilot Sport Cup 2 | 325/30ZR21 | 108Y | ND1 | o
Panamera (970, 2010–2016) | Pilot Super Sport | 255/45ZR19 | 100Y | N0 | o
Panamera (970, 2010–2016) | Pilot Super Sport | 285/40ZR19 | 103Y | N0 | o
Panamera (970, 2010–2016) | Pilot Super Sport | 255/40ZR20 | 101Y | N0 | o
Panamera (970, 2010–2016) | Pilot Super Sport | 295/35ZR20 | 105Y | N0 | o
Cayenne (9YA, depuis 2023) | Pilot Sport 4 SUV | 285/45ZR21 | 113Y | NC0 | o
Cayenne (9YA) E-Hybrid | Pilot Sport 4 SUV | 315/40ZR21 | 115Y | NC0 | o
Cayenne (2018–2022) | Latitude Sport 3 | 255/55ZR19 | 111Y | N0 | o
Cayenne (2018–2022) | Latitude Sport 3 | 275/50ZR19 | 112Y | N0 | o
Cayenne (2018–2022) E-Hybrid, GTS Coupé | Pilot Sport 4S | 285/35ZR22 | 106Y | N0 | o
Cayenne (2018–2022) E-Hybrid, GTS Coupé | Pilot Sport 4S | 315/30ZR22 | 107Y | N0 | o
Cayenne (2015–2017, 2003–2010) | Latitude Sport | 255/55R18 | 109Y | N1 | o
Cayenne (2015–2017) | Latitude Sport 3 | 265/50R19 | 110Y | N1 | o
Cayenne (2015–2017) | Latitude Sport 3 | 295/35R21 | 107Y | N1 | o
Cayenne (2011–2017) S E-Hybrid, Turbo | Latitude Sport | 275/45R20 | 110Y | N0 | o
Cayenne (2003–2010) | Latitude Sport | 275/45R19 | 108Y | N0 | o
Cayenne (2003–2010) | Latitude Tour HP | 275/45R19 | 108V | N0 | o
Cayenne (2003–2010) | Latitude Tour HP | 255/55R18 | 109V | N2 | o
Cayenne (2003–2010) | 4x4 Diamaris | 275/40R20 | 106Y | N1 | o
Cayenne (2003–2010) | Latitude Sport | 295/35R21 | 107Y | N1 | o
Macan électrique (depuis 2024) | Pilot Sport EV | 235/55R20 | 105Y | NE0 | o
Macan électrique (depuis 2024) | Pilot Sport EV | 285/45R20 | 112Y | NE0 | o
Macan électrique (depuis 2024) | Pilot Sport EV | 255/45R21 | 106Y | NE0 | o
Macan électrique (depuis 2024) | Pilot Sport EV | 295/40R21 | 111Y | NE0 | o
Macan (2018–2023) | Pilot Sport 4 SUV | 235/55R19 | 101Y | NE0 | n
Macan (2018–2023) | Pilot Sport 4 SUV | 255/50R19 | 103Y | NE0 | n
Macan (2014–2023) | Latitude Sport 3 | 235/60R18 | 103W | N1 | n
Macan (2014–2023) | Latitude Sport 3 | 255/55R18 | 105W | N1 | n
Macan (2014–2023) | Latitude Sport 3 | 235/55R19 | 101Y | N0 | n
Macan (2014–2023) | Latitude Sport 3 | 255/50R19 | 103Y | N0 | n
Macan (2014–2023) | Latitude Sport 3 | 265/45R20 | 104Y | N0 | n
Macan (2014–2023) | Latitude Sport 3 | 295/40R20 | 106Y | N0 | n
Macan (2014–2023) | Latitude Sport 3 | 265/40R21 | 101Y | N0 | n
Macan (2014–2023) | Latitude Sport 3 | 295/35R21 | 103Y | N0 | n
Macan (2014–2023) | Latitude Sport 3 | 265/40R21 | 101Y | N2 | n
Macan (2014–2023) | Latitude Sport 3 | 295/35R21 | 103Y | N2 | n
Taycan (depuis 2019) | Pilot Sport 4 | 225/55R19 | 103Y | NF0 | o
Taycan (depuis 2019) | Pilot Sport 4 | 275/45R19 | 108Y | NF0 | o
Taycan (depuis 2019) | Pilot Sport 4 | 245/45R20 | 103Y | NF0 | o
Taycan (depuis 2019) | Pilot Sport 4 | 285/40R20 | 108Y | NF0 | o
Taycan (2019–2023), version faible résistance au roulement | Pilot Sport 4 | 245/45R20 | 103V | NF0 | o
911 (992) Carrera (depuis 2024) | Pilot Alpin 5 | 245/35R20 | 95V | NA0 | o
911 (992) Carrera (depuis 2024) | Pilot Alpin 5 | 295/30R21 | 102V | NA0 | o
911 (992) GTS (depuis 2024) | Pilot Alpin 5 | 245/35R20 | 95V | NA2 | o
911 (992) GTS (depuis 2024) | Pilot Alpin 5 | 305/30R21 | 104V | NA2 | o
911 (992) GT3, GT3 RS, Turbo S | Pilot Alpin 5 | 245/35R20 | 95V | NA5 | o
911 (992) GT3, GT3 RS, Turbo S | Pilot Alpin 5 | 305/30R21 | 104V | NA5 | o
911 (992) Turbo (2019–2023) | Pilot Alpin P | 245/35R20 | 95V | NA5 | o
911 (991) GT3 RS, GT2 RS, Carrera T, Carrera S ; 718 Cayman GT4 | Pilot Alpin PA4 | 245/35R20 | 91V | N1 | n
911 (991) GT3 RS, GT2 RS | Pilot Alpin PA4 | 315/35R20 | 110V | N0 | o
911 (991) Carrera T, Carrera S ; 718 Cayman GT4 RS | Pilot Alpin PA4 | 295/30R20 | 101V | N1 | o
911 classique (964), 928, 944, Boxster (986) | Pilot Alpin 5 | 205/55R16 | 91H | N0 | n
911 (964) Speedster, 928, 944 Turbo | Pilot Alpin 5 | 225/50R16 | 96H | N0 | n
718 Spyder (depuis 2019) | Pilot Alpin PA4 | 235/35R20 | 92V | N0 | o
718 Spyder RS | Pilot Alpin PA4 | 275/30R20 | 97V | N0 | o
718 Boxster (depuis 2017) | Pilot Alpin PA4 | 235/40R19 | 92V | N0 | n
718 Boxster T | Pilot Alpin PA4 | 265/40R19 | 98V | N0 | n
Panamera (972, depuis 2023) | Pilot Alpin 5 | 275/40R20 | 106V | ND0 | o
Panamera (972, depuis 2023) | Pilot Alpin 5 | 315/35R20 | 110V | ND0 | o
Panamera (972) E-Hybrid | Pilot Alpin 5 | 275/35R21 | 105V | ND0 | n
Panamera (972) E-Hybrid | Pilot Alpin 5 | 315/30R21 | 109V | ND0 | n
Panamera (971, 2017–2022) | Pilot Alpin PA4 | 265/45R19 | 105V | N0 | o
Panamera (971, 2017–2022) | Pilot Alpin PA4 | 295/40R19 | 108V | N0 | o
Panamera (971, 2017–2022) | Pilot Alpin PA4 | 275/40R20 | 106V | N0 | o
Panamera (971, 2017–2022) | Pilot Alpin PA4 | 315/35R20 | 110V | N0 | o
Panamera (970, 2010–2016) | Pilot Alpin PA4 | 255/45R19 | 100V | N1 | n
Panamera (970, 2010–2016) | Pilot Alpin PA4 | 285/40R19 | 103V | N1 | n
Panamera (970, 2010–2016) | Pilot Alpin PA4 | 255/40R20 | 101V | N0 | o
Panamera (970, 2010–2016) | Pilot Alpin PA4 | 285/35R20 | 104V | N0 | o
Cayenne (9YA, depuis 2023) | Pilot Alpin 5 SUV | 255/55R20 | 110V | NC0 | o
Cayenne (9YA) E-Hybrid | Pilot Alpin 5 SUV | 295/45R20 | 114V | NC0 | o
Cayenne (9YA) S | Pilot Alpin 5 SUV | 285/45R21 | 113V | NC0 | o
Cayenne (9YA) S E-Hybrid | Pilot Alpin 5 SUV | 305/40R21 | 113V | NC0 | o
Cayenne (2018–2022) | Pilot Alpin 5 SUV | 255/55R19 | 111V | N0 | o
Cayenne (2018–2022) | Pilot Alpin 5 SUV | 275/50R19 | 112V | N0 | o
Cayenne (2018–2022) | Pilot Alpin 5 SUV | 275/45R20 | 110V | N0 | o
Cayenne (2018–2022) | Pilot Alpin 5 SUV | 305/40R20 | 112V | N0 | o
Cayenne (2018–2022) | Pilot Alpin 5 SUV | 275/40R21 | 107V | N0 | o
Cayenne (2018–2022) | Pilot Alpin 5 SUV | 305/35R21 | 109V | N0 | o
Cayenne (2015–2017) | Latitude Alpin | 255/55R18 | 109V | N1 | o
Cayenne (2015–2017) Diesel, GTS | Latitude Alpin LA2 | 275/45R20 | 110V | N0 | o
Cayenne (2003–2010) | Latitude Alpin LA2 | 235/65R17 | 108H | N0 | o
Cayenne (2003–2010) | Latitude Alpin LA2 | 255/55R18 | 109V | N0 | o
Cayenne (2003–2010) | Latitude Alpin LA2 | 255/50R19 | 107V | N0 | o
Cayenne (2003–2010) | Latitude Alpin LA2 | 275/40R20 | 106V | N0 | o
Macan électrique (depuis 2024) | Pilot Alpin 5 SUV | 235/55R20 | 105V | NE0 | o
Macan électrique (depuis 2024) | Pilot Alpin 5 SUV | 285/45R20 | 112V | NE0 | o
Macan électrique (depuis 2024) | Pilot Alpin 5 SUV | 255/45R21 | 106V | NE0 | o
Macan électrique (depuis 2024) | Pilot Alpin 5 SUV | 285/40R21 | 109V | NE0 | o
Macan (depuis 2014) | Pilot Alpin 5 SUV | 265/45R20 | 104V | N0 | n
Macan S (depuis 2014) | Pilot Alpin 5 SUV | 295/40R20 | 106V | N0 | n
Taycan (depuis 2019) | Pilot Alpin 5 | 245/45R20 | 103V | NF0 | o
Taycan 4S (depuis 2019) | Pilot Alpin 5 | 285/40R20 | 108V | NF0 | o
"""


def pneus_porsche():
    """Pneus Michelin homologués Porsche au format du référentiel (+ « vehicules » : modèles Porsche)."""
    res = {}
    for ligne in LIGNES.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 6:
            continue
        modeles, gamme, dim, indices, n, xl = champs
        d = analyser(f"{dim.replace('ZR', 'R')} {indices} {n} (Porsche){' XL' if xl == 'o' else ''}")
        if not d:
            continue
        cle = (gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"],
               d["indice_vitesse"], d["numero_oem"])
        if cle in res:   # même pneu pour plusieurs Porsche : modèles regroupés
            res[cle]["vehicules"] += f" ; {modeles}"
            continue
        res[cle] = {"manufacturier": "MICHELIN", "nom_type": gamme, "type_pneus": SAISONS.get(gamme, "ete"),
                    **d, "vehicules": f"Porsche {modeles}"}
    return list(res.values())
