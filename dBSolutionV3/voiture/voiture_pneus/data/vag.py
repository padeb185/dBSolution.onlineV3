# -*- coding: utf-8 -*-
"""
Pneus PIRELLI homologués par le groupe VOLKSWAGEN : Audi, Volkswagen, SEAT, Cupra et Skoda.

Marquages sur le flanc (relevés tels qu'affichés par Pirelli) :
  - Audi : AO, AO1 (Audi Original), AOE (version Seal Inside / runflat Audi) ;
           R0, R1, RO1, RO2 (Audi Sport : RS, R8…), RE0, RE1 (Audi Sport électriques : RS e-tron GT…) ;
  - Volkswagen, SEAT, Cupra, Skoda : « + » (homologation commune aux marques du groupe hors Audi) ;
  - « AO + » : pneu homologué à la fois par Audi et par les autres marques du groupe.
Un pneu marqué est homologué pour les véhicules qui le reçoivent en monte d'origine : à monter par train
complet, sans mélanger les marquages. Les modèles précis ne sont pas indiqués par Pirelli et ne sont pas
déduits ici (le même marquage couvre de nombreux modèles du groupe).

Source (consultée en décembre 2026) : catalogue Pirelli Royaume-Uni, pages par dimension
(pirelli.com/tyres/en-gb/car/catalogue/size/<dimension>), cartes marquées « AUDI » / « VOLKSWAGEN + »,
pour les dimensions d'origine courantes du groupe (16 à 22 pouces). Dimensions consultées sans pneu marqué :
205/55R16, 215/55R16, 205/60R16, 215/60R16, 215/60R17, 215/65R17, 225/45R18, 235/40R18, 245/45R18,
225/35R19, 245/40R19, 235/45R19, 245/45R20, 265/45R20, 285/30R20, 265/40R21, 285/35R22.
Liste PARTIELLE : à compléter (même format) pour d'autres dimensions ou manufacturiers.
Format d'une ligne : "<gamme> | <dimension> | <indices> | <marquage> | <XL o/n>"
(indices entre parenthèses : ZR, homologué au-delà de la vitesse indiquée).
"""
from .michelin import analyser

# Marquage → constructeurs (format « CODE (constructeurs) » du référentiel)
CONSTRUCTEURS = {
    "AO": "Audi", "AO1": "Audi", "AOE": "Audi",
    "R0": "Audi RS", "R1": "Audi RS", "RO1": "Audi RS", "RO2": "Audi RS", "RE0": "Audi RS", "RE1": "Audi RS",
    "+": "Seat, Skoda, Volkswagen",
}


def _saison(gamme):
    g = gamme.casefold()
    if "all season" in g:
        return "4saisons"
    if "winter" in g:
        return "hiver"
    return "ete"


LIGNES = """
Cinturato P7 (P7C2) | 225/45R17 | 91Y | AO | n
Winter Sottozero 3 | 225/50R17 | 98H | AO | o
Cinturato P7 Blue | 225/50R17 | 94H | AO | n
Cinturato P7 | 225/50R17 | 98Y | AO | o
Cinturato P7 (P7C2) | 225/55R17 | 101Y | R0 | o
Cinturato P7 | 225/55R17 | 97Y | AO | n
Cinturato Winter 2 | 215/55R17 | 94H | + | n
Scorpion Verde | 235/55R17 | 99V | AO | n
Winter Sottozero 3 | 225/40R18 | 92V | AO1 | o
Cinturato P7 (P7C2) | 225/40R18 | 92Y | AO | o
Cinturato P7 | 245/40R18 | 93Y | AO | n
Cinturato P7 | 245/40R18 | 97Y | AO | o
Winter Sottozero 3 | 245/40R18 | 97V | AO | o
Cinturato Winter 2 | 235/45R18 | 94V | + | n
Cinturato Winter 2 | 235/45R18 | 98H | R0 | o
Cinturato P7 (P7C2) | 235/45R18 | 98Y | RE0 | o
Cinturato P7 (P7C2) | 235/45R18 | 94W | + | n
Cinturato P7 (P7C2) | 235/45R18 | 98Y | R0 | o
Winter Sottozero 3 | 225/50R18 | 99H | AO | o
Winter Sottozero 3 | 235/55R18 | 104H | AO | o
Winter Sottozero 3 | 225/55R18 | 102V | AO | o
Cinturato P7 | 225/55R18 | 102Y | AO | o
Scorpion Winter 2 | 235/60R18 | 107H | R0 | o
Scorpion | 235/60R18 | 103T | + | n
Scorpion | 235/60R18 | 107W | R0 | o
Scorpion Verde | 235/60R18 | 103W | AO | n
Scorpion Zero All Season | 235/60R18 | 103T | + | n
Scorpion Zero All Season | 255/55R18 | 105T | + | n
Winter Sottozero 3 | 235/35R19 | 91V | RO1 | o
P Zero (PZ4) | 235/35R19 | 91Y | RO2 | o
P Zero (PZ4) | 235/35R19 | 91Y | AO1 | o
Winter Sottozero Serie II | 235/40R19 | 96V | AO | o
Cinturato P7 (P7C2) | 235/40R19 | 96W | + | o
Winter Sottozero 3 | 225/40R19 | 93V | AO | o
P Zero (PZ4) | 225/40R19 | 93W | AO | o
P Zero Winter | 245/35R19 | 93V | AO | o
P Zero (PZ4) | 245/35ZR19 | (93Y) | AO | o
P Zero R | 245/35ZR19 | (93Y) | R1 | o
P Zero (PZ4) | 245/35R19 | 93Y | AO | o
P Zero | 255/35R19 | 96Y | AO | o
P Zero (PZ4) | 255/30R19 | 91Y | RO2 | o
Winter Sottozero 3 | 255/40R19 | 100V | RO1 | o
P Zero | 255/40R19 | 100Y | AO | o
Winter Sottozero 3 | 245/45R19 | 102V | AO | o
P Zero (PZ4) | 245/45R19 | 102Y | AO | o
Cinturato Winter 2 | 255/45R19 | 100H | + | n
Cinturato All Season SF2 | 255/45R19 | 100T | + | n
Cinturato P7 (P7C2) | 255/45R19 | 100T | + | n
Cinturato P7 | 255/45R19 | 104Y | AO | o
Cinturato P7 | 255/45R19 | 104Y | AO1 | o
Cinturato Winter 2 | 235/50R19 | 99H | + | n
Winter Sottozero Serie II | 235/50R19 | 103H | AO | o
Cinturato All Season SF2 | 235/50R19 | 99T | + | n
Cinturato P7 (P7C2) | 235/50R19 | 99T | + | n
Scorpion Winter | 235/55R19 | 101T | AO + | n
Scorpion Winter 2 | 235/55R19 | 105H | R0 | o
Scorpion Winter | 235/55R19 | 101H | AO | n
Scorpion Zero All Season | 235/55R19 | 101T | AO + | n
Scorpion | 235/55R19 | 105W | RE0 | o
Scorpion | 235/55R19 | 101T | AO + | n
Scorpion | 235/55R19 | 101T | + | n
Scorpion | 235/55R19 | 105T | + | o
Scorpion Winter | 255/50R19 | 103T | AO + | n
Scorpion Zero All Season | 255/50R19 | 103T | AO + | n
Scorpion | 255/50R19 | 103T | + | n
Scorpion | 255/50R19 | 103T | AO + | n
Scorpion | 255/50R19 | 107T | + | o
Scorpion Winter | 255/55R19 | 111H | R0 | o
Scorpion Winter | 255/55R19 | 111H | AO | o
Scorpion Verde All Season | 255/55R19 | 111H | AOE | o
Scorpion | 255/55R19 | 111H | RE0 | o
Scorpion Verde | 255/55R19 | 111V | AO | o
P Zero (PZ4) | 295/35ZR19 | (104Y) | AO | o
Scorpion Winter 2 | 255/45R20 | 105V | R0 | o
Scorpion Winter | 255/45R20 | 101V | AO | n
Scorpion Verde All Season | 255/45R20 | 101H | AO | n
P Zero (PZ4) | 255/45R20 | 105W | RE0 | o
Scorpion | 255/45R20 | 101T | AO + | n
P Zero (PZ4) | 255/45R20 | 105W | R0 | o
P Zero (PZ4) | 255/45R20 | 105W | R1 | o
Scorpion Verde | 255/45R20 | 101W | AO | n
Winter Sottozero 3 | 255/40R20 | 101W | AO | o
Cinturato P7 (P7C2) | 255/40R20 | 101H | + | o
P Zero (PZ4) | 255/40R20 | 101H | + | o
Scorpion | 255/40R20 | 101V | + | o
P Zero (PZ4) | 255/40R20 | 101Y | AO1 | o
P Zero | 265/35R20 | 99Y | AO | o
P Zero | 275/35ZR20 | (102Y) | RO1 | o
P Zero | 255/35R20 | 97Y | AO | o
Scorpion | 235/50R20 | 100T | AO + | n
Scorpion Winter | 255/50R20 | 109H | AO | o
P Zero (PZ4) | 255/50R20 | 109W | RE0 | o
P Zero (PZ4) | 255/50R20 | 109W | R0 | o
P Zero Winter | 235/45R20 | 100H | R0 | o
P Zero (PZ4) | 235/45R20 | 100Y | RE1 | o
Cinturato P7 (P7C2) | 235/45R20 | 100H | + | o
P Zero (PZ4) | 235/45R20 | 100H | + | o
Scorpion Zero Asimmetrico | 275/45R20 | 110H | AO | o
P Zero (PZ4) | 285/40R21 | 109W | R0 | o
P Zero (PZ4) | 285/40R21 | 109Y | AO1 | o
Scorpion Verde | 285/40R21 | 109Y | AO | o
Scorpion | 255/40R21 | 102T | AO + | o
P Zero (PZ4) | 255/40R21 | 102Y | R0 | o
P Zero (PZ4) | 255/40R21 | 102Y | RO1 | o
P Zero | 255/40R21 | 102Y | RO1 | o
Winter Sottozero 3 | 285/30R21 | 100W | RO1 | o
P Zero | 285/30ZR21 | (100Y) | RO1 | o
P Zero R | 285/30R21 | 103Y | R0 | o
P Zero | 275/30ZR21 | (98Y) | RO1 | o
Scorpion | 235/45R21 | 101T | AO + | o
P Zero (PZ4) | 255/45R21 | 106W | R1 | o
Scorpion Winter 2 | 285/40R22 | 110V | R0 | o
P Zero (PZ5) | 285/40R22 | 110Y | R0 | o
"""


def _vehicules(marquages):
    marques = []
    if any(m != "+" for m in marquages):
        marques.append("Audi")
    if "+" in marquages:
        marques.append("Volkswagen, SEAT, Cupra, Skoda")
    return " ; ".join(marques)


def pneus_vag():
    """Pneus Pirelli homologués Audi / Volkswagen / SEAT / Cupra / Skoda au format du référentiel."""
    res = {}
    for ligne in LIGNES.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 5:
            continue
        gamme, dim, indices, marquage, xl = champs
        codes = marquage.split()
        oe = " ".join(f"{c} ({CONSTRUCTEURS[c]})" for c in codes)
        d = analyser(f"{dim.replace('ZR', 'R')} {indices} {oe}{' XL' if xl == 'o' else ''}")
        if not d:
            continue
        cle = ("PIRELLI", gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"],
               d["indice_vitesse"], d["numero_oem"])
        if cle in res:
            continue
        res[cle] = {"manufacturier": "PIRELLI", "nom_type": gamme, "type_pneus": _saison(gamme), **d,
                    "vehicules": _vehicules(codes)}
    return list(res.values())
