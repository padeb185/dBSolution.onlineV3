# -*- coding: utf-8 -*-
"""
Référentiel pneus – complément « dimensions des variantes », autres manufacturiers que Michelin (décembre 2026).

But : que chaque dimension de monte d'origine du référentiel véhicules (pneus avant / arrière des jantes d'origine,
voiture_jantes/data/origine_*.py, toutes marques, modèles, générations et variantes) trouve un pneu chez chaque
manufacturier qui en propose un. Une ligne n'est ajoutée que si le manufacturier n'avait AUCUN pneu dans la dimension.

Source : « Pneumarkt Schweiz – Sommerreifen 2026 » (aperçu des prix indicatifs du marché suisse, mars 2026 :
https://a.storyblok.com/f/332646/x/2aa6f6dc6e/pm_pneupaket_sommer26.pdf), rubrique « voitures de tourisme – pneus d'été »,
consultée le 23 décembre 2026 : indice de charge, indice de vitesse, marque, modèle, marquages. Format de michelin.py.
Noms ramenés aux conventions du référentiel (Rain Expert → RainExpert, Efficient Grip → EfficientGrip, Kinergy ECO 2 →
Kinergy Eco 2, T005 → Turanza T005, EP 150 ECO → Ecopia EP150, EcoContact 3 / 5 → ContiEcoContact 3 / 5).
Lot 1 : séries 80 à 55, jantes de 12 à 16 pouces.
Lot 2 (23/12/2026) : séries 55 à 45 (caractères 100 000 à 200 000 du document), lignes sans marquage constructeur ni roulage à plat seulement.
Lot 3 (23/12/2026) : séries 45 et 40 (caractères 200 000 à 300 000), mêmes règles ; lignes « (Y) » et « en préparation » non reprises.
Lot 4 (23/12/2026) : séries 40 et 35 (caractères 300 000 à 400 000), mêmes règles.
Lot 5 (23/12/2026) : séries 35 à 25 (caractères 400 000 à 480 000, fin de la rubrique pneus d'été), mêmes règles.
Lot 6 (23/12/2026) : rubrique « Personenwagen – Ganzjahresreifen » du même document, type 4 saisons, tailles 125/80 R 13 à 205/60 R 17, mêmes règles.
Lot 7 (23/12/2026) : suite de la rubrique 4 saisons (caractères 500 000 à 600 000, séries 60 à 30), mêmes règles.
Lot 8 (23/12/2026) : rubrique « 4 × 4 – Sommer- und Ganzjahresreifen » (caractères 500 000 à 800 000) ; la liste n'indique pas la saison par ligne : seules les gammes dont le nom la dit (All Season, 4S, 4Seasons) sont reprises, en 4 saisons.
Lignes « (Y) » de la rubrique été (23/12/2026, sur demande) : pneus sans marquage constructeur imprimés avec « (Y) », saisis sous la forme (indice Y), comme dans michelin.py.
Tailles sans aucun pneu, lot 1 (23/12/2026) : Pirelli Scorpion ATR 215/80 R 16 107 T XL, catalogue Pirelli (pirelli.com/tyres/en-ww/car/catalogue/size/215_80-r16 : SUV, all terrain, M+S, « all season »). Tailles LT à double indice (120/116 R) non saisies : format non prévu.
Tailles nord-américaines, lot 1 (23/12/2026) : tableaux des dimensions de tiresize.com (tires/Goodyear/Wrangler-Fortitude-HT.htm,
tires/BFGoodrich/Trail-Terrain-TA.htm : dimension, indices, charge SL / XL), pneus « P-metric » seulement (LT et C non
repris), type 4 saisons. Source secondaire : À vérifier.
Lot 2 (même source, mêmes règles) : Firestone Destination LE3, General Grabber HTS60, Cooper Discoverer Road+Trail AT. Marque de distributeur ESA+TECAR non reprise.
Lot 3 (même source, mêmes règles, berlines et crossovers) : Goodyear Assurance All-Season, BFGoodrich Advantage Control, Firestone All Season, General AltiMAX RT45, Cooper ProControl.
Lot 4 (même source, mêmes règles) : pneus hiver Bridgestone Blizzak DM-V2 et WS90, General AltiMAX Arctic 12, Cooper Discoverer True North, Goodyear WinterCommand Ultra ; BFGoodrich Radial T/A (4 saisons).
"""
from .michelin import construire

MARQUES = {
    "CONTINENTAL": {
        "SportContact 6": ("ete", """
295/35R23 (108Y) XL
"""),
        "SportContact 7": ("ete", """
265/45R19 (105Y) XL
295/40R19 (108Y) XL
295/35R19 (104Y) XL
325/35R20 (108Y)
"""),
        "SportContact 5 SUV": ("ete", """
295/40R22 112Y XL
"""),
        "SportContact 3": ("ete", """
195/40R17 81V XL
"""),
        "PremiumContact 6": ("ete", """
245/40R21 100Y XL
205/50R16 87W
"""),
        "PremiumContact 2": ("ete", """
205/50R15 86V
"""),
        "EcoContact 6": ("ete", """
175/55R20 85Q
"""),
        "eContact": ("ete", """
145/80R13 75M
"""),
        "UltraContact": ("ete", """
245/40R17 95Y XL
225/50R16 92W
175/80R14 88T
155/70R14 77T
175/55R15 77T
205/55R15 88V
"""),
        "ContiEcoContact 3": ("ete", """
165/70R13 79T
155/60R15 74T
175/55R15 77T
"""),
    },
    "DUNLOP": {
        "SP Sport Maxx RT": ("ete", """
265/30R20 (94Y) XL
"""),
        "Sport All Season": ("4saisons", """
165/65R15 81T
"""),
        "All Season 2": ("4saisons", """
215/65R17 103V XL
225/60R18 104W XL
235/55R18 104V XL
235/50R19 103W XL
215/60R17 100V XL
215/55R17 98W XL
225/55R17 101W XL
175/55R20 89T XL
195/50R20 93T XL
215/70R16 100H
155/70R19 88H XL
175/65R17 87H
225/65R17 106V XL
215/60R16 99V XL
235/60R16 104V XL
"""),
        "Sport Maxx RT2": ("ete", """
255/45R18 (99Y)
255/40R18 99Y XL
"""),
        "SP Sport Maxx": ("ete", """
215/45R16 86H
"""),
        "Sport Classic": ("ete", """
165/80R14 85H
175/80R14 88H
"""),
        "Sport BluResponse": ("ete", """
195/50R16 84V
185/55R14 80H
"""),
    },
    "FIRESTONE": {
        "Multiseason GEN 02": ("4saisons", """
225/55R16 99V XL
"""),
        "Firehawk Sport": ("ete", """
245/30R20 90Y XL
255/30R20 92Y XL
265/30R20 94Y XL
275/30R20 97Y XL
235/35R20 92Y XL
265/35R20 99Y XL
245/40R20 99Y XL
265/35R18 97Y XL
225/35R19 88Y XL
265/35R19 98Y XL
275/35R19 100Y XL
245/35R20 95Y XL
255/35R20 97Y XL
275/35R20 102Y XL
225/45R19 96Y XL
"""),
        "Roadhawk 2": ("ete", """
255/35R21 98Y XL
275/40R22 107Y XL
285/40R22 110Y XL
255/40R20 101Y XL
255/40R21 102Y XL
265/40R21 105Y XL
245/35R18 92Y XL
255/35R18 94Y XL
245/35R19 93Y XL
255/35R19 96Y XL
285/45R20 112Y XL
195/40R17 81W XL
245/40R17 95Y XL
255/40R17 98Y XL
245/45R18 100Y XL
255/45R18 103Y XL
245/45R19 102Y XL
255/45R19 104Y XL
215/40R18 89Y
225/40R18 92Y XL
235/40R18 95Y XL
245/40R18 97Y XL
255/40R18 99Y XL
225/40R19 93Y
235/40R19 96Y XL
195/50R16 88V XL
225/50R18 95W
215/45R16 90V XL
"""),
        "All Season": ("4saisons", """
195/70R14 91T
205/65R15 94T
205/70R15 96T
185/55R16 83T
205/65R16 95T
225/60R16 98T
225/65R16 100T
235/60R16 100T
225/50R17 94T
235/45R18 94V
245/55R18 103T
"""),
        "Destination LE3": ("4saisons", """
215/75R15 100T
225/70R15 100T
225/75R15 102T
235/75R15 109T XL
265/75R15 112T
205/70R16 97H
215/70R16 100H
225/70R16 103T
225/75R16 104T
235/65R16 103H
235/70R16 106T
235/75R16 108T
245/70R16 107T
245/75R16 111T
255/65R16 109T
255/70R16 111T
265/70R16 112T
265/75R16 116T
215/65R17 99H
225/55R17 97V
225/65R17 102H
235/60R17 102H
235/65R17 104H
235/70R17 109T XL
245/65R17 107T
245/70R17 110T
255/65R17 110T
255/70R17 112T
265/65R17 112T
265/70R17 115T
235/50R18 97H
235/55R18 100V
235/60R18 103V
235/65R18 106T
245/60R18 105H
255/55R18 109H XL
255/65R18 111H
255/70R18 113T
265/60R18 110T
265/65R18 114T
265/70R18 116T
275/65R18 116T
225/55R19 99H
235/45R19 95H
235/50R19 99H
235/55R19 101V
245/55R19 103H
255/50R19 107H XL
255/60R19 109H
275/55R19 111H
235/55R20 102H
245/50R20 102V
245/60R20 107H
255/50R20 109H XL
255/55R20 107H
265/50R20 107H
275/45R20 110H XL
275/55R20 113H
275/60R20 115H
275/50R22 111H
285/45R22 110H
"""),
        "Multihawk 2": ("ete", """
175/80R14 88H
185/70R14 88T
185/55R14 80H
"""),
        "Roadhawk": ("ete", """
165/65R15 81T
"""),
    },
    "GOODYEAR": {
        "Eagle F1 SuperSport": ("ete", """
275/40R18 (103Y) XL
225/40R20 (94Y) XL
265/30R19 (93Y) XL
295/30R19 (100Y) XL
245/30R20 (90Y) XL
255/30R20 (92Y) XL
265/30R20 (94Y) XL
275/30R21 (98Y) XL
285/30R21 (100Y) XL
"""),
        "Vector 4Seasons Gen-3 SUV": ("4saisons", """
255/60R18 112V XL
"""),
        "Vector 4Seasons": ("4saisons", """
185/55R14 80H
175/65R13 80T
"""),
        "Vector 4Seasons Gen-2": ("4saisons", """
195/55R15 85H
195/50R15 82H
175/80R14 88T
155/70R13 75T
165/70R13 79T
175/70R13 82T
165/65R14 79T
165/60R14 75H
"""),
        "Eagle F1 Asymmetric 5": ("ete", """
295/35R20 105Y XL
"""),
        "Eagle F1 Asymmetric 3": ("ete", """
265/40R20 104Y XL
"""),
        "Eagle F1 Asymmetric 2": ("ete", """
255/40R17 94Y
"""),
        "EfficientGrip Performance 2": ("ete", """
205/45R16 87W XL
"""),
        "Assurance All-Season": ("4saisons", """
195/70R14 91T
205/70R15 96T
205/75R15 97T
215/65R15 96T
215/70R15 98T
215/75R15 100T
195/50R16 84V
205/50R16 87H
215/70R16 100T
225/60R16 98T
225/65R16 100T
225/70R16 103T
235/60R16 100T
235/65R16 103T
245/55R19 103V
245/50R20 102H
"""),
        "Wrangler Fortitude HT": ("4saisons", """
235/75R15 105T
225/75R16 104T
235/70R16 106T
235/75R16 112T XL
245/70R16 107T
245/75R16 111T
265/70R16 112T
265/75R16 116T
235/70R17 109T XL
235/75R17 109T
245/65R17 107T
245/70R17 110T
255/65R17 110T
255/70R17 112T
265/65R17 112T
265/70R17 115T
245/60R18 105T
255/65R18 111T
255/70R18 113T
265/65R18 114T
265/70R18 116T
"""),
        "EfficientGrip Compact 2": ("ete", """
165/70R14 81T
175/70R14 84T
175/70R14 88T XL
185/70R14 88T
155/65R14 75T
165/65R15 81T
"""),
        "EfficientGrip Performance": ("ete", """
195/40R17 81V XL
195/55R20 95H XL
165/65R15 81H
"""),
        "DuraGrip": ("ete", """
165/60R15 81T XL
"""),
    },
    "HANKOOK": {
        "Kinergy 4S2 X": ("4saisons", """
265/65R17 116H XL
265/60R18 114V XL
255/60R20 113W XL
275/45R21 110Y XL
285/40R21 109Y XL
285/40R22 110Y XL
"""),
        "Kinergy 4S": ("4saisons", """
155/70R13 75T
"""),
        "Ventus evo Z": ("ete", """
325/30R20 (106Y) XL
355/25R21 (107Y) XL
305/30R21 104Y XL
"""),
        "Ventus S1 evo3": ("ete", """
295/30R18 98Y XL
"""),
        "Ventus S1 evo 2": ("ete", """
295/30R19 (100Y) XL
255/40R17 98Y XL
"""),
        "Ventus S1 evo": ("ete", """
195/40R17 81W XL
"""),
        "Ventus V12 evo 2": ("ete", """
225/35R17 86Y XL
215/40R16 86W XL
"""),
        "Ventus Prime 2": ("ete", """
195/45R15 78V
"""),
        "Ventus Prime 4": ("ete", """
245/40R17 95Y XL
215/50R19 97V XL
"""),
        "Ventus evo": ("ete", """
285/35R18 (101Y) XL
285/35R19 (103Y) XL
305/35R19 (106Y) XL
285/35R20 (104Y) XL
295/35R20 (105Y) XL
285/30R19 (98Y) XL
295/30R20 (101Y) XL
305/30R20 (103Y) XL
315/30R20 (104Y) XL
285/30R21 (100Y) XL
295/30R21 (102Y) XL
335/25R20 (103Y) XL
265/40R19 102Y XL
275/45R18 107Y XL
275/55R20 117W XL
255/50R21 109Y XL
"""),
        "Optimo K715": ("ete", """
135/80R13 70T
145/80R13 75T
185/80R14 91T
145/70R13 71T
"""),
        "Kinergy Eco 2": ("ete", """
155/80R13 79T
165/80R13 83T
165/70R13 79T
175/70R13 82T
175/70R13 82H
155/70R14 77T
195/70R15 97T XL
155/65R13 73T
"""),
        "Ventus Prime 3": ("ete", """
205/55R15 88V
205/55R15 92V XL
"""),
    },
    "UNIROYAL": {
        "AllSeasonExpert 3": ("4saisons", """
235/60R17 106V XL
225/60R18 100H
255/60R18 112V XL
195/55R18 93H XL
245/50R18 100V
225/50R19 100V XL
245/50R19 105W XL
235/45R21 101V XL
"""),
        "AllSeasonExpert 2": ("4saisons", """
225/60R17 99H
235/60R18 107V XL
175/55R15 77T
185/50R16 81H
215/45R16 90V XL
205/65R15 94H
225/65R17 106V XL
235/65R17 108V XL
155/60R15 74T
215/60R16 99V XL
"""),
        "RainExpert 3": ("ete", """
145/80R13 75T
165/80R13 87T XL
145/70R13 71T
175/70R13 82T
165/65R13 77T
175/65R13 80T
225/60R15 96V
225/60R15 96Y
"""),
        "RainExpert 5": ("ete", """
195/70R14 91T
205/70R15 96H
"""),
        "RainExpert": ("ete", """
195/70R14 91H
"""),
        "RainSport 3": ("ete", """
185/55R14 80H
"""),
    },
    "YOKOHAMA": {
        "Geolandar CV 4S G061": ("4saisons", """
245/65R17 111H XL
265/65R18 114T
275/60R20 116H XL
275/55R19 111V
"""),
        "BluEarth-4S AW21": ("4saisons", """
295/35R21 107W XL
255/60R18 112V XL
225/55R19 99V
215/50R17 95W XL
235/50R18 101V XL
"""),
        "Advan Neova AD09": ("ete", """
295/30R20 101W XL
"""),
        "s.drive": ("ete", """
225/35R17 86Y XL
"""),
        "BluEarth-GT AE51": ("ete", """
205/40R18 86W XL
"""),
        "Advan Sport V105": ("ete", """
275/45R18 (107Y) XL
265/40R18 (101Y) XL
295/40R21 111Y XL
295/45R20 114W XL
"""),
        "BluEarth-A AE50": ("ete", """
185/45R17 78H
"""),
        "Advan Sport V107": ("ete", """
265/45R19 (105Y) XL
285/40R18 (105Y) XL
285/40R19 (107Y) XL
295/40R19 (108Y) XL
295/40R20 (110Y) XL
325/35R20 (110Y) XL
265/35R21 (101Y) XL
255/30R20 (92Y) XL
275/30R21 (98Y) XL
285/30R21 (100Y) XL
295/30R21 (102Y) XL
285/40R23 111Y XL
285/45R20 112Y XL
255/45R21 106Y XL
265/45R21 108Y XL
265/50R20 111W XL
"""),
        "A539": ("ete", """
175/50R13 72V
165/60R12 71H
"""),
        "Advan Fleva V701": ("ete", """
195/40R17 81W XL
205/55R15 88V
"""),
    },
    "BFGOODRICH": {
        "Radial T/A": ("4saisons", """
205/70R14 93S
215/70R14 96S
225/70R14 98S
215/60R15 93S
215/65R15 95S
225/60R15 95S
225/70R15 100S
255/70R15 108S
"""),
        "Advantage Control": ("4saisons", """
215/70R15 98H
205/50R16 87V
205/65R16 95H
225/60R16 98H
225/65R16 100H
235/60R16 100H
235/65R16 103H
235/50R17 96H
235/60R17 102H
225/50R18 95H
235/65R18 106H
245/50R18 104V XL
245/55R18 103V
255/60R18 112V XL
235/40R19 96V XL
245/45R19 98V
245/55R19 103H
255/50R19 107V XL
255/60R19 109H
235/55R20 102V
245/45R20 99V
255/50R20 109H XL
275/45R20 110V XL
275/45R21 110W XL
"""),
        "Trail-Terrain T/A": ("4saisons", """
235/75R15 109T XL
245/70R16 111T XL
245/75R16 111T
265/75R16 116T
215/60R17 96H
225/65R17 102T
235/65R17 108T XL
245/70R17 114T XL
255/65R17 110T
255/70R17 112T
255/75R17 115T
265/65R17 112T
265/70R17 115T
235/60R18 107H XL
245/60R18 105H
255/55R18 109H XL
255/65R18 111T
255/70R18 116H XL
265/60R18 110T
265/65R18 114T
265/70R18 116T
275/65R18 116T
285/60R18 116H
255/55R19 111H XL
245/50R20 102H
245/60R20 107H
255/55R20 110H XL
265/50R20 107H
265/60R20 115H XL
275/55R20 113T
275/60R20 115T
265/50R22 112H XL
275/45R22 112H XL
275/50R22 115H XL
285/45R22 114H XL
"""),
    },
    "GENERAL_TIRE": {
        "AltiMAX RT45": ("4saisons", """
175/70R14 84T
185/60R14 82H
185/65R14 86H
185/70R14 88T
195/60R14 86H
195/70R14 91T
205/70R14 98T XL
215/70R14 96T
225/70R14 99T
175/65R15 84H
185/55R15 82V
195/55R15 85V
195/60R15 88T
205/60R15 91H
205/65R15 99T XL
205/70R15 96T
215/60R15 94T
215/65R15 96T
215/70R15 98T
225/60R15 96H
225/70R15 100T
185/55R16 87H XL
185/60R16 86H
195/50R16 84V
195/55R16 87V
205/50R16 87H
205/55R16 91T
205/65R16 95H
205/70R16 97T
215/55R16 97H XL
215/60R16 95T
215/65R16 98H
225/55R16 95H
225/60R16 98T
225/65R16 100H
235/60R16 100T
235/65R16 103T
205/45R17 88V XL
205/50R17 93H XL
205/55R17 95V XL
215/45R17 91V XL
215/50R17 95H XL
215/55R17 94H
215/60R17 96T
215/65R17 99T
225/45R17 94V XL
225/50R17 98T XL
225/55R17 97V
225/60R17 99T
225/65R17 102H
235/45R17 97H XL
235/50R17 96H
235/55R17 99T
235/60R17 102T
245/45R17 99H XL
215/55R18 95H
225/40R18 92V XL
225/45R18 95V XL
225/50R18 95H
225/55R18 98H
225/60R18 100H
235/45R18 98V XL
235/50R18 97V
235/55R18 100H
245/40R18 97V XL
245/45R18 100V XL
245/50R18 100V
245/55R18 103T
225/55R19 99H
235/40R19 96V XL
235/45R19 95H
235/50R19 99H
245/40R19 98V XL
245/45R19 102V XL
255/45R19 104V XL
245/40R20 99V XL
245/45R20 99V
"""),
        "Grabber HTS60": ("4saisons", """
255/70R15 108S
265/75R15 112S
215/70R16 100T
225/70R16 103T
225/75R16 104S
235/70R16 106T
235/75R16 108S
245/70R16 107T
245/75R16 111S
255/65R16 109S
255/70R16 111S
265/70R16 112T
265/75R16 116T
235/65R17 108T XL
235/70R17 111T XL
245/65R17 107T
245/70R17 110T
255/65R17 110T
265/65R17 112H
265/70R17 115S
275/60R17 110T
235/60R18 103H
235/65R18 106T
245/60R18 105H
255/55R18 109H XL
255/65R18 111S
255/70R18 113T
265/65R18 114T
265/70R18 116T
275/65R18 116T
235/55R19 101H
245/55R19 103T
255/50R19 107H XL
255/60R19 109S
235/55R20 102H
245/50R20 102H
245/60R20 107H
255/50R20 109H XL
255/55R20 107H
265/50R20 107T
275/50R20 113H XL
275/55R20 117T XL
275/60R20 115S
275/50R22 115H XL
285/45R22 114H XL
"""),
    },
    "COOPER": {
        "Discoverer True North": ("hiver", """
195/60R15 88T
195/65R15 91T
205/60R16 92H
215/55R16 97H XL
225/60R16 98T
225/65R16 100T
245/55R18 103H
"""),
        "ProControl": ("4saisons", """
205/55R16 91V
205/65R16 95H
215/60R16 95V
205/50R17 93V XL
205/55R17 95V XL
215/45R17 91W XL
215/55R17 94V
225/45R17 94W XL
225/50R17 98V XL
225/55R17 97V
235/50R17 96V
235/55R17 99W
225/40R18 92V XL
225/45R18 95W XL
225/50R18 95V
225/55R18 98H
235/40R18 95W XL
235/45R18 94V
235/50R18 97W
235/55R18 104V XL
245/40R18 97W XL
245/45R18 100V XL
245/50R18 100V
255/65R18 111H
225/45R19 96W XL
225/55R19 99V
235/40R19 96V XL
235/45R19 95H
235/50R19 99V
235/55R19 105V XL
245/40R19 98W XL
245/45R19 102W XL
245/55R19 107H XL
255/45R19 104V XL
255/50R19 107V XL
255/55R19 111V XL
235/55R20 102V
245/45R20 103V XL
245/60R20 107H
255/45R20 105V XL
255/50R20 109V XL
265/45R20 108H XL
275/45R20 110V XL
275/50R22 111H
"""),
        "Discoverer Road+Trail AT": ("4saisons", """
225/70R15 100T
235/75R15 109T XL
225/75R16 104T
235/70R16 106T
245/70R16 107T
245/75R16 111T
255/70R16 115T XL
265/75R16 116T
225/60R17 103H XL
225/65R17 102H
235/65R17 108H XL
235/75R17 109T
245/65R17 111T XL
245/70R17 114T XL
245/75R17 112T
255/65R17 110T
255/70R17 112T
255/75R17 115T
265/65R17 112T
265/70R17 115T
225/60R18 104H XL
235/60R18 107H XL
235/65R18 106V
245/60R18 105H
255/70R18 116T XL
265/60R18 114H XL
265/65R18 116H XL
265/70R18 116H
275/65R18 116H
245/50R20 102V
255/55R20 110V XL
265/50R20 111V XL
275/55R20 117H XL
275/60R20 115H
285/45R22 114H XL
"""),
    },
    "BRIDGESTONE": {
        "Potenza Sport": ("ete", """
275/45R18 107Y XL
"""),
        "Blizzak WS90": ("hiver", """
225/65R16 100T
235/65R16 103T
245/50R17 98H
"""),
        "Blizzak DM-V2": ("hiver", """
235/75R15 109R XL
225/75R16 104R
235/70R16 106S
245/75R16 111R
255/70R16 111S
265/70R16 112R
265/75R16 114R
235/70R17 108S XL
245/70R17 110S
255/70R17 112S
255/65R18 109S
265/70R18 116R
275/65R18 114R
235/65R19 109T XL
255/60R19 108S
245/60R20 107S
275/55R20 117T XL
275/50R22 111T
"""),
    },
    "PIRELLI": {
        "Scorpion ATR": ("4saisons", """
215/80R16 107T XL
"""),
        "Scorpion Verde All Season": ("4saisons", """
245/50R20 107V
"""),
        "Scorpion All Season SF2": ("4saisons", """
235/60R17 106V XL
"""),
    },
}


def pneus_dimensions_variantes():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
