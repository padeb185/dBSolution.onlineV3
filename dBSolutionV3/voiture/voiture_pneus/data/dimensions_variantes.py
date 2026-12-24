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
Tailles sans aucun pneu, lot 2 (23/12/2026) : Hankook Kinergy ST (H735) 205/75 R 14 95 T et 195/75 R 14 92 T, tableau du fabricant (hankooktire.com/us/en/tire/kinergy/st-h735.html : toutes saisons, M+S).
Tailles sans aucun pneu, lot 3 (23/12/2026) : Nitto NT555RII 245/50 R 16 97 W, fiche du fabricant (nittotire.com/competition-tires/nt555rii-dot-compliant-competition-drag-radial-tire : pneu de compétition homologué route, classé semi-slick).
Tailles sans aucun pneu, lot 4 (23/12/2026) : Nitto NT555 G2 285/40 R 17 104 W XL (fiche nittotire.com/car-tires/nt555-g2-ultra-high-performance-tire : pneu été) ; Hankook Optimo K715 135/70 R 13 68 T (tableau EPREL recopié par tyrereviews.com, été).
Tailles sans aucun pneu, lot 5 (23/12/2026) : Continental WinterContact TS 860 155/65 R 15 77 T (tableau EPREL recopié par tyrereviews.com, hiver).
Tailles sans aucun pneu, lot 6 (23/12/2026) : Toyo Proxes TR1 205/45 R 15 81 V (été) ; Yokohama Geolandar A/T G015 225/70 R 17 108 T et 285/65 R 17 116 H (4 saisons) ; tableaux EPREL recopiés par tyrereviews.com.
Tailles sans aucun pneu, lot 7 (23/12/2026) : Toyo Proxes CF2 SUV 225/65 R 18 103 H (été) ; Yokohama Geolandar A/T G015 215/80 R 15 102 S et Geolandar G039 235/80 R 16 109 S (4 saisons) ; tableaux EPREL recopiés par tyrereviews.com. Écartées car à double indice : 285/60 R 20, 235/85 R 16, 215/85 R 16, 235/80 R 17.
Tailles sans aucun pneu, double indice (23/12/2026, format ajouté à michelin.analyser : « 120/116R » = indice 120 en monte simple, couple gardé en marquage) : Yokohama Geolandar A/T G015 235/85 R 16 120/116 R, 215/85 R 16 115/112 R, 235/80 R 17 120/117 R ; Atturo Trail Blade ATS 285/60 R 20 125/122 Q (4 saisons) ; tableaux EPREL recopiés par tyrereviews.com.
Tailles sans aucun pneu, revendeurs lot 1 (23/12/2026, fiches de revendeurs américains, à vérifier) : Milestar MS775 175/80 R 13 86 S (tires-easy.com, « all-season passenger tire ») ; Maxxis MA-1 185/80 R 13 90 S (simpletire.com : motif toutes saisons ; prioritytire.com le dit « summer » : saison à vérifier).
Tailles sans aucun pneu, revendeurs lot 2 (23/12/2026, fiches de revendeurs américains, à vérifier) : Falken Ziex ZE912 215/50 R 16 90 V (prioritytire.com, « All Season ») ; Kumho Solus TA31 235/55 R 16 98 V (prioritytire.com, « All Season »). Sans fiche exploitable : 235/50 R 16, 245/60 R 17.
Tailles sans aucun pneu, revendeurs lot 3 (23/12/2026, fiche de revendeur américain, à vérifier) : Toyo Open Country A/T II LT285/75 R 18 129/126 S (tires-easy.com, « all season, all terrain », E/10 plis). Sans fiche exploitable : 265/35 R 17, 275/55 R 15, 265/55 R 18.
Tailles sans aucun pneu, revendeurs lot 4 (23/12/2026, fiches de revendeurs américains, à vérifier) : Achilles ATR Sport 175/80 R 15 90 S (prioritytire.com, « Summer », fiche d'un stock DOT 2017) ; Achilles ATR-K Economist 175/55 R 17 88 V XL (prioritytire.com, « All Season »). Sans fiche exploitable : 170/65 R 14, 365/25 R 21.
Apollo (23/12/2026, sur demande) : tableaux de dimensions du site du fabricant, apollotyres.com/en-gb/car-suv-tyres/products/862-ALNAC-4G-ALL-SEASON (4 saisons) et …/2316-ASPIRE-5/ (été) ; une ligne par dimension de monte d'origine. Alnac 4G non repris : saison donnée de façon contradictoire par le site.
Revue des manufacturiers sans pneu, lot 1 (23/12/2026) : Atturo AZ810 et AZ850, tableaux de tiresize.com (tires/Atturo/AZ810.htm, AZ850.htm : « All Season - Ultra High Performance »), 4 saisons, lignes LT écartées. Source secondaire : À vérifier.
Revue des manufacturiers, lot 3 (23/12/2026) : CEAT SecuraDrive et SportDrive SUV, tableaux du site du fabricant (ceat.com/tyres/car/product/securadrive, ceat.com/car-tyres/sportdrive-suv-tyres.html) ; pneus d'été selon Tyrepress (07/2022, « Ceat offering broad summer, all-season & winter line-up »). SportDrive non repris (saison non précisée).
Revue des manufacturiers, lot 5 (23/12/2026) : Hercules Roadtour Connect PCV, tableau du site du fabricant (herculestire.com/rtcdealer), « all-season ».
Revue des manufacturiers, lot 6 (23/12/2026) : Nitto Motivo 365 (nittotire.com), Sumitomo HTR A/S P03 (tiresize.com), Delinte DH2 (catalogue Delinte 2024, Sentury Tire USA) ; tous « all-season ».
Revue des manufacturiers, lot 7 (23/12/2026) : Mickey Thompson Street Comp, tableau de tiresize.com (« Summer - Ultra High Performance »), recoupé avec mickeythompsontires.com.
Revue des manufacturiers, lot 9 (23/12/2026) : Semperit Speed-Life 3, fiche produit PDF du fabricant (semperit.com), « summer ».
Revue des manufacturiers, lot 12 (23/12/2026) : Sava Intensa HP 2, dimensions et indices de la base européenne EPREL (fiches officielles et tableau qui les recopie, admis par l'utilisateur) ; type « ete » repris de la gamme déjà au référentiel.
Revue des manufacturiers, lot 13 (23/12/2026) : Viking ProTech NewGen et Kormoran Road Performance, tableaux « tailles et étiquette UE » de tyrereviews.com (copie de la base EPREL, lus au navigateur avec l'accord de l'utilisateur ; 12 premières lignes par diamètre) ; saison « summer » donnée par le même site.
Revue des manufacturiers, lot 14 (23/12/2026) : Debica Presto HP 2 et Lassa DriveWays Sport+, tableaux « tailles et étiquette UE » de tyrereviews.com (copie EPREL, lus au navigateur), saison « summer » du même site.
Revue des manufacturiers, lot 15 (23/12/2026) : Fulda EcoControl HP 2 et Gislaved Ultra*Speed 2, tableaux « tailles et étiquette UE » de tyrereviews.com (copie EPREL, lus au navigateur), saison « summer » du même site.
Revue des manufacturiers, lot 16 (23/12/2026) : Barum Bravuris 6 et Matador Hectorra 5, tableaux « tailles et étiquette UE » de tyrereviews.com (copie EPREL, lus au navigateur), saison « summer » du même site.
Revue des manufacturiers, lot 17 (23/12/2026) : Riken Ultra High Performance (« Riken UHP » sur tyrereviews.com), tableau « tailles et étiquette UE » (copie EPREL, lu au navigateur), « High Performance Summer » ; Taurus : pas de données EPREL sur ce site.
Revue des manufacturiers, lot 18 (23/12/2026) : Tigar High Performance et Petlas Imperium PT515, tableaux « tailles et étiquette UE » de tyrereviews.com (copie EPREL, lus au navigateur), gammes été du même site ; le tableau Petlas n'affiche pas de mention XL.
Revue des manufacturiers, lot 19 (23/12/2026) : Giti GitiSport S2+ et Nordman South (nom « Nordman South » comme déjà au référentiel), tableaux « tailles et étiquette UE » de tyrereviews.com (copie EPREL, lus au navigateur, tableaux complets), gammes été du même site.
Revue des manufacturiers, lot 20 (23/12/2026) : Maxxis Victra Sport 6 VS6 et Marshal MU12, tableaux « tailles et étiquette UE » de tyrereviews.com (copie EPREL, lus au navigateur), gammes été du même site ; le tableau Maxxis n'affiche presque aucune mention XL.
Revue des manufacturiers, lot 21 (23/12/2026) : Sailun Atrezzo ZSR2 et Roadstone Eurovis Sport 04, tableaux « tailles et étiquette UE » de tyrereviews.com (copie EPREL, lus au navigateur), gammes été du même site.
Revue des manufacturiers, lot 22 (23/12/2026) : Imperial Ecodriver 5 et Laufenn S Fit EQ+ LK01 (nom du site, sans le « + » final de la gamme LK01+ déjà au référentiel), tableaux « tailles et étiquette UE » de tyrereviews.com (copie EPREL, lus au navigateur), gammes été du même site.
Revue des manufacturiers, lot 23 : Minerva F205, Avon ZX7, Davanti DX640 (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 24 : Radar Dimax R8+, Federal Evoluzion ST-1, GT Radial SportActive 2 evo (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 25 : Kenda Emera A1 KR41 (mention XL absente du tableau), Accelera Iota (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 26 : Austone Athena SP-303, Double Coin DC-100 (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 27 : Firemax FM601, Formula Energy (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 28 : Goodride SA57 (tableau EPREL recopié par tyrereviews.com, lu le 23/12/2026).
Revue des manufacturiers, lot 29 : Haida HD921, Hifly Vigorous HP801, Infinity Ecomax (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 30 : Kapsen Papide K3000, Landsail RapidDragon (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 31 : Leao Nova Force Acro, Mabor Sport-Jet 3 (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 32 : MOMO Outrun M20 Pro, Nordexx NS9000 (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 33 : Ovation VI-388, Platin RP 420 Summer (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 34 : Powertrac CityRacing (mention XL incohérente dans le tableau, saisie telle qu'affichée), Premiorri Solazo S+ (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 35 : Rapid P609, RoadX RXMOTION H12 (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 36 : Rotalla RU01 S Pace, Rockblade ROCK 525 (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 37 : Sunny SN3970, Tracmax X Privilo TX3 (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 38 : Triangle EffeXSport TH202, Tristar Sportpower 2 F205 (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 39 : Westlake Z 107, Wanli S-1063, Windforce Catchfors UHP PRO (tableaux EPREL recopiés par tyrereviews.com, lus le 23/12/2026).
Revue des manufacturiers, lot 40 (dernier) : Zeetex HP2000 vfm (tableau EPREL recopié par tyrereviews.com, lu le 23/12/2026).
Milestar (23/12/2026, sur demande ; fabricant ajouté à FabricantPneus) : MS932 Sport, tableau de tiresize.com (« All Season - High Performance »).
Vredestein (23/12/2026, sur demande) : Ultrac Vorti+, dimensions de la fiche produit du fabricant (vredestein.com/content/dam/orbit/syncforce/products/1870/en-US/ULTRAC VORTI+.pdf), indices imprimés entre parenthèses ; pneu d'été selon le communiqué Vredestein « Breadvan Hommage ». Les tableaux des autres gammes ne sont pas lisibles sur le site (non repris).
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
        "WinterContact TS 860": ("hiver", """
155/65R15 77T
"""),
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
        "Kinergy ST (H735)": ("4saisons", """
205/75R14 95T
195/75R14 92T
"""),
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
135/70R13 68T SL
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
        "Geolandar G039": ("4saisons", """
235/80R16 109S
"""),
        "Geolandar A/T G015": ("4saisons", """
235/85R16 120/116R
215/85R16 115/112R
235/80R17 120/117R
215/80R15 102S SL
225/70R17 108T
285/65R17 116H
"""),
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
    "APOLLO": {
        "Aspire 5": ("ete", """
225/50R17 98Y XL
225/55R17 101Y XL
225/55R18 98V
245/35R18 92Y XL
245/40R18 97Y XL
245/45R17 99Y XL
245/45R18 100Y XL
255/35R19 96Y XL
255/40R20 101Y XL
255/45R18 103Y XL
275/40R20 106Y XL
"""),
        "Alnac 4G All Season": ("4saisons", """
155/65R14 75T
155/70R13 75T
155/80R13 79T
165/65R14 79T
165/65R15 81T
165/70R14 81T
175/65R14 82T
175/65R15 84H
175/70R14 84T
185/55R15 82H
185/60R14 82T
185/60R15 88H XL
185/65R14 86T
185/65R15 88H
195/45R16 84V XL
195/50R15 82H
195/55R15 85H
195/55R16 87H
195/60R15 88H
195/60R16 89H
195/65R15 91H
205/45R17 88V XL
205/50R17 93V XL
205/55R16 91H
205/55R17 95V XL
205/60R15 91V
205/60R16 92H
205/65R15 99V XL
215/45R17 91V XL
215/50R17 95W XL
215/55R17 98V XL
215/60R16 99H XL
225/40R18 92Y XL
225/45R18 95Y XL
225/45R17 94V XL
225/50R18 99W XL
235/45R18 98Y XL
235/55R17 103Y XL
235/65R17 108V XL
"""),
    },
    "ATTURO": {
        "Trail Blade ATS": ("4saisons", """
285/60R20 125/122Q
"""),
        "AZ850": ("4saisons", """
235/60R18 107Y XL
245/50R18 104Y XL
255/55R18 109Y XL
235/55R19 105Y XL
245/35R19 93Y XL
245/55R19 103V
255/40R19 100Y XL
265/50R19 110Y XL
275/40R19 105Y XL
285/30R19 98Y XL
285/35R19 103Y XL
285/45R19 111Y XL
305/30R19 102Y XL
235/40R20 96Y XL
235/45R20 100Y XL
245/40R20 99Y XL
255/35R20 97Y XL
255/50R20 109Y XL
265/35R20 99Y XL
265/45R20 108Y XL
275/30R20 97Y XL
275/35R20 102Y XL
285/30R20 99Y XL
285/35R20 104Y XL
285/40R20 108Y XL
295/40R20 110Y XL
305/30R20 103Y XL
315/30R20 104Y XL
315/35R20 110Y XL
315/30R22 107Y XL
"""),
        "AZ810": ("4saisons", """
205/55R16 94W XL
215/60R16 99V XL
215/60R17 100V XL
225/45R17 94Y XL
225/50R17 98W XL
235/45R17 97Y XL
225/40R18 92Y XL
225/45R18 95Y XL
235/40R18 95Y XL
235/45R18 98Y XL
235/50R18 101W XL
255/45R18 103Y XL
225/40R19 93Y XL
225/45R19 96Y XL
235/35R19 91Y XL
235/40R19 96Y XL
235/45R19 99W XL
245/40R19 98Y XL
255/50R19 107W XL
255/55R19 111W XL
235/35R20 92Y XL
235/50R20 104W XL
235/55R20 105V XL
245/35R20 95Y XL
245/45R20 103W XL
255/40R20 101Y XL
255/45R20 105W XL
275/40R20 106W XL
275/45R20 110Y XL
275/50R20 113Y XL
295/45R20 114Y XL
305/35R20 107Y XL
305/40R20 112Y XL
235/45R21 101Y XL
245/35R21 96Y XL
255/35R21 98Y XL
255/40R21 102Y XL
265/40R21 105Y XL
265/45R21 108Y XL
275/35R21 103Y XL
275/45R21 110Y XL
285/40R21 109Y XL
295/35R21 107Y XL
295/40R21 111Y XL
265/35R22 102Y XL
265/40R22 106W XL
275/40R22 107Y XL
275/45R22 112W XL
285/35R22 106Y XL
285/40R22 110Y XL
"""),
    },
    "VREDESTEIN": {
        "Ultrac Vorti+": ("ete", """
335/25R22 (105Y) XL
265/35R22 (102Y) XL
275/40R22 (108Y) XL
295/35R21 (107Y) XL
275/35R21 (103Y) XL
265/35R21 (101Y) XL
245/35R21 (96Y) XL
295/40R21 (111Y) XL
265/40R21 (105Y) XL
275/45R21 (110Y) XL
295/30R20 (101Y) XL
285/30R20 (99Y) XL
275/30R20 (97Y) XL
265/30R20 (94Y) XL
255/30R20 (92Y) XL
315/35R20 (110Y) XL
295/35R20 (105Y) XL
275/35R20 (102Y) XL
275/40R20 (106Y) XL
265/40R20 (104Y) XL
275/45R20 (110Y) XL
245/45R20 (103Y) XL
255/50R20 (109Y) XL
285/30R19 (98Y) XL
275/30R19 (96Y) XL
255/30R19 (91Y) XL
275/35R19 (100Y) XL
265/35R19 (98Y) XL
265/35R18 (97Y) XL
255/35R18 (94Y) XL
255/40R18 (99Y) XL
265/30R21 (96Y) XL
305/30R20 (103Y) XL
265/35R20 (99Y) XL
"""),
    },
    "CEAT": {
        "SportDrive SUV": ("ete", """
235/50R18 101V XL
235/55R18 104W XL
235/60R18 107W XL
235/55R19 105W XL
255/50R19 107W XL
255/55R19 111W XL
"""),
        "SecuraDrive": ("ete", """
175/60R15 81H
185/55R16 83V
185/70R15 89H
195/55R16 87V
195/60R15 88V
195/65R15 91H
205/55R16 91H
205/55R17 91H
165/80R14 85T
165/70R14 81T
215/55R18 95H
"""),
    },
    "HERCULES": {
        "Roadtour Connect PCV": ("4saisons", """
185/65R15 88H
195/65R15 91H
195/60R15 88H
205/70R16 97H
205/65R16 95H
205/60R16 92V
205/55R16 91V
215/65R16 98H
215/60R16 95V
215/55R16 97H XL
225/60R16 98H
205/50R17 93V XL
215/65R17 99T
215/55R17 94V
215/50R17 95V XL
215/45R17 91V XL
225/65R17 102H
225/60R17 99H
225/55R17 97V
225/50R17 98V XL
225/45R17 91V
235/65R17 104H
235/60R17 102H
235/55R17 99H
215/55R18 95H
225/60R18 100H
225/55R18 98H
225/50R18 95V
225/45R18 95V XL
235/60R18 107V XL
235/55R18 104V XL
235/50R18 97V
235/45R18 94V
225/55R19 99H
235/55R19 105V XL
235/40R19 96V XL
235/55R20 102H
245/50R20 102V
"""),
    },
    "NITTO": {
        "NT555 G2": ("ete", """
285/40R17 104W XL
"""),
        "NT555RII": ("semi_slick", """
245/50R16 97W
"""),
        "Motivo 365": ("4saisons", """
205/50R17 93W XL
215/45R17 91W XL
215/50R17 95W XL
215/55R17 98W XL
215/60R17 100V XL
225/45R17 94W XL
225/50R17 98W XL
225/55R17 101W XL
225/60R17 103V XL
225/65R17 106V XL
235/45R17 97W XL
235/55R17 103V XL
235/60R17 106V XL
235/65R17 108V XL
245/40R17 95W XL
245/45R17 99W XL
245/50R17 103W XL
245/65R17 111V XL
255/40R17 98W XL
255/60R17 110V XL
275/40R17 102W XL
225/40R18 92W XL
225/45R18 95W XL
225/50R18 99W XL
225/55R18 102V XL
225/60R18 104V XL
235/40R18 95W XL
235/45R18 98W XL
235/50R18 101W XL
235/55R18 104V XL
235/60R18 107V XL
235/65R18 110V XL
245/40R18 97W XL
245/45R18 100W XL
245/55R18 107W XL
245/60R18 109V XL
255/35R18 94W XL
255/40R18 99W XL
255/45R18 103W XL
255/65R18 115V XL
265/60R18 114V XL
265/65R18 116V XL
225/40R19 93W XL
225/45R19 96W XL
225/55R19 103V XL
235/35R19 91W XL
235/40R19 96W XL
235/45R19 99W XL
235/55R19 105V XL
245/35R19 93W XL
245/40R19 98W XL
245/55R19 107V XL
255/35R19 96W XL
255/45R19 104W XL
255/60R19 113V XL
265/35R19 98W XL
265/50R19 110V XL
275/35R19 100W XL
275/55R19 115V XL
235/50R20 104W XL
235/55R20 105V XL
245/35R20 95W XL
245/40R20 99W XL
245/45R20 103W XL
245/50R20 105V XL
255/35R20 97W XL
255/45R20 105W XL
255/50R20 109V XL
265/35R20 99W XL
265/50R20 111V XL
275/30R20 97W XL
275/35R20 102W XL
275/40R20 106W XL
275/45R20 110V XL
275/55R20 117V XL
295/30R20 101W XL
315/35R20 110W XL
265/45R21 108W XL
275/40R21 107V XL
315/40R21 115W XL
"""),
    },
    "SUMITOMO": {
        "HTR A/S P03": ("4saisons", """
175/65R15 84H
185/65R15 88H
195/65R15 91H
205/65R15 99V XL
185/55R16 83H
195/50R16 84V
195/55R16 87V
205/50R16 87V
205/55R16 94H XL
205/60R16 92V
205/65R16 95V
215/55R16 97V XL
215/60R16 99V XL
215/65R16 98H
225/60R16 98V
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95V XL
215/45R17 91W XL
215/50R17 91W
215/55R17 94W
225/45R17 94W XL
225/50R17 94W
225/55R17 101W XL
225/65R17 102H
235/45R17 94W
235/50R17 96W
235/55R17 99W
235/60R17 102V
235/65R17 108V XL
245/40R17 95W XL
245/45R17 99W XL
245/50R17 99W
275/40R17 98W
215/45R18 93W XL
215/55R18 95H
225/40R18 92W XL
225/45R18 95W XL
225/50R18 95W
225/55R18 98V
225/60R18 100V
235/40R18 95W XL
235/45R18 94W
235/50R18 101W XL
235/55R18 104W XL
235/60R18 107V XL
235/65R18 106H
245/40R18 97W XL
245/45R18 100W XL
245/50R18 100W
245/55R18 103W
245/60R18 105H
255/35R18 94W XL
255/40R18 99W XL
225/40R19 93W XL
225/45R19 92W
225/55R19 99V
235/40R19 96V XL
235/45R19 99W XL
235/55R19 105W XL
245/40R19 94W
245/45R19 98W
245/55R19 103H
255/35R19 96W XL
255/40R19 100W XL
255/45R19 100V
255/50R19 107W XL
275/40R19 101W
235/55R20 102H
245/35R20 95W XL
245/40R20 95V
245/45R20 103W XL
245/50R20 102V
255/35R20 97W XL
255/45R20 105W XL
275/35R20 102W XL
275/40R20 106W XL
"""),
    },
    "DELINTE": {
        "DH2": ("4saisons", """
165/65R13 77T
165/70R13 79T
175/70R13 82T
165/60R14 75T
185/60R14 82H
175/60R14 79T
195/60R14 86H
165/65R14 79T
175/65R14 82T
185/65R14 86T
165/70R14 81T
175/70R14 88T XL
185/70R14 88T
195/70R14 91T
195/50R15 82V
195/55R15 85V
195/60R15 88V
185/60R15 84H
205/60R15 91V
175/65R15 84T
185/65R15 88T
195/65R15 91V
205/65R15 94H
215/70R15 98H
205/60R16 92V
215/60R16 95V
225/60R16 98H
205/50R16 87W
195/55R16 87W
205/55R16 91W
205/65R16 99H
215/55R16 97W XL
215/65R16 102H XL
225/55R16 99W XL
225/65R16 100H
215/70R16 100H
205/70R16 98H
205/40R17 84W XL
245/40R17 95W XL
215/60R17 100V XL
215/45R17 91W XL
225/45R17 94W
235/45R17 97W XL
245/45R17 99W XL
205/50R17 93W
215/50R17 95W XL
225/50R17 98W XL
215/55R17 94W
225/55R17 101W XL
235/60R17 105H XL
255/35R18 94W XL
215/40R18 89W XL
225/40R18 92W XL
235/40R18 95W XL
245/40R18 97W XL
225/60R18 100H XL
225/45R18 95W XL
235/45R18 98W XL
245/45R18 100W XL
225/50R18 99W XL
235/50R18 101W XL
225/55R18 102W XL
235/55R18 104W XL
235/40R19 98Y
245/45R19 102Y
255/40R19 101Y
265/35R19 99Y
275/40R19 103Y
285/35R19 101Y
295/30R20 105Y
245/35R21 100Y XL
275/30R21 102Y
"""),
    },
    "MICKEY_THOMPSON": {
        "Street Comp": ("ete", """
245/45R17 95Y
275/40R17 98W
315/35R17 102W
245/40R18 97Y XL
255/45R18 103W XL
275/35R18 99Y XL
275/40R18 99Y
295/35R18 99Y
255/40R19 100Y XL
285/35R19 99Y
245/45R20 103Y XL
255/35R20 97W XL
275/35R20 102W XL
275/40R20 106Y XL
305/35R20 107Y XL
"""),
    },
    "MILESTAR": {
        "MS775": ("4saisons", """
175/80R13 86S
"""),
        "MS932 Sport": ("4saisons", """
175/65R14 82T
185/65R14 86H
185/65R15 88H
195/60R15 88H
195/65R15 91H
205/60R15 91H
205/65R15 94V
205/55R16 91V
205/60R16 92V
205/65R16 95H
215/55R16 97V XL
215/60R16 95V
215/65R16 102H XL
225/60R16 98H
225/65R16 100H
235/60R16 100H
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93V XL
215/45R17 91W XL
215/50R17 95W XL
215/55R17 98V XL
215/60R17 100H XL
215/65R17 99V
225/45R17 94W XL
225/50R17 98V XL
225/55R17 101V XL
225/60R17 99V
225/65R17 102V
235/45R17 97W XL
235/50R17 96V
235/55R17 99W
235/60R17 102V
235/65R17 108V XL
245/45R17 99V XL
215/55R18 99V XL
225/40R18 92W XL
225/45R18 95W XL
225/50R18 95W
225/55R18 98V
225/60R18 104V XL
235/40R18 95W XL
235/45R18 94W
235/50R18 101W XL
235/55R18 104V XL
235/60R18 107V XL
235/65R18 106V
245/40R18 97W XL
245/45R18 100W XL
245/50R18 104W XL
245/55R18 103V
245/60R18 105H
255/55R18 109V XL
255/60R18 112V XL
255/65R18 111H
265/60R18 110V
225/55R19 103V XL
235/40R19 96W XL
235/45R19 99W XL
235/50R19 103V XL
235/55R19 105V XL
245/40R19 98W XL
245/45R19 102W XL
245/55R19 103V
255/40R19 100W XL
255/45R19 100V
255/50R19 107V XL
255/55R19 107V
255/60R19 113H XL
235/55R20 105V XL
245/40R20 99W XL
245/45R20 103W XL
245/50R20 105V XL
255/35R20 97W XL
255/45R20 105W XL
255/50R20 109V XL
255/55R20 110V XL
265/50R20 111V XL
"""),
    },
    "SEMPERIT": {
        "Speed-Life 3": ("ete", """
195/65R15 95T XL
195/60R15 88V
195/55R15 85V
195/50R15 82V
185/65R15 88T
185/60R15 88H XL
175/65R15 84T
215/65R16 102V XL
215/60R16 99V XL
215/55R16 97Y XL
205/60R16 96W XL
235/65R17 108V XL
235/55R17 103Y XL
235/45R17 97Y XL
225/65R17 106V XL
225/55R17 101Y XL
225/50R17 98Y XL
225/45R17 94Y XL
215/60R17 96V
215/50R17 95Y XL
215/45R17 91Y XL
215/40R17 87Y XL
205/55R17 95V XL
205/50R17 93Y XL
205/45R17 88Y XL
205/40R17 84W XL
255/40R18 99Y XL
245/45R18 100Y XL
245/40R18 97Y XL
245/35R18 92Y XL
235/60R18 107W XL
235/45R18 98Y XL
235/40R18 95Y XL
225/55R18 98V
225/45R18 95Y XL
225/40R18 92Y XL
215/55R18 99V XL
215/40R18 89Y XL
255/50R19 107Y XL
255/45R19 104Y XL
255/40R19 100Y XL
255/35R19 96Y XL
235/35R19 91Y XL
225/35R19 88Y XL
255/40R20 101Y XL
245/35R20 95Y XL
195/55R20 95H XL
"""),
    },
    "SAVA": {
        "Intensa HP 2": ("ete", """
185/65R15 88H
195/65R15 91H
195/45R16 84V XL
195/55R16 87H
205/60R16 92H
215/60R17 96H
"""),
    },
    "VIKING": {
        "ProTech NewGen": ("ete", """
175/65R15 84H
185/55R15 82V
185/65R15 88H
195/50R15 82V
195/55R15 85V
195/60R15 88H
195/65R15 91H
195/45R16 84V XL
195/50R16 88V XL
195/55R16 87V
205/45R16 83W
205/55R16 91V
205/60R16 92H
215/45R16 90V XL
205/40R17 84W XL
205/45R17 88Y XL
205/50R17 93Y XL
205/55R17 95V XL
215/40R17 87Y XL
215/45R17 91Y XL
215/50R17 95Y XL
215/55R17 94Y
215/60R17 96V
225/45R17 91Y
215/55R18 99V XL
225/40R18 92Y XL
225/45R18 95Y XL
225/55R18 98V
235/40R18 95Y XL
235/45R18 98Y XL
235/50R18 97V
235/55R18 100V
235/60R18 107W XL
245/35R18 92Y XL
245/40R18 97Y XL
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96W XL
235/35R19 91Y XL
235/40R19 96Y XL
235/50R19 99V
235/55R19 105Y XL
245/35R19 93Y XL
245/40R19 98Y XL
245/45R19 102Y XL
255/35R19 96Y XL
245/35R20 95Y XL
255/35R20 97Y XL
255/40R20 101Y XL
275/40R20 106Y XL
275/45R20 110Y XL
295/35R21 107Y XL
"""),
    },
    "KORMORAN": {
        "Road Performance": ("ete", """
165/60R15 77H
165/65R15 81H
175/55R15 77H
175/65R15 84H
185/55R15 82H
185/60R15 84H
185/65R15 88H
195/50R15 82H
185/50R16 81V
185/55R16 87V XL
195/45R16 84V XL
195/50R16 88V XL
195/55R16 87H
195/60R16 89V
205/45R16 87W XL
205/50R16 87V
"""),
    },
    "DEBICA": {
        "Presto HP 2": ("ete", """
185/65R15 88H
195/65R15 91H
215/55R16 93V
215/60R16 99V XL
215/65R16 98V
225/55R16 99W XL
215/60R17 96H
"""),
    },
    "LASSA": {
        "DriveWays Sport+": ("ete", """
205/45R17 88W XL
215/45R17 91Y XL
225/45R17 94Y XL
235/45R17 97Y XL
245/40R17 95Y XL
245/45R17 99Y XL
225/40R18 92Y XL
225/45R18 95Y XL
235/40R18 95Y XL
235/45R18 98Y XL
245/40R18 97Y XL
245/50R18 104Y XL
255/35R18 94Y XL
255/45R18 103Y XL
225/35R19 88Y XL
235/35R19 91Y XL
245/40R19 98Y XL
255/35R19 96Y XL
255/40R19 100Y XL
255/35R20 97Y XL
255/40R20 101Y XL
295/35R20 105Y XL
"""),
    },
    "FULDA": {
        "EcoControl HP 2": ("ete", """
185/65R15 88H
195/65R15 91H
195/45R16 84V XL
195/55R16 87H
205/55R16 91H
205/60R16 92H
215/45R16 90V XL
215/55R16 93H
205/45R17 88V XL
205/50R17 93V XL
205/55R17 95V XL
215/55R17 94V
215/60R17 96H
225/50R17 98V XL
225/50R18 99W XL
"""),
    },
    "GISLAVED": {
        "Ultra*Speed 2": ("ete", """
175/65R15 84H
185/55R15 82V
185/65R15 88H
195/50R15 82V
195/55R15 85V
195/60R15 88H
195/65R15 91H
195/45R16 84V XL
195/50R16 88V XL
195/55R16 87V
205/45R16 83W
205/55R16 91V
205/60R16 92H
215/45R16 90V XL
215/55R16 93V
205/40R17 84W XL
205/45R17 88Y XL
205/50R17 93Y XL
205/55R17 95V XL
215/40R17 87Y XL
215/45R17 91Y XL
215/50R17 95Y XL
215/55R17 98W XL
215/60R17 96V
225/45R17 91Y
225/50R17 98Y XL
215/55R18 99V XL
225/40R18 92Y XL
225/45R18 95Y XL
225/55R18 98V
235/40R18 95Y XL
235/45R18 98Y XL
235/50R18 97V
235/55R18 100V
235/60R18 107W XL
245/35R18 92Y XL
245/40R18 97Y XL
245/45R18 100Y XL
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96W XL
235/35R19 91Y XL
235/40R19 96Y XL
235/50R19 99V
235/55R19 105Y XL
245/35R19 93Y XL
245/40R19 98Y XL
245/45R19 102Y XL
255/35R19 96Y XL
245/35R20 95Y XL
255/35R20 97Y XL
255/40R20 101Y XL
275/40R20 106Y XL
275/45R20 110Y XL
295/35R21 107Y XL
"""),
    },
    "BARUM": {
        "Bravuris 6": ("ete", """
165/70R14 81T
175/65R14 82H
185/60R14 82H
175/65R15 84H
185/55R15 82H
185/60R15 88H XL
185/65R15 88H
195/50R15 82V
195/55R15 85V
195/65R15 91H
195/55R16 87H
205/55R16 91V
205/60R16 92H
205/45R17 88V XL
205/50R17 89V
205/55R17 95V XL
215/50R17 95Y XL
215/55R17 94V
215/60R17 96V
195/60R18 96H XL
215/45R18 93Y XL
215/50R18 92W
215/55R18 99V XL
215/60R18 98H
225/40R18 92Y XL
225/45R18 95Y XL
225/50R18 99W XL
225/55R18 98V
225/60R18 100V
235/40R18 95Y XL
205/55R19 97V XL
215/50R19 93T
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96W XL
235/35R19 91Y XL
235/40R19 96Y XL
235/45R19 99Y XL
235/50R19 99V
235/55R19 105V XL
195/55R20 95H XL
215/45R20 95T XL
235/35R20 92Y XL
235/50R20 100T
245/35R20 95Y XL
255/35R20 97Y XL
255/40R20 101Y XL
255/45R20 101T
265/30R20 94Y XL
235/45R21 101T XL
245/35R21 96Y XL
245/40R21 100Y XL
255/40R21 102T XL
265/45R21 108H XL
275/35R21 103Y XL
275/40R21 107Y XL
275/45R21 110Y XL
"""),
    },
    "MATADOR": {
        "Hectorra 5": ("ete", """
165/60R15 77H
175/65R15 84T
185/65R15 88H
195/55R15 85H
185/50R16 81V
185/55R16 83V
195/45R16 84V XL
195/50R16 88V XL
195/55R16 87H
205/45R16 83Y
205/40R17 84Y XL
205/45R17 88V XL
205/50R17 93V XL
205/55R17 95V XL
215/40R17 87Y XL
215/45R17 91Y XL
215/50R17 95W XL
215/55R17 98Y XL
215/60R17 96H
215/65R17 99V
215/50R18 96W XL
215/55R18 99V XL
225/40R18 92Y XL
225/45R18 95Y XL
225/50R18 99W XL
225/55R18 98V
235/40R18 91Y
235/45R18 98Y XL
235/50R18 97V
235/55R18 100V
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96W XL
225/55R19 99V
235/35R19 91Y XL
235/40R19 96Y XL
235/45R19 99W XL
235/50R19 99V
235/55R19 105V XL
245/35R19 93Y XL
245/40R19 98Y XL
245/45R19 102Y XL
235/45R20 100W XL
245/35R20 95Y XL
245/40R20 95Y
245/45R20 103Y XL
255/35R20 97Y XL
255/40R20 101Y XL
255/45R20 105Y XL
275/40R20 106Y XL
295/35R21 107Y XL
"""),
    },
    "RIKEN": {
        "Ultra High Performance": ("ete", """
205/40R17 84W XL
205/45R17 88V XL
205/50R17 93V XL
205/55R17 95V XL
215/40R17 87W XL
215/45R17 87V
215/50R17 95W XL
215/45R18 93W XL
215/55R18 99V XL
225/40R18 92W XL
225/45R18 95W XL
235/40R18 95Y XL
235/45R18 98W XL
235/55R18 100V
245/35R18 92Y XL
205/55R19 97V XL
225/40R19 93Y XL
225/45R19 96W XL
235/35R19 91Y XL
235/40R19 96Y XL
245/40R19 98Y XL
255/35R19 96Y XL
255/40R19 100Y XL
195/55R20 95H XL
"""),
    },
    "TIGAR": {
        "High Performance": ("ete", """
165/60R15 77H
165/65R15 81H
175/55R15 77H
175/65R15 84H
185/55R15 82H
185/60R15 84H
185/65R15 88H
195/50R15 82H
185/50R16 81V
185/55R16 87V XL
195/45R16 84V XL
195/50R16 88V XL
195/60R16 89V
205/45R16 87W XL
205/50R16 87V
"""),
    },
    "PETLAS": {
        "Imperium PT515": ("ete", """
175/70R13 82H
175/65R14 82H
175/70R14 84H
185/60R14 82H
185/65R14 86H
185/70R14 88H
195/60R14 86H
175/65R15 84H
185/55R15 82V
185/60R15 84H
185/65R15 88H
195/50R15 82V
195/55R15 85V
195/60R15 88H
195/65R15 91H
195/55R16 87V
205/50R16 87W
205/55R16 91H
205/60R16 92H
205/65R16 95H
215/55R16 93H
215/65R16 98H
205/50R17 93W
215/45R17 91W
225/45R17 94W
225/50R17 98W
225/55R17 97W
"""),
    },
    "GITI": {
        "GitiSport S2+": ("ete", """
225/45R17 94Y XL
225/40R18 92Y XL
225/45R18 95Y XL
235/40R18 95Y XL
245/45R18 100Y XL
225/35R19 88Y XL
225/45R19 96Y XL
235/35R19 91Y XL
235/40R19 96Y XL
235/55R19 105W XL
245/35R19 93Y XL
245/40R19 98Y XL
255/45R19 104Y XL
245/35R20 95Y XL
245/45R20 103Y XL
255/35R20 97Y XL
255/45R20 105W XL
"""),
    },
    "NORDMAN": {
        "Nordman South": ("ete", """
185/60R15 88H XL
185/65R15 92H XL
195/60R15 88H
195/65R15 95V XL
205/60R16 96W XL
215/55R16 97V XL
215/60R16 99V XL
215/65R16 102V XL
205/50R17 93V XL
215/50R17 95V XL
215/55R17 98W XL
215/60R17 100H XL
225/45R17 94W XL
225/50R17 98W XL
225/55R17 101W XL
225/60R17 99H
225/65R17 106H XL
235/45R17 97W XL
235/55R17 99H
235/65R17 104H
225/40R18 92W XL
225/55R18 98V
225/60R18 100H
235/45R18 94W
235/55R18 100V
235/60R18 107H XL
245/45R18 100W XL
235/55R19 105V XL
245/45R19 102W XL
255/45R19 104V XL
"""),
    },
    "MAXXIS": {
        "MA-1": ("4saisons", """
185/80R13 90S
"""),
        "Victra Sport 6 VS6": ("ete", """
235/45R18 98Y
245/40R18 97Y
245/45R18 100Y
255/40R18 99Y
275/40R18 103Y
225/40R19 93Y
225/45R19 96Y
235/35R19 91Y
235/40R19 96Y
235/45R19 99W
245/40R19 98Y
245/45R19 102Y XL
245/50R19 105V
255/35R19 96Y
245/40R20 99Y
245/45R20 103V
255/40R20 101Y
265/40R20 104Y
275/35R20 102Y
275/40R20 106V
245/35R21 96Y
265/35R21 101Y
265/45R21 108Y
"""),
    },
    "MARSHAL": {
        "MU12": ("ete", """
185/55R15 82H
195/50R15 86H XL
195/55R15 85H
205/55R15 88V
185/50R16 81V
195/45R16 84V XL
195/50R16 88V XL
195/55R16 87H
205/45R16 87V XL
205/50R16 87W
205/55R16 91V
205/40R17 84W XL
205/45R17 84V
205/50R17 93W XL
215/40R17 87Y XL
215/45R17 87W
215/50R17 91W
215/40R18 89W XL
215/45R18 93Y XL
215/50R18 92W
215/55R18 99V XL
225/40R18 88Y
225/45R18 95Y XL
225/50R18 95W
225/55R18 98H
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96Y XL
225/55R19 99V
235/35R19 91Y XL
235/40R19 96Y XL
235/50R19 103V XL
235/55R19 101V
245/35R19 93Y XL
245/40R19 98Y XL
245/35R20 95Y XL
245/40R20 99Y XL
245/45R20 103V XL
255/45R20 105W XL
255/55R20 110W XL
265/45R20 108Y XL
265/50R20 111V XL
275/35R20 102Y XL
275/40R20 106Y XL
255/40R21 102Y XL
275/45R21 110Y XL
275/50R21 113V XL
295/35R21 107Y XL
275/40R22 108Y XL
275/50R22 111H
"""),
    },
    "SAILUN": {
        "Atrezzo ZSR2": ("ete", """
205/40R17 84Y XL
205/45R17 88W XL
205/50R17 93W XL
215/40R17 87Y XL
215/45R17 91Y XL
215/50R17 95W XL
205/40R18 86Y XL
215/40R18 89Y XL
215/45R18 93Y XL
215/50R18 96W XL
225/40R18 92Y XL
225/45R18 95Y XL
205/55R19 97V XL
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96Y XL
235/35R19 91Y XL
235/40R19 96Y XL
235/45R19 99Y XL
215/45R20 95Y XL
235/35R20 92Y XL
235/45R20 100W XL
245/35R20 95Y XL
245/40R20 99Y XL
245/45R20 103Y XL
"""),
    },
    "ROADSTONE": {
        "Eurovis Sport 04": ("ete", """
165/60R14 75H
175/65R14 82T
185/60R14 82H
175/60R15 81H
175/65R15 84H
185/55R15 82H
185/60R15 88H XL
185/65R15 88H
195/45R15 78V
195/50R15 82H
195/55R15 85V
195/60R15 88H
195/45R16 84V XL
195/50R16 84V
195/55R16 87V
205/45R16 87W XL
205/50R16 87W
205/55R16 91H
205/60R16 96H XL
215/55R16 93V
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95Y XL
215/40R17 87W XL
215/45R17 91W XL
215/50R17 91W
215/55R17 94W
225/45R17 91Y
215/45R18 93W XL
215/50R18 96W XL
225/40R18 92W XL
225/45R18 95Y XL
225/50R18 99W XL
235/40R18 95W XL
245/40R18 97W XL
245/45R18 100W XL
225/45R19 96W XL
235/35R19 91Y XL
235/40R19 96W XL
245/35R19 93Y XL
245/40R19 98W XL
245/45R19 102W XL
255/35R19 96W XL
255/40R19 100Y XL
275/35R19 100W XL
245/45R20 103Y XL
255/35R20 97Y XL
"""),
    },
    "IMPERIAL": {
        "Ecodriver 5": ("ete", """
205/70R14 95T
195/50R15 82H
195/55R15 85H
205/50R15 89V XL
205/55R15 88V
205/60R15 91H
205/65R15 94H
205/70R15 96T
205/75R15 97T
195/50R16 84H
195/60R16 89V
205/50R16 87V
"""),
    },
    "LAUFENN": {
        "S Fit EQ+ LK01": ("ete", """
195/55R15 85H
195/60R15 88H
195/65R15 91V
185/50R16 81V
185/55R16 83V
195/45R16 84V XL
195/50R16 84V
205/40R17 84W XL
205/50R17 93V XL
215/40R17 87W XL
215/45R17 91W XL
215/55R18 99V XL
225/40R18 92Y XL
225/45R18 95Y XL
225/55R18 98V
235/45R18 98Y XL
235/55R18 100V
235/60R18 107V XL
245/40R18 97Y XL
235/35R19 91Y XL
235/50R19 99V
235/55R19 105W XL
245/40R19 98Y XL
245/45R19 102Y XL
255/35R19 96Y XL
255/40R19 100Y XL
255/50R19 107W XL
255/35R20 97Y XL
255/45R20 105W XL
275/40R20 106Y XL
275/45R20 110Y XL
"""),
    },
    "MINERVA": {
        "F205": ("ete", """
195/45R15 78V
195/45R16 84V XL
205/45R16 87W XL
225/50R16 92W
195/40R17 81W XL
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95W XL
215/40R17 87Y XL
215/45R17 91Y XL
215/50R17 91W
215/55R17 98W XL
225/45R17 91Y
195/60R18 96H XL
205/40R18 86Y XL
215/45R18 93Y XL
215/50R18 92W
225/45R18 95Y XL
225/50R18 99W XL
235/40R18 95Y XL
235/45R18 98Y XL
205/55R19 97W XL
215/50R19 93T
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96Y XL
235/35R19 91Y XL
235/40R19 96Y XL
235/50R19 103Y XL
245/40R19 98Y XL
195/55R20 95H XL
215/45R20 95Y XL
225/40R20 94Y XL
235/35R20 92Y XL
245/35R20 95Y XL
245/40R20 99Y XL
255/30R20 92Y XL
255/35R20 97Y XL
"""),
    },
    "AVON": {
        "ZX7": ("ete", """
215/65R16 98H
235/60R16 100H
215/60R17 96H
215/65R17 99V
225/60R17 99V
225/65R17 102H
235/55R17 99V
235/65R17 104V
255/65R17 110H
265/65R17 112H
275/55R17 109V
225/60R18 100H
235/55R18 100H
235/60R18 103V
255/55R18 109V XL
255/60R18 112V XL
225/45R19 96Y XL
235/45R19 99V XL
235/55R19 105V XL
245/45R19 102Y XL
255/50R19 107Y XL
255/55R19 111V XL
285/45R19 111W XL
245/45R20 103Y XL
255/45R20 101W
255/50R20 109Y XL
255/55R20 110Y XL
265/45R20 108Y XL
275/40R20 106Y XL
275/45R20 110Y XL
275/45R21 110Y XL
295/35R21 107Y XL
"""),
    },
    "DAVANTI": {
        "DX640": ("ete", """
235/60R16 104V XL
205/40R17 84W XL
205/45R17 84V
205/50R17 89W
205/55R17 95W XL
215/40R18 89Y XL
215/45R18 93W XL
215/50R18 92W
215/55R18 99V XL
225/40R18 92W XL
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96W XL
225/55R19 99V
235/35R19 91W XL
245/35R20 95W XL
245/40R20 99Y XL
245/45R20 103Y XL
255/35R20 97Y XL
255/40R20 101Y XL
255/45R20 101W
255/40R21 102Y XL
265/40R21 105Y XL
275/40R21 107Y XL
275/45R21 110Y XL
275/50R21 113V XL
285/40R21 109Y XL
295/35R21 107Y XL
265/35R22 102W XL
275/40R22 108Y XL
285/35R22 106W XL
"""),
    },
    "RADAR": {
        "Dimax R8+": ("ete", """
215/40R17 87Y XL
215/55R17 98Y XL
225/55R17 101Y XL
235/55R17 103Y XL
205/40R18 86Y XL
215/40R18 89Y XL
215/45R18 93Y XL
225/40R18 92Y XL
225/45R18 95Y XL
225/50R18 99Y XL
235/40R18 95Y XL
235/45R18 98Y XL
235/50R18 101Y XL
235/55R18 104Y XL
245/35R18 92Y XL
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96Y XL
225/55R19 103Y XL
235/35R19 91Y XL
235/40R19 96Y XL
235/45R19 99Y XL
235/50R19 103W XL
235/55R19 105Y XL
245/40R19 98Y XL
245/45R19 102Y XL
235/45R20 100Y XL
245/30R20 90Y XL
245/35R20 98Y XL
245/40R20 99Y XL
245/45R20 103Y XL
245/50R20 105W XL
255/40R20 101Y XL
255/45R20 105Y XL
255/50R20 109Y XL
255/55R20 110Y XL
245/35R21 96Y XL
255/35R21 98Y XL
255/40R21 102Y XL
265/35R21 96Y
265/40R21 105Y XL
265/45R21 108Y XL
275/30R21 98Y XL
275/40R21 107Y XL
275/45R21 110Y XL
285/35R21 105Y XL
285/40R21 109Y XL
295/35R21 107Y XL
265/35R22 102Y XL
265/40R22 106Y XL
275/35R22 104Y XL
275/40R22 108Y XL
285/35R22 106Y XL
295/40R22 112W XL
"""),
    },
    "FEDERAL": {
        "Evoluzion ST-1": ("ete", """
205/65R15 99V XL
195/45R16 84V XL
195/55R16 87V
205/55R16 94W XL
215/45R16 86W
215/55R16 97Y XL
215/65R16 98H
225/50R16 96W XL
225/55R16 95W
195/40R17 81W XL
205/40R17 84Y XL
205/45R17 88Y XL
205/50R17 93Y XL
205/55R17 95Y XL
215/40R17 87Y XL
215/45R17 91Y XL
215/50R17 95W XL
215/55R17 98Y XL
215/65R17 99H
225/45R17 94Y XL
225/50R17 98Y XL
205/40R18 86Y XL
215/40R18 89Y XL
225/40R18 92Y XL
225/45R18 95Y XL
235/40R18 95Y XL
235/50R18 101W XL
245/35R18 92Y XL
245/40R18 97Y XL
245/45R18 100Y XL
245/55R18 103W
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96Y XL
235/35R19 91Y XL
235/40R19 96Y XL
245/35R19 93Y XL
245/40R19 98Y XL
245/45R19 98Y
255/35R19 96Y XL
255/40R19 100Y XL
265/30R19 93Y XL
245/35R20 95Y XL
245/40R20 99Y XL
245/45R20 103Y XL
255/30R20 92Y XL
255/35R20 97Y XL
255/40R20 101Y XL
275/30R20 97Y XL
275/35R20 102Y XL
275/40R20 106Y XL
285/30R20 99Y XL
"""),
    },
    "GT_RADIAL": {
        "SportActive 2 evo": ("ete", """
225/45R17 94Y XL
225/40R18 92Y XL
225/45R18 95Y XL
235/40R18 95Y XL
245/45R18 100Y XL
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96Y XL
235/35R19 91Y XL
235/40R19 96Y XL
235/55R19 105W XL
245/35R19 93Y XL
245/40R19 98Y XL
245/45R19 102Y XL
255/45R19 104Y XL
245/35R20 95Y XL
245/45R20 103Y XL
255/35R20 97Y XL
255/45R20 105W XL
"""),
    },
    "KENDA": {
        "Emera A1 KR41": ("ete", """
195/45R15 78V
195/50R16 88V
195/55R16 91W
205/45R16 87W
205/55R16 91V
215/55R16 97W
225/50R16 96W
205/40R17 84W
205/45R17 88W
205/50R17 93W
205/55R17 95W
215/40R17 87W
215/45R17 91W
215/55R18 99V
225/40R18 92W
225/45R18 95W
225/55R18 98V
235/40R18 95W
235/45R18 98Y
225/35R19 88W
225/40R19 93W
235/35R19 91W
235/55R19 101V
255/35R20 97W
"""),
    },
    "ACCELERA": {
        "Iota": ("ete", """
265/70R16 116V XL
255/60R17 110V XL
255/60R18 112V XL
265/60R18 114V XL
255/55R19 111V XL
275/45R19 108W XL
285/45R19 111V XL
255/50R20 109V XL
265/45R20 108Y XL
275/40R20 106Y XL
275/45R20 110V XL
295/35R21 107Y XL
265/35R22 102V XL
265/40R22 106V XL
285/35R22 106W XL
"""),
    },
    "AUSTONE": {
        "Athena SP-303": ("ete", """
225/70R15 100H
215/65R16 102V XL
215/70R16 100H
225/70R16 103T
235/60R16 100T
235/70R16 106H
245/70R16 107T
255/70R16 111T
215/60R17 96H
215/65R17 103V XL
225/60R17 99V
225/65R17 102T
235/55R17 99H
235/60R17 102V
235/65R17 108V XL
245/65R17 111H XL
255/60R17 106H
255/65R17 110H
265/65R17 112H
265/70R17 115T
215/50R18 92W
215/55R18 99V XL
225/50R18 99W XL
225/55R18 98W
225/60R18 100V
235/50R18 101W XL
235/55R18 104V XL
235/60R18 107V XL
235/65R18 110H XL
245/60R18 109V XL
255/55R18 109V XL
255/60R18 112V XL
225/55R19 103W XL
235/50R19 103W XL
235/55R19 105W XL
245/45R19 102Y XL
245/55R19 103W
255/50R19 107V XL
255/55R19 111V XL
265/50R19 110Y XL
275/45R19 108Y XL
285/45R19 111V XL
245/45R20 103W XL
245/50R20 102W
255/45R20 105Y XL
255/50R20 109Y
255/55R20 110V XL
265/45R20 108Y XL
275/40R20 106V XL
315/35R20 110Y
255/40R21 102Y XL
265/40R21 101Y
275/40R21 107Y XL
275/45R21 110Y XL
285/35R21 105Y
285/40R21 109Y XL
315/40R21 111Y
325/30R21 108Y
285/40R22 110Y XL
"""),
    },
    "DOUBLE_COIN": {
        "DC-100": ("ete", """
205/50R17 93W XL
215/45R17 91W XL
225/45R17 94W XL
235/45R17 97W XL
235/50R17 96W
235/55R17 99W
245/45R17 99W XL
255/45R17 98W
225/40R18 92W XL
225/45R18 95W XL
225/50R18 95W
235/40R18 95Y XL
235/45R18 98W XL
235/50R18 97W
245/40R18 97W XL
245/45R18 100W XL
245/50R18 100W
225/45R19 96W XL
235/35R19 91Y XL
245/35R19 93Y XL
245/40R19 98W XL
245/45R19 102Y XL
255/35R19 96Y XL
255/45R19 104W XL
255/35R20 97Y XL
"""),
    },
    "FIREMAX": {
        "FM601": ("ete", """
155/65R13 73T
155/70R13 75T
155/80R13 79T
165/65R13 77H
165/70R13 79T
165/80R13 83T
175/70R13 82T
185/70R13 86H
155/65R14 75T
155/70R14 77T
165/60R14 75H
165/65R14 79T
165/70R14 81T
175/65R14 82H
175/70R14 84H
185/55R14 80H
185/60R14 82H
185/65R14 86H
155/60R15 74T
165/60R15 81H XL
165/65R15 81T
175/55R15 77T
175/60R15 81H
175/65R15 84H
185/55R15 82V
185/60R15 84H
185/65R15 88H
195/50R15 82V
175/50R16 77V
175/60R16 82H
185/50R16 81V
185/55R16 87V XL
195/45R16 84V XL
195/50R16 84V
195/55R16 87V
195/60R16 89H
205/45R16 87W XL
205/50R16 87W
205/55R16 91V
195/40R17 81W XL
205/40R17 84W XL
205/45R17 84W
205/50R17 93W XL
205/55R17 95W XL
215/40R17 87W XL
215/45R17 91W XL
215/50R17 95W XL
215/55R17 98W XL
225/45R17 91W
215/40R18 89W XL
215/45R18 93W XL
225/40R18 88W
225/45R18 95W XL
225/35R19 88W XL
225/40R19 93Y XL
225/45R19 96Y XL
235/35R19 91W XL
235/40R19 96W XL
245/35R19 93W XL
245/40R19 98Y XL
245/30R20 90Y XL
245/35R20 95W XL
245/40R20 99Y XL
255/30R20 92W XL
255/35R20 97Y XL
275/30R20 97Y XL
275/35R20 102W XL
295/40R22 112W XL
"""),
    },
    "FORMULA": {
        "Formula Energy": ("ete", """
165/65R14 79T
165/70R14 81T
175/65R14 82T
175/70R14 84T
185/60R14 82H
185/65R14 86H
185/55R15 82V
185/60R15 88H XL
185/65R15 88T
195/50R15 82V
195/55R15 85V
195/60R15 88V
195/65R15 91V
195/55R16 87V
205/55R16 91V
205/60R16 92V
215/55R16 97V XL
215/60R16 99H XL
215/65R16 98H
215/55R17 94W
225/45R17 91W
225/50R17 98Y XL
225/65R17 102H
235/65R17 108V XL
225/55R18 98V
225/60R18 100H
235/60R18 107V XL
235/55R19 105V XL
"""),
    },
    "GOODRIDE": {
        "SA57": ("ete", """
245/40R17 95W XL
245/45R19 102W XL
"""),
    },
    "HAIDA": {
        "HD921": ("ete", """
185/55R14 80V
185/55R15 86V XL
195/45R15 78V
195/55R15 89V XL
185/50R16 81V
195/45R16 84V XL
205/50R16 91V XL
215/55R16 97V XL
215/65R16 102H XL
205/40R17 84W XL
205/45R17 88H XL
205/50R17 93W XL
215/45R17 87W
215/50R17 95W XL
225/40R18 92W XL
225/45R18 95W XL
245/40R18 97W XL
255/45R18 103W XL
235/35R19 91W XL
245/35R19 93W XL
245/35R20 95W XL
245/45R20 103W XL
255/35R20 97Y XL
275/40R20 106W XL
275/45R20 110W XL
275/55R20 117V XL
265/35R22 102W XL
265/40R22 106W XL
"""),
    },
    "HIFLY": {
        "Vigorous HP801": ("ete", """
215/60R16 95V
215/60R17 96H
215/55R18 99V XL
225/55R18 98V
225/60R18 100V
235/55R18 100V
235/60R18 107V XL
245/60R18 105V
255/55R18 109W XL
255/60R18 112V XL
225/45R19 96W XL
225/55R19 99V
235/45R19 99W XL
235/55R19 105V XL
245/55R19 103V
255/50R19 107V XL
255/55R19 111V XL
285/45R19 111W XL
245/45R20 99Y
255/45R20 105V XL
255/50R20 109V XL
265/50R20 111V XL
275/40R20 106W XL
275/45R20 110V XL
275/55R20 117V XL
295/40R21 111W XL
285/35R22 106V XL
"""),
    },
    "INFINITY": {
        "Ecomax": ("ete", """
205/45R16 87W XL
205/50R16 91W XL
205/55R16 91W
215/40R16 86W XL
215/45R16 90V XL
215/55R16 97W XL
225/50R16 96W XL
225/55R16 99Y XL
225/60R16 102V XL
205/40R17 84W XL
205/45R17 84W
205/50R17 89W
205/55R17 95V XL
215/40R17 87W XL
215/45R17 91Y XL
215/50R17 95W XL
215/55R17 98W XL
215/45R18 93Y XL
225/40R18 92W XL
225/45R18 91Y
235/40R18 95W XL
235/45R18 98Y XL
235/50R18 101Y XL
245/40R18 93Y
225/35R19 88Y XL
225/45R19 96Y XL
235/35R19 91Y XL
235/40R19 96W XL
235/45R19 99W XL
245/35R19 93W XL
245/40R19 98Y XL
245/45R19 102W XL
245/35R20 95Y XL
245/40R20 99W XL
245/45R20 103W XL
245/50R20 102W
255/30R20 92W XL
255/35R20 97Y XL
255/40R20 101Y XL
255/50R20 109W XL
275/35R20 102W XL
275/40R20 106Y XL
265/40R21 105Y XL
275/35R21 103Y XL
285/35R21 105Y XL
295/40R21 111Y XL
275/40R22 107Y XL
285/40R22 110Y XL
"""),
    },
    "KAPSEN": {
        "Papide K3000": ("ete", """
195/45R16 84V XL
195/50R16 88V XL
195/55R16 91V XL
205/45R16 87W XL
205/50R16 91W XL
205/55R16 94W XL
215/45R16 90W XL
215/55R16 97W XL
225/50R16 96W XL
225/55R16 99W XL
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95W XL
215/40R17 87W XL
215/45R17 91W XL
215/50R17 95W XL
215/55R17 98W XL
225/45R17 94W XL
225/50R17 98W XL
225/55R17 101W XL
215/40R18 89W XL
215/45R18 93W XL
215/50R18 96W XL
215/55R18 99W XL
225/40R18 92W XL
225/45R18 95W XL
225/50R18 99W XL
225/55R18 102W XL
235/40R18 95W XL
235/45R18 98W XL
235/50R18 101W XL
235/55R18 104W XL
225/40R19 93W XL
225/45R19 96W XL
225/55R19 99V
235/35R19 91W XL
235/40R19 96W XL
235/45R19 99Y XL
235/50R19 103W XL
235/55R19 105W XL
245/35R19 93W XL
245/40R19 98Y XL
245/45R19 102Y XL
235/35R20 92W XL
235/45R20 100W XL
245/35R20 95W XL
245/40R20 99Y XL
245/45R20 103Y XL
255/35R20 97W XL
255/40R20 101Y XL
255/45R20 105W XL
265/30R20 94W XL
265/35R20 99W XL
265/40R20 104W XL
255/40R21 102W XL
275/40R21 107Y XL
285/35R21 105W XL
285/40R21 109W XL
315/35R21 111Y XL
315/40R21 115W XL
285/40R22 110W XL
325/35R22 114W XL
"""),
    },
    "LANDSAIL": {
        "RapidDragon": ("ete", """
135/80R13 70T
145/70R13 71T
145/80R13 75T
155/65R13 73T
155/70R13 75T
155/80R13 79T
165/65R13 77T
165/70R13 79T
165/80R13 87H XL
175/70R13 82H
175/60R14 79H
175/65R14 82H
185/55R14 80H
185/65R14 86H
185/70R14 88H
195/70R14 91H
175/55R15 77T
175/60R15 81H
175/65R15 84H
185/55R15 82V
185/60R15 84H
185/65R15 88H
185/55R16 83V
195/45R16 84V XL
195/50R16 84V
195/55R16 91V XL
195/60R16 89H
205/45R16 87H XL
205/50R16 87V
195/40R17 81W XL
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95V XL
215/40R17 87W XL
215/45R17 91W XL
215/40R18 85W
215/45R18 89W
215/55R18 99V XL
225/40R18 88W
225/45R18 91Y
225/35R19 88W XL
225/40R19 89W
225/45R19 92W
235/35R19 91W XL
235/40R19 96W XL
235/35R20 92W XL
235/55R20 104W XL
245/30R20 90W XL
245/35R20 95W XL
245/40R20 99W XL
245/45R20 103W XL
245/50R20 102W
255/35R20 97W XL
255/40R20 101W XL
275/35R21 103Y XL
275/50R21 113V XL
295/40R21 111W XL
265/40R22 106W XL
275/40R22 108Y XL
285/45R22 114V XL
"""),
    },
    "LEAO": {
        "Nova Force Acro": ("ete", """
185/55R16 87W XL
195/45R16 84V XL
205/55R16 94W XL
215/55R16 97W XL
225/55R16 95W
205/45R17 88W XL
205/50R17 93Y XL
215/45R17 91Y XL
215/50R17 95W XL
215/55R17 94Y XL
225/45R17 94W XL
215/45R18 93W XL
225/40R18 92Y XL
225/45R18 91W
235/45R18 98W XL
245/40R18 97Y XL
245/45R18 96W
245/50R18 100W
255/55R18 105W
275/45R18 107W XL
225/40R19 89W
225/45R19 96W XL
225/55R19 103Y XL
235/35R19 91Y XL
235/40R19 96Y XL
235/50R19 103Y XL
245/40R19 94W
245/45R19 98W
255/35R19 92Y
245/40R20 99Y XL
245/45R20 103W XL
255/35R20 97Y XL
255/45R20 105W XL
265/30R20 94Y XL
275/35R20 102Y XL
275/40R20 102W
275/45R20 106W
305/40R20 112Y XL
315/35R20 110W XL
295/35R21 107W XL
"""),
    },
    "MABOR": {
        "Sport-Jet 3": ("ete", """
145/70R13 71T
145/80R13 75T
155/70R13 75T
155/80R13 79T
165/65R13 77T
165/70R13 79T
175/70R13 82T
155/65R14 75T
165/65R14 79T
165/70R14 81T
175/65R14 82T
175/70R14 84T
185/55R14 80H
185/60R14 82H
185/65R14 86H
185/70R14 88T
175/65R15 84T
185/55R15 82V
185/60R15 88H XL
185/65R15 88H
195/50R15 82V
195/55R15 85V
195/60R15 88H
195/65R15 91H
195/45R16 84V XL
195/50R16 88V XL
195/55R16 87V
205/45R16 83Y
205/55R16 91H
205/60R16 92H
205/80R16 104T XL
215/55R16 93V
205/50R17 93Y XL
205/55R17 95V XL
215/45R17 91Y XL
215/50R17 95Y XL
215/55R17 94Y
215/60R17 96H
225/45R17 91Y
225/50R17 98Y XL
225/55R17 101Y XL
235/65R17 104V
215/55R18 99V XL
225/40R18 92Y XL
235/40R18 95Y XL
235/45R18 98Y XL
235/60R18 107V XL
245/40R18 97Y XL
245/45R18 100Y XL
255/55R18 109Y XL
235/35R19 91Y XL
255/35R19 96Y XL
"""),
    },
    "MOMO": {
        "Outrun M20 Pro": ("ete", """
155/65R13 73T
155/80R13 79T
175/70R13 82T
155/65R14 75T
165/60R14 75H
165/70R14 85T XL
175/65R14 82T
175/70R14 88T XL
185/60R14 82H
185/65R14 86H
185/70R14 88T
155/60R15 74T
165/60R15 81H XL
165/65R15 81H
175/55R15 77H
175/65R15 88H XL
185/55R15 82V
185/60R15 84H
185/65R15 88H
185/60R16 90V XL
205/55R16 91H
"""),
    },
    "NORDEXX": {
        "NS9000": ("ete", """
195/45R16 84V XL
195/55R16 87V
205/45R16 87W XL
205/50R16 91W XL
205/55R16 91V
215/55R16 97W XL
225/55R16 99W XL
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93Y XL
205/55R17 95W XL
215/40R17 87W XL
215/45R17 91W XL
215/50R17 95W XL
225/45R17 94Y XL
225/50R17 98W XL
225/55R17 101W XL
235/45R17 97Y XL
245/45R17 99W XL
225/40R18 92Y XL
225/45R18 95W XL
235/40R18 95W XL
235/45R18 98Y XL
245/40R18 97W XL
245/45R18 100W XL
225/35R19 88W XL
235/35R19 91W XL
245/35R19 93W XL
255/50R19 107W XL
"""),
    },
    "OVATION": {
        "VI-388": ("ete", """
165/50R15 72V
195/50R15 86V XL
205/50R15 86V
205/55R15 88V
185/50R16 81V
185/55R16 83V
195/45R16 84V XL
195/50R16 88V XL
195/55R16 91V XL
205/45R16 87W XL
205/50R16 91W XL
205/55R16 94W XL
215/55R16 97V XL
215/60R16 95V
225/50R16 92V
195/40R17 81W XL
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95W XL
215/40R17 87W XL
215/45R17 91W XL
215/50R17 95W XL
215/55R17 98W XL
225/45R17 94W XL
225/50R17 98W XL
225/55R17 101W XL
215/45R18 93W XL
225/40R18 92W XL
225/45R18 95W XL
235/40R18 95W XL
235/45R18 98W XL
245/40R18 97W XL
245/45R18 100W XL
265/35R18 97W XL
225/35R19 88W XL
225/40R19 93W XL
235/35R19 91W XL
235/40R19 96W XL
245/35R19 93W XL
245/40R19 98W XL
245/45R19 102W XL
255/35R19 96W XL
255/40R19 100W XL
265/30R19 93W XL
245/35R20 95W XL
255/30R20 92W XL
255/35R20 97W XL
275/30R20 97W XL
295/35R21 107Y XL
"""),
    },
    "PLATIN": {
        "RP 420 Summer": ("ete", """
185/55R15 82V
195/50R15 82V
195/55R15 85V
205/60R15 91V
205/65R15 94V
195/45R16 84V XL
195/50R16 88V XL
195/55R16 87V
205/45R16 87W XL
205/50R16 87W
205/55R16 91V
205/60R16 92V
215/45R16 90V XL
215/55R16 97V XL
215/60R16 99H XL
215/65R16 98H
205/40R17 84Y XL
205/45R17 88Y XL
205/50R17 93Y XL
215/40R17 87Y XL
215/45R17 91Y XL
215/50R17 95Y XL
215/55R17 98Y XL
215/60R17 96V
225/45R17 94Y XL
225/50R17 98Y XL
225/55R17 101Y XL
225/60R17 99V
215/55R18 99V XL
225/40R18 92Y XL
225/45R18 95Y XL
225/55R18 98V
235/40R18 95Y XL
235/45R18 98Y XL
235/50R18 101Y XL
235/55R18 104V XL
235/60R18 107W XL
245/35R18 92Y XL
245/40R18 97Y XL
245/45R18 100Y XL
225/35R19 88Y XL
235/35R19 91Y XL
245/35R19 93Y XL
255/35R19 96Y XL
"""),
    },
    "POWERTRAC": {
        "CityRacing": ("ete", """
195/50R15 82V
195/55R15 85V
185/55R16 87V
195/45R16 84V XL
195/50R16 88V
195/55R16 91V
205/45R16 87W
205/50R16 91W
205/55R16 94W
215/55R16 97W
225/50R16 96W
205/40R17 84W
205/45R17 88W
205/50R17 93W
205/55R17 95W
215/45R17 91W
215/50R17 95W
215/55R17 98W
225/45R17 94W
225/50R17 98W
225/55R17 101W
235/45R17 97W
215/45R18 93W
225/40R18 92W
225/45R18 95W
235/40R18 95W
235/45R18 98W
235/50R18 101W
245/40R18 97W
245/45R18 100W
255/35R18 94W
255/40R18 99W
225/35R19 88W
235/35R19 91W
235/55R19 105V
245/35R19 93W
245/40R19 98W
245/45R19 102W
245/55R19 107V
255/35R19 96W
245/30R20 90W
245/35R20 95W
245/45R20 103W
255/35R20 97W
"""),
    },
    "PREMIORRI": {
        "Solazo S+": ("ete", """
185/65R15 88H
195/65R15 95V XL
205/65R15 94V
205/55R16 94W XL
215/55R16 97W XL
225/55R16 95V
205/50R17 93V XL
215/45R17 91W XL
215/55R17 94V
225/45R17 91V
225/50R17 98V XL
225/55R17 97W
235/45R17 97V XL
225/40R18 92V
225/45R18 95W XL
235/55R18 100V
245/40R18 97V
255/55R18 109W XL
245/40R19 94W
235/55R20 102W
"""),
    },
    "RAPID": {
        "P609": ("ete", """
195/55R15 85H
205/55R16 91V
225/55R16 99H
205/40R17 80V
205/45R17 84W
215/55R17 94W
225/45R17 91W
225/50R17 94W
225/55R17 97W
235/50R17 96W
235/50R18 101V
245/45R18 96W
255/35R20 102W
265/45R20 108W XL
275/45R20 106V
275/55R20 117W
"""),
    },
    "ROADX": {
        "RXMOTION H12": ("ete", """
185/55R14 80V
205/70R14 98T XL
165/65R15 81H
175/55R15 77H
175/65R15 84H
185/55R15 82V
185/60R15 84H
185/65R15 88H
195/45R15 78W
175/60R16 82H
185/55R16 83V
185/60R16 86H
195/45R16 84V XL
195/50R16 88V XL
195/55R16 87V
195/60R16 89V
205/45R16 87W XL
205/55R16 91V
215/65R17 103V XL
215/55R18 99V XL
"""),
    },
    "ROTALLA": {
        "RU01 S Pace": ("ete", """
195/45R15 78V
195/45R16 84V XL
205/45R16 87W XL
205/55R16 91W
215/40R16 86W XL
215/45R16 86H
195/40R17 81W XL
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95W XL
215/40R17 87W XL
215/45R17 91W XL
215/50R17 95W XL
215/55R17 98W XL
225/45R17 94W XL
205/40R18 86Y XL
215/40R18 89W XL
215/45R18 93Y XL
215/50R18 92W
215/55R18 99V XL
225/40R18 92W XL
225/45R18 95W XL
205/55R19 97W XL
225/35R19 88W XL
225/40R19 93Y XL
225/45R19 96Y XL
225/50R19 100W XL
225/55R19 103W XL
235/35R19 91W XL
235/40R19 96Y XL
235/45R19 99Y XL
195/50R20 93V XL
195/55R20 95H XL
215/45R20 95W XL
235/35R20 92Y XL
235/45R20 100Y XL
235/50R20 104W XL
235/55R20 105W XL
245/30R20 95Y XL
245/35R20 95Y XL
"""),
    },
    "ROCKBLADE": {
        "ROCK 525": ("ete", """
195/45R16 84V XL
205/45R16 87W XL
205/50R16 91W XL
205/55R16 94W XL
215/40R16 86W XL
215/45R16 90V XL
215/55R16 97W XL
225/50R16 96W XL
225/55R16 99W XL
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95W XL
215/40R17 87W XL
215/45R17 91W XL
215/50R17 95W XL
215/55R17 98W XL
225/45R17 94W XL
225/50R17 98W XL
225/55R17 101W XL
215/40R18 89W XL
215/45R18 93W XL
215/55R18 99V XL
225/40R18 92W XL
225/45R18 95W
225/55R18 102V XL
235/40R18 95W XL
235/45R18 98W XL
235/50R18 97V
235/55R18 104V XL
245/40R18 97W XL
225/35R19 88W XL
225/45R19 96W XL
225/55R19 99V
235/35R19 91W XL
235/40R19 96W XL
235/45R19 99W XL
235/50R19 103W XL
235/55R19 105V XL
245/35R19 93W XL
245/40R19 98W XL
245/45R19 102W XL
245/35R20 95W XL
245/40R20 99W XL
255/35R20 97W XL
275/30R20 97W XL
275/35R20 102W XL
265/45R21 108W XL
275/45R21 110W XL
295/35R21 107W XL
295/40R21 111W XL
"""),
    },
    "SUNNY": {
        "SN3970": ("ete", """
205/40R17 84W XL
205/50R17 93W XL
215/45R17 91W XL
215/50R17 95W XL
215/55R17 98W XL
225/45R17 94W XL
235/40R18 95W XL
255/35R18 94W XL
225/35R19 88W XL
245/35R20 95W XL
"""),
    },
    "TRACMAX": {
        "X Privilo TX3": ("ete", """
195/45R15 78V
195/45R16 84V XL
205/45R16 87W XL
205/55R16 94W XL
215/40R16 86W XL
215/45R16 86H
195/40R17 81W XL
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95W XL
215/40R17 87W XL
215/45R17 91W XL
215/50R17 95W XL
215/55R17 98W XL
225/45R17 94W XL
205/40R18 86Y XL
215/40R18 89W XL
215/45R18 93Y XL
215/50R18 92W
215/55R18 99V XL
225/40R18 92Y XL
225/45R18 95Y XL
225/50R18 99W XL
225/55R18 98H
205/55R19 97W XL
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96Y XL
225/50R19 100W XL
225/55R19 103W XL
235/35R19 91Y XL
235/40R19 96Y XL
235/45R19 99Y XL
235/50R19 103Y XL
235/55R19 105Y XL
195/50R20 93V XL
195/55R20 95H XL
215/45R20 95W XL
225/40R20 94Y XL
235/35R20 92Y XL
235/45R20 100Y XL
235/50R20 104W XL
235/55R20 105W XL
245/30R20 95Y XL
"""),
    },
    "TRIANGLE": {
        "EffeXSport TH202": ("ete", """
195/45R16 84W XL
205/45R16 87W XL
205/55R16 91V
215/45R16 90V XL
215/55R16 97W XL
205/40R17 84W XL
205/45R17 88Y XL
205/50R17 93Y XL
205/55R17 95W XL
215/40R17 87Y XL
215/45R17 91Y XL
215/50R17 95Y XL
215/55R17 98Y XL
225/45R17 94Y XL
225/50R17 98Y XL
225/55R17 101Y XL
235/45R17 97Y XL
215/40R18 89Y XL
215/45R18 93Y XL
215/55R18 99W XL
225/40R18 92Y XL
225/45R18 95Y XL
225/50R18 99W XL
225/55R18 102Y XL
235/40R18 95Y XL
235/45R18 98Y XL
235/55R18 104W XL
245/35R18 92Y XL
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96Y XL
235/35R19 91Y XL
235/40R19 96Y XL
235/45R19 99W XL
235/50R19 103W XL
235/55R19 105W XL
245/35R19 93Y XL
245/40R19 98Y XL
245/45R19 102Y XL
235/35R20 92Y XL
235/45R20 100Y XL
235/50R20 104W XL
235/55R20 105W XL
245/30R20 95Y XL
245/35R20 95Y XL
245/40R20 99Y XL
245/45R20 103Y XL
245/50R20 105V XL
255/30R20 92Y XL
255/40R21 102Y
265/45R21 108W XL
275/40R21 107Y
275/45R21 110Y
275/50R21 113W
285/45R21 113W XL
265/40R22 106W XL
275/40R22 107Y
"""),
    },
    "TRISTAR": {
        "Sportpower 2 F205": ("ete", """
195/45R15 78V
195/45R16 84V XL
205/45R16 87W XL
215/45R16 86H
225/50R16 92W
195/40R17 81W XL
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95W XL
215/40R17 87Y XL
215/45R17 91Y XL
215/50R17 91W
215/55R17 98W XL
225/45R17 91Y
195/60R18 96H XL
205/40R18 86Y XL
215/40R18 89Y XL
215/45R18 93Y XL
215/50R18 92W
225/40R18 92Y XL
225/45R18 95Y XL
225/50R18 99W XL
235/40R18 95Y XL
235/45R18 98Y XL
205/55R19 97W XL
215/50R19 93T
225/35R19 88Y XL
225/40R19 93Y XL
225/45R19 96Y XL
235/35R19 91Y XL
235/40R19 96Y XL
235/45R19 99Y XL
235/50R19 103Y XL
245/35R19 93Y XL
245/40R19 98Y XL
195/55R20 95H XL
215/45R20 95Y XL
225/40R20 94Y XL
235/35R20 92Y XL
235/45R20 100W XL
235/50R20 104Y XL
245/35R20 95Y XL
245/40R20 99Y XL
245/45R20 103Y XL
255/30R20 92Y XL
255/35R20 97Y XL
"""),
    },
    "WESTLAKE": {
        "Z 107": ("ete", """
155/65R13 73T
155/70R13 75T
155/80R13 79T
165/70R13 79T
165/80R13 83T
175/70R13 82T
185/70R13 86T
155/65R14 75T
165/60R14 75H
165/65R14 79T
165/70R14 81T
175/60R14 79H
175/65R14 82H
175/70R14 84T
185/55R14 80V
185/60R14 82H
185/65R14 86H
165/65R15 81H
175/55R15 77H
175/60R15 81H
175/65R15 84H
185/55R15 82H
185/60R15 84H
185/65R15 88H
195/45R15 78V
185/55R16 83V
195/45R16 84V XL
195/50R16 84V
195/55R16 87H
195/60R16 89V
205/45R16 87W XL
205/50R16 87V
205/55R16 91H
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95W XL
215/40R17 87W XL
215/45R17 91W XL
215/50R17 95W XL
215/55R17 98W XL
215/60R17 96H
225/45R17 94W XL
205/40R18 86W XL
215/40R18 89W XL
215/45R18 93W XL
215/55R18 99V XL
225/40R18 92W XL
225/45R18 95W XL
225/55R18 98V
225/60R18 100H
235/40R18 95W XL
235/45R18 98W XL
235/50R18 97V
235/55R18 100H
205/55R19 97V XL
225/35R19 88W XL
225/45R19 96W XL
235/35R19 91W XL
235/40R19 96W XL
235/45R19 99W XL
235/50R19 99W
235/55R19 105V XL
245/35R19 93W XL
245/40R19 98W XL
265/35R19 98W XL
275/40R19 105W XL
195/55R20 95H XL
245/30R20 90W XL
275/30R20 97W XL
"""),
    },
    "WANLI": {
        "S-1063": ("ete", """
195/45R16 84V XL
225/50R16 96W XL
"""),
    },
    "WINDFORCE": {
        "Catchfors UHP PRO": ("ete", """
195/45R15 82V XL
205/50R15 86V
185/55R16 87V XL
195/45R16 84V XL
195/55R16 91V XL
205/45R16 87W XL
205/50R16 91W XL
205/55R16 94W XL
215/40R16 86W XL
215/45R16 90W XL
215/55R16 97W XL
225/50R16 96W XL
225/55R16 99W XL
195/40R17 81W XL
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95W XL
215/40R17 87W XL
215/45R17 91W XL
215/50R17 95W XL
215/55R17 98W XL
215/40R18 89W XL
215/45R18 93W XL
215/50R18 92W
215/55R18 99W XL
225/40R18 92W XL
225/45R18 95W XL
225/50R18 99W XL
225/35R19 88Y XL
225/40R19 93W XL
225/45R19 96W XL
225/55R19 103W XL
235/35R19 91Y XL
235/40R19 96Y XL
235/45R19 99Y XL
235/50R19 103Y XL
235/55R19 105Y XL
195/55R20 95H XL
235/45R20 100Y XL
235/55R20 105W XL
245/30R20 97Y XL
245/35R20 95Y XL
245/40R20 99Y XL
245/45R20 103Y XL
245/50R20 105Y XL
255/30R20 92Y XL
255/35R20 102Y XL
245/35R21 96Y XL
275/30R21 98Y XL
275/40R21 107Y XL
275/45R21 110Y XL
295/35R21 107Y XL
295/40R21 111Y XL
315/35R21 111Y XL
315/40R21 115Y XL
"""),
    },
    "ZEETEX": {
        "HP2000 vfm": ("ete", """
205/55R15 88V
195/50R16 88V XL
195/55R16 91V XL
205/45R16 87W XL
205/50R16 91W XL
215/45R16 90W XL
215/55R16 97Y XL
225/55R16 95Y
195/40R17 81H XL
205/40R17 84W XL
205/45R17 88W XL
205/50R17 93W XL
205/55R17 95W XL
215/40R17 87Y XL
215/45R17 91W XL
215/50R17 95V XL
215/55R17 98W XL
215/60R17 96H
215/40R18 89H XL
215/45R18 93Y XL
225/40R18 92Y XL
225/45R18 95Y XL
225/50R18 95V
235/40R18 95Y XL
235/45R18 98Y XL
235/50R18 101W XL
245/40R18 97Y XL
245/45R18 100Y XL
225/35R19 88Y XL
245/35R19 93Y XL
245/40R19 98W XL
"""),
    },
    "TOYO": {
        "Open Country A/T II": ("4saisons", """
285/75R18 129/126S
"""),
        "Proxes CF2 SUV": ("ete", """
225/65R18 103H
"""),
        "Proxes TR1": ("ete", """
205/45R15 81V
"""),
    },
    "FALKEN": {
        "Ziex ZE912": ("4saisons", """
215/50R16 90V
"""),
    },
    "KUMHO": {
        "Solus TA31": ("4saisons", """
235/55R16 98V
"""),
    },
    "ACHILLES": {
        "ATR Sport": ("ete", """
175/80R15 90S
"""),
        "ATR-K Economist": ("4saisons", """
175/55R17 88V XL
"""),
    },
}


def pneus_dimensions_variantes():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
