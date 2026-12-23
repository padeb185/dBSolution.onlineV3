# -*- coding: utf-8 -*-
"""
Pneus de la liste officielle BMW (monte d'origine, pneus marqués de l'étoile *) : dimension, indices,
Standard / Runflat (RSC), manufacturier, position (avant / arrière en monte décalée) et modèles BMW actuels.

Source (consultée en décembre 2026) : page « BMW Wheels & Tyres – Tyre labelling » de bmw.co.uk
(www.bmw.co.uk/en/more-bmw/technology-and-innovation/bmw-tyre-label.html), un tableau par modèle :
taille de jante, position (All-round / Front / Rear), dimension et indices, STD (pneu standard) ou RSC
(Runflat System Component), manufacturier. BMW y précise que ces pneus portent le marquage étoile (*).
La liste ne donne pas le nom de la gamme : elle est enregistrée comme « Monte d'origine BMW ».
M+S : pneu hiver ou toutes saisons (la liste ne précise pas) → 4 saisons, gamme « Monte d'origine BMW M+S ».
HL : High Load ; P / HP / UHP : variantes du manufacturier, reprises telles qu'affichées.
Modèles : Série 1 à 7, X1 à X7, XM, électriques (i3 Berline, i4, i5, i7, iX, iX3, iX4, iX5) et BMW M
(M2, M3 Berline / Touring, M4 Coupé / Cabriolet, M5 Berline, X6 M). Une ligne i3 au manufacturier « LL »
(non identifié) n'est pas reprise.
Les doublons de la page (même pneu, même manufacturier, autre référence EPREL) sont fusionnés.
Générations 2020-2026 absentes de la page actuelle : listes BMW AG au même format (PDF « <code>-reifenliste.pdf »,
bmw.rs/assets/common/topics/fascination-bmw/bmw-efficientdynamics-2020/tyre-labels/) ; section « <modèle> (<code>) » :
Série 8 Gran Coupé (G16), Série 2 Cabriolet (F23), X5 M (F95 : code lu dans le nom du fichier, la page ne l'imprime pas).

Format d'une ligne : "<jante> | <A tous / F avant / R arrière> | <dimension et indices> | <manufacturier>",
précédée de « ## <modèle> ».
"""
import re

GAMME = "Monte d'origine BMW"
HOMOLOGATION = "* (BMW)"
POSITIONS = {"A": "", "F": "avant", "R": "arrière"}

LISTE = """
## Série 1
17|A|205/55 R 17 95 Y XL|Goodyear
17|A|205/55 R 17 95 Y XL|MAXXIS
17|A|205/55 R 17 95 Y XL|Nexen
17|A|205/55 R 17 95 H XL M+S|Bridgestone
17|A|205/55 R 17 95 H XL M+S|Goodyear
18|A|HL 195/50 R 18 93 H XL M+S|Apollo Vredestein
18|A|HL 195/50 R 18 93 H XL M+S|Goodyear
18|A|225/45 R 18 95 Y XL|Bridgestone
18|A|225/45 R 18 95 Y XL|Goodyear
18|A|225/45 R 18 95 Y XL|MAXXIS
18|A|225/45 R 18 95 Y XL|Nexen
18|A|225/45 R 18 95 Y XL P|Continental
18|A|225/45 R 18 95 V XL M+S|Bridgestone
18|A|225/45 R 18 95 V XL M+S|Goodyear
18|A|225/45 R 18 95 Y XL RSC|Hankook
19|A|HL 195/45 R 19 91 H XL M+S|Hankook
19|A|225/40 R 19 93 Y XL|Bridgestone
19|A|225/40 R 19 93 Y XL|Goodyear
19|A|225/40 R 19 93 H XL M+S|Giti
19|A|235/40 R 19 96 Y XL|Bridgestone
19|A|235/40 R 19 96 Y XL|Goodyear
19|A|235/40 R 19 96 Y XL P|Goodyear
## Série 2 Coupé
17|A|225/50 R 17 98 Y XL|Bridgestone
17|A|225/50 R 17 98 Y XL|Hankook
17|A|225/50 R 17 98 Y XL|Michelin
17|A|225/50 R 17 98 H XL M+S|Bridgestone
17|A|225/50 R 17 98 H XL M+S|Hankook
17|A|225/50 R 17 98 Y XL RSC|Pirelli
17|A|225/50 R 17 98 H XL M+S RSC|Hankook
17|A|225/50 R 17 98 H XL M+S RSC|Pirelli
18|A|225/45 R 18 95 Y XL|Hankook
18|A|225/45 R 18 95 Y XL|Michelin
18|A|225/45 R 18 95 Y XL|Pirelli
18|A|225/45 R 18 95 Y XL RSC|Bridgestone
18|A|225/45 R 18 95 Y XL RSC|Hankook
18|A|225/45 R 18 95 Y XL RSC|Michelin
18|A|225/45 R 18 95 H XL M+S RSC|Bridgestone
18|A|225/45 R 18 95 H XL M+S RSC|Continental
18|A|225/45 R 18 95 H XL M+S RSC|Hankook
18|A|225/45 R 18 95 H XL M+S RSC|Pirelli
18|F|225/45 R 18 95 Y XL|Hankook
18|F|225/45 R 18 95 Y XL|Michelin
18|F|225/45 R 18 95 Y XL|Pirelli
18|R|255/40 R 18 99 Y XL|Hankook
18|R|255/40 R 18 99 Y XL|Michelin
18|R|255/40 R 18 99 Y XL|Pirelli
18|F|225/45 R 18 95 Y XL HP|Michelin
18|R|255/40 R 18 99 Y XL HP|Michelin
18|F|225/45 R 18 95 Y XL RSC|Bridgestone
18|F|225/45 R 18 95 Y XL RSC|Hankook
18|F|225/45 R 18 95 Y XL RSC|Michelin
18|R|255/40 R 18 99 Y XL RSC|Bridgestone
18|R|255/40 R 18 99 Y XL RSC|Hankook
18|R|255/40 R 18 99 Y XL RSC|Michelin
18|F|225/45 R 18 95 V XL M+S RSC|Continental
18|F|225/45 R 18 95 V XL M+S RSC|Pirelli
18|R|255/40 R 18 99 V XL M+S RSC|Continental
18|R|255/40 R 18 99 V XL M+S RSC|Pirelli
19|F|225/40 R 19 93 Y XL|Goodyear
19|F|225/40 R 19 93 Y XL|Michelin
19|F|225/40 R 19 93 Y XL|Pirelli
19|R|255/35 R 19 96 Y XL|Goodyear
19|R|255/35 R 19 96 Y XL|Michelin
19|R|255/35 R 19 96 Y XL|Pirelli
19|F|245/35 ZR 19 93 Y XL HP|Michelin
19|R|255/35 ZR 19 96 Y XL HP|Michelin
19|F|225/40 R 19 93 Y XL RSC|Pirelli
19|R|255/35 R 19 96 Y XL RSC|Pirelli
19|F|225/40 R 19 93 H XL M+S RSC|Continental
19|R|255/35 R 19 96 H XL M+S RSC|Continental
20|F|225/35 R 20 90 Y XL RSC|Pirelli
20|R|255/30 R 20 92 Y XL RSC|Pirelli
## Série 2 Gran Coupé
17|A|205/55 R 17 95 Y XL|Goodyear
17|A|205/55 R 17 95 Y XL|MAXXIS
17|A|205/55 R 17 95 Y XL|Nexen
17|A|205/55 R 17 95 H XL M+S|Bridgestone
17|A|205/55 R 17 95 H XL M+S|Goodyear
18|A|HL 195/50 R 18 93 H XL M+S|Apollo Vredestein
18|A|HL 195/50 R 18 93 H XL M+S|Goodyear
18|A|225/45 R 18 95 Y XL|Apollo Vredestein
18|A|225/45 R 18 95 Y XL|Bridgestone
18|A|225/45 R 18 95 Y XL|Goodyear
18|A|225/45 R 18 95 Y XL|MAXXIS
18|A|225/45 R 18 95 Y XL|Nexen
18|A|225/45 R 18 95 Y XL P|Continental
18|A|225/45 R 18 95 V XL M+S|Bridgestone
18|A|225/45 R 18 95 V XL M+S|Goodyear
18|A|225/45 R 18 95 Y XL RSC|Hankook
19|A|HL 195/45 R 19 91 H XL M+S|Hankook
19|A|225/40 R 19 93 Y XL|Bridgestone
19|A|225/40 R 19 93 Y XL|Goodyear
19|A|225/40 R 19 93 H XL M+S|Giti
19|A|235/40 R 19 96 Y XL|Bridgestone
19|A|235/40 R 19 96 Y XL|Goodyear
19|A|235/40 R 19 96 Y XL P|Goodyear
## Série 2 Active Tourer
16|A|205/65 R 16 95 W|Hankook
16|A|205/65 R 16 95 W|MAXXIS
16|A|205/65 R 16 95 W|Nexen
16|A|205/65 R 16 95 H M+S|Continental
16|A|205/65 R 16 95 H M+S|Goodyear
17|A|205/60 R 17 97 W XL|Apollo Vredestein
17|A|205/60 R 17 97 W XL|Bridgestone
17|A|205/60 R 17 97 W XL|Hankook
17|A|205/60 R 17 97 W XL|MAXXIS
17|A|205/60 R 17 97 H XL M+S|Continental
17|A|205/60 R 17 97 H XL M+S|Hankook
18|A|225/50 R 18 99 W XL|Bridgestone
18|A|225/50 R 18 99 W XL|Goodyear
18|A|225/50 R 18 99 W XL|MAXXIS
18|A|225/50 R 18 99 W XL HP|Continental
18|A|225/50 R 18 99 V XL M+S|Continental
18|A|225/50 R 18 99 V XL M+S|Goodyear
19|A|225/45 R 19 96 W XL|Continental
19|A|225/45 R 19 96 W XL|Goodyear
## Série 3 Berline
18|A|245/45 R 18 100 Y XL|Goodyear
18|A|245/45 R 18 100 Y XL|Hankook
18|A|245/45 R 18 100 H XL M+S|Goodyear
19|F|245/40 R 19 98 Y XL|Apollo Vredestein
19|F|245/40 R 19 98 Y XL|Bridgestone
19|F|245/40 R 19 98 Y XL|Hankook
19|R|255/40 R 19 100 Y XL|Apollo Vredestein
19|R|255/40 R 19 100 Y XL|Bridgestone
19|R|255/40 R 19 100 Y XL|Hankook
19|F|245/40 R 19 98 V XL M+S|Goodyear
19|R|255/40 R 19 100 V XL M+S|Goodyear
19|F|245/40 R 19 98 Y XL RSC|Pirelli
19|R|255/40 R 19 100 Y XL RSC|Pirelli
20|F|245/35 R 20 95 Y XL|Goodyear
20|F|245/35 R 20 95 Y XL|Hankook
20|R|255/35 R 20 97 Y XL|Goodyear
20|R|255/35 R 20 97 Y XL|Hankook
20|F|245/35 R 20 95 Y XL P|Bridgestone
20|R|275/30 R 20 97 Y XL P|Bridgestone
## Série 3 Touring
16|A|205/60 R 16 96 H XL M+S|Bridgestone
16|A|205/60 R 16 96 H XL M+S|Continental
16|A|205/60 R 16 96 H XL M+S|Michelin
16|A|205/60 R 16 96 H XL M+S|Pirelli
16|A|205/60 R 16 96 H XL M+S RSC|Bridgestone
16|A|205/60 R 16 96 H XL M+S RSC|Continental
16|A|205/60 R 16 96 H XL M+S RSC|Goodyear
16|A|205/60 R 16 96 H XL M+S RSC|Pirelli
17|A|225/50 R 17 98 Y XL|Bridgestone
17|A|225/50 R 17 98 Y XL|Hankook
17|A|225/50 R 17 98 Y XL|Michelin
17|A|225/50 R 17 98 H XL M+S|Bridgestone
17|A|225/50 R 17 98 H XL M+S|Hankook
17|A|225/50 R 17 98 Y XL RSC|Bridgestone
17|A|225/50 R 17 98 Y XL RSC|Goodyear
17|A|225/50 R 17 98 Y XL RSC|Pirelli
17|A|225/50 R 17 98 H XL M+S RSC|Bridgestone
17|A|225/50 R 17 98 H XL M+S RSC|Goodyear
17|A|225/50 R 17 98 H XL M+S RSC|Hankook
17|A|225/50 R 17 98 H XL M+S RSC|Pirelli
18|A|225/45 R 18 95 Y XL|Hankook
18|A|225/45 R 18 95 Y XL|Michelin
18|A|225/45 R 18 95 Y XL|Pirelli
18|A|225/45 R 18 95 Y XL RSC|Bridgestone
18|A|225/45 R 18 95 Y XL RSC|Hankook
18|A|225/45 R 18 95 Y XL RSC|Michelin
18|A|225/45 R 18 95 H XL M+S RSC|Bridgestone
18|A|225/45 R 18 95 H XL M+S RSC|Continental
18|A|225/45 R 18 95 H XL M+S RSC|Hankook
18|A|225/45 R 18 95 H XL M+S RSC|Pirelli
18|A|HL 225/45 R 18 98 H XL M+S RSC|Pirelli
18|F|225/45 R 18 95 Y XL|Hankook
18|F|225/45 R 18 95 Y XL|Michelin
18|F|225/45 R 18 95 Y XL|Pirelli
18|R|255/40 R 18 99 Y XL|Hankook
18|R|255/40 R 18 99 Y XL|Michelin
18|R|255/40 R 18 99 Y XL|Pirelli
18|F|225/45 R 18 95 Y XL RSC|Bridgestone
18|F|225/45 R 18 95 Y XL RSC|Hankook
18|F|225/45 R 18 95 Y XL RSC|Michelin
18|R|255/40 R 18 99 Y XL RSC|Bridgestone
18|R|255/40 R 18 99 Y XL RSC|Hankook
18|R|255/40 R 18 99 Y XL RSC|Michelin
18|F|225/45 R 18 95 V XL M+S RSC|Continental
18|F|225/45 R 18 95 V XL M+S RSC|Pirelli
18|R|255/40 R 18 99 V XL M+S RSC|Continental
18|R|255/40 R 18 99 V XL M+S RSC|Pirelli
19|F|225/40 R 19 93 Y XL|Goodyear
19|F|225/40 R 19 93 Y XL|Michelin
19|F|225/40 R 19 93 Y XL|Pirelli
19|R|255/35 R 19 96 Y XL|Goodyear
19|R|255/35 R 19 96 Y XL|Michelin
19|R|255/35 R 19 96 Y XL|Pirelli
19|F|225/40 R 19 93 Y XL HP|Goodyear
19|R|255/35 R 19 96 Y XL HP|Goodyear
19|R|HL 255/35 R 19 99 Y XL|Michelin
19|F|225/40 R 19 93 Y XL RSC|Bridgestone
19|F|225/40 R 19 93 Y XL RSC|Goodyear
19|F|225/40 R 19 93 Y XL RSC|Pirelli
19|R|255/35 R 19 96 Y XL RSC|Bridgestone
19|R|255/35 R 19 96 Y XL RSC|Goodyear
19|R|255/35 R 19 96 Y XL RSC|Pirelli
19|F|225/40 R 19 93 H XL M+S RSC|Continental
19|R|255/35 R 19 96 H XL M+S RSC|Continental
## Série 4 Coupé
17|A|225/50 R 17 98 Y XL|Bridgestone
17|A|225/50 R 17 98 Y XL|Hankook
17|A|225/50 R 17 98 Y XL|Michelin
17|A|225/50 R 17 98 H XL M+S|Bridgestone
17|A|225/50 R 17 98 H XL M+S|Hankook
17|A|225/50 R 17 98 Y XL RSC|Bridgestone
17|A|225/50 R 17 98 Y XL RSC|Goodyear
17|A|225/50 R 17 98 Y XL RSC|Pirelli
17|A|225/50 R 17 98 H XL M+S RSC|Bridgestone
17|A|225/50 R 17 98 H XL M+S RSC|Goodyear
17|A|225/50 R 17 98 H XL M+S RSC|Hankook
17|A|225/50 R 17 98 H XL M+S RSC|Pirelli
18|A|225/45 R 18 95 Y XL|Hankook
18|A|225/45 R 18 95 Y XL|Michelin
18|A|225/45 R 18 95 Y XL|Pirelli
18|A|225/45 R 18 95 Y XL RSC|Bridgestone
18|A|225/45 R 18 95 Y XL RSC|Hankook
18|A|225/45 R 18 95 Y XL RSC|Michelin
18|A|225/45 R 18 95 H XL M+S RSC|Bridgestone
18|A|225/45 R 18 95 H XL M+S RSC|Continental
18|A|225/45 R 18 95 H XL M+S RSC|Hankook
18|A|225/45 R 18 95 H XL M+S RSC|Pirelli
18|F|225/45 R 18 95 Y XL|Hankook
18|F|225/45 R 18 95 Y XL|Michelin
18|F|225/45 R 18 95 Y XL|Pirelli
18|R|255/40 R 18 99 Y XL|Hankook
18|R|255/40 R 18 99 Y XL|Michelin
18|R|255/40 R 18 99 Y XL|Pirelli
18|F|225/45 R 18 95 Y XL RSC|Bridgestone
18|F|225/45 R 18 95 Y XL RSC|Hankook
18|F|225/45 R 18 95 Y XL RSC|Michelin
18|R|255/40 R 18 99 Y XL RSC|Bridgestone
18|R|255/40 R 18 99 Y XL RSC|Hankook
18|R|255/40 R 18 99 Y XL RSC|Michelin
18|F|225/45 R 18 95 V XL M+S RSC|Continental
18|F|225/45 R 18 95 V XL M+S RSC|Pirelli
18|R|255/40 R 18 99 V XL M+S RSC|Continental
18|R|255/40 R 18 99 V XL M+S RSC|Pirelli
19|F|225/40 R 19 93 Y XL|Goodyear
19|F|225/40 R 19 93 Y XL|Michelin
19|F|225/40 R 19 93 Y XL|Pirelli
19|R|255/35 R 19 96 Y XL|Goodyear
19|R|255/35 R 19 96 Y XL|Michelin
19|R|255/35 R 19 96 Y XL|Pirelli
19|F|225/40 R 19 93 Y XL HP|Goodyear
19|R|255/35 R 19 96 Y XL HP|Goodyear
19|F|225/40 R 19 93 Y XL RSC|Bridgestone
19|F|225/40 R 19 93 Y XL RSC|Goodyear
19|F|225/40 R 19 93 Y XL RSC|Pirelli
19|R|255/35 R 19 96 Y XL RSC|Bridgestone
19|R|255/35 R 19 96 Y XL RSC|Goodyear
19|R|255/35 R 19 96 Y XL RSC|Pirelli
19|F|225/40 R 19 93 H XL M+S RSC|Continental
19|R|255/35 R 19 96 H XL M+S RSC|Continental
20|F|225/35 R 20 90 Y XL RSC|Bridgestone
20|F|225/35 R 20 90 Y XL RSC|Pirelli
20|R|255/30 R 20 92 Y XL RSC|Bridgestone
20|R|255/30 R 20 92 Y XL RSC|Pirelli
## Série 4 Gran Coupé
17|A|225/55 R 17 101 Y XL|Continental
17|A|225/55 R 17 101 H XL M+S|Continental
17|A|225/55 R 17 101 H XL M+S|Goodyear
18|A|245/45 R 18 100 Y XL|Goodyear
18|A|245/45 R 18 100 Y XL|Hankook
18|A|245/45 R 18 100 H XL M+S|Goodyear
18|A|245/45 R 18 100 H XL M+S|Pirelli
18|A|245/45 R 18 100 Y XL RSC|Bridgestone
18|A|245/45 R 18 100 Y XL RSC|Pirelli
18|F|245/45 R 18 100 Y XL|Hankook
18|F|245/45 R 18 100 Y XL|Pirelli
18|R|255/45 R 18 103 Y XL|Hankook
18|R|255/45 R 18 103 Y XL|Pirelli
19|F|245/40 R 19 98 Y XL|Bridgestone
19|F|245/40 R 19 98 Y XL|Hankook
19|R|255/40 R 19 100 Y XL|Bridgestone
19|R|255/40 R 19 100 Y XL|Hankook
19|F|245/40 R 19 98 Y XL HP|Hankook
19|R|255/40 R 19 100 Y XL HP|Hankook
19|F|245/40 R 19 98 V XL M+S|Pirelli
19|R|255/40 R 19 100 V XL M+S|Pirelli
19|F|245/40 R 19 98 W XL M+S|Goodyear
19|R|255/40 R 19 100 W XL M+S|Goodyear
19|F|245/40 R 19 98 Y XL RSC|Hankook
19|F|245/40 R 19 98 Y XL RSC|Pirelli
19|R|255/40 R 19 100 Y XL RSC|Hankook
19|R|255/40 R 19 100 Y XL RSC|Pirelli
20|F|245/35 R 20 95 Y XL|Goodyear
20|F|245/35 R 20 95 Y XL|Hankook
20|R|255/35 R 20 97 Y XL|Goodyear
20|R|255/35 R 20 97 Y XL|Hankook
20|R|HL 255/35 R 20 100 Y XL|Goodyear
20|F|255/35 R 20 97 Y XL HP|Pirelli
20|R|285/30 R 20 99 Y XL HP|Pirelli
## Série 4 Cabriolet
17|A|225/50 R 17 98 Y XL|Bridgestone
17|A|225/50 R 17 98 Y XL|Hankook
17|A|225/50 R 17 98 Y XL|Michelin
17|A|225/50 R 17 98 H XL M+S|Bridgestone
17|A|225/50 R 17 98 H XL M+S|Hankook
17|A|225/50 R 17 98 Y XL RSC|Bridgestone
17|A|225/50 R 17 98 Y XL RSC|Goodyear
17|A|225/50 R 17 98 Y XL RSC|Pirelli
17|A|225/50 R 17 98 H XL M+S RSC|Bridgestone
17|A|225/50 R 17 98 H XL M+S RSC|Goodyear
17|A|225/50 R 17 98 H XL M+S RSC|Hankook
17|A|225/50 R 17 98 H XL M+S RSC|Pirelli
18|A|225/45 R 18 95 Y XL|Hankook
18|A|225/45 R 18 95 Y XL|Michelin
18|A|225/45 R 18 95 Y XL|Pirelli
18|A|225/45 R 18 95 Y XL RSC|Bridgestone
18|A|225/45 R 18 95 Y XL RSC|Hankook
18|A|225/45 R 18 95 Y XL RSC|Michelin
18|A|225/45 R 18 95 H XL M+S RSC|Bridgestone
18|A|225/45 R 18 95 H XL M+S RSC|Continental
18|A|225/45 R 18 95 H XL M+S RSC|Hankook
18|A|225/45 R 18 95 H XL M+S RSC|Pirelli
18|F|225/45 R 18 95 Y XL|Hankook
18|F|225/45 R 18 95 Y XL|Michelin
18|F|225/45 R 18 95 Y XL|Pirelli
18|R|255/40 R 18 99 Y XL|Hankook
18|R|255/40 R 18 99 Y XL|Michelin
18|R|255/40 R 18 99 Y XL|Pirelli
18|F|225/45 R 18 95 Y XL RSC|Bridgestone
18|F|225/45 R 18 95 Y XL RSC|Hankook
18|F|225/45 R 18 95 Y XL RSC|Michelin
18|R|255/40 R 18 99 Y XL RSC|Bridgestone
18|R|255/40 R 18 99 Y XL RSC|Hankook
18|R|255/40 R 18 99 Y XL RSC|Michelin
18|F|225/45 R 18 95 V XL M+S RSC|Continental
18|F|225/45 R 18 95 V XL M+S RSC|Pirelli
18|R|255/40 R 18 99 V XL M+S RSC|Continental
18|R|255/40 R 18 99 V XL M+S RSC|Pirelli
19|F|225/40 R 19 93 Y XL|Goodyear
19|F|225/40 R 19 93 Y XL|Michelin
19|F|225/40 R 19 93 Y XL|Pirelli
19|R|255/35 R 19 96 Y XL|Goodyear
19|R|255/35 R 19 96 Y XL|Michelin
19|R|255/35 R 19 96 Y XL|Pirelli
19|F|225/40 R 19 93 Y XL HP|Goodyear
19|R|255/35 R 19 96 Y XL HP|Goodyear
19|F|225/40 R 19 93 Y XL RSC|Goodyear
19|F|225/40 R 19 93 Y XL RSC|Pirelli
19|R|255/35 R 19 96 Y XL RSC|Goodyear
19|R|255/35 R 19 96 Y XL RSC|Pirelli
19|F|225/40 R 19 93 H XL M+S RSC|Continental
19|R|255/35 R 19 96 H XL M+S RSC|Continental
## Série 5 Berline
18|A|225/55 R 18 102 Y XL|Apollo Vredestein
18|A|225/55 R 18 102 Y XL|Bridgestone
18|A|225/55 R 18 102 Y XL|Hankook
18|A|225/55 R 18 102 Y XL|Nexen
18|A|225/55 R 18 102 H XL M+S|Bridgestone
18|A|225/55 R 18 102 H XL M+S|Continental
18|A|225/55 R 18 102 H XL M+S|Pirelli
19|A|245/45 R 19 102 Y XL|Bridgestone
19|A|245/45 R 19 102 Y XL|Continental
19|A|245/45 R 19 102 Y XL|Goodyear
19|A|245/45 R 19 102 Y XL|Hankook
19|A|245/45 R 19 102 Y XL|Michelin
19|A|245/45 R 19 102 Y XL|Pirelli
19|A|245/45 R 19 102 H XL M+S|Continental
19|A|245/45 R 19 102 H XL M+S|Pirelli
19|A|245/45 R 19 98 Y RSC|Hankook
19|F|245/45 R 19 102 Y XL|Continental
19|F|245/45 R 19 102 Y XL|Hankook
19|F|245/45 R 19 102 Y XL|Pirelli
19|R|275/40 R 19 105 Y XL|Continental
19|R|275/40 R 19 105 Y XL|Hankook
19|R|275/40 R 19 105 Y XL|Pirelli
19|F|245/45 R 19 102 H XL M+S|Continental
19|F|245/45 R 19 102 H XL M+S|Pirelli
19|R|275/40 R 19 105 H XL M+S|Continental
19|R|275/40 R 19 105 H XL M+S|Pirelli
20|F|245/40 R 20 99 Y XL|Continental
20|F|245/40 R 20 99 Y XL|Michelin
20|F|245/40 R 20 99 Y XL|Pirelli
20|R|275/35 R 20 102 Y XL|Continental
20|R|275/35 R 20 102 Y XL|Michelin
20|R|275/35 R 20 102 Y XL|Pirelli
20|F|245/40 R 20 99 Y XL HP|Pirelli
20|R|275/35 R 20 102 Y XL HP|Pirelli
20|R|275/35 R 20 102 H XL M+S|Continental
20|F|245/40 R 20 99 V XL M+S|Pirelli
20|R|275/35 R 20 102 V XL M+S|Continental
20|R|275/35 R 20 102 V XL M+S|Pirelli
21|F|245/35 R 21 96 Y XL|Bridgestone
21|F|245/35 R 21 96 Y XL|Continental
21|F|245/35 R 21 96 Y XL|Pirelli
21|R|275/30 R 21 98 Y XL|Bridgestone
21|R|275/30 R 21 98 Y XL|Continental
21|R|275/30 R 21 98 Y XL|Pirelli
21|F|HL 255/35 R 21 101 Y XL|Continental
21|F|HL 255/35 R 21 101 Y XL|Pirelli
21|R|HL 285/30 R 21 103 Y XL|Continental
21|R|HL 285/30 R 21 103 Y XL|Pirelli
## Série 5 Touring
18|A|225/55 R 18 102 Y XL|Apollo Vredestein
18|A|225/55 R 18 102 Y XL|Bridgestone
18|A|225/55 R 18 102 Y XL|Hankook
18|A|225/55 R 18 102 Y XL|Nexen
18|A|225/55 R 18 102 H XL M+S|Bridgestone
18|A|225/55 R 18 102 H XL M+S|Continental
18|A|225/55 R 18 102 H XL M+S|Pirelli
19|A|245/45 R 19 102 Y XL|Bridgestone
19|A|245/45 R 19 102 Y XL|Continental
19|A|245/45 R 19 102 Y XL|Hankook
19|A|245/45 R 19 102 Y XL|Michelin
19|A|245/45 R 19 102 Y XL|Pirelli
19|A|245/45 R 19 102 H XL M+S|Continental
19|A|245/45 R 19 102 H XL M+S|Pirelli
19|F|245/45 R 19 102 Y XL|Continental
19|F|245/45 R 19 102 Y XL|Goodyear
19|F|245/45 R 19 102 Y XL|Hankook
19|F|245/45 R 19 102 Y XL|Pirelli
19|R|275/40 R 19 105 Y XL|Continental
19|R|275/40 R 19 105 Y XL|Goodyear
19|R|275/40 R 19 105 Y XL|Hankook
19|R|275/40 R 19 105 Y XL|Pirelli
19|F|245/45 R 19 102 H XL M+S|Continental
19|F|245/45 R 19 102 H XL M+S|Goodyear
19|F|245/45 R 19 102 H XL M+S|Pirelli
19|R|275/40 R 19 105 H XL M+S|Continental
19|R|275/40 R 19 105 H XL M+S|Goodyear
19|R|275/40 R 19 105 H XL M+S|Pirelli
20|F|245/40 R 20 99 Y XL|Bridgestone
20|F|245/40 R 20 99 Y XL|Continental
20|F|245/40 R 20 99 Y XL|Michelin
20|F|245/40 R 20 99 Y XL|Pirelli
20|R|275/35 R 20 102 Y XL|Bridgestone
20|R|275/35 R 20 102 Y XL|Continental
20|R|275/35 R 20 102 Y XL|Michelin
20|R|275/35 R 20 102 Y XL|Pirelli
20|F|245/40 R 20 99 Y XL HP|Pirelli
20|R|275/35 R 20 102 Y XL HP|Pirelli
20|R|275/35 R 20 102 H XL M+S|Continental
20|F|245/40 R 20 99 V XL M+S|Pirelli
20|R|275/35 R 20 102 V XL M+S|Continental
20|R|275/35 R 20 102 V XL M+S|Pirelli
21|F|245/35 R 21 96 Y XL|Bridgestone
21|F|245/35 R 21 96 Y XL|Continental
21|F|245/35 R 21 96 Y XL|Pirelli
21|R|275/30 R 21 98 Y XL|Bridgestone
21|R|275/30 R 21 98 Y XL|Continental
21|R|275/30 R 21 98 Y XL|Pirelli
21|F|HL 255/35 R 21 101 Y XL|Continental
21|F|HL 255/35 R 21 101 Y XL|Pirelli
21|R|HL 285/30 R 21 103 Y XL|Continental
21|R|HL 285/30 R 21 103 Y XL|Pirelli
## Série 7 Berline
20|A|HL 255/45 R 20 108 H XL M+S|Michelin
20|A|HL 255/45 R 20 108 H XL M+S|Pirelli
20|F|255/45 R 20 105 Y XL|Bridgestone
20|F|255/45 R 20 105 Y XL|Continental
20|F|255/45 R 20 105 Y XL|Goodyear
20|F|255/45 R 20 105 Y XL|Pirelli
20|R|285/40 R 20 108 Y XL|Bridgestone
20|R|285/40 R 20 108 Y XL|Continental
20|R|285/40 R 20 108 Y XL|Goodyear
20|R|285/40 R 20 108 Y XL|Pirelli
20|F|255/45 R 20 105 Y XL P|Continental
20|R|285/40 R 20 108 Y XL P|Continental
20|F|255/45 R 20 105 V XL M+S|Goodyear
20|F|255/45 R 20 105 V XL M+S|Michelin
## Série 7 Berline
20|F|255/45 R 20 105 V XL M+S|Pirelli
20|R|285/40 R 20 108 V XL M+S|Goodyear
20|R|285/40 R 20 108 V XL M+S|Michelin
20|R|285/40 R 20 108 V XL M+S|Pirelli
21|F|255/40 R 21 102 Y XL|Bridgestone
21|F|255/40 R 21 102 Y XL|Goodyear
21|F|255/40 R 21 102 Y XL|Michelin
21|F|255/40 R 21 102 Y XL|Pirelli
21|R|285/35 R 21 105 Y XL|Goodyear
21|R|285/35 R 21 105 Y XL|Michelin
21|R|285/35 R 21 105 Y XL|Pirelli
21|F|255/40 R 21 102 H XL M+S|Goodyear
21|F|255/40 R 21 102 H XL M+S|Hankook
21|R|HL 285/35 R 21 108 H XL M+S|Goodyear
21|R|HL 285/35 R 21 108 H XL M+S|Hankook
21|F|HL 255/40 R 21 105 Y XL RSC|Pirelli
21|R|HL 285/35 R 21 108 Y XL RSC|Pirelli
22|F|HL 255/35 R 22 102 Y XL P|Hankook
22|F|HL 255/35 R 22 102 Y XL|Pirelli
22|R|HL 295/30 R 22 106 Y XL|Pirelli
22|R|HL 295/30 R 22 106 Y XL P|Hankook
## X1
17|A|205/65 R 17 100 Y XL|Apollo Vredestein
17|A|205/65 R 17 100 Y XL|Hankook
17|A|205/65 R 17 100 Y XL|Nexen
17|A|205/65 R 17 100 H XL M+S|Apollo Vredestein
17|A|205/65 R 17 100 H XL M+S|Continental
17|A|205/65 R 17 100 H XL M+S|Pirelli
18|A|205/60 R 18 99 H XL M+S|Apollo Vredestein
18|A|205/60 R 18 99 H XL M+S|Bridgestone
18|A|205/60 R 18 99 H XL M+S|Continental
18|A|225/55 R 18 98 V|Bridgestone
18|A|225/55 R 18 102 Y XL|Apollo Vredestein
18|A|225/55 R 18 102 Y XL|Bridgestone
18|A|225/55 R 18 102 Y XL|Hankook
18|A|225/55 R 18 102 Y XL|Nexen
18|A|225/55 R 18 102 H XL M+S|Bridgestone
18|A|225/55 R 18 102 H XL M+S|Continental
18|A|225/55 R 18 102 H XL M+S|Goodyear
18|A|225/55 R 18 102 H XL M+S|Pirelli
19|A|HL 195/55 R 19 97 H XL M+S|Hankook
19|A|245/45 R 19 102 Y XL|Bridgestone
19|A|245/45 R 19 102 Y XL|Continental
19|A|245/45 R 19 102 Y XL|Goodyear
19|A|245/45 R 19 102 Y XL|Hankook
19|A|245/45 R 19 102 Y XL|Michelin
19|A|245/45 R 19 102 Y XL|Nexen
19|A|245/45 R 19 102 Y XL|Pirelli
19|A|245/45 R 19 102 Y XL HP|Michelin
19|A|245/45 R 19 102 H XL M+S|Continental
19|A|245/45 R 19 102 H XL M+S|Hankook
19|A|245/45 R 19 102 H XL M+S|Pirelli
19|A|245/45 R 19 98 Y RSC|Hankook
20|A|245/40 R 20 99 Y XL|Bridgestone
20|A|245/40 R 20 99 Y XL|Continental
20|A|245/40 R 20 99 Y XL|Giti
20|A|245/40 R 20 99 Y XL|Michelin
20|A|245/40 R 20 99 Y XL|Nexen
20|A|245/40 R 20 99 Y XL|Pirelli
20|A|245/40 R 20 99 Y XL HP|Pirelli
20|A|245/40 R 20 99 V XL M+S|Pirelli
21|A|245/35 R 21 96 Y XL|Bridgestone
21|A|245/35 R 21 96 Y XL|Continental
21|A|245/35 R 21 96 Y XL|Pirelli
## X2
17|A|205/65 R 17 100 Y XL|Apollo Vredestein
17|A|205/65 R 17 100 Y XL|Hankook
17|A|205/65 R 17 100 Y XL|Nexen
17|A|205/65 R 17 100 H XL M+S|Apollo Vredestein
17|A|205/65 R 17 100 H XL M+S|Continental
17|A|205/65 R 17 100 H XL M+S|Pirelli
18|A|205/60 R 18 99 H XL M+S|Apollo Vredestein
18|A|205/60 R 18 99 H XL M+S|Bridgestone
18|A|205/60 R 18 99 H XL M+S|Continental
18|A|225/55 R 18 102 Y XL|Apollo Vredestein
18|A|225/55 R 18 102 Y XL|Bridgestone
18|A|225/55 R 18 102 Y XL|Hankook
18|A|225/55 R 18 102 Y XL|Nexen
18|A|225/55 R 18 102 H XL M+S|Bridgestone
18|A|225/55 R 18 102 H XL M+S|Continental
18|A|225/55 R 18 102 H XL M+S|Goodyear
18|A|225/55 R 18 102 H XL M+S|Pirelli
19|A|HL 195/55 R 19 97 H XL M+S|Hankook
19|A|245/45 R 19 102 Y XL|Bridgestone
19|A|245/45 R 19 102 Y XL|Continental
19|A|245/45 R 19 102 Y XL|Hankook
19|A|245/45 R 19 102 Y XL|Michelin
19|A|245/45 R 19 102 Y XL|Nexen
19|A|245/45 R 19 102 Y XL|Pirelli
19|A|245/45 R 19 102 Y XL HP|Michelin
19|A|245/45 R 19 102 H XL M+S|Continental
19|A|245/45 R 19 102 H XL M+S|Hankook
19|A|245/45 R 19 102 H XL M+S|Pirelli
19|A|245/45 R 19 98 Y RSC|Hankook
20|A|245/40 R 20 99 Y XL|Bridgestone
20|A|245/40 R 20 99 Y XL|Continental
20|A|245/40 R 20 99 Y XL|Giti
20|A|245/40 R 20 99 Y XL|Michelin
20|A|245/40 R 20 99 Y XL|Nexen
20|A|245/40 R 20 99 Y XL|Pirelli
20|A|245/40 R 20 99 Y XL HP|Pirelli
20|A|245/40 R 20 99 V XL M+S|Pirelli
21|A|245/35 R 21 96 Y XL|Continental
21|A|245/35 R 21 96 Y XL|Pirelli
21|A|245/35 R 21 96 Y XL HP|Hankook
## X3
18|A|225/60 R 18 104 Y XL|Continental
18|A|225/60 R 18 104 Y XL|Nexen
18|A|225/60 R 18 104 Y XL|Pirelli
18|A|225/60 R 18 104 H XL M+S|Hankook
18|A|225/60 R 18 104 H XL M+S|Michelin
19|A|245/50 R 19 105 W XL|Apollo Vredestein
19|A|245/50 R 19 105 Y XL|Continental
19|A|245/50 R 19 105 Y XL|Goodyear
19|A|245/50 R 19 105 Y XL|Michelin
19|A|245/50 R 19 105 Y XL|Nexen
19|A|245/50 R 19 105 H XL M+S|Goodyear
19|A|245/50 R 19 105 H XL M+S|Pirelli
19|A|245/50 R 19 105 W XL RSC|Pirelli
20|F|255/45 R 20 105 Y XL|Continental
20|F|255/45 R 20 105 Y XL|Goodyear
20|F|255/45 R 20 105 Y XL|Pirelli
20|R|285/40 R 20 108 Y XL|Continental
20|R|285/40 R 20 108 Y XL|Goodyear
20|R|285/40 R 20 108 Y XL|Pirelli
20|F|255/45 R 20 105 Y XL P|Continental
20|R|285/40 R 20 108 Y XL P|Continental
20|F|255/45 R 20 105 V XL M+S|Goodyear
20|F|255/45 R 20 105 V XL M+S|Michelin
20|F|255/45 R 20 105 V XL M+S|Pirelli
20|R|285/40 R 20 108 V XL M+S|Goodyear
20|R|285/40 R 20 108 V XL M+S|Michelin
20|R|285/40 R 20 108 V XL M+S|Pirelli
21|F|255/40 R 21 102 Y XL|Goodyear
21|F|255/40 R 21 102 Y XL|Pirelli
21|R|285/35 R 21 105 Y XL|Goodyear
21|R|285/35 R 21 105 Y XL|Pirelli
21|F|255/40 R 21 102 H XL M+S|Pirelli
21|R|285/35 R 21 105 H XL M+S|Pirelli
22|F|HL 255/35 R 22 102 Y XL|Goodyear
22|R|HL 285/30 R 22 104 Y XL|Goodyear
## X5
21|F|255/50 R 21 109 Y XL|Continental
21|F|255/50 R 21 109 Y XL|Nexen
21|R|285/45 R 21 113 Y XL|Continental
21|R|285/45 R 21 113 Y XL|Nexen
21|F|255/50 R 21 109 H XL M+S|Continental
21|F|255/50 R 21 109 H XL M+S|Michelin
21|F|255/50 R 21 109 H XL M+S|Pirelli
21|R|285/45 R 21 113 H XL M+S|Continental
21|R|285/45 R 21 113 H XL M+S|Michelin
21|R|285/45 R 21 113 H XL M+S|Pirelli
22|F|275/40 R 22 107 Y XL|Michelin
22|F|275/40 R 22 107 Y XL|Pirelli
22|R|315/35 R 22 111 Y XL|Michelin
22|R|315/35 R 22 111 Y XL|Pirelli
22|F|275/40 R 22 107 Y XL P|Michelin
22|R|HL 315/35 R 22 115 Y XL P|Michelin
22|F|275/40 R 22 107 H XL M+S|Continental
22|F|275/40 R 22 107 H XL M+S|Pirelli
22|R|HL 315/35 R 22 115 H XL M+S|Continental
22|R|HL 315/35 R 22 115 H XL M+S|Pirelli
22|F|275/40 R 22 107 Y XL RSC|Pirelli
22|R|HL 315/35 R 22 115 Y XL RSC|Pirelli
23|F|275/35 R 23 104 Y XL|Michelin
23|F|275/35 R 23 104 Y XL|Pirelli
23|R|HL 315/30 R 23 111 Y XL|Michelin
23|R|HL 315/30 R 23 111 Y XL|Pirelli
23|F|275/35 R 23 104 H XL M+S|Michelin
23|R|HL 315/30 R 23 111 H XL M+S|Michelin
## X6
20|A|275/45 R 20 110 V XL M+S RSC|Bridgestone
20|A|275/45 R 20 110 V XL M+S RSC|Michelin
20|A|275/45 R 20 110 V XL M+S RSC|Pirelli
20|F|275/45 R 20 110 Y XL RSC|Bridgestone
20|F|275/45 R 20 110 Y XL RSC|Hankook
20|F|275/45 R 20 110 Y XL RSC|Pirelli
20|R|305/40 R 20 112 Y XL RSC|Bridgestone
20|R|305/40 R 20 112 Y XL RSC|Hankook
20|R|305/40 R 20 112 Y XL RSC|Pirelli
21|F|275/40 R 21 107 Y XL HP|Pirelli
21|F|275/40 R 21 107 Y XL HP|Yokohama
21|R|315/35 R 21 111 Y XL HP|Pirelli
21|R|315/35 R 21 111 Y XL HP|Yokohama
21|F|275/40 R 21 107 Y XL RSC|Continental
21|F|275/40 R 21 107 Y XL RSC|Goodyear
21|F|275/40 R 21 107 Y XL RSC|Hankook
21|F|275/40 R 21 107 Y XL RSC|Michelin
21|F|275/40 R 21 107 Y XL RSC|Pirelli
21|R|315/35 R 21 111 Y XL RSC|Continental
21|R|315/35 R 21 111 Y XL RSC|Goodyear
21|R|315/35 R 21 111 Y XL RSC|Hankook
21|R|315/35 R 21 111 Y XL RSC|Michelin
21|R|315/35 R 21 111 Y XL RSC|Pirelli
21|F|275/40 R 21 107 V XL M+S RSC|Pirelli
21|R|315/35 R 21 111 V XL M+S RSC|Pirelli
22|F|275/35 R 22 104 Y XL|Continental
22|F|275/35 R 22 104 Y XL|Pirelli
22|R|315/30 R 22 107 Y XL|Continental
22|R|315/30 R 22 107 Y XL|Pirelli
## X7
20|A|255/55 R 20 110 H XL M+S RSC|Bridgestone
20|A|255/55 R 20 110 H XL M+S RSC|Continental
20|A|275/50 R 20 113 W XL RSC|Bridgestone
20|A|275/50 R 20 113 W XL RSC|Michelin
20|A|275/50 R 20 113 W XL RSC|Pirelli
21|A|285/45 R 21 113 Y XL RSC|Continental
21|A|285/45 R 21 113 Y XL RSC|Pirelli
21|A|285/45 R 21 113 V XL M+S RSC|Bridgestone
21|A|285/45 R 21 113 V XL M+S RSC|Pirelli
22|F|275/40 R 22 107 Y XL HP|Pirelli
22|R|315/35 R 22 111 Y XL HP|Pirelli
22|F|275/40 R 22 107 H XL M+S|Pirelli
22|R|315/35 R 22 111 H XL M+S|Pirelli
22|F|275/40 R 22 107 V XL M+S|Pirelli
22|R|315/35 R 22 111 V XL M+S|Pirelli
22|F|275/40 R 22 107 Y XL RSC|Continental
22|F|275/40 R 22 107 Y XL RSC|Pirelli
22|R|315/35 R 22 111 Y XL RSC|Continental
22|R|315/35 R 22 111 Y XL RSC|Pirelli
23|F|HL 275/35 R 23 108 Y XL HP|Pirelli
23|F|HL 275/35 R 23 108 Y XL HP|Yokohama
23|R|HL 315/30 R 23 111 Y XL HP|Pirelli
23|R|HL 315/30 R 23 111 Y XL HP|Yokohama
## XM
21|A|285/45 R 21 113 V XL M+S RSC|Pirelli
21|F|275/45 R 21 110 Y XL HP|Yokohama
21|R|315/40 R 21 115 Y XL HP|Yokohama
22|F|275/40 R 22 107 Y XL HP|Pirelli
22|F|275/40 R 22 107 Y XL HP|Yokohama
22|R|315/35 R 22 111 Y XL HP|Pirelli
22|R|315/35 R 22 111 Y XL HP|Yokohama
22|F|275/40 R 22 107 V XL M+S|Pirelli
22|R|315/35 R 22 111 V XL M+S|Pirelli
23|F|HL 275/35 R 23 108 Y XL HP|Pirelli
23|F|HL 275/35 R 23 108 Y XL HP|Yokohama
23|R|HL 315/30 R 23 111 Y XL HP|Pirelli
23|R|HL 315/30 R 23 111 Y XL HP|Yokohama
## i3 Berline
19|A|245/45 R 19 102 W XL|Continental
19|A|245/45 R 19 102 W XL|Giti
19|A|245/45 R 19 102 W XL|Nexen
19|A|245/45 R 19 102 Y XL|Continental
19|A|245/45 R 19 102 Y XL|Nexen
19|A|245/45 R 19 102 Y XL|Pirelli
19|A|245/45 R 19 102 H XL M+S|Continental
19|A|245/45 R 19 102 H XL M+S|Hankook
19|A|245/45 R 19 102 Y XL RSC|Pirelli
20|A|245/40 R 20 99 W XL|Bridgestone
20|A|245/40 R 20 99 W XL|Hankook
20|A|245/40 R 20 99 W XL|Nexen
20|A|245/40 R 20 99 W XL|Pirelli
20|A|245/40 R 20 99 Y XL|Bridgestone
20|A|245/40 R 20 99 Y XL|Giti
20|A|245/40 R 20 99 Y XL|Michelin
20|A|245/40 R 20 99 Y XL|Nexen
20|A|245/40 R 20 99 H XL M+S|Bridgestone
20|A|245/40 R 20 99 H XL M+S|Continental
20|A|245/40 R 20 99 H XL M+S|Pirelli
20|F|245/40 R 20 99 Y XL|Michelin
20|F|245/40 R 20 99 Y XL|Nexen
20|R|265/40 R 20 104 Y XL|Michelin
20|R|265/40 R 20 104 Y XL|Nexen
20|F|245/40 R 20 99 Y XL P|Continental
20|R|265/40 R 20 104 Y XL P|Continental
21|F|245/35 R 21 96 Y XL|Hankook
21|F|245/35 R 21 96 Y XL|Pirelli
21|R|265/35 R 21 101 Y XL|Hankook
21|R|265/35 R 21 101 Y XL|Pirelli
## i4 Gran Coupé
17|A|225/55 R 17 101 Y XL|Continental
17|A|225/55 R 17 101 H XL M+S|Continental
17|A|225/55 R 17 101 H XL M+S|Goodyear
18|A|245/45 R 18 100 Y XL|Goodyear
18|A|245/45 R 18 100 Y XL|Hankook
18|A|245/45 R 18 100 H XL M+S|Goodyear
18|A|245/45 R 18 100 H XL M+S|Pirelli
18|A|245/45 R 18 100 Y XL RSC|Bridgestone
18|A|245/45 R 18 100 Y XL RSC|Pirelli
18|F|245/45 R 18 100 Y XL|Hankook
18|F|245/45 R 18 100 Y XL|Pirelli
18|R|255/45 R 18 103 Y XL|Hankook
18|R|255/45 R 18 103 Y XL|Pirelli
19|F|245/40 R 19 98 Y XL|Bridgestone
19|F|245/40 R 19 98 Y XL|Hankook
19|R|255/40 R 19 100 Y XL|Bridgestone
19|R|255/40 R 19 100 Y XL|Hankook
19|F|245/40 R 19 98 Y XL HP|Hankook
19|R|255/40 R 19 100 Y XL HP|Hankook
19|F|245/40 R 19 98 V XL M+S|Pirelli
19|R|255/40 R 19 100 V XL M+S|Pirelli
19|F|245/40 R 19 98 W XL M+S|Goodyear
19|R|255/40 R 19 100 W XL M+S|Goodyear
19|F|245/40 R 19 98 Y XL RSC|Hankook
19|F|245/40 R 19 98 Y XL RSC|Pirelli
19|R|255/40 R 19 100 Y XL RSC|Hankook
19|R|255/40 R 19 100 Y XL RSC|Pirelli
20|F|245/35 R 20 95 Y XL|Goodyear
20|F|245/35 R 20 95 Y XL|Hankook
20|R|255/35 R 20 97 Y XL|Goodyear
20|R|255/35 R 20 97 Y XL|Hankook
20|R|HL 255/35 R 20 100 Y XL|Goodyear
20|F|255/35 R 20 97 Y XL HP|Pirelli
20|R|285/30 R 20 99 Y XL HP|Pirelli
## i5 Berline
18|A|225/55 R 18 102 Y XL|Apollo Vredestein
18|A|225/55 R 18 102 Y XL|Bridgestone
18|A|225/55 R 18 102 Y XL|Hankook
18|A|225/55 R 18 102 Y XL|Nexen
18|A|225/55 R 18 102 H XL M+S|Bridgestone
18|A|225/55 R 18 102 H XL M+S|Continental
18|A|225/55 R 18 102 H XL M+S|Pirelli
19|A|245/45 R 19 102 Y XL|Bridgestone
19|A|245/45 R 19 102 Y XL|Continental
19|A|245/45 R 19 102 Y XL|Goodyear
19|A|245/45 R 19 102 Y XL|Hankook
19|A|245/45 R 19 102 Y XL|Michelin
19|A|245/45 R 19 102 Y XL|Pirelli
19|A|245/45 R 19 102 H XL M+S|Continental
19|A|245/45 R 19 102 H XL M+S|Pirelli
19|A|245/45 R 19 98 Y RSC|Hankook
19|F|245/45 R 19 102 Y XL|Continental
19|F|245/45 R 19 102 Y XL|Hankook
19|F|245/45 R 19 102 Y XL|Pirelli
19|R|275/40 R 19 105 Y XL|Continental
19|R|275/40 R 19 105 Y XL|Hankook
19|R|275/40 R 19 105 Y XL|Pirelli
19|F|245/45 R 19 102 H XL M+S|Continental
19|F|245/45 R 19 102 H XL M+S|Pirelli
19|R|275/40 R 19 105 H XL M+S|Continental
19|R|275/40 R 19 105 H XL M+S|Pirelli
20|F|245/40 R 20 99 Y XL|Continental
20|F|245/40 R 20 99 Y XL|Michelin
20|F|245/40 R 20 99 Y XL|Pirelli
20|R|275/35 R 20 102 Y XL|Continental
20|R|275/35 R 20 102 Y XL|Michelin
20|R|275/35 R 20 102 Y XL|Pirelli
20|F|245/40 R 20 99 Y XL HP|Pirelli
20|R|275/35 R 20 102 Y XL HP|Pirelli
20|R|275/35 R 20 102 H XL M+S|Continental
20|F|245/40 R 20 99 V XL M+S|Pirelli
20|R|275/35 R 20 102 V XL M+S|Continental
20|R|275/35 R 20 102 V XL M+S|Pirelli
21|F|245/35 R 21 96 Y XL|Bridgestone
21|F|245/35 R 21 96 Y XL|Continental
21|F|245/35 R 21 96 Y XL|Pirelli
21|R|275/30 R 21 98 Y XL|Bridgestone
21|R|275/30 R 21 98 Y XL|Continental
21|R|275/30 R 21 98 Y XL|Pirelli
21|F|HL 255/35 R 21 101 Y XL|Continental
21|F|HL 255/35 R 21 101 Y XL|Pirelli
21|R|HL 285/30 R 21 103 Y XL|Continental
21|R|HL 285/30 R 21 103 Y XL|Pirelli
## i5 Touring
18|A|225/55 R 18 102 Y XL|Apollo Vredestein
18|A|225/55 R 18 102 Y XL|Bridgestone
18|A|225/55 R 18 102 Y XL|Hankook
18|A|225/55 R 18 102 Y XL|Nexen
18|A|225/55 R 18 102 H XL M+S|Bridgestone
18|A|225/55 R 18 102 H XL M+S|Continental
18|A|225/55 R 18 102 H XL M+S|Pirelli
19|A|245/45 R 19 102 Y XL|Bridgestone
19|A|245/45 R 19 102 Y XL|Continental
19|A|245/45 R 19 102 Y XL|Hankook
19|A|245/45 R 19 102 Y XL|Michelin
19|A|245/45 R 19 102 Y XL|Pirelli
19|A|245/45 R 19 102 H XL M+S|Continental
19|A|245/45 R 19 102 H XL M+S|Pirelli
19|F|245/45 R 19 102 Y XL|Continental
19|F|245/45 R 19 102 Y XL|Goodyear
19|F|245/45 R 19 102 Y XL|Hankook
19|F|245/45 R 19 102 Y XL|Pirelli
19|R|275/40 R 19 105 Y XL|Continental
19|R|275/40 R 19 105 Y XL|Goodyear
19|R|275/40 R 19 105 Y XL|Hankook
19|R|275/40 R 19 105 Y XL|Pirelli
19|F|245/45 R 19 102 H XL M+S|Continental
19|F|245/45 R 19 102 H XL M+S|Goodyear
19|F|245/45 R 19 102 H XL M+S|Pirelli
19|R|275/40 R 19 105 H XL M+S|Continental
19|R|275/40 R 19 105 H XL M+S|Goodyear
19|R|275/40 R 19 105 H XL M+S|Pirelli
20|F|245/40 R 20 99 Y XL|Bridgestone
20|F|245/40 R 20 99 Y XL|Continental
20|F|245/40 R 20 99 Y XL|Michelin
20|F|245/40 R 20 99 Y XL|Pirelli
20|R|275/35 R 20 102 Y XL|Bridgestone
20|R|275/35 R 20 102 Y XL|Continental
20|R|275/35 R 20 102 Y XL|Michelin
20|R|275/35 R 20 102 Y XL|Pirelli
20|F|245/40 R 20 99 Y XL HP|Pirelli
20|R|275/35 R 20 102 Y XL HP|Pirelli
20|R|275/35 R 20 102 H XL M+S|Continental
20|F|245/40 R 20 99 V XL M+S|Pirelli
20|R|275/35 R 20 102 V XL M+S|Continental
20|R|275/35 R 20 102 V XL M+S|Pirelli
21|F|245/35 R 21 96 Y XL|Bridgestone
21|F|245/35 R 21 96 Y XL|Continental
21|F|245/35 R 21 96 Y XL|Pirelli
21|R|275/30 R 21 98 Y XL|Bridgestone
21|R|275/30 R 21 98 Y XL|Continental
21|R|275/30 R 21 98 Y XL|Pirelli
21|F|HL 255/35 R 21 101 Y XL|Continental
21|F|HL 255/35 R 21 101 Y XL|Pirelli
21|R|HL 285/30 R 21 103 Y XL|Continental
21|R|HL 285/30 R 21 103 Y XL|Pirelli
## i7 Berline
20|A|HL 255/45 R 20 108 H XL M+S|Michelin
20|A|HL 255/45 R 20 108 H XL M+S|Pirelli
20|F|255/45 R 20 105 Y XL|Bridgestone
20|F|255/45 R 20 105 Y XL|Continental
20|F|255/45 R 20 105 Y XL|Goodyear
20|F|255/45 R 20 105 Y XL|Pirelli
20|R|285/40 R 20 108 Y XL|Bridgestone
20|R|285/40 R 20 108 Y XL|Continental
20|R|285/40 R 20 108 Y XL|Goodyear
20|R|285/40 R 20 108 Y XL|Pirelli
20|F|255/45 R 20 105 Y XL P|Continental
20|R|285/40 R 20 108 Y XL P|Continental
20|F|255/45 R 20 105 V XL M+S|Goodyear
20|F|255/45 R 20 105 V XL M+S|Michelin
20|F|255/45 R 20 105 V XL M+S|Pirelli
20|R|285/40 R 20 108 V XL M+S|Goodyear
20|R|285/40 R 20 108 V XL M+S|Michelin
20|R|285/40 R 20 108 V XL M+S|Pirelli
21|F|255/40 R 21 102 Y XL|Bridgestone
21|F|255/40 R 21 102 Y XL|Goodyear
21|F|255/40 R 21 102 Y XL|Michelin
21|F|255/40 R 21 102 Y XL|Pirelli
21|R|285/35 R 21 105 Y XL|Goodyear
21|R|285/35 R 21 105 Y XL|Michelin
21|R|285/35 R 21 105 Y XL|Pirelli
21|F|255/40 R 21 102 H XL M+S|Goodyear
21|F|255/40 R 21 102 H XL M+S|Hankook
21|R|HL 285/35 R 21 108 H XL M+S|Goodyear
21|R|HL 285/35 R 21 108 H XL M+S|Hankook
21|F|HL 255/40 R 21 105 Y XL RSC|Pirelli
21|R|HL 285/35 R 21 108 Y XL RSC|Pirelli
22|F|HL 255/35 R 22 102 Y XL P|Hankook
22|F|HL 255/35 R 22 102 Y XL|Pirelli
22|R|HL 295/30 R 22 106 Y XL|Pirelli
22|R|HL 295/30 R 22 106 Y XL P|Hankook
## iX
20|A|235/60 R 20 108 H XL|Apollo Vredestein
20|A|235/60 R 20 108 H XL|Nexen
20|A|235/60 R 20 108 H XL M+S|Pirelli
21|A|255/50 R 21 109 Y XL|Nexen
21|A|255/50 R 21 109 Y XL|Pirelli
21|A|255/50 R 21 109 H XL M+S|Goodyear
21|A|255/50 R 21 109 H XL M+S|Michelin
22|A|275/40 R 22 107 Y XL|Bridgestone
22|A|275/40 R 22 107 Y XL|Hankook
22|A|275/40 R 22 107 Y XL|Pirelli
22|A|275/40 R 22 107 Y XL HP|Pirelli
23|A|HL 275/35 R 23 108 Y XL|Goodyear
23|A|HL 275/35 R 23 108 Y XL|Hankook
23|A|HL 275/35 R 23 108 Y XL|Pirelli
## iX3
20|A|255/45 R 20 105 W XL|Apollo Vredestein
20|A|255/45 R 20 105 W XL|Goodyear
20|A|255/45 R 20 105 W XL|Hankook
20|A|255/45 R 20 105 Y XL|Apollo Vredestein
20|A|255/45 R 20 105 Y XL|Hankook
20|A|255/45 R 20 105 Y XL|Nexen
20|A|255/45 R 20 105 Y XL|Pirelli
20|A|255/45 R 20 105 H XL M+S|Apollo Vredestein
20|A|255/45 R 20 105 H XL M+S|Goodyear
21|A|255/40 R 21 102 W XL|Apollo Vredestein
21|A|255/40 R 21 102 W XL|Goodyear
21|A|255/40 R 21 102 W XL|Nexen
21|A|255/40 R 21 102 Y XL|Hankook
21|A|255/40 R 21 102 Y XL|Yokohama
21|A|255/40 R 21 102 H XL M+S|Goodyear
21|A|255/40 R 21 102 H XL M+S|Hankook
21|A|HL 255/40 R 21 105 Y XL RSC|Pirelli
21|F|255/40 R 21 102 Y XL|Hankook
21|F|255/40 R 21 102 Y XL|Yokohama
21|R|275/40 R 21 107 Y XL|Hankook
21|R|275/40 R 21 107 Y XL|Yokohama
21|F|255/40 R 21 102 Y XL P|Michelin
21|R|275/40 R 21 107 Y XL P|Michelin
22|F|255/35 R 22 99 Y XL|Hankook
22|F|255/35 R 22 99 Y XL|Pirelli
22|R|275/35 R 22 104 Y XL|Hankook
22|R|275/35 R 22 104 Y XL|Pirelli
## iX4
20|A|255/45 R 20 105 W XL|Apollo Vredestein
20|A|255/45 R 20 105 W XL|Goodyear
20|A|255/45 R 20 105 W XL|Hankook
20|A|255/45 R 20 105 Y XL|Apollo Vredestein
20|A|255/45 R 20 105 Y XL|Hankook
20|A|255/45 R 20 105 Y XL|Nexen
20|A|255/45 R 20 105 Y XL|Pirelli
20|A|255/45 R 20 105 H XL M+S|Apollo Vredestein
20|A|255/45 R 20 105 H XL M+S|Goodyear
21|A|255/40 R 21 102 W XL|Apollo Vredestein
21|A|255/40 R 21 102 W XL|Goodyear
21|A|255/40 R 21 102 W XL|Nexen
21|A|255/40 R 21 102 Y XL|Hankook
21|A|255/40 R 21 102 Y XL|Yokohama
21|A|255/40 R 21 102 H XL M+S|Goodyear
21|A|255/40 R 21 102 H XL M+S|Hankook
21|A|HL 255/40 R 21 105 Y XL RSC|Pirelli
21|F|255/40 R 21 102 Y XL|Hankook
21|F|255/40 R 21 102 Y XL|Yokohama
21|R|275/40 R 21 107 Y XL|Hankook
21|R|275/40 R 21 107 Y XL|Yokohama
21|F|255/40 R 21 102 Y XL P|Michelin
21|R|275/40 R 21 107 Y XL P|Michelin
22|F|255/35 R 22 99 Y XL|Hankook
22|F|255/35 R 22 99 Y XL|Pirelli
22|R|275/35 R 22 104 Y XL|Hankook
22|R|275/35 R 22 104 Y XL|Pirelli
## iX5
21|F|255/50 R 21 109 Y XL|Continental
21|F|255/50 R 21 109 Y XL|Nexen
21|R|285/45 R 21 113 Y XL|Continental
21|R|285/45 R 21 113 Y XL|Nexen
21|F|255/50 R 21 109 H XL M+S|Continental
21|F|255/50 R 21 109 H XL M+S|Michelin
21|F|255/50 R 21 109 H XL M+S|Pirelli
21|R|285/45 R 21 113 H XL M+S|Continental
21|R|285/45 R 21 113 H XL M+S|Michelin
21|R|285/45 R 21 113 H XL M+S|Pirelli
22|F|275/40 R 22 107 Y XL|Michelin
22|F|275/40 R 22 107 Y XL|Pirelli
22|R|315/35 R 22 111 Y XL|Michelin
22|R|315/35 R 22 111 Y XL|Pirelli
22|F|275/40 R 22 107 Y XL P|Michelin
22|R|HL 315/35 R 22 115 Y XL P|Michelin
22|F|275/40 R 22 107 H XL M+S|Continental
22|F|275/40 R 22 107 H XL M+S|Pirelli
22|R|HL 315/35 R 22 115 H XL M+S|Continental
22|R|HL 315/35 R 22 115 H XL M+S|Pirelli
22|F|275/40 R 22 107 Y XL RSC|Pirelli
22|R|HL 315/35 R 22 115 Y XL RSC|Pirelli
23|F|275/35 R 23 104 Y XL|Michelin
23|F|275/35 R 23 104 Y XL|Pirelli
23|R|HL 315/30 R 23 111 Y XL|Michelin
23|R|HL 315/30 R 23 111 Y XL|Pirelli
23|F|275/35 R 23 104 H XL M+S|Michelin
23|R|HL 315/30 R 23 111 H XL M+S|Michelin
## M2
19|F|275/35 R 19 100 V XL M+S|Michelin
19|F|275/35 R 19 100 V XL M+S|Pirelli
19|R|275/35 R 19 100 V XL M+S|Michelin
19|R|275/35 R 19 100 V XL M+S|Pirelli
19|F|275/35 ZR 19 100 Y XL|Michelin
19|F|275/35 ZR 19 100 Y XL|Pirelli
19|F|275/35 ZR 19 100 Y XL|Yokohama
20|R|285/30 ZR 20 99 Y XL|Michelin
20|R|285/30 ZR 20 99 Y XL|Pirelli
20|R|285/30 ZR 20 99 Y XL|Yokohama
19|F|275/35 ZR 19 100 Y XL UHP|Bridgestone
19|F|275/35 ZR 19 100 Y XL UHP|Michelin
19|F|275/35 ZR 19 100 Y XL UHP|Pirelli
19|F|275/35 ZR 19 100 Y XL UHP|Yokohama
20|R|285/30 ZR 20 99 Y XL UHP|Bridgestone
20|R|285/30 ZR 20 99 Y XL UHP|Michelin
20|R|285/30 ZR 20 99 Y XL UHP|Pirelli
20|R|285/30 ZR 20 99 Y XL UHP|Yokohama
20|R|285/30 R 20 99 V XL M+S|Michelin
20|F|285/30 ZR 20 99 Y XL|Yokohama
21|R|295/25 ZR 21 96 Y XL|Michelin
21|R|295/25 ZR 21 96 Y XL|Yokohama
## M3 Berline
18|F|275/40 ZR 18 103 Y XL|Continental
18|F|275/40 ZR 18 103 Y XL|Yokohama
19|R|285/35 ZR 19 103 Y XL|Continental
19|R|285/35 ZR 19 103 Y XL|Yokohama
19|F|275/35 R 19 100 V XL M+S|Michelin
19|F|275/35 R 19 100 V XL M+S|Pirelli
19|R|275/35 R 19 100 V XL M+S|Michelin
19|R|275/35 R 19 100 V XL M+S|Pirelli
19|F|275/35 ZR 19 100 Y XL|Michelin
19|F|275/35 ZR 19 100 Y XL|Pirelli
19|F|275/35 ZR 19 100 Y XL|Yokohama
20|R|285/30 ZR 20 99 Y XL|Michelin
20|R|285/30 ZR 20 99 Y XL|Pirelli
20|R|285/30 ZR 20 99 Y XL|Yokohama
19|F|275/35 ZR 19 100 Y XL UHP|Bridgestone
19|F|275/35 ZR 19 100 Y XL UHP|Michelin
19|F|275/35 ZR 19 100 Y XL UHP|Pirelli
19|F|275/35 ZR 19 100 Y XL UHP|Yokohama
20|R|285/30 ZR 20 99 Y XL UHP|Bridgestone
20|R|285/30 ZR 20 99 Y XL UHP|Michelin
20|R|285/30 ZR 20 99 Y XL UHP|Pirelli
20|R|285/30 ZR 20 99 Y XL UHP|Yokohama
20|R|285/30 R 20 99 V XL M+S|Michelin
20|F|285/30 ZR 20 99 Y XL|Yokohama
21|R|295/25 ZR 21 96 Y XL|Michelin
21|R|295/25 ZR 21 96 Y XL|Yokohama
## M3 Touring
19|F|275/35 R 19 100 V XL M+S|Michelin
19|F|275/35 R 19 100 V XL M+S|Pirelli
19|R|275/35 R 19 100 V XL M+S|Michelin
19|R|275/35 R 19 100 V XL M+S|Pirelli
19|F|275/35 ZR 19 100 Y XL|Michelin
19|F|275/35 ZR 19 100 Y XL|Pirelli
19|F|275/35 ZR 19 100 Y XL|Yokohama
20|R|285/30 ZR 20 99 Y XL|Michelin
20|R|285/30 ZR 20 99 Y XL|Pirelli
20|R|285/30 ZR 20 99 Y XL|Yokohama
19|F|275/35 ZR 19 100 Y XL UHP|Bridgestone
19|F|275/35 ZR 19 100 Y XL UHP|Michelin
19|F|275/35 ZR 19 100 Y XL UHP|Pirelli
19|F|275/35 ZR 19 100 Y XL UHP|Yokohama
20|R|285/30 ZR 20 99 Y XL UHP|Bridgestone
20|R|285/30 ZR 20 99 Y XL UHP|Michelin
20|R|285/30 ZR 20 99 Y XL UHP|Pirelli
20|R|285/30 ZR 20 99 Y XL UHP|Yokohama
20|R|285/30 R 20 99 V XL M+S|Michelin
20|F|285/30 ZR 20 99 Y XL|Yokohama
21|R|295/25 ZR 21 96 Y XL|Michelin
21|R|295/25 ZR 21 96 Y XL|Yokohama
## M4 Coupé
18|F|275/40 ZR 18 103 Y XL|Continental
18|F|275/40 ZR 18 103 Y XL|Yokohama
19|R|285/35 ZR 19 103 Y XL|Continental
19|R|285/35 ZR 19 103 Y XL|Yokohama
19|F|275/35 R 19 100 V XL M+S|Michelin
19|F|275/35 R 19 100 V XL M+S|Pirelli
19|R|275/35 R 19 100 V XL M+S|Michelin
19|R|275/35 R 19 100 V XL M+S|Pirelli
19|F|275/35 ZR 19 100 Y XL|Michelin
19|F|275/35 ZR 19 100 Y XL|Pirelli
19|F|275/35 ZR 19 100 Y XL|Yokohama
20|R|285/30 ZR 20 99 Y XL|Michelin
20|R|285/30 ZR 20 99 Y XL|Pirelli
20|R|285/30 ZR 20 99 Y XL|Yokohama
19|F|275/35 ZR 19 100 Y XL UHP|Bridgestone
19|F|275/35 ZR 19 100 Y XL UHP|Michelin
19|F|275/35 ZR 19 100 Y XL UHP|Pirelli
19|F|275/35 ZR 19 100 Y XL UHP|Yokohama
20|R|285/30 ZR 20 99 Y XL UHP|Bridgestone
20|R|285/30 ZR 20 99 Y XL UHP|Michelin
20|R|285/30 ZR 20 99 Y XL UHP|Pirelli
20|R|285/30 ZR 20 99 Y XL UHP|Yokohama
20|R|285/30 R 20 99 V XL M+S|Michelin
20|F|285/30 ZR 20 99 Y XL|Yokohama
21|R|295/25 ZR 21 96 Y XL|Michelin
21|R|295/25 ZR 21 96 Y XL|Yokohama
## M4 Cabriolet
19|F|275/35 R 19 100 V XL M+S|Michelin
19|F|275/35 R 19 100 V XL M+S|Pirelli
19|R|275/35 R 19 100 V XL M+S|Michelin
19|R|275/35 R 19 100 V XL M+S|Pirelli
19|F|275/35 ZR 19 100 Y XL|Michelin
19|F|275/35 ZR 19 100 Y XL|Pirelli
19|F|275/35 ZR 19 100 Y XL|Yokohama
20|R|285/30 ZR 20 99 Y XL|Michelin
20|R|285/30 ZR 20 99 Y XL|Pirelli
20|R|285/30 ZR 20 99 Y XL|Yokohama
19|F|275/35 ZR 19 100 Y XL UHP|Bridgestone
19|F|275/35 ZR 19 100 Y XL UHP|Michelin
19|F|275/35 ZR 19 100 Y XL UHP|Pirelli
19|F|275/35 ZR 19 100 Y XL UHP|Yokohama
20|R|285/30 ZR 20 99 Y XL UHP|Bridgestone
20|R|285/30 ZR 20 99 Y XL UHP|Michelin
20|R|285/30 ZR 20 99 Y XL UHP|Pirelli
20|R|285/30 ZR 20 99 Y XL UHP|Yokohama
20|R|285/30 R 20 99 V XL M+S|Michelin
20|F|285/30 ZR 20 99 Y XL|Yokohama
21|R|295/25 ZR 21 96 Y XL|Michelin
21|R|295/25 ZR 21 96 Y XL|Yokohama
## M5 Berline
20|F|HL 275/40 R 20 109 V XL M+S|Hankook
20|F|HL 275/40 R 20 109 V XL M+S|Michelin
20|F|HL 275/40 R 20 109 V XL M+S|Pirelli
20|R|HL 285/40 R 20 111 V XL M+S|Hankook
20|R|HL 285/40 R 20 111 V XL M+S|Michelin
20|R|HL 285/40 R 20 111 V XL M+S|Pirelli
20|F|HL 285/40 ZR 20 111 Y XL|Hankook
20|F|HL 285/40 ZR 20 111 Y XL|Michelin
20|F|HL 285/40 ZR 20 111 Y XL|Pirelli
21|R|HL 295/35 ZR 21 110 Y XL|Hankook
21|R|HL 295/35 ZR 21 110 Y XL|Michelin
21|R|HL 295/35 ZR 21 110 Y XL|Pirelli
## X6 M
21|F|295/35 R 21 107 V XL M+S|Michelin
21|R|295/35 R 21 107 V XL M+S|Michelin
21|F|295/35 ZR 21 107 Y XL|Michelin
21|F|295/35 ZR 21 107 Y XL|Pirelli
21|R|315/35 ZR 21 111 Y XL|Pirelli
22|R|315/30 ZR 22 107 Y XL|Michelin
22|R|315/30 ZR 22 107 Y XL|Pirelli
## Série 8 Gran Coupé (G16)
19|A|245/40 R 19 98 H XL M+S RSC|Pirelli
19|F|245/40 R 19 98 Y XL RSC|Bridgestone
19|F|245/40 R 19 98 Y XL RSC|Goodyear
19|F|245/40 R 19 98 Y XL RSC|Michelin
19|R|275/35 R 19 100 Y XL RSC|Bridgestone
19|R|275/35 R 19 100 Y XL RSC|Goodyear
19|R|275/35 R 19 100 Y XL RSC|Michelin
19|F|245/40 R 19 98 V XL M+S RSC|Pirelli
19|R|275/35 R 19 100 V XL M+S RSC|Pirelli
20|F|245/35 R 20 95 Y XL HP|Bridgestone
20|F|245/35 R 20 95 Y XL HP|Michelin
20|R|275/30 R 20 97 Y XL HP|Bridgestone
20|R|275/30 R 20 97 Y XL HP|Michelin
20|F|245/35 R 20 95 Y XL RSC|Goodyear
20|F|245/35 R 20 95 Y XL RSC|Pirelli
20|R|275/30 R 20 97 Y XL RSC|Goodyear
20|R|275/30 R 20 97 Y XL RSC|Pirelli
## Série 2 Cabriolet (F23)
16|A|205/55 R 16 91 W|Bridgestone
16|A|205/55 R 16 91 W|Dunlop
16|A|205/55 R 16 91 W|Michelin
16|A|205/55 R 16 91 W RSC|Bridgestone
16|A|205/55 R 16 91 W RSC|Goodyear
16|A|205/55 R 16 91 W RSC|Pirelli
16|A|205/55 R 16 91 H M+S RSC|Bridgestone
16|A|205/55 R 16 91 H M+S RSC|Continental
16|A|205/55 R 16 91 H M+S RSC|Goodyear
17|A|205/50 R 17 89 Y|Bridgestone
17|A|205/50 R 17 89 Y|Michelin
17|A|205/50 R 17 89 W RSC|Bridgestone
17|A|205/50 R 17 89 W RSC|Continental
17|A|205/50 R 17 89 W RSC|Goodyear
17|A|205/50 R 17 89 W RSC|Pirelli
17|A|205/50 R 17 89 Y RSC|Bridgestone
17|A|205/50 R 17 89 Y RSC|Continental
17|A|205/50 R 17 89 Y RSC|Goodyear
17|A|205/50 R 17 89 Y RSC|Pirelli
17|A|205/50 R 17 89 H M+S RSC|Continental
17|A|205/50 R 17 89 H M+S RSC|Goodyear
17|A|225/45 R 17 91 W RSC|Bridgestone
17|A|225/45 R 17 91 W RSC|Continental
17|A|225/45 R 17 91 W RSC|Dunlop
17|F|225/45 R 17 91 W RSC|Bridgestone
17|F|225/45 R 17 91 W RSC|Dunlop
17|R|245/40 R 17 91 W RSC|Bridgestone
17|R|245/40 R 17 91 W RSC|Dunlop
18|F|225/40 ZR 18 88 Y|Michelin
18|R|245/35 ZR 18 92 Y XL|Michelin
18|F|225/40 R 18 92 Y XL RSC|Bridgestone
18|R|245/35 R 18 92 Y XL RSC|Bridgestone
## X5 M (F95)
21|F|295/35 R 21 107 V XL M+S|Michelin
21|R|295/35 R 21 107 V XL M+S|Michelin
21|F|295/35 ZR 21 107 Y XL|Pirelli
21|F|295/35 ZR 21 107 Y XL|Michelin
21|R|315/35 ZR 21 111 Y XL|Pirelli
22|R|315/30 ZR 22 107 Y XL|Michelin
22|R|315/30 ZR 22 107 Y XL|Pirelli
"""

RE_PNEU = re.compile(r"^(HL\s+)?(\d{3})/(\d{2})\s*Z?R\s*(\d{2})\s+(\d{2,3})\s*([A-Z])\b\s*(.*)$")
MANUFACTURIERS = {"Apollo Vredestein": "VREDESTEIN", "MAXXIS": "MAXXIS"}


def analyser_bmw(dimension):
    """'HL 255/35 R 21 101 Y XL RSC' → champs du référentiel ; None si la dimension n'est pas reconnue."""
    texte = dimension.strip()
    m = RE_PNEU.match(texte)
    if not m:
        return None
    hl, largeur, serie, jante, charge, vitesse, reste = m.groups()
    marquages = ["*"] + [t for t in reste.split() if t != "RSC"]
    if hl:
        marquages.insert(1, "HL")
    if " ZR " in f" {texte} ":
        marquages.append("ZR")
    return {
        "pneus_largeur": largeur, "pneus_hauteur": serie, "pneus_jante": jante,
        "indice_charge": charge, "indice_vitesse": vitesse,
        "numero_oem": "", "homologation": HOMOLOGATION,
        "marquages": " ".join(dict.fromkeys(marquages)),
        "_runflat": "RSC" in reste.split(),
    }


def lignes_bmw():
    """[(modèle, position, dimension, manufacturier)] de la liste."""
    res, modele = [], None
    for ligne in LISTE.strip().splitlines():
        ligne = ligne.strip()
        if ligne.startswith("## "):
            modele = "BMW " + ligne[3:].strip()
            continue
        champs = [c.strip() for c in ligne.split("|")]
        if modele and len(champs) == 4:
            _jante, position, dimension, fabricant = champs
            res.append((modele, POSITIONS.get(position, ""), dimension, fabricant))
    return res


def pneus_bmw():
    """Pneus de la liste BMW au format du référentiel (+ « vehicules » : modèles BMW, position)."""
    res = {}
    for modele, position, dimension, fabricant in lignes_bmw():
        d = analyser_bmw(dimension)
        if not d:
            continue
        runflat = d.pop("_runflat")
        jetons = d["marquages"].split()
        variante = [t for t in jetons if t in ("P", "HP", "UHP")]
        m_s = "M+S" in jetons
        nom = (GAMME + (" M+S" if m_s else "") + (f" ({variante[0]})" if variante else "")
               + (" Run Flat" if runflat else ""))
        manufacturier = MANUFACTURIERS.get(fabricant, fabricant.upper())
        vehicule = f"{modele} ({position})" if position else modele
        cle = (manufacturier, nom, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"],
               d["indice_vitesse"], d["marquages"])
        if cle in res:
            if vehicule not in res[cle]["vehicules"].split(" ; "):
                res[cle]["vehicules"] += f" ; {vehicule}"
            continue
        res[cle] = {"manufacturier": manufacturier, "nom_type": nom,
                    "type_pneus": "4saisons" if m_s else "ete", **d, "vehicules": vehicule}
    return list(res.values())
