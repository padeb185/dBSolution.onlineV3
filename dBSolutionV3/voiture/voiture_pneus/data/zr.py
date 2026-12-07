# -*- coding: utf-8 -*-
"""Pneus ZR à indice de vitesse entre parenthèses « (Y) » : homologués AU-DELÀ de 300 km/h
(indice « ZR Y » du référentiel). Un « Y » sans parenthèses reste limité à 300 km/h.

Seules les dimensions dont le marquage « (Y) » est documenté sont reprises :
- Michelin Pilot Sport 4S : liste des tailles (Y) de tire-reviews.com (étiquettes UE) ;
- Michelin Pilot Sport Cup 2 : liste des tailles (Y) de tyrereview.com.au ; Bugatti Chiron (Michelin) ;
- Michelin Pilot Sport Cup 2 R : Ferrari SF90 (ferrari.com) ;
- Pirelli P Zero / P Zero R : fiche pneus Porsche 911 (992) et Bugatti Chiron ;
- Bridgestone Potenza Race : fiches reifen.com (225/45 ZR17 (94Y), 245/40 ZR18 (97Y)).
Les codes d'homologation sont convertis en « CODE (constructeurs) » via CODES_OE de prix.py."""

from .michelin import analyser

GAMMES = {
    ("MICHELIN", "Pilot Sport 4S"): ("ete", """
225/45ZR17 (94Y) XL
265/40ZR17 (100Y) XL
205/40ZR18 (86Y) XL
215/35ZR18 (84Y) XL
215/40ZR18 (89Y) XL
225/40ZR18 (92Y) XL
225/50ZR18 (99Y) XL
245/35ZR18 (92Y) XL
245/45ZR18 (100Y) XL
285/30ZR18 (97Y) XL
285/40ZR18 (105Y) XL
295/30ZR18 (98Y) XL
295/45ZR18 (112Y) XL
225/35ZR19 (88Y) XL
225/40ZR19 (93Y) XL *
225/45ZR19 (96Y) XL
235/35ZR19 (91Y) XL MO1 *
235/40ZR19 (96Y) XL
245/30ZR19 (89Y) XL
245/35ZR19 (89Y)
245/35ZR19 (93Y) XL MO1 *
245/40ZR19 (98Y) XL MO1
255/30ZR19 (91Y) XL
255/35ZR19 (92Y)
255/35ZR19 (96Y) XL * MO1 MO
255/40ZR19 (100Y) XL
265/30ZR19 (93Y) XL
265/35ZR19 (98Y) XL MO1
275/30ZR19 (96Y) XL
275/35ZR19 (96Y)
275/35ZR19 (100Y) XL *
275/40ZR19 (105Y) XL MO1
285/30ZR19 (98Y) XL MO1
285/35ZR19 (103Y) XL
295/25ZR19 (94Y) XL
295/30ZR19 (100Y) XL
305/30ZR19 (102Y) XL
315/30ZR19 (104Y) XL
325/30ZR19 (105Y) XL
355/30ZR19 (110Y) XL
215/45ZR20 (95Y) XL
225/35ZR20 (90Y) XL
235/30ZR20 (88Y) XL
235/35ZR20 (92Y) XL T0 N0
235/40ZR20 (96Y) XL
235/45ZR20 (100Y) XL
245/30ZR20 (90Y) XL AO
245/35ZR20 (95Y) XL N0 K2 MO1 K1 MO
245/40ZR20 (99Y) XL
245/45ZR20 (103Y) XL
255/30ZR20 (92Y) XL
255/35ZR20 (93Y)
255/35ZR20 (97Y) XL
255/40ZR20 (101Y) XL MO1
255/45ZR20 (105Y) XL
265/30ZR20 (94Y) XL MO1
265/35ZR20 (99Y) XL N0 MO1
265/40ZR20 (104Y) XL MO1
275/30ZR20 (97Y) XL MO
275/35ZR20 (102Y) XL * MO1
275/40ZR20 (106Y) XL ND0
285/25ZR20 (93Y) XL
285/30ZR20 (99Y) XL MO1 *
285/35ZR20 (104Y) XL * K2
295/25ZR20 (95Y) XL
295/30ZR20 (101Y) XL MO1 N0
295/35ZR20 (105Y) XL K1 MO1
305/25ZR20 (97Y) XL
305/30ZR20 (99Y)
305/30ZR20 (103Y) XL N0 AO
305/35ZR20 (104Y)
315/30ZR20 (104Y) XL
315/35ZR20 (106Y)
325/25ZR20 (101Y) XL
345/30ZR20 (106Y)
245/30ZR21 (91Y) XL
245/35ZR21 (96Y) XL T0
245/40ZR21 (100Y) XL
255/30ZR21 (93Y) XL
255/35ZR21 (98Y) XL
265/30ZR21 (96Y) XL
265/35ZR21 (101Y) XL T0 T2 MO1
275/25ZR21 (92Y) XL
275/30ZR21 (98Y) XL
275/35ZR21 (103Y) XL MO1 ND0
285/30ZR21 (100Y) XL
295/25ZR21 (96Y) XL
295/30ZR21 (102Y) XL T2
305/25ZR21 (98Y) XL
305/30ZR21 (104Y) XL NA0
325/25ZR21 (102Y) XL
325/30ZR21 (108Y) XL ND0
345/25ZR21 (104Y) XL
355/25ZR21 (107Y) XL
245/30ZR22 (92Y) XL
255/30ZR22 (95Y) XL
265/35ZR22 (102Y) XL
265/40ZR22 (106Y) XL
275/35ZR22 (104Y) XL
275/40ZR22 (108Y) XL
285/25ZR22 (95Y) XL
285/30ZR22 (101Y) XL
285/35ZR22 (106Y) XL N0
295/25ZR22 (97Y) XL
295/35ZR22 (108Y) XL
315/30ZR22 (107Y) XL N0 *
335/25ZR22 (105Y) XL
"""),
    ("MICHELIN", "Pilot Sport Cup 2"): ("semi_slick", """
215/45ZR17 (91Y)
225/45ZR17 (94Y)
205/40ZR18 (86Y) XL
225/40ZR18 (92Y) XL
285/30ZR18 (97Y)
295/30ZR18 (98Y)
235/35ZR19 (91Y) XL
235/40ZR19 (96Y) XL
245/35ZR19 (93Y) XL
255/35ZR19 (96Y) XL
265/35ZR19 (98Y) XL
275/35ZR19 (100Y) XL
285/30ZR19 (94Y)
285/35ZR19 (98Y)
295/35ZR19 (104Y)
305/30ZR19 (98Y)
305/30ZR19 (102Y) XL
305/35ZR19 (106Y)
315/30ZR19 (100Y)
325/30ZR19 (105Y) XL
345/30ZR19 (109Y)
245/30ZR20 (90Y) XL
245/35ZR20 (95Y)
255/35ZR20 (97Y) XL
265/35ZR20 (95Y)
265/35ZR20 (99Y) XL
275/35ZR20 (102Y) XL
285/30ZR20 (99Y) XL BG
295/30ZR20 (101Y) XL
295/35ZR20 (105Y)
305/30ZR20 (103Y) XL
305/35ZR20 (107Y) XL
315/25ZR20 (99Y)
315/30ZR20 (104Y) XL
325/30ZR20 (106Y) XL
335/25ZR20 (99Y)
335/30ZR20 (108Y) XL
345/30ZR20 (106Y)
275/35ZR21 (103Y) XL
315/30ZR21 (105Y) XL
325/30ZR21 (104Y)
325/30ZR21 (108Y) XL
335/30ZR21 (109Y)
345/30ZR21 (111Y)
355/25ZR21 (107Y) XL BG
"""),
    ("MICHELIN", "Pilot Sport Cup 2 R"): ("semi_slick", """
255/35ZR20 (97Y) XL K1
315/30ZR20 (104Y) XL K1
"""),
    ("PIRELLI", "P Zero"): ("ete", """
235/40ZR19 (92Y)
295/35ZR20 (101Y)
245/35ZR20 (91Y)
305/30ZR21 (100Y)
"""),
    ("PIRELLI", "P Zero (PZ4)"): ("ete", """
285/30ZR20 (99Y) XL
355/25ZR21 (107Y) XL
"""),
    ("PIRELLI", "P Zero R"): ("ete", """
245/35ZR20 (95Y) XL
315/30ZR21 (105Y) XL
255/35ZR20 (97Y) XL
325/30ZR21 (108Y) XL
"""),
    ("BRIDGESTONE", "Potenza Race"): ("semi_slick", """
225/45ZR17 (94Y) XL
245/40ZR18 (97Y) XL
"""),
}


def _avec_constructeurs(ligne):
    """« … XL K1 N0 » → « … XL K1 (Ferrari) N0 (Porsche) » pour que l'analyseur range les homologations."""
    from .prix import CODES_OE
    jetons = ligne.split()
    return " ".join(f"{j} ({CODES_OE[j]})" if j in CODES_OE else j for j in jetons)


def pneus_zr():
    vus, res = set(), []
    for (marque, gamme), (saison, bloc) in GAMMES.items():
        for ligne in bloc.strip().splitlines():
            d = analyser(_avec_constructeurs(ligne))
            if not d or d["indice_vitesse"] != "ZR Y":
                continue
            cle = (marque, gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"], d["numero_oem"])
            if cle in vus:
                continue
            vus.add(cle)
            res.append({"manufacturier": marque, "nom_type": gamme, "type_pneus": saison, **d})
    return res
