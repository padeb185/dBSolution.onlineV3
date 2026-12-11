# -*- coding: utf-8 -*-
"""
Pneus de la liste officielle Tesla (étiquetage des pneus, monte d'origine) : Model S, Model X, Model 3, Model Y.

Source (consultée en décembre 2026) : page Tesla « Reifenkennzeichnung » (www.tesla.com/de_LU/tyrelabelling), un tableau
par jeu de pneus : pneu (manufacturier, gamme, avant / arrière), taille, indice de charge, symbole de vitesse, type
(Sommer / Winter / Track). La page ne donne ni l'année ni la version des modèles, ni les marquages T0 / T1 / XL :
ils ne sont pas repris (le marquage Tesla T0 / T1 / T2 reste reconnu dans conseil.py). Les noms de gammes sont repris
tels qu'affichés (« CSCSP » : désignation Continental de la page, non développée ici). Track : pneus piste
(Model S Plaid, Model 3 Performance), enregistrés en été. Doublons de la page fusionnés.

Format : "<modèle (jeu) (position)> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Tesla)"}

LISTE = """
Tesla Model S (jeu 1) (avant) | PIRELLI | P Zero 4 | 255/45 R 19 104 Y | ete |
Tesla Model S (jeu 1) (arrière) | PIRELLI | P Zero 4 | 285/40 R 19 107 Y | ete |
Tesla Model S (jeu 2) (avant) | MICHELIN | Pilot Sport 4 S | 265/35 R 21 101 Y | ete |
Tesla Model S (jeu 2) (arrière) | MICHELIN | Pilot Sport 4 S | 295/30 R 21 102 Y | ete |
Tesla Model S (hiver 1) (avant) | PIRELLI | Sottozero 3 | 255/45 R 19 104 W | hiver |
Tesla Model S (hiver 1) (arrière) | PIRELLI | Sottozero 3 | 285/40 R 19 107 V | hiver |
Tesla Model S (hiver 2) (avant) | PIRELLI | Sottozero 3 | 265/35 R 21 101 W | hiver |
Tesla Model S (hiver 2) (arrière) | PIRELLI | Sottozero 3 | 295/30 R 21 102 W | hiver |
Tesla Model S (piste) (avant) | GOODYEAR | Supercar 3R | 285/35 R 20 104 Y | ete |
Tesla Model S (piste) (arrière) | GOODYEAR | Supercar 3R | 305/30 R 20 103 Y | ete |
Tesla Model S (avant) | CONTINENTAL | CSCSP | 245/35 R 21 96 Y | ete |
Tesla Model S (arrière) | CONTINENTAL | CSCSP | 265/35 R 21 101 Y | ete |
Tesla Model S (avant) | MICHELIN | Pilot Sport 4 S | 245/35 R 21 96 Y | ete |
Tesla Model S (arrière) | MICHELIN | Pilot Sport 4 S | 265/35 R 21 101 Y | ete |
Tesla Model S (hiver) (avant) | PIRELLI | P Zero Winter | 255/45 R 19 104 V | hiver |
Tesla Model S (hiver) | PIRELLI | Sottozero 3 | 245/45 R 19 102 V | hiver |
Tesla Model X (jeu 1) (avant) | MICHELIN | Latitude Sport 3 | 255/45 R 20 105 Y | ete |
Tesla Model X (jeu 1) (arrière) | MICHELIN | Latitude Sport 3 | 275/45 R 20 110 Y | ete |
Tesla Model X (jeu 2) (avant) | CONTINENTAL | SportContact 6 | 265/35 R 22 102 Y | ete |
Tesla Model X (jeu 2) (arrière) | CONTINENTAL | SportContact 6 | 285/35 R 22 106 Y | ete |
Tesla Model X (jeu 3) (avant) | MICHELIN | Pilot Sport EV | 265/45 R 20 108 Y | ete |
Tesla Model X (jeu 3) (arrière) | MICHELIN | Pilot Sport EV | 275/45 R 20 110 Y | ete |
Tesla Model X (jeu 4) (avant) | GOODYEAR | Eagle F1 Asymmetric 3 | 265/35 R 22 102 W | ete |
Tesla Model X (jeu 4) (arrière) | GOODYEAR | Eagle F1 Asymmetric 3 | 285/35 R 22 106 W | ete |
Tesla Model X (hiver) (avant) | PIRELLI | Winter Scorpion | 265/45 R 20 108 V | hiver |
Tesla Model X (hiver) (arrière) | PIRELLI | Winter Scorpion | 275/45 R 20 110 V | hiver |
Tesla Model X (hiver) | PIRELLI | Winter Scorpion | 265/50 R 19 110 V | hiver |
Tesla Model 3 | HANKOOK | Ventus S1 evo3 | 235/40 R 19 96 W | ete |
Tesla Model 3 | MICHELIN | Pilot Sport 4 | 235/45 ZR 18 98 Y | ete |
Tesla Model 3 | MICHELIN | e.Primacy | 235/45 R 18 98 V | ete |
Tesla Model 3 | MICHELIN | Pilot Sport 4 | 245/35 ZR 20 95 Y | ete |
Tesla Model 3 | PIRELLI | P Zero 4 | 235/35 R 20 92 Y | ete |
Tesla Model 3 | PIRELLI | P Zero 4 | 235/40 R 19 96 W | ete |
Tesla Model 3 | HANKOOK | iON evo | 235/40 R 19 96 W | ete |
Tesla Model 3 (hiver) | PIRELLI | Sottozero 3 | 235/45 R 18 98 V | hiver |
Tesla Model 3 (hiver) (avant) | PIRELLI | P Zero Winter | 235/40 R 19 96 V | hiver |
Tesla Model 3 (hiver) (arrière) | PIRELLI | P Zero Winter | 265/35 R 19 98 W | hiver |
Tesla Model 3 (hiver) | PIRELLI | Sottozero 3 | 235/35 R 20 92 W | hiver |
Tesla Model 3 | MICHELIN | Pilot Sport Cup 2 | 245/35 ZR 20 95 Y | ete |
Tesla Model 3 | GITI | Control P10 | 235/45 R 18 98 Y | ete |
Tesla Model 3 | BRIDGESTONE | Turanza T005 EV | 235/45 R 18 98 V | ete |
Tesla Model 3 (piste) (arrière) | PIRELLI | P Zero 4 | 275/30 R 20 97 Y | ete |
Tesla Model 3 (piste) (avant) | PIRELLI | P Zero Trofeo RS | 235/35 ZR 20 88 Y | ete |
Tesla Model 3 (piste) (arrière) | PIRELLI | P Zero Trofeo RS | 275/30 ZR 20 102 Y | ete |
Tesla Model Y | MICHELIN | Pilot Sport EV | 255/40 R 20 101 W | ete |
Tesla Model Y | PIRELLI | P Zero 4 | 255/45 R 19 104 Y | ete |
Tesla Model Y | HANKOOK | Ventus S1 evo3 EV | 255/45 R 19 104 W | ete |
Tesla Model Y (avant) | PIRELLI | P Zero 4 | 255/35 R 21 98 W | ete |
Tesla Model Y (arrière) | PIRELLI | P Zero 4 | 275/35 R 21 103 W | ete |
Tesla Model Y (hiver) | PIRELLI | Sottozero 3 | 255/45 R 19 104 W | hiver |
Tesla Model Y (hiver) (avant) | PIRELLI | Sottozero 3 | 255/35 R 21 98 W | hiver |
Tesla Model Y (hiver) (arrière) | PIRELLI | Sottozero 3 | 275/35 R 21 103 W | hiver |
Tesla Model Y (hiver) | PIRELLI | Sottozero 3 | 255/40 R 20 101 W | hiver |
Tesla Model Y | CONTINENTAL | SportContact 7 | 255/45 R 19 104 W | ete |
Tesla Model Y | HANKOOK | iON evo SUV | 235/55 R 18 104 W | ete |
Tesla Model Y | HANKOOK | iON GT SUV | 235/55 R 18 104 H | ete |
Tesla Model Y (avant) | PIRELLI | P Zero 5 | 255/35 R 21 98 W | ete |
Tesla Model Y (arrière) | PIRELLI | P Zero 5 | 275/35 R 21 103 W | ete |
"""


def pneus_tesla():
    return construire(LISTE, HOMOLOGATIONS)
