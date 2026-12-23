# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine, second passage (toutes marques) : communiqués récents des manufacturiers japonais
(Yokohama, Toyo, Dunlop/Sumitomo) citant manufacturier, gamme et dimension avec indices, absents des autres fichiers.
Sources consultées en décembre 2026 :
- Mazda CX-5 (2026) : Yokohama Advan V61 225/65R17 102V (Japon, Europe) et Geolandar X-CV 225/65R17 102H
  (Amérique du Nord) (communiqué Yokohama, Rubber World) ; Toyo Open Country H/T 225/55R19 99V (Amérique du Nord,
  communiqué Toyo, Tire Review).
- Nissan Fairlady Z restylée (Japon, août 2026) : Yokohama Advan Sport V107 245/45R18 100W (Tire Review).
- Toyota Wildlander (GAC Toyota, Chine, novembre 2025) : Yokohama Advan V61 235/60R18 103H (AutoTechInsight).
- Toyota bZ (Amérique du Nord, MY2026) : Yokohama Geolandar X-CV 235/50R20 100V (communiqué Yokohama).
- BMW iX3 (2026) : Yokohama Advan Sport V107 255/40R21 102Y avant, 275/40R21 107Y arrière (communiqué Yokohama).
- Toyota GR Yaris (Moyen-Orient, décembre 2025) : Yokohama Advan Sport ZPS 225/40RF18 88Y (communiqué Yokohama).
- Subaru Trailseeker : Yokohama Advan V61 235/60R18 103H (Japon, Europe), Geolandar X-CV 235/50R20 100V
  (Amérique du Nord) (Tyre Trends).
- Toyota Sienta (2022) : Dunlop Enasave EC300+ 185/65R15 88S (communiqué Sumitomo Rubber, MarkLines).
- Lexus RX (4e génération, 2015) : Dunlop SP Sport Maxx 050 235/65R18 106V et 235/55R20 102V (communiqué Sumitomo
  Rubber, AutoTechInsight).
- Porsche Panamera (972, 2026) : Hankook Ventus S1 evo Z 275/35 ZR21 (103Y) XL avant et 325/30 ZR21 (108Y) XL
  arrière, marquage ND0 (communiqué Hankook, The Tire Lab).
- BMW i3 (NA0, 2026) : Continental EcoContact 7, SportContact 7, ProContact GX (États-Unis) et WinterContact 8 S
  (recommandé par BMW pour l'hiver), dix dimensions marquées * (communiqué Continental, 09/12/2026).
- McLaren : catalogue Pirelli Royaume-Uni par dimension filtré « mclaren » (pirelli.com/tyres/en-gb/car/catalogue/size/…),
  pneus marqués MC / MC1 avec indices. Pirelli n'indique pas le modèle : il est déduit de la dimension de monte d'origine
  (245/35R19 + 305/30R20 : 720S, 765LT, 750S ; 225/35R20 + 295/30R21 : GT ; 225/35R19 + 285/35R20 : 570S, 600LT ;
  305/30ZR20 99Y MC1 non XL : 12C / 650S). 235/35ZR19 MC1 et 295/35ZR20 MC-C : déjà dans marques_diverses.py.
- Maserati : même catalogue filtré « maserati », pneus marqués MGT / MGT1 / MGT2 ; modèles déduits de la dimension
  (245/40R20 + 285/35R20 : Ghibli, Quattroporte ; 265/40R21 + 295/35R21 : Levante) ; 245/35ZR20 MGT sans modèle
  identifiable. Rien de marqué Maserati en 305/30R20 (MC20).
- Jaguar, Alfa Romeo, Land Rover : même catalogue filtré par marque, marquages J / JRS, AR, LR ; modèles déduits de
  la dimension (255/35R20 + 295/30R20 : F-Type ; 255/45R20 + 285/40R20 : Stelvio ; 285/40R23, 275/45R21, 275/40R22,
  285/45R22 : Range Rover, Range Rover Sport, Discovery). Pirelli liste deux Scorpion Verde All Season LR identiques
  en 275/45R21 (variantes non distinguées) : saisis une fois par indice.
- Tesla, Volvo, Lotus, Ford : même catalogue filtré par marque, marquages T0, VOL, LTS, FR ; modèles déduits de la
  dimension (265/35R22 + 285/35R22 : Model X ; 275/35R22, 275/40R21 : XC90 ; 255/40R21 : XC60 ; 275/40R22 +
  315/35R22 : Eletre). Les autres Pirelli T0 / T1 / T2 (Model S, Y) sont déjà dans tesla.py (liste Tesla, sans
  marquage) ; FR 305/30ZR20 et 315/30ZR20 sans modèle Ford identifiable.
- Hyundai N, Lucid, Polestar, Alpina : même catalogue (marquages HN, LM2, POL, ALP ; le code ALPINA est utilisé ici pour
  ne pas confondre avec ALP d'Alpine dans marques_a.py). 245/35R21 + 265/35R21 LM2 : Lucid Air ; 275/35R21 HN :
  IONIQ 5 N (le P Zero est déjà dans marques_diverses.py, 235/35R19 HN dans pirelli.py).
- Hankook (catalogue produits Amérique du Nord 2025, tableau « OE Supply » + tableaux de dimensions de chaque gamme,
  qui donnent l'indice et le véhicule d'origine) : Tesla Model Y 2023-2024 iON evo AS SUV 255/35R21 98W XL /
  275/35R21 103W XL ; Tesla Model 3 2021- Ventus S1 AS 235/45R18 98V XL ; Porsche Cayenne 2023- Winter i*cept evo3 X
  255/55R20 110V XL (indice du tableau de la gamme ; le 295/45R20 arrière n'y figure pas).
- Falken (Data Book Falken Amérique du Nord 2023, section « Original Equipment » : dimension, indice, véhicule) :
  Sincera SN250A A/S (VW Jetta, Golf Alltrack, Passat, Nissan Altima, Rogue Sport, Mitsubishi Eclipse Cross) ; Porsche
  Macan 2019 : la ligne porte « Ziex ZE914A Ecorun / Azenis FK510A SUV », saisie en Azenis FK510A SUV (gamme que Falken
  donne comme monte d'origine du Macan). Non repris : lignes dont la gamme est ambiguë dans la mise en page (Wildpeak
  H/T ou Ziex pour Nissan Rogue, Mazda 6, Subaru Ascent / Crosstrek / Forester ; Ziex ZE001 / CT50 pour VW Tiguan et
  Audi Q3 ; Jeep Renegade / Compass, Chrysler Pacifica, Mazda CX-9, RAM 1500, Mercedes Classe G, Toyota RAV4 TRD sans
  gamme) et pneus LT à double indice (Wildpeak M/T et A/T3W des Jeep Wrangler / Gladiator Rubicon).
- Maserati Quattroporte (2004-2013) et GranTurismo / GranCabrio (2007-) : brochure d'homologation Maserati Suisse /
  Pirelli (2019, maserati.com), gamme été ; indices imprimés entre parenthèses (saisis ZR), pneus sans marquage dans la
  brochure. Non repris : 295/30R20 arrière (se confondrait avec le P Zero J Jaguar), P Zero Corsa 255/35 et 295/35R20
  (renvoi *A incertain).
- BMW Série 3 E90/E91/E92/E93 : « Reifenübersicht » BMW AG, Sommerbereifung, Stand 06/13 (myair-bdr.bmwgroup.com,
  e9xso.pdf) : dimension, indices et fabrications homologuées (étoile). Run Flat (RFT, SSR, ZP, DSST, RSC) noté
  « Run Flat » + R-F ; la liste ne donne pas la position avant / arrière. Pneus standard 205/55 R 16 : E90 / E91 seulement.
- BMW Série 1 E81/E82/E87/E88 (e8xso.pdf, Stand 08/14), X5 / X6 E70/E71/E72 (e70so.pdf, Stand 08/14), Z4 E89
  (e89so.pdf, Stand 07/13) : mêmes listes BMW AG, mêmes conventions. Non repris : « Continental Contact UHP SSR »
  (nom de gamme incomplet), lignes « nur für Japan / Korea », tableau E82E (ActiveE, incohérent), P Zero Run Flat
  205/50 R 17 89 V (rattachement incertain à la lecture).
- Mini R55/R56/R57/R58/R59 (r5xso.pdf, Stand 08/14) et BMW X1 E84 (e84so.pdf, Stand 10/13) : mêmes listes BMW AG ;
  l'étoile des Mini est le marquage BMW (libellé « * (BMW) »). Non repris : Mini 215/40 ZR 17 Potenza RE050A RFT
  (dimension non imprimée sur la ligne), 205/40 R 18 82 W (ligne vide).
- Hiver, BMW Série 3 E90-E93 (e9xwi.pdf, Stand 08/14) et Mini R55-R59 (r5xwi.pdf, Stand 08/14) : listes BMW AG
  « Winterbereifung » ; codes de vitesse Pirelli (« Winter 210 / 190 ») retirés du nom de gamme ; « Primacy Alpin 3 ZP »
  saisi Primacy Alpin PA3 Run Flat.
- Audi (A3 8P, A4 8E/8H/8K, A6 4B/4F, TT 8N/8J, A5 8T/8F, Q5 8R et suivants) : prospectus après-vente « Audi Original
  Reifen » (AO) de l'Audi Zentrum Ingolstadt (été, prix valables jusqu'au 15.09.2019 ; hiver 2017 et 2018) : pneus de
  REMPLACEMENT homologués AO pour ces modèles, pas la monte d'époque. Non repris : lignes sans modèle antérieur à 2011,
  245/40 R18 et 225/50 R17 hiver (gammes différentes d'un prospectus à l'autre), TT « FY » (code douteux).
- Nissan GT-R R35 : communiqué Bridgestone du 22/11/2007 (tyrepress, Modern Tire Dealer, European Rubber Journal) ;
  Mitsubishi Lancer Evolution X : communiqué Yokohama de janvier 2008 (Tire Review, The Auto Channel, tyrepress).
- Subaru Impreza WRX STI 2008 : communiqué Dunlop / Goodyear du 03/01/2008 (The Auto Channel, Modern Tire Dealer),
  SP Sport 01 aussi annoncé pour l'Europe (tyrepress, 11/2008).
- 2010-2020, BMW Série 3 F30/F31/F35 (f30so.pdf, Stand 12/15), Série 5 F10/F11/F18 (f10so.pdf, Stand 08/15), Série 1 /
  Série 2 F20-F23 (f20so.pdf, Stand 03/15) : listes BMW AG, mêmes conventions. Non repris : lignes « production locale
  Chine », « Dunlop SP Sport GT » et « Ventus Prime² A » (noms douteux), Cinturato P7 * MO 245/45 R 18 100 Y.
- 2010-2020, BMW Série 4 F32/F33/F36 (f32so.pdf, Stand 12/15 : seules les lignes 17" sont lisibles), Série 3 GT F34
  (f34so2669305.pdf, Stand 10/13), Série 6 F12/F13/F06 (f12so.pdf, Stand 04/12 ; ligne 225/55 R 17 « Japon » non reprise).
- 2010-2020, BMW X3 / X4 F25/F26 (f25so.pdf, Stand 06/15), X5 / X6 F15/F16 (f15so.pdf, Stand 06/15), X1 F48 (f48so.pdf,
  Stand 10/15 ; la variante « K1 » du Cinturato P7 run flat n'est pas distinguée).
- 2010-2020, BMW Série 7 G11/G12 (g11so.pdf, Stand 06/16), Mini F55/F56/F57 (f56so.pdf, Stand 03/15), Mini Clubman F54
  (f54so.pdf, Stand 07/16) : suffixes GRNX / S1 non repris dans le nom ; « (RSC) » seul = Run Flat.
- 2010-2020, Mini Countryman F60 (f60so.pdf, Stand 02/17), Countryman / Paceman R60/R61 (r60so.pdf, Stand 02/14),
  BMW Série 5 G30/G31/G38 (g30so.pdf, Stand 02/17 : seuls les Pilot Super Sport au marquage * seul ; les 14 autres lignes
  portent le double marquage * MO / * MOE et ne sont pas reprises). Non repris : R60 225/40 R 19 « 89V/W ».
- 2010-2020, BMW Série 2 Active Tourer / Gran Tourer F45/F46 (f45so.pdf, Stand 05/16), i3 I01 (i01so.pdf, Stand 02/16),
  i8 I12 (i12so.pdf, Stand 05/14 ; Potenza S001 II en 215/45 R 20 non repris, rattachement incertain).
- 2010-2020, Audi (A1 8X, A3 8V, A4 F4, A5 F5, A6 4G / 4A, A7 4G, Q2 GA, Q5 FY, Q7 4M) : mêmes prospectus Audi Zentrum
  Ingolstadt (été 2019, hiver 2018) ; pneus de remplacement AO / RO1 ; « NCS » non repris dans le nom. Non repris : P Zero AO 255/35 R 20
  (A6 4G, fusionnerait avec le P Zero J Jaguar) et Ventus S1 evo 2 RO1 245/35 R 19 (fusionnerait avec la version AO).
- 2010-2020, Maserati Ghibli (2013-), Quattroporte (2013-), Levante (2016-) : même brochure Maserati Suisse / Pirelli
  (2019), été ; hiver pour la seule Quattroporte. Non repris : hiver Ghibli / Levante / GranTurismo et toutes saisons
  Levante (titres empilés, rattachement incertain), GranTurismo 2018 (aucune ligne été).
- 2010-2020, communiqués : Yokohama (Subaru WRX STI 2017, Modern Tire Dealer ;
  Subaru Impreza 2016, Modern Tire Dealer), Hankook (Audi RS 5 Coupé, 06/09/2017, et RS 4 Avant, 08/02/2018, hankooktire.com ;
  marquage constructeur non indiqué par Hankook).
- 2010-2020, communiqués (suite) : Yokohama (y-yokohama.com : Lexus IS 16/05/2013, BMW X3 / X4 30/04/2020, Mercedes-AMG
  GLE 53 / GLE 63 / GLS 63 2020, GLB 35 06/04/2021 ; MarkLines : Toyota Esquire 30/10/2014 ; AutoTechInsight : Mazda3
  29/05/2019), Hankook (BMW X3 G01, 31/05/2018). Marquages constructeur (*, MO) non indiqués par les communiqués.
- 2020-2026, communiqués Yokohama (y-yokohama.com/release) : Mercedes-AMG CLE 53 Coupé (29/03/2024), BMW iX3 G08
  (05/04/2021, étoile), Mazda CX-90 (27/07/2023), Mazda CX-60 (06/10/2022), Lexus RX (02/12/2022).
Repassage Volkswagen (23/12/2026) : communiqué Continental du 27/02/2025 (ID.7, EcoContact 7 S ContiSeal en 21") ; communiqué
Continental du 11/07/2022 repris par Tyrepress (ID. Buzz, EcoContact 6 Q, 4 tailles) ; communiqué Hankook du 15/02/2023
(ID. Buzz, Ventus S1 evo 3 ev HL en 21", avant / arrière, hors Cargo ; taille 18" non lue : non reprise).
Non repris faute d'indices : autres montes Hankook du catalogue 2025 (Porsche Boxster, Cayenne, Macan, Taycan, Panamera
19 et 20" : gammes absentes des tableaux de dimensions ; Tesla Model 3 Kinergy GT 235/45R18 : 94V ou 94H selon la ligne) ; Hankook Ventus evo SUV des VW Tiguan / Tayron ; Nexen Kia Seltos, Sorento Hybrid 2027,
Hyundai Grandeur.
Non repris faute de dimension publiée : Honda Super-ONE (Advan Fleva V701), Subaru Uncharted (Dunlop SP Sport Maxx 060
et e. Sport Maxx), Toyota Hilux Travo (Grandtrek A/T31, dimension tronquée), Lexus LX (Grandtrek H/T31), Toyota Crown
(SP Sport Maxx 055), Nissan Serena e-POWER (Enasave EC350+), Subaru Outback 2025 (Grandtrek PT20).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine", "ND0": "Monte d'origine Porsche ND0", "*": "* (BMW)", "MC": "MC (McLaren)", "MC1": "MC1 (McLaren)", "MGT": "MGT (Maserati)",
                 "MGT1": "MGT1 (Maserati)", "MGT2": "MGT2 (Maserati)",
                 "J": "J (Jaguar)", "JRS": "JRS (Jaguar)", "AR": "AR (Alfa Romeo)", "LR": "LR (Land Rover)",
                 "T0": "T0 (Tesla)", "VOL": "VOL (Volvo)", "LTS": "LTS (Lotus)", "FR": "FR (Ford)",
                 "AO": "AO (Audi)", "RO1": "RO1 (Audi Sport)", "AO1": "AO1 (Audi)",
                 "HN": "HN (Hyundai N)", "LM2": "LM2 (Lucid)", "POL": "POL (Polestar)", "ALPINA": "ALP (Alpina)"}

LISTE = """
Mazda CX-5 (2026-, Japon et Europe) | YOKOHAMA | Advan V61 | 225/65 R 17 102 V | ete |
Mazda CX-5 (2026-, Amérique du Nord) | YOKOHAMA | Geolandar X-CV | 225/65 R 17 102 H | ete |
Mazda CX-5 (2026-, Amérique du Nord) | TOYO | Open Country H/T | 225/55 R 19 99 V | ete |
Nissan Fairlady Z (restylée 2026, Japon) | YOKOHAMA | Advan Sport V107 | 245/45 R 18 100 W XL | ete |
Toyota Wildlander (Chine, 2025-) | YOKOHAMA | Advan V61 | 235/60 R 18 103 H | ete |
Toyota bZ (2026, Amérique du Nord) | YOKOHAMA | Geolandar X-CV | 235/50 R 20 100 V | ete |
BMW iX3 (2026-, avant) | YOKOHAMA | Advan Sport V107 | 255/40 R 21 102 Y XL | ete |
BMW iX3 (2026-, arrière) | YOKOHAMA | Advan Sport V107 | 275/40 R 21 107 Y XL | ete |
Toyota GR Yaris (Moyen-Orient, 2025-) | YOKOHAMA | Advan Sport ZPS | 225/40 R 18 88 Y RF | ete |
Subaru Trailseeker (Japon et Europe) | YOKOHAMA | Advan V61 | 235/60 R 18 103 H | ete |
Subaru Trailseeker (Amérique du Nord) | YOKOHAMA | Geolandar X-CV | 235/50 R 20 100 V | ete |
Toyota Sienta (2022-) | DUNLOP | Enasave EC300+ | 185/65 R 15 88 S | ete |
Lexus RX (4e gén., 2015-) | DUNLOP | SP Sport Maxx 050 | 235/65 R 18 106 V | ete |
Lexus RX (4e gén., 2015-) | DUNLOP | SP Sport Maxx 050 | 235/55 R 20 102 V | ete |
Porsche Panamera (972, 2026, avant, jantes 21") | HANKOOK | Ventus S1 evo Z | 275/35 ZR 21 103 Y XL | ete | ND0
Porsche Panamera (972, 2026, arrière, jantes 21") | HANKOOK | Ventus S1 evo Z | 325/30 ZR 21 108 Y XL | ete | ND0
McLaren 720S / 765LT / 750S (avant, pneu marqué MC) | PIRELLI | P Zero (PZ4) | 245/35 ZR 19 93 Y XL | ete | MC
McLaren 720S / 765LT / 750S (avant, pneu marqué MC) | PIRELLI | P Zero Corsa (PZC4) | 245/35 ZR 19 93 Y XL | ete | MC
McLaren 720S / 765LT / 750S (avant, pneu marqué MC) | PIRELLI | Winter Sottozero Serie II | 245/35 R 19 93 W XL | hiver | MC
McLaren 720S / 765LT / 750S (arrière, pneu marqué MC) | PIRELLI | P Zero (PZ4) | 305/30 ZR 20 103 Y XL | ete | MC
McLaren 720S / 765LT / 750S (arrière, pneu marqué MC) | PIRELLI | P Zero Corsa (PZC4) | 305/30 ZR 20 103 Y XL | ete | MC
McLaren 720S / 765LT / 750S (arrière, pneu marqué MC) | PIRELLI | Winter Sottozero Serie II | 305/30 R 20 103 W XL | hiver | MC
McLaren 12C / 650S (arrière, pneu marqué MC1) | PIRELLI | P Zero | 305/30 ZR 20 99 Y | ete | MC1
McLaren GT / GTS (avant, pneu marqué MC) | PIRELLI | P Zero (PZ4) | 225/35 ZR 20 90 Y XL | ete | MC
McLaren GT / GTS (avant, pneu marqué MC) | PIRELLI | P Zero Winter | 225/35 R 20 90 W XL | hiver | MC
McLaren GT / GTS (arrière, pneu marqué MC) | PIRELLI | P Zero (PZ4) | 295/30 ZR 21 102 Y XL | ete | MC
McLaren GT / GTS (arrière, pneu marqué MC) | PIRELLI | P Zero Winter | 295/30 R 21 102 W XL | hiver | MC
McLaren 570S / 600LT (avant, pneu marqué MC) | PIRELLI | P Zero Corsa (PZC4) | 225/35 ZR 19 88 Y XL | ete | MC
McLaren 570S / 600LT (arrière, pneu marqué MC) | PIRELLI | P Zero Corsa (PZC4) | 285/35 ZR 20 104 Y XL | ete | MC
Maserati (pneu marqué MGT, modèle non précisé par Pirelli) | PIRELLI | P Zero (PZ4) | 245/35 ZR 20 95 Y XL | ete | MGT
Maserati Ghibli / Quattroporte (avant, jantes 20") | PIRELLI | P Zero (PZ4) | 245/40 ZR 20 99 Y XL | ete | MGT
Maserati Ghibli / Quattroporte (avant, jantes 20") | PIRELLI | Winter Sottozero 3 | 245/40 R 20 99 W XL | hiver | MGT
Maserati Ghibli / Quattroporte (arrière, jantes 20") | PIRELLI | P Zero (PZ4) | 285/35 ZR 20 104 Y XL | ete | MGT
Maserati Ghibli / Quattroporte (arrière, jantes 20") | PIRELLI | P Zero (PZ4) | 285/35 ZR 20 100 Y | ete | MGT
Maserati Ghibli / Quattroporte (arrière, jantes 20") | PIRELLI | Winter Sottozero 3 | 285/35 R 20 100 W | hiver | MGT
Maserati Levante (avant, jantes 21") | PIRELLI | P Zero (PZ4) | 265/40 ZR 21 105 Y XL | ete | MGT1
Maserati Levante (avant, jantes 21") | PIRELLI | Scorpion Verde All Season | 265/40 R 21 105 W XL | 4saisons | MGT
Maserati Levante (avant, jantes 21") | PIRELLI | Scorpion Winter | 265/40 R 21 105 V XL | hiver | MGT
Maserati Levante (arrière, jantes 21") | PIRELLI | P Zero (PZ4) | 295/35 ZR 21 107 Y XL | ete | MGT1
Maserati Levante (arrière, jantes 21") | PIRELLI | P Zero (PZ4) | 295/35 R 21 107 W XL | ete | MGT
Maserati Levante (arrière, jantes 21") | PIRELLI | P Zero (PZ4) | 295/35 R 21 107 W XL | ete | MGT2
Maserati Levante (arrière, jantes 21") | PIRELLI | Scorpion Verde All Season | 295/35 R 21 107 W XL | 4saisons | MGT
Maserati Levante (arrière, jantes 21") | PIRELLI | Scorpion Winter | 295/35 R 21 107 V XL | hiver | MGT
Jaguar F-Type (avant, jantes 20") | PIRELLI | P Zero (PZ4) | 255/35 R 20 97 Y XL | ete | J
Jaguar F-Type (avant, jantes 20") | PIRELLI | P Zero | 255/35 ZR 20 97 Y XL | ete | J
Jaguar F-Type (avant, jantes 20", pneu marqué JRS) | PIRELLI | P Zero | 255/35 ZR 20 97 Y XL | ete | JRS
Jaguar F-Type (avant, jantes 20") | PIRELLI | Winter Sottozero 3 | 255/35 R 20 97 W XL | hiver | J
Jaguar F-Type (arrière, jantes 20") | PIRELLI | P Zero | 295/30 ZR 20 101 Y XL | ete | J
Jaguar F-Type (arrière, jantes 20") | PIRELLI | Winter Sottozero 3 | 295/30 R 20 101 W XL | hiver | J
Alfa Romeo Stelvio (avant, jantes 20") | PIRELLI | P Zero (PZ4) | 255/45 R 20 101 Y | ete | AR
Alfa Romeo Stelvio (avant, jantes 20") | PIRELLI | Scorpion Zero All Season | 255/45 R 20 105 Y XL | 4saisons | AR
Alfa Romeo Stelvio (avant, jantes 20") | PIRELLI | Scorpion Winter | 255/45 R 20 101 W | hiver | AR
Alfa Romeo Stelvio (arrière, jantes 20") | PIRELLI | P Zero (PZ4) | 285/40 R 20 104 Y | ete | AR
Alfa Romeo Stelvio (arrière, jantes 20") | PIRELLI | Scorpion Zero All Season | 285/40 R 20 108 Y XL | 4saisons | AR
Alfa Romeo Stelvio (arrière, jantes 20") | PIRELLI | Scorpion Winter | 285/40 R 20 104 W | hiver | AR
Range Rover / Range Rover Sport (jantes 23") | PIRELLI | Scorpion MS | 285/40 R 23 115 Y XL | 4saisons | LR
Range Rover / Range Rover Sport (jantes 23") | PIRELLI | Scorpion Zero All Season | 285/40 R 23 111 Y XL | 4saisons | LR
Range Rover / Range Rover Sport (jantes 23") | PIRELLI | Scorpion Winter 2 | 285/40 R 23 115 V XL | hiver | LR
Range Rover / Discovery (jantes 21") | PIRELLI | Scorpion Zero All Season | 275/45 R 21 110 W XL | 4saisons | LR
Range Rover / Discovery (jantes 21") | PIRELLI | Scorpion Zero All Season | 275/45 R 21 110 Y XL | 4saisons | LR
Range Rover / Discovery (jantes 21") | PIRELLI | Scorpion Verde All Season | 275/45 R 21 110 W XL | 4saisons | LR
Range Rover / Discovery (jantes 21") | PIRELLI | Scorpion Verde All Season | 275/45 R 21 110 Y XL | 4saisons | LR
Range Rover Sport (L494, jantes 22") | PIRELLI | P Zero | 275/40 R 22 108 Y XL | ete | LR
Range Rover Sport (L494, jantes 22") | PIRELLI | Scorpion Zero All Season | 275/40 R 22 108 Y XL | 4saisons | LR
Range Rover Sport (L494, jantes 22") | PIRELLI | Scorpion Verde All Season | 275/40 R 22 108 Y XL | 4saisons | LR
Range Rover (jantes 22") | PIRELLI | P Zero (PZ4) | 285/45 R 22 114 Y XL | ete | LR
Range Rover (jantes 22") | PIRELLI | Scorpion Zero All Season | 285/45 R 22 114 Y XL | 4saisons | LR
Range Rover (jantes 22") | PIRELLI | Scorpion Winter | 285/45 R 22 114 V XL | hiver | LR
Tesla Model X (avant, jantes 22") | PIRELLI | Scorpion Zero All Season | 265/35 R 22 102 Y XL | 4saisons | T0
Tesla Model X (arrière, jantes 22") | PIRELLI | Scorpion Zero All Season | 285/35 R 22 106 Y XL | 4saisons | T0
Volvo XC90 (jantes 22") | PIRELLI | P Zero (PZ4) | 275/35 R 22 104 W XL | ete | VOL
Volvo XC90 (jantes 22") | PIRELLI | Scorpion Verde | 275/35 R 22 104 W XL | ete | VOL
Volvo XC90 (jantes 21") | PIRELLI | Scorpion Verde All Season | 275/40 R 21 107 V XL | 4saisons | VOL
Volvo XC90 (jantes 21") | PIRELLI | Cinturato All Season SF2 | 275/40 R 21 107 V XL | 4saisons | VOL
Volvo XC60 (jantes 21") | PIRELLI | P Zero (PZ4) | 255/40 R 21 102 V XL | ete | VOL
Lotus Eletre (avant, jantes 22") | PIRELLI | P Zero (PZ4) | 275/40 R 22 107 Y XL | ete | LTS
Lotus Eletre (avant, jantes 22") | PIRELLI | P Zero E | 275/40 R 22 107 Y XL | ete | LTS
Lotus Eletre (avant, jantes 22") | PIRELLI | P Zero Corsa (PZC4) | 275/40 R 22 107 Y XL | ete | LTS
Lotus Eletre (avant, jantes 22") | PIRELLI | Scorpion Winter | 275/40 R 22 107 V XL | hiver | LTS
Lotus Eletre (arrière, jantes 22") | PIRELLI | P Zero (PZ4) | 315/35 R 22 111 Y XL | ete | LTS
Lotus Eletre (arrière, jantes 22") | PIRELLI | P Zero E | 315/35 R 22 111 Y XL | ete | LTS
Lotus Eletre (arrière, jantes 22") | PIRELLI | P Zero Corsa (PZC4) | 315/35 R 22 111 Y XL | ete | LTS
Lotus Eletre (arrière, jantes 22") | PIRELLI | Scorpion Winter | 315/35 R 22 111 V XL | hiver | LTS
Ford (avant, pneu marqué FR, modèle non précisé par Pirelli) | PIRELLI | P Zero R | 305/30 ZR 20 103 Y XL | ete | FR
Ford (arrière, pneu marqué FR, modèle non précisé par Pirelli) | PIRELLI | P Zero R | 315/30 ZR 20 104 Y XL | ete | FR
Hyundai IONIQ 5 N | PIRELLI | P Zero Corsa (PZC4) | 275/35 ZR 21 103 Y XL | ete | HN
Hyundai IONIQ 5 N | PIRELLI | Winter Sottozero 3 | 275/35 R 21 103 V XL | hiver | HN
Lucid Air (avant, jantes 21") | PIRELLI | P Zero (PZ4) | 245/35 R 21 99 Y XL | ete | LM2
Lucid Air (arrière, jantes 21") | PIRELLI | P Zero (PZ4) | 265/35 R 21 103 Y XL | ete | LM2
Polestar (pneu marqué POL, modèle non précisé par Pirelli) | PIRELLI | P Zero (PZ4) | 245/35 ZR 21 99 Y XL | ete | POL
Volvo (pneu marqué VOL, modèle non précisé par Pirelli) | PIRELLI | P Zero (PZ4) | 245/35 R 21 96 Y XL | ete | VOL
Maserati (pneu marqué MGT, modèle non précisé par Pirelli) | PIRELLI | P Zero (PZ4) | 245/35 ZR 21 96 Y XL | ete | MGT
Maserati (pneu marqué MGT, modèle non précisé par Pirelli) | PIRELLI | Winter Sottozero 3 | 245/35 R 21 96 W XL | hiver | MGT
BMW Alpina (pneu marqué ALP, modèle non précisé par Pirelli) | PIRELLI | P Zero (PZ4) | 245/35 ZR 21 96 Y XL | ete | ALPINA
Tesla Model Y (2023-2024, avant, jantes 21") | HANKOOK | iON evo AS SUV | 255/35 R 21 98 W XL | 4saisons |
Tesla Model Y (2023-2024, arrière, jantes 21") | HANKOOK | iON evo AS SUV | 275/35 R 21 103 W XL | 4saisons |
Tesla Model 3 (2021-, jantes 18") | HANKOOK | Ventus S1 AS | 235/45 R 18 98 V XL | 4saisons |
Porsche Cayenne (2023-, jantes 20", avant) | HANKOOK | Winter i*cept evo3 X | 255/55 R 20 110 V XL | hiver |
Volkswagen Jetta (2019-) | FALKEN | Sincera SN250A A/S | 205/60 R 16 92 H | 4saisons |
Volkswagen Jetta (2019-) | FALKEN | Sincera SN250A A/S | 205/55 R 17 91 H | 4saisons |
Volkswagen Golf Alltrack (2017-) | FALKEN | Sincera SN250A A/S | 205/55 R 17 95 H XL | 4saisons |
Nissan Altima (2019-) | FALKEN | Sincera SN250A A/S | 215/60 R 16 95 H | 4saisons |
Mitsubishi Eclipse Cross (2018-) | FALKEN | Sincera SN250A A/S | 215/70 R 16 99 H | 4saisons |
Nissan Rogue Sport (2017-) | FALKEN | Sincera SN250A A/S | 215/60 R 17 96 H | 4saisons |
Volkswagen Passat (2019-) | FALKEN | Sincera SN250A A/S | 215/60 R 16 95 T | 4saisons |
Volkswagen Passat (2019-) | FALKEN | Sincera SN250A A/S | 215/55 R 17 94 H | 4saisons |
Volkswagen Passat (2019-) | FALKEN | Sincera SN250A A/S | 235/45 R 18 94 H | 4saisons |
Volkswagen Passat (2019-) | FALKEN | Sincera SN250A A/S | 235/40 R 19 92 H | 4saisons |
Porsche Macan (2019-, avant, Amérique du Nord) | FALKEN | Azenis FK510A SUV | 235/60 R 18 103 W | ete |
Porsche Macan (2019-, arrière, Amérique du Nord) | FALKEN | Azenis FK510A SUV | 255/55 R 18 105 W | ete |
BMW i3 (NA0, 2026-) | CONTINENTAL | EcoContact 7 | 245/45 R 19 102 W XL | ete | *
BMW i3 (NA0, 2026-, arrière en monte décalée) | CONTINENTAL | EcoContact 7 | 255/45 R 19 104 W XL | ete | *
BMW i3 (NA0, 2026-) | CONTINENTAL | EcoContact 7 | 245/45 R 19 102 Y XL | ete | *
BMW i3 (NA0, 2026-, avant) | CONTINENTAL | SportContact 7 | 245/40 R 20 99 Y XL | ete | *
BMW i3 (NA0, 2026-, arrière) | CONTINENTAL | SportContact 7 | 265/40 R 20 104 Y XL | ete | *
BMW i3 (NA0, 2026-, États-Unis) | CONTINENTAL | ProContact GX | 245/45 R 19 102 H XL | 4saisons | *
BMW i3 (NA0, 2026-, États-Unis) | CONTINENTAL | ProContact GX | 245/40 R 20 99 H XL | 4saisons | *
BMW i3 (NA0, 2026-) | CONTINENTAL | WinterContact 8 S | 245/45 R 19 102 H XL | hiver | *
BMW i3 (NA0, 2026-, arrière en monte décalée) | CONTINENTAL | WinterContact 8 S | 255/45 R 19 104 H XL | hiver | *
BMW i3 (NA0, 2026-) | CONTINENTAL | WinterContact 8 S | 245/40 R 20 99 H XL | hiver | *
Maserati Quattroporte (2004–2013, avant, jantes 18") | PIRELLI | P Zero Rosso Direzionale | 245/45 ZR 18 100 Y XL | ete |
Maserati Quattroporte (2004–2013, arrière, jantes 18") | PIRELLI | P Zero Rosso | 285/40 ZR 18 101 Y | ete |
Maserati Quattroporte (2004–2013, avant, jantes 19") | PIRELLI | P Zero Rosso Direzionale | 245/40 ZR 19 98 Y XL | ete |
Maserati Quattroporte (2004–2013, arrière, jantes 19") | PIRELLI | P Zero Rosso | 285/35 ZR 19 99 Y | ete |
Maserati Quattroporte (2004–2013, avant, jantes 20") | PIRELLI | P Zero | 245/35 ZR 20 95 Y XL | ete |
Maserati Quattroporte (2004–2013, arrière, jantes 20") | PIRELLI | P Zero | 285/30 ZR 20 99 Y XL | ete |
Maserati GranTurismo / GranCabrio (2007–, avant, jantes 19") | PIRELLI | P Zero | 245/40 ZR 19 94 Y | ete |
Maserati GranTurismo / GranCabrio (2007–, arrière, jantes 19") | PIRELLI | P Zero | 285/40 ZR 19 103 Y | ete |
Maserati GranTurismo / GranCabrio (2007–, avant, jantes 20") | PIRELLI | P Zero | 245/35 ZR 20 95 Y XL | ete |
Maserati GranTurismo / GranCabrio (2007–, arrière, jantes 20") | PIRELLI | P Zero | 285/35 ZR 20 100 Y | ete |
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Turanza ER300 Run Flat | 205/55 R 16 91 H R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiPremiumContact Run Flat | 205/55 R 16 91 H R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiPremiumContact 2 Run Flat | 205/55 R 16 91 H R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Pilot Primacy Run Flat | 205/55 R 16 91 H R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Pilot Primacy HP Run Flat | 205/55 R 16 91 H R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Turanza ER300 I Run Flat | 205/55 R 16 91 H R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Turanza ER300 Run Flat | 205/55 R 16 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiPremiumContact Run Flat | 205/55 R 16 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiPremiumContact 2 Run Flat | 205/55 R 16 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Pilot Primacy Run Flat | 205/55 R 16 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Pilot Primacy HP Run Flat | 205/55 R 16 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Turanza ER300 I Run Flat | 205/55 R 16 91 V R-F | ete | *
BMW Série 3 (E90/E91) | BRIDGESTONE | Turanza ER300 | 205/55 R 16 91 V | ete | *
BMW Série 3 (E90/E91) | CONTINENTAL | ContiPremiumContact 2 | 205/55 R 16 91 V | ete | *
BMW Série 3 (E90/E91) | MICHELIN | Energy Saver | 205/55 R 16 91 V | ete | *
BMW Série 3 (E90/E91) | PIRELLI | Cinturato P7 | 205/55 R 16 91 V | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Turanza ER300 Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiPremiumContact Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiPremiumContact 2 Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Pilot Primacy Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Pilot Primacy HP Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Turanza ER300 I Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 3 (E90/E91) | BRIDGESTONE | Turanza ER300 | 205/55 R 16 91 W | ete | *
BMW Série 3 (E90/E91) | MICHELIN | Energy Saver | 205/55 R 16 91 W | ete | *
BMW Série 3 (E90/E91) | PIRELLI | Cinturato P7 | 205/55 R 16 91 W | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050 Run Flat | 225/50 R 16 92 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050 I Run Flat | 225/50 R 16 92 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | Cinturato P7 | 225/50 R 16 92 V | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050 I Run Flat | 225/50 R 16 92 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | Cinturato P7 | 225/50 R 16 92 W | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A II Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A I Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | Eufori@ Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | P Zero Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiSportContact 2 Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A Ecopia Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiSportContact 3 E Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | DUNLOP | SP Sport 01A Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A II Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A I Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | Eufori@ Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | P Zero Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiSportContact 2 Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A Ecopia Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiSportContact 3 E Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | DUNLOP | SP Sport 01A Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A II Run Flat | 225/45 R 17 91 Y R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A I Run Flat | 225/45 R 17 91 Y R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | Eufori@ Run Flat | 225/45 R 17 91 Y R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | P Zero Run Flat | 225/45 R 17 91 Y R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A Ecopia Run Flat | 225/45 R 17 91 Y R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiSportContact 3 E Run Flat | 225/45 R 17 91 Y R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | DUNLOP | SP Sport 01A Run Flat | 225/45 R 17 91 Y R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 17 91 Y R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A II Run Flat | 255/40 R 17 94 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A I Run Flat | 255/40 R 17 94 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | Eufori@ Run Flat | 255/40 R 17 94 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | P Zero Run Flat | 255/40 R 17 94 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiSportContact 2 Run Flat | 255/40 R 17 94 V R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A II Run Flat | 255/40 R 17 94 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A I Run Flat | 255/40 R 17 94 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | Eufori@ Run Flat | 255/40 R 17 94 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | P Zero Run Flat | 255/40 R 17 94 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiSportContact 2 Run Flat | 255/40 R 17 94 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A Run Flat | 225/40 R 18 88 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A I Run Flat | 225/40 R 18 88 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Pilot Sport PS2 Run Flat | 225/40 R 18 88 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A I Run Flat | 225/40 R 18 88 Y R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Pilot Sport PS2 Run Flat | 225/40 R 18 88 Y R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A Run Flat | 255/35 R 18 90 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A I Run Flat | 255/35 R 18 90 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Pilot Sport PS2 Run Flat | 255/35 R 18 90 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A I Run Flat | 255/35 R 18 90 Y R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Pilot Sport PS2 Run Flat | 255/35 R 18 90 Y R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A Run Flat | 225/35 R 19 88 Y XL R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | P Zero Run Flat | 225/35 R 19 88 Y XL R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Potenza RE050A Run Flat | 255/30 R 19 91 Y XL R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | P Zero Run Flat | 255/30 R 19 91 Y XL R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 | 195/55 R 16 87 H | ete | *
BMW Série 1 (E81/E82/E87/E88) | CONTINENTAL | ContiPremiumContact 2 | 195/55 R 16 87 H | ete | *
BMW Série 1 (E81/E82/E87/E88) | MICHELIN | Energy Saver | 195/55 R 16 87 H | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 Run Flat | 195/55 R 16 87 H R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 A Run Flat | 195/55 R 16 87 H R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Eufori@ Run Flat | 195/55 R 16 87 H R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Cinturato P1 Run Flat | 195/55 R 16 87 H R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 I Run Flat | 195/55 R 16 87 H R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 | 195/55 R 16 87 V | ete | *
BMW Série 1 (E81/E82/E87/E88) | CONTINENTAL | ContiPremiumContact 2 | 195/55 R 16 87 V | ete | *
BMW Série 1 (E81/E82/E87/E88) | MICHELIN | Energy Saver | 195/55 R 16 87 V | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 Run Flat | 195/55 R 16 87 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 A Run Flat | 195/55 R 16 87 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Eufori@ Run Flat | 195/55 R 16 87 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Cinturato P1 Run Flat | 195/55 R 16 87 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 I Run Flat | 195/55 R 16 87 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | DUNLOP | SP Sport Maxx TT Run Flat | 195/55 R 16 87 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 Run Flat | 205/55 R 16 91 H R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | CONTINENTAL | ContiPremiumContact Run Flat | 205/55 R 16 91 H R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | CONTINENTAL | ContiPremiumContact 2 Run Flat | 205/55 R 16 91 H R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | MICHELIN | Pilot Primacy Run Flat | 205/55 R 16 91 H R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | MICHELIN | Pilot Primacy HP Run Flat | 205/55 R 16 91 H R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 I Run Flat | 205/55 R 16 91 H R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 Run Flat | 205/55 R 16 91 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | CONTINENTAL | ContiPremiumContact Run Flat | 205/55 R 16 91 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | CONTINENTAL | ContiPremiumContact 2 Run Flat | 205/55 R 16 91 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | MICHELIN | Pilot Primacy Run Flat | 205/55 R 16 91 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | MICHELIN | Pilot Primacy HP Run Flat | 205/55 R 16 91 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 I Run Flat | 205/55 R 16 91 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 | 205/55 R 16 91 V | ete | *
BMW Série 1 (E81/E82/E87/E88) | CONTINENTAL | ContiPremiumContact 2 | 205/55 R 16 91 V | ete | *
BMW Série 1 (E81/E82/E87/E88) | MICHELIN | Energy Saver | 205/55 R 16 91 V | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Cinturato P7 | 205/55 R 16 91 V | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | CONTINENTAL | ContiPremiumContact Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | CONTINENTAL | ContiPremiumContact 2 Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | MICHELIN | Pilot Primacy Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | MICHELIN | Pilot Primacy HP Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 I Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Turanza ER300 | 205/55 R 16 91 W | ete | *
BMW Série 1 (E81/E82/E87/E88) | MICHELIN | Energy Saver | 205/55 R 16 91 W | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Cinturato P7 | 205/55 R 16 91 W | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Potenza RE050A I Run Flat | 205/50 R 17 89 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 A Run Flat | 205/50 R 17 89 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Eufori@ Run Flat | 205/50 R 17 89 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Cinturato P7 Run Flat | 205/50 R 17 89 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Potenza RE050A I Run Flat | 205/50 R 17 89 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 A Run Flat | 205/50 R 17 89 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Eufori@ Run Flat | 205/50 R 17 89 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | P Zero Run Flat | 205/50 R 17 89 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Potenza RE050A Run Flat | 205/50 R 17 89 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 Run Flat | 205/50 R 17 89 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Cinturato P7 Run Flat | 205/50 R 17 89 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | EfficientGrip Run Flat | 205/50 R 17 89 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Potenza RE050A I Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 A Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Eufori@ Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | P Zero Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Potenza RE050A I Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 A Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Eufori@ Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | P Zero Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 Run Flat | 205/45 R 18 86 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 Run Flat | 205/45 R 18 86 Y R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Potenza RE050A Run Flat | 215/40 R 18 85 Y R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | DUNLOP | SP Sport 01 Run Flat | 215/40 R 18 85 Y R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 Run Flat | 225/40 R 18 88 W R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | GOODYEAR | Eagle NCT5 Run Flat | 225/40 R 18 88 Y R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | BRIDGESTONE | Potenza RE050A Run Flat | 245/35 R 18 88 Y R-F | ete | *
BMW Série 1 (E81/E82/E87/E88) | DUNLOP | SP Sport 01 Run Flat | 245/35 R 18 88 Y R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport 01 Run Flat | 255/55 R 18 109 H XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | CONTINENTAL | ContiSportContact 5 Run Flat | 255/55 R 18 109 H XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport 01 Run Flat | 255/55 R 18 109 V XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | CONTINENTAL | ContiSportContact 5 Run Flat | 255/55 R 18 109 V XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | GOODYEAR | Eagle F1 Asymmetric SUV Run Flat | 255/55 R 18 109 V XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | MICHELIN | Latitude Sport 3 Run Flat | 255/55 R 18 109 V XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | BRIDGESTONE | Dueler H/P Sport Run Flat | 255/50 R 19 107 V XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | GOODYEAR | Excellence Run Flat | 255/50 R 19 107 V XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | BRIDGESTONE | Dueler H/P Sport Run Flat | 255/50 R 19 107 W XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | GOODYEAR | Excellence Run Flat | 255/50 R 19 107 W XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | BRIDGESTONE | Dueler H/P Sport Run Flat | 285/45 R 19 111 V XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | GOODYEAR | Excellence Run Flat | 285/45 R 19 111 V XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | BRIDGESTONE | Dueler H/P Sport Run Flat | 285/45 R 19 111 W XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | GOODYEAR | Excellence Run Flat | 285/45 R 19 111 W XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | BRIDGESTONE | Dueler H/P Sport Run Flat | 275/40 R 20 106 W XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport Maxx Run Flat | 275/40 R 20 106 W XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport Maxx GT Run Flat | 275/40 R 20 106 W XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | BRIDGESTONE | Dueler H/P Sport Run Flat | 275/40 R 20 106 Y XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport Maxx Run Flat | 275/40 R 20 106 Y XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | BRIDGESTONE | Dueler H/P Sport Run Flat | 315/35 R 20 110 W XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport Maxx Run Flat | 315/35 R 20 110 W XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport Maxx GT Run Flat | 315/35 R 20 110 W XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | BRIDGESTONE | Dueler H/P Sport Run Flat | 315/35 R 20 110 Y XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport Maxx Run Flat | 315/35 R 20 110 Y XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport Maxx Run Flat | 285/35 R 21 105 W XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport Maxx Run Flat | 285/35 R 21 105 Y XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | PIRELLI | P Zero Run Flat | 285/35 R 21 105 Y XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport Maxx GT Run Flat | 285/35 R 21 105 Y XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport Maxx Run Flat | 325/30 R 21 108 W XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport Maxx Run Flat | 325/30 R 21 108 Y XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | PIRELLI | P Zero Run Flat | 325/30 R 21 108 Y XL R-F | ete | *
BMW X5 / X6 (E70/E71/E72) | DUNLOP | SP Sport Maxx GT Run Flat | 325/30 R 21 108 Y XL R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A I Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A Ecopia Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Z4 (E89) | CONTINENTAL | ContiSportContact 3 E Run Flat | 225/45 R 17 91 V R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A I Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A Ecopia Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Z4 (E89) | CONTINENTAL | ContiSportContact 3 E Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A II Run Flat | 255/40 R 17 94 V R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A I Run Flat | 255/40 R 17 94 V R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A II Run Flat | 255/40 R 17 94 W R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A I Run Flat | 255/40 R 17 94 W R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A Run Flat | 225/40 R 18 88 W R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A I Run Flat | 225/40 R 18 88 W R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A Run Flat | 255/35 R 18 90 W R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A I Run Flat | 255/35 R 18 90 W R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A Run Flat | 225/35 R 19 88 Y XL R-F | ete | *
BMW Z4 (E89) | BRIDGESTONE | Potenza RE050A Run Flat | 255/30 R 19 91 Y XL R-F | ete | *
Mini (R55/R56/R57/R58/R59) | CONTINENTAL | ContiPremiumContact 2 | 175/65 R 15 84 H | ete | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | SP Sport 01 | 175/65 R 15 84 H | ete | *
Mini (R55/R56/R57/R58/R59) | MICHELIN | Energy Saver | 175/65 R 15 84 H | ete | *
Mini (R55/R56/R57/R58/R59) | MICHELIN | Energy E3A | 175/65 R 15 84 H | ete | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | Sport BluResponse | 175/65 R 15 84 H | ete | *
Mini (R55/R56/R57/R58/R59) | BRIDGESTONE | Turanza ER300 | 195/55 R 16 87 H | ete | *
Mini (R55/R56/R57/R58/R59) | CONTINENTAL | ContiPremiumContact 2 | 195/55 R 16 87 H | ete | *
Mini (R55/R56/R57/R58/R59) | HANKOOK | Ventus Prime 2 | 195/55 R 16 87 H | ete | *
Mini (R55/R56/R57/R58/R59) | MICHELIN | Energy Saver | 195/55 R 16 87 H | ete | *
Mini (R55/R56/R57/R58/R59) | BRIDGESTONE | Turanza ER300 II Run Flat | 195/55 R 16 87 H R-F | ete | *
Mini (R55/R56/R57/R58/R59) | CONTINENTAL | ContiPremiumContact 2 Run Flat | 195/55 R 16 87 H R-F | ete | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | SP Sport 01 Run Flat | 195/55 R 16 87 H R-F | ete | *
Mini (R55/R56/R57/R58/R59) | GOODYEAR | Excellence Run Flat | 195/55 R 16 87 H R-F | ete | *
Mini (R55/R56/R57/R58/R59) | BRIDGESTONE | Turanza ER300 | 195/55 R 16 87 V | ete | *
Mini (R55/R56/R57/R58/R59) | CONTINENTAL | ContiPremiumContact 2 | 195/55 R 16 87 V | ete | *
Mini (R55/R56/R57/R58/R59) | HANKOOK | Ventus Prime 2 | 195/55 R 16 87 V | ete | *
Mini (R55/R56/R57/R58/R59) | MICHELIN | Energy Saver | 195/55 R 16 87 V | ete | *
Mini (R55/R56/R57/R58/R59) | BRIDGESTONE | Turanza ER300 II Run Flat | 195/55 R 16 87 V R-F | ete | *
Mini (R55/R56/R57/R58/R59) | CONTINENTAL | ContiPremiumContact 2 Run Flat | 195/55 R 16 87 V R-F | ete | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | SP Sport 01 Run Flat | 195/55 R 16 87 V R-F | ete | *
Mini (R55/R56/R57/R58/R59) | GOODYEAR | Excellence Run Flat | 195/55 R 16 87 V R-F | ete | *
Mini (R55/R56/R57/R58/R59) | GOODYEAR | EfficientGrip Performance Run Flat | 195/55 R 16 87 W R-F | ete | *
Mini (R55/R56/R57/R58/R59) | BRIDGESTONE | Potenza RE050A | 205/45 R 17 84 V | ete | *
Mini (R55/R56/R57/R58/R59) | CONTINENTAL | ContiSportContact 3 | 205/45 R 17 84 V | ete | *
Mini (R55/R56/R57/R58/R59) | HANKOOK | Ventus V12 evo | 205/45 R 17 84 V | ete | *
Mini (R55/R56/R57/R58/R59) | MICHELIN | Pilot Exalto PE2 | 205/45 R 17 84 V | ete | *
Mini (R55/R56/R57/R58/R59) | CONTINENTAL | ContiSportContact 3 Run Flat | 205/45 R 17 84 V R-F | ete | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | SP Sport 01 Run Flat | 205/45 R 17 84 V R-F | ete | *
Mini (R55/R56/R57/R58/R59) | PIRELLI | P Zero Run Flat | 205/45 R 17 84 V R-F | ete | *
Mini (R55/R56/R57/R58/R59) | BRIDGESTONE | Potenza RE050A | 205/45 R 17 84 W | ete | *
Mini (R55/R56/R57/R58/R59) | CONTINENTAL | ContiSportContact 3 | 205/45 R 17 84 W | ete | *
Mini (R55/R56/R57/R58/R59) | MICHELIN | Pilot Exalto PE2 | 205/45 R 17 84 W | ete | *
Mini (R55/R56/R57/R58/R59) | BRIDGESTONE | Potenza RE050A Run Flat | 205/45 R 17 84 W R-F | ete | *
Mini (R55/R56/R57/R58/R59) | CONTINENTAL | ContiSportContact 3 Run Flat | 205/45 R 17 84 W R-F | ete | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | SP Sport 01 Run Flat | 205/45 R 17 84 W R-F | ete | *
Mini (R55/R56/R57/R58/R59) | PIRELLI | P Zero Run Flat | 205/45 R 17 84 W R-F | ete | *
Mini (R55/R56/R57/R58/R59) | CONTINENTAL | ContiSportContact 3 Run Flat | 205/45 R 17 88 V XL R-F | ete | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | Sport Maxx RT Run Flat | 205/45 R 17 88 W XL R-F | ete | *
Mini (R55/R56/R57/R58/R59) | MICHELIN | Pilot Super Sport | 205/45 R 17 88 Y XL | ete | *
Mini (R55/R56/R57/R58/R59) | PIRELLI | P Zero | 205/45 R 17 88 Y XL | ete | *
Mini (R55/R56/R57/R58/R59) | KUMHO | Ecsta V700 | 215/40 ZR 17 83 W | ete | *
Mini (R55/R56/R57/R58/R59) | PIRELLI | P Zero Run Flat | 205/40 R 18 86 W XL R-F | ete | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | Sport Maxx RT Run Flat | 205/40 R 18 86 W XL R-F | ete | *
BMW X1 (E84) | BRIDGESTONE | Dueler H/P Sport | 225/50 R 17 94 H | ete | *
BMW X1 (E84) | CONTINENTAL | ContiSportContact 2 | 225/50 R 17 94 H | ete | *
BMW X1 (E84) | MICHELIN | Primacy HP | 225/50 R 17 94 H | ete | *
BMW X1 (E84) | BRIDGESTONE | Dueler H/P Sport Run Flat | 225/50 R 17 94 H R-F | ete | *
BMW X1 (E84) | PIRELLI | Cinturato P7 Run Flat | 225/50 R 17 94 H R-F | ete | *
BMW X1 (E84) | BRIDGESTONE | Dueler H/P Sport | 225/50 R 17 94 V | ete | *
BMW X1 (E84) | CONTINENTAL | ContiSportContact 2 | 225/50 R 17 94 V | ete | *
BMW X1 (E84) | MICHELIN | Primacy HP | 225/50 R 17 94 V | ete | *
BMW X1 (E84) | BRIDGESTONE | Dueler H/P Sport Run Flat | 225/50 R 17 94 V R-F | ete | *
BMW X1 (E84) | PIRELLI | Cinturato P7 Run Flat | 225/50 R 17 94 V R-F | ete | *
BMW X1 (E84) | CONTINENTAL | ContiSportContact 5 Run Flat | 225/50 R 17 94 W R-F | ete | *
BMW X1 (E84) | PIRELLI | Cinturato P7 Run Flat | 225/50 R 17 94 W R-F | ete | *
BMW X1 (E84) | GOODYEAR | EfficientGrip Run Flat | 225/45 R 18 91 V R-F | ete | *
BMW X1 (E84) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 18 91 V R-F | ete | *
BMW X1 (E84) | GOODYEAR | EfficientGrip Run Flat | 225/45 R 18 91 W R-F | ete | *
BMW X1 (E84) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 18 91 W R-F | ete | *
BMW X1 (E84) | GOODYEAR | EfficientGrip Run Flat | 255/40 R 18 95 V R-F | ete | *
BMW X1 (E84) | PIRELLI | Cinturato P7 Run Flat | 255/40 R 18 95 V R-F | ete | *
BMW X1 (E84) | GOODYEAR | EfficientGrip Run Flat | 255/40 R 18 95 W R-F | ete | *
BMW X1 (E84) | PIRELLI | Cinturato P7 Run Flat | 255/40 R 18 95 W R-F | ete | *
BMW X1 (E84) | DUNLOP | SP Sport Maxx GT Run Flat | 225/40 R 19 89 W R-F | ete | *
BMW X1 (E84) | PIRELLI | P Zero Run Flat | 225/40 R 19 89 W R-F | ete | *
BMW X1 (E84) | DUNLOP | SP Sport Maxx GT Run Flat | 255/35 R 19 92 W R-F | ete | *
BMW X1 (E84) | PIRELLI | P Zero Run Flat | 255/35 R 19 92 W R-F | ete | *
BMW Série 3 (E90/E91/E92/E93) | GOODYEAR | UltraGrip 7+ | 205/55 R 16 91 H M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Pilot Alpin PA3 | 205/55 R 16 91 H M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | Winter Sottozero Serie II | 205/55 R 16 91 H M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Blizzak LM22 Run Flat | 205/55 R 16 91 H R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Blizzak LM25 Run Flat | 205/55 R 16 91 H R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | DUNLOP | SP Winter Sport M3 Run Flat | 205/55 R 16 91 H R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | GOODYEAR | Eagle UltraGrip GW-3 Run Flat | 205/55 R 16 91 H R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Pilot Alpin PA2 Run Flat | 205/55 R 16 91 H R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | GOODYEAR | Eagle UltraGrip GW-3 Run Flat | 225/50 R 16 92 H R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Blizzak LM25 Run Flat | 225/45 R 17 91 H R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiWinterContact TS 810 S Run Flat | 225/45 R 17 91 H R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | DUNLOP | SP Winter Sport 3D Run Flat | 225/45 R 17 91 H R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | GOODYEAR | Eagle UltraGrip GW-3 Run Flat | 225/45 R 17 91 H R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | MICHELIN | Primacy Alpin PA3 Run Flat | 225/45 R 17 91 H R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | PIRELLI | Winter Sottozero Run Flat | 225/45 R 17 91 H R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | BRIDGESTONE | Blizzak LM25 Run Flat | 225/45 R 17 94 V XL R-F M+S | hiver | *
BMW Série 3 (E90/E91/E92/E93) | CONTINENTAL | ContiWinterContact TS 810 S Run Flat | 225/45 R 17 94 V XL R-F M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | CONTINENTAL | ContiWinterContact TS 810 S | 175/65 R 15 84 T M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | MICHELIN | Alpin A2 | 175/65 R 15 84 T M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | MICHELIN | Alpin A3 | 175/65 R 15 84 T M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | NOKIAN | WR D3 | 175/65 R 15 84 T M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | PIRELLI | Winter Snowcontrol | 175/65 R 15 84 T M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | SP Winter Sport 3D Run Flat | 175/60 R 16 82 H R-F M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | SP Winter Sport 3D Run Flat | 175/60 R 16 86 H XL R-F M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | SP Winter Sport 3D Run Flat | 185/50 R 17 86 H XL R-F M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | MICHELIN | Primacy Alpin PA3 | 195/55 R 16 87 H M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | CONTINENTAL | ContiWinterContact TS 810 S | 195/55 R 16 87 H M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | BRIDGESTONE | Blizzak LM25 Run Flat | 195/55 R 16 87 H R-F M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | SP Winter Sport 3D Run Flat | 195/55 R 16 87 H R-F M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | GOODYEAR | Eagle UltraGrip GW-3A Run Flat | 195/55 R 16 87 H R-F M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | GOODYEAR | UltraGrip 7+ Run Flat | 195/55 R 16 87 H R-F M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | GOODYEAR | UltraGrip 8 Run Flat | 195/55 R 16 87 H R-F M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | DUNLOP | SP Winter Sport 3D Run Flat | 195/55 R 16 87 V R-F M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | BRIDGESTONE | Blizzak LM25 Run Flat | 205/45 R 17 84 V R-F M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | MICHELIN | Alpin A3 | 205/45 R 17 84 V M+S | hiver | *
Mini (R55/R56/R57/R58/R59) | BRIDGESTONE | Blizzak LM25 Run Flat | 205/45 R 17 88 V XL R-F M+S | hiver | *
Audi A3 (8P, 8V) | PIRELLI | Cinturato P7 | 225/45 R 17 91 Y | ete | AO
Audi A3 (8P, 8V) | DUNLOP | Sport Maxx RT | 225/40 R 18 92 Y XL | ete | AO1
Audi A3 (8P, 8V) | CONTINENTAL | ContiPremiumContact 5 | 205/55 R 16 91 W | ete | AO
Audi A4 (8E, 8H, 8K) sauf allroad | CONTINENTAL | ContiPremiumContact 5 | 205/55 R 16 91 W | ete | AO
Audi A6 (4F) sauf allroad | CONTINENTAL | ContiPremiumContact 5 | 205/55 R 16 91 W | ete | AO
Audi A4 allroad quattro (8K, F4) | PIRELLI | Cinturato P7 | 225/55 R 17 97 Y | ete | AO
Audi A4 (8K, F4) | CONTINENTAL | ContiSportContact 5 | 225/50 R 17 98 Y XL | ete | AO
Audi A5 (8T, 8F, F5) | CONTINENTAL | ContiSportContact 5 | 225/50 R 17 98 Y XL | ete | AO
Audi A4 (8K, F4) sauf allroad | PIRELLI | Cinturato P7 | 245/40 R 18 93 Y | ete | AO
Audi A5 (8T, 8F, F5) | PIRELLI | Cinturato P7 | 245/40 R 18 93 Y | ete | AO
Audi A6 (4G) sauf allroad | PIRELLI | Cinturato P7 | 245/40 R 18 93 Y | ete | AO
Audi A4 (8K, F4) | HANKOOK | Ventus S1 evo 2 | 245/35 ZR 19 93 Y XL | ete | AO
Audi A4 (8K, F4) sauf allroad | CONTINENTAL | ContiSportContact 5P | 255/35 R 19 96 Y XL | ete | AO
Audi A5 (8T, 8F, F5) | CONTINENTAL | ContiSportContact 5P | 255/35 R 19 96 Y XL | ete | AO
Audi A6 (4F, 4G) sauf allroad | CONTINENTAL | ContiSportContact 5P | 255/35 R 19 96 Y XL | ete | AO
Audi Q5 (8R, FY) | GOODYEAR | Excellence | 255/45 R 20 101 W | ete | AO
Audi A3 (8P, 8V) | DUNLOP | SP Winter Sport 4D | 205/55 R 16 91 H M+S | hiver | AO
Audi A4 (8K) sauf allroad | DUNLOP | SP Winter Sport 3D | 225/55 R 16 95 H M+S | hiver | AO
Audi A5 (8F, 8T) | DUNLOP | SP Winter Sport 3D | 225/55 R 16 95 H M+S | hiver | AO
Audi A6 (4F) sauf allroad | DUNLOP | SP Winter Sport 3D | 225/55 R 16 95 H M+S | hiver | AO
Audi TT (8J) | DUNLOP | SP Winter Sport 3D | 225/55 R 16 95 H M+S | hiver | AO
Audi A3, A3 Sportback, A3 Cabriolet (8P, 8V) | MICHELIN | Alpin 5 | 205/55 R 16 91 H M+S | hiver | AO
Audi A4, A4 Avant, A4 Cabriolet (8E, 8H) | MICHELIN | Alpin 5 | 205/55 R 16 91 H M+S | hiver | AO
Audi A6, A6 Avant (4B) sauf allroad | MICHELIN | Alpin 5 | 205/55 R 16 91 H M+S | hiver | AO
Audi TT (8N) | MICHELIN | Alpin 5 | 205/55 R 16 91 H M+S | hiver | AO
Audi A4 (8K, F4) sauf allroad | CONTINENTAL | WinterContact TS 850 P | 205/60 R 16 92 H M+S | hiver | AO
Audi A4 allroad quattro (8K) | PIRELLI | Winter Sottozero Serie II | 225/55 R 17 97 H M+S | hiver | AO
Audi A6 (4G) | PIRELLI | Winter Sottozero Serie II | 225/55 R 17 97 H M+S | hiver | AO
Audi A4 (8K) | PIRELLI | Winter Sottozero Serie II | 205/60 R 16 92 H M+S | hiver | AO
Audi Q5 (8R) | CONTINENTAL | WinterContact TS 850 P SUV | 235/65 R 17 104 H M+S | hiver | AO
Audi Q5 (8R, FY) | DUNLOP | SP Winter Sport 3D | 255/45 R 20 101 V M+S | hiver | AO
Nissan GT-R (R35, 2007-, avant) | BRIDGESTONE | Potenza RE070R Run Flat | 255/40 ZR 20 97 Y R-F | ete |
Nissan GT-R (R35, 2007-, arrière) | BRIDGESTONE | Potenza RE070R Run Flat | 285/35 ZR 20 100 Y R-F | ete |
Mitsubishi Lancer Evolution X (2008-) | YOKOHAMA | Advan A13C | 245/40 R 18 93 Y | ete |
Subaru Impreza WRX STI (2008-) | DUNLOP | SP Sport 600 | 245/40 R 18 93 W | ete |
Subaru Impreza WRX STI (2008-, jantes 17" en option) | DUNLOP | SP Sport 01 | 235/45 R 17 94 W | ete |
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Turanza ER300A Ecopia | 205/60 R 16 92 W | ete | *
BMW Série 3 (F30/F31/F35) | GOODYEAR | EfficientGrip | 205/60 R 16 92 W | ete | *
BMW Série 3 (F30/F31/F35) | HANKOOK | Ventus S1 evo 2 | 205/60 R 16 92 W | ete | *
BMW Série 3 (F30/F31/F35) | MICHELIN | Energy Saver | 205/60 R 16 92 W | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Turanza ER300A Ecopia Run Flat | 205/60 R 16 92 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | GOODYEAR | EfficientGrip Run Flat | 205/60 R 16 92 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | Cinturato P7 Run Flat | 205/60 R 16 92 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Turanza ER300A Ecopia | 225/55 R 16 95 W | ete | *
BMW Série 3 (F30/F31/F35) | DUNLOP | SP Sport Maxx TT | 225/55 R 16 95 W | ete | *
BMW Série 3 (F30/F31/F35) | KUMHO | Ecsta HM KH31 | 225/55 R 16 95 W | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Turanza ER300A Ecopia Run Flat | 225/55 R 16 95 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | CONTINENTAL | ContiPremiumContact 2 Run Flat | 225/55 R 16 95 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | Cinturato P7 Run Flat | 225/55 R 16 95 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Potenza S001 Run Flat | 225/50 R 17 94 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | CONTINENTAL | ContiSportContact 5 Run Flat | 225/50 R 17 94 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | DUNLOP | SP Sport Maxx TT Run Flat | 225/50 R 17 94 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | Cinturato P7 Run Flat | 225/50 R 17 94 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Potenza S001 | 225/50 R 17 94 W | ete | *
BMW Série 3 (F30/F31/F35) | HANKOOK | Ventus S1 evo 2 | 225/50 R 17 98 W XL | ete | *
BMW Série 3 (F30/F31/F35) | MICHELIN | Primacy 3 | 225/50 R 17 98 W XL | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Potenza S001 Run Flat | 225/50 R 17 98 W XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | Cinturato P7 Run Flat | 225/50 R 17 98 W XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Potenza S001 Run Flat | 255/45 R 17 98 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | CONTINENTAL | ContiSportContact 5 Run Flat | 255/45 R 17 98 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | DUNLOP | SP Sport Maxx TT Run Flat | 255/45 R 17 98 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | Cinturato P7 Run Flat | 255/45 R 17 98 W R-F | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Potenza S001 Run Flat | 225/45 R 18 91 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | CONTINENTAL | ContiSportContact 5 Run Flat | 225/45 R 18 91 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | GOODYEAR | EfficientGrip Run Flat | 225/45 R 18 91 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 18 91 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | CONTINENTAL | ContiSportContact 5 Run Flat | 225/45 R 18 95 Y XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 18 95 Y XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | MICHELIN | Pilot Super Sport | 225/45 ZR 18 95 Y XL | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Potenza S001 Run Flat | 255/40 R 18 95 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | CONTINENTAL | ContiSportContact 5 Run Flat | 255/40 R 18 95 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | GOODYEAR | EfficientGrip Run Flat | 255/40 R 18 95 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | Cinturato P7 Run Flat | 255/40 R 18 95 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | MICHELIN | Pilot Super Sport | 255/40 ZR 18 99 Y XL | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Potenza S001 Run Flat | 225/40 R 19 89 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | CONTINENTAL | ContiSportContact 5 Run Flat | 225/40 R 19 89 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | GOODYEAR | Eagle F1 Asymmetric 2 Run Flat | 225/40 R 19 89 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | P Zero Run Flat | 225/40 R 19 89 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Potenza S001 Run Flat | 255/35 R 19 92 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | CONTINENTAL | ContiSportContact 5 Run Flat | 255/35 R 19 92 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | GOODYEAR | Eagle F1 Asymmetric 2 Run Flat | 255/35 R 19 92 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | P Zero Run Flat | 255/35 R 19 92 Y R-F | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Potenza S001 Run Flat | 225/40 R 19 93 Y XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | P Zero Run Flat | 225/40 R 19 93 Y XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Potenza S001 Run Flat | 255/35 R 19 96 Y XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | P Zero Run Flat | 255/35 R 19 96 Y XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Potenza S001 Run Flat | 225/35 R 20 90 Y XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | DUNLOP | SP Sport Maxx GT Run Flat | 225/35 R 20 90 Y XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | P Zero Run Flat | 225/35 R 20 90 Y XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | BRIDGESTONE | Potenza S001 Run Flat | 255/30 R 20 92 Y XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | DUNLOP | SP Sport Maxx GT Run Flat | 255/30 R 20 92 Y XL R-F | ete | *
BMW Série 3 (F30/F31/F35) | PIRELLI | P Zero Run Flat | 255/30 R 20 92 Y XL R-F | ete | *
BMW Série 5 (F10/F11/F18) | CONTINENTAL | ContiPremiumContact 2 | 225/55 R 17 97 W | ete | *
BMW Série 5 (F10/F11/F18) | GOODYEAR | Excellence | 225/55 R 17 97 W | ete | *
BMW Série 5 (F10/F11/F18) | HANKOOK | Ventus S1 evo 2 | 225/55 R 17 97 W | ete | *
BMW Série 5 (F10/F11/F18) | CONTINENTAL | ContiPremiumContact 2 | 225/55 R 17 97 Y | ete | *
BMW Série 5 (F10/F11/F18) | GOODYEAR | Excellence | 225/55 R 17 97 Y | ete | *
BMW Série 5 (F10/F11/F18) | MICHELIN | Primacy 3 | 225/55 R 17 97 Y | ete | *
BMW Série 5 (F10/F11/F18) | BRIDGESTONE | Turanza ER300 Ecopia Run Flat | 225/55 R 17 97 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | GOODYEAR | Excellence Run Flat | 225/55 R 17 97 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | PIRELLI | Cinturato P7 Run Flat | 225/55 R 17 97 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | BRIDGESTONE | Turanza ER300 Run Flat | 245/45 R 18 96 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | CONTINENTAL | ContiSportContact 3 E Run Flat | 245/45 R 18 96 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | DUNLOP | SP Sport Maxx GT Run Flat | 245/45 R 18 96 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | GOODYEAR | Excellence Run Flat | 245/45 R 18 96 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | GOODYEAR | EfficientGrip Run Flat | 245/45 R 18 96 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | PIRELLI | Cinturato P7 Run Flat | 245/45 R 18 96 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | BRIDGESTONE | Turanza ER300 Run Flat | 275/40 R 18 99 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | CONTINENTAL | ContiSportContact 3 E Run Flat | 275/40 R 18 99 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | DUNLOP | SP Sport Maxx GT Run Flat | 275/40 R 18 99 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | PIRELLI | Cinturato P7 Run Flat | 275/40 R 18 99 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | BRIDGESTONE | Turanza ER300 Run Flat | 245/40 R 19 94 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | DUNLOP | SP Sport Maxx GT Run Flat | 245/40 R 19 94 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | GOODYEAR | Excellence Run Flat | 245/40 R 19 94 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | MICHELIN | Primacy HP Run Flat | 245/40 R 19 94 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | PIRELLI | P Zero Run Flat | 245/40 R 19 94 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | GOODYEAR | Excellence Run Flat | 245/40 R 19 98 Y XL R-F | ete | *
BMW Série 5 (F10/F11/F18) | BRIDGESTONE | Turanza ER300 Run Flat | 275/35 R 19 96 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | DUNLOP | SP Sport Maxx GT Run Flat | 275/35 R 19 96 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | GOODYEAR | Excellence Run Flat | 275/35 R 19 96 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | MICHELIN | Primacy HP Run Flat | 275/35 R 19 96 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | PIRELLI | P Zero Run Flat | 275/35 R 19 96 Y R-F | ete | *
BMW Série 5 (F10/F11/F18) | BRIDGESTONE | Potenza RE050A Run Flat | 245/35 R 20 95 Y XL R-F | ete | *
BMW Série 5 (F10/F11/F18) | DUNLOP | SP Sport Maxx GT Run Flat | 245/35 R 20 95 Y XL R-F | ete | *
BMW Série 5 (F10/F11/F18) | BRIDGESTONE | Potenza RE050A Run Flat | 275/30 R 20 97 Y XL R-F | ete | *
BMW Série 5 (F10/F11/F18) | DUNLOP | SP Sport Maxx GT Run Flat | 275/30 R 20 97 Y XL R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Turanza ER300A Ecopia Run Flat | 195/55 R 16 87 V R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | DUNLOP | SP Sport Maxx TT Run Flat | 195/55 R 16 87 V R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | PIRELLI | Cinturato P1 Run Flat | 195/55 R 16 87 V R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Turanza ER300A Ecopia | 195/55 R 16 87 V | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | KUMHO | Ecsta HM KH31 | 195/55 R 16 87 V | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | MICHELIN | Energy Saver | 195/55 R 16 87 V | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | DUNLOP | SP Sport Maxx TT Run Flat | 195/55 R 16 87 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Turanza ER300A Ecopia | 195/55 R 16 87 W | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | MICHELIN | Energy Saver+ | 205/55 R 16 91 V | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | PIRELLI | Cinturato P7 | 205/55 R 16 91 V | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Turanza ER300A Ecopia Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | GOODYEAR | EfficientGrip Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | PIRELLI | Cinturato P7 Run Flat | 205/55 R 16 91 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Turanza ER300A Ecopia | 205/55 R 16 91 W | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | DUNLOP | SP Sport Maxx TT | 205/55 R 16 91 W | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | HANKOOK | Ventus Prime 2 | 205/55 R 16 91 W | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | MICHELIN | Energy Saver | 205/55 R 16 91 W | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Potenza S001 Run Flat | 205/50 R 17 89 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | GOODYEAR | EfficientGrip Run Flat | 205/50 R 17 89 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | CONTINENTAL | ContiPremiumContact 2 Run Flat | 205/50 R 17 89 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | PIRELLI | Cinturato P7 Run Flat | 205/50 R 17 89 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Potenza S001 | 205/50 R 17 89 Y | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | MICHELIN | Primacy 3 | 205/50 R 17 89 Y | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Potenza S001 Run Flat | 205/50 R 17 89 Y R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | GOODYEAR | EfficientGrip Run Flat | 205/50 R 17 89 Y R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | CONTINENTAL | ContiPremiumContact 2 Run Flat | 205/50 R 17 89 Y R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | PIRELLI | Cinturato P7 Run Flat | 205/50 R 17 89 Y R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Potenza S001 Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | CONTINENTAL | ContiSportContact 5 Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | DUNLOP | SP Sport Maxx TT Run Flat | 225/45 R 17 91 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Potenza S001 Run Flat | 245/40 R 17 91 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | DUNLOP | SP Sport Maxx TT Run Flat | 245/40 R 17 91 W R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Potenza S001 Run Flat | 225/40 R 18 88 Y R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | CONTINENTAL | ContiSportContact 5 Run Flat | 225/40 R 18 88 Y R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | GOODYEAR | Eagle F1 Asymmetric 2 Run Flat | 225/40 R 18 88 Y R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | PIRELLI | P Zero Run Flat | 225/40 R 18 88 Y R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | MICHELIN | Pilot Super Sport | 225/40 R 18 88 Y | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Potenza S001 Run Flat | 225/40 R 18 92 Y XL R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Potenza S001 Run Flat | 245/35 R 18 88 Y R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | CONTINENTAL | ContiSportContact 5 Run Flat | 245/35 R 18 88 Y R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | GOODYEAR | Eagle F1 Asymmetric 2 Run Flat | 245/35 R 18 88 Y R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | PIRELLI | P Zero Run Flat | 245/35 R 18 88 Y R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | BRIDGESTONE | Potenza S001 Run Flat | 245/35 R 18 92 Y XL R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | MICHELIN | Pilot Super Sport | 245/35 R 18 92 Y XL | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | PIRELLI | P Zero Run Flat | 225/35 R 19 88 Y XL R-F | ete | *
BMW Série 1 / Série 2 (F20/F21/F22/F23) | PIRELLI | P Zero Run Flat | 245/30 R 19 89 Y XL R-F | ete | *
BMW Série 4 (F32/F33/F36) | HANKOOK | Ventus S1 evo 2 | 225/50 R 17 94 W | ete | *
BMW Série 4 (F32/F33/F36) | MICHELIN | Primacy 3 | 225/50 R 17 94 W | ete | *
BMW Série 4 (F32/F33/F36) | BRIDGESTONE | Potenza S001 | 225/50 R 17 94 W | ete | *
BMW Série 4 (F32/F33/F36) | BRIDGESTONE | Potenza S001 Run Flat | 225/50 R 17 94 W R-F | ete | *
BMW Série 4 (F32/F33/F36) | CONTINENTAL | ContiSportContact 5 Run Flat | 225/50 R 17 94 W R-F | ete | *
BMW Série 4 (F32/F33/F36) | DUNLOP | SP Sport Maxx TT Run Flat | 225/50 R 17 94 W R-F | ete | *
BMW Série 4 (F32/F33/F36) | PIRELLI | Cinturato P7 Run Flat | 225/50 R 17 94 W R-F | ete | *
BMW Série 4 (F32/F33/F36) | HANKOOK | Ventus S1 evo 2 | 225/50 R 17 98 W XL | ete | *
BMW Série 4 (F32/F33/F36) | MICHELIN | Primacy 3 | 225/50 R 17 98 W XL | ete | *
BMW Série 4 (F32/F33/F36) | BRIDGESTONE | Potenza S001 Run Flat | 225/50 R 17 98 W XL R-F | ete | *
BMW Série 4 (F32/F33/F36) | PIRELLI | Cinturato P7 Run Flat | 225/50 R 17 98 W XL R-F | ete | *
BMW Série 3 Gran Turismo (F34) | BRIDGESTONE | Turanza T001 | 225/55 R 17 97 W | ete | *
BMW Série 3 Gran Turismo (F34) | CONTINENTAL | ContiEcoContact 5 | 225/55 R 17 97 W | ete | *
BMW Série 3 Gran Turismo (F34) | BRIDGESTONE | Turanza T001 Run Flat | 225/55 R 17 97 W R-F | ete | *
BMW Série 3 Gran Turismo (F34) | PIRELLI | Cinturato P7 Run Flat | 225/55 R 17 97 W R-F | ete | *
BMW Série 3 Gran Turismo (F34) | MICHELIN | Primacy 3 | 225/55 R 17 97 Y | ete | *
BMW Série 3 Gran Turismo (F34) | CONTINENTAL | ContiSportContact 5 Run Flat | 225/50 R 18 95 W R-F | ete | *
BMW Série 3 Gran Turismo (F34) | PIRELLI | Cinturato P7 Run Flat | 225/50 R 18 95 W R-F | ete | *
BMW Série 3 Gran Turismo (F34) | CONTINENTAL | ContiSportContact 5 Run Flat | 255/45 R 18 99 W R-F | ete | *
BMW Série 3 Gran Turismo (F34) | PIRELLI | Cinturato P7 Run Flat | 255/45 R 18 99 W R-F | ete | *
BMW Série 3 Gran Turismo (F34) | CONTINENTAL | ContiSportContact 5 Run Flat | 225/45 R 19 92 W R-F | ete | *
BMW Série 3 Gran Turismo (F34) | PIRELLI | P Zero Run Flat | 225/45 R 19 92 W R-F | ete | *
BMW Série 3 Gran Turismo (F34) | CONTINENTAL | ContiSportContact 5 Run Flat | 255/40 R 19 96 W R-F | ete | *
BMW Série 3 Gran Turismo (F34) | PIRELLI | P Zero Run Flat | 255/40 R 19 96 W R-F | ete | *
BMW Série 6 (F12/F13/F06) | DUNLOP | SP Sport Maxx GT Run Flat | 245/45 R 18 96 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | PIRELLI | Cinturato P7 Run Flat | 245/45 R 18 96 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | BRIDGESTONE | Turanza ER300 Run Flat | 275/40 R 18 99 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | DUNLOP | SP Sport Maxx GT Run Flat | 275/40 R 18 99 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | PIRELLI | Cinturato P7 Run Flat | 275/40 R 18 99 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | BRIDGESTONE | Turanza ER300 Run Flat | 245/40 R 19 94 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | DUNLOP | SP Sport Maxx GT Run Flat | 245/40 R 19 94 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | MICHELIN | Primacy HP Run Flat | 245/40 R 19 94 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | PIRELLI | P Zero Run Flat | 245/40 R 19 94 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | BRIDGESTONE | Turanza ER300 Run Flat | 275/35 R 19 96 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | DUNLOP | SP Sport Maxx GT Run Flat | 275/35 R 19 96 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | MICHELIN | Primacy HP Run Flat | 275/35 R 19 96 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | PIRELLI | P Zero Run Flat | 275/35 R 19 96 Y R-F | ete | *
BMW Série 6 (F12/F13/F06) | BRIDGESTONE | Potenza RE050A Run Flat | 245/35 R 20 95 Y XL R-F | ete | *
BMW Série 6 (F12/F13/F06) | DUNLOP | SP Sport Maxx GT Run Flat | 245/35 R 20 95 Y XL R-F | ete | *
BMW Série 6 (F12/F13/F06) | BRIDGESTONE | Potenza RE050A Run Flat | 275/30 R 20 97 Y XL R-F | ete | *
BMW Série 6 (F12/F13/F06) | DUNLOP | SP Sport Maxx GT Run Flat | 275/30 R 20 97 Y XL R-F | ete | *
BMW X3 / X4 (F25/F26) | DUNLOP | SP Sport Maxx TT | 225/60 R 17 99 V | ete | *
BMW X3 / X4 (F25/F26) | PIRELLI | Cinturato P7 | 225/60 R 17 99 V | ete | *
BMW X3 / X4 (F25/F26) | DUNLOP | SP Sport Maxx TT Run Flat | 225/60 R 17 99 V R-F | ete | *
BMW X3 / X4 (F25/F26) | PIRELLI | Cinturato P7 Run Flat | 225/60 R 17 99 V R-F | ete | *
BMW X3 / X4 (F25/F26) | GOODYEAR | Excellence Run Flat | 245/55 R 17 102 V R-F | ete | *
BMW X3 / X4 (F25/F26) | PIRELLI | Cinturato P7 Run Flat | 245/55 R 17 102 V R-F | ete | *
BMW X3 / X4 (F25/F26) | MICHELIN | Primacy 3 | 245/55 R 17 102 W | ete | *
BMW X3 / X4 (F25/F26) | DUNLOP | SP Sport Maxx GT Run Flat | 245/50 R 18 100 W R-F | ete | *
BMW X3 / X4 (F25/F26) | PIRELLI | P Zero Run Flat | 245/50 R 18 100 W R-F | ete | *
BMW X3 / X4 (F25/F26) | PIRELLI | Cinturato P7 Run Flat | 245/50 R 18 100 W R-F | ete | *
BMW X3 / X4 (F25/F26) | PIRELLI | P Zero Run Flat | 245/50 R 18 100 Y R-F | ete | *
BMW X3 / X4 (F25/F26) | CONTINENTAL | ContiSportContact 3 Run Flat | 245/45 R 19 98 W R-F | ete | *
BMW X3 / X4 (F25/F26) | CONTINENTAL | ContiSportContact 3 Run Flat | 275/40 R 19 101 W R-F | ete | *
BMW X3 / X4 (F25/F26) | MICHELIN | Primacy 3 Run Flat | 245/45 R 19 98 Y R-F | ete | *
BMW X3 / X4 (F25/F26) | PIRELLI | P Zero Run Flat | 245/45 R 19 98 Y R-F | ete | *
BMW X3 / X4 (F25/F26) | MICHELIN | Primacy 3 Run Flat | 275/40 R 19 101 Y R-F | ete | *
BMW X3 / X4 (F25/F26) | PIRELLI | P Zero Run Flat | 275/40 R 19 101 Y R-F | ete | *
BMW X3 / X4 (F25/F26) | GOODYEAR | Excellence Run Flat | 245/40 R 20 99 Y XL R-F | ete | *
BMW X3 / X4 (F25/F26) | PIRELLI | P Zero Run Flat | 245/40 R 20 99 Y XL R-F | ete | *
BMW X3 / X4 (F25/F26) | GOODYEAR | Excellence Run Flat | 275/35 R 20 102 Y XL R-F | ete | *
BMW X3 / X4 (F25/F26) | PIRELLI | P Zero Run Flat | 275/35 R 20 102 Y XL R-F | ete | *
BMW X3 / X4 (F25/F26) | MICHELIN | Pilot Super Sport | 245/40 ZR 20 99 Y XL | ete | *
BMW X3 / X4 (F25/F26) | MICHELIN | Pilot Super Sport | 275/35 ZR 20 102 Y XL | ete | *
BMW X5 / X6 (F15/F16) | GOODYEAR | Eagle F1 Asymmetric SUV | 255/55 R 18 109 V XL | ete | *
BMW X5 / X6 (F15/F16) | HANKOOK | Ventus S1 evo 2 | 255/55 R 18 109 V XL | ete | *
BMW X5 / X6 (F15/F16) | HANKOOK | Ventus S1 evo 2 SUV | 255/55 R 18 109 V XL | ete | *
BMW X5 / X6 (F15/F16) | MICHELIN | Latitude Sport 3 | 255/55 R 18 109 V XL | ete | *
BMW X5 / X6 (F15/F16) | PIRELLI | Scorpion Verde | 255/55 R 18 109 V XL | ete | *
BMW X5 / X6 (F15/F16) | CONTINENTAL | ContiSportContact 5 SUV Run Flat | 255/55 R 18 109 V XL R-F | ete | *
BMW X5 / X6 (F15/F16) | GOODYEAR | Eagle F1 Asymmetric SUV Run Flat | 255/55 R 18 109 V XL R-F | ete | *
BMW X5 / X6 (F15/F16) | MICHELIN | Latitude Sport 3 Run Flat | 255/55 R 18 109 V XL R-F | ete | *
BMW X5 / X6 (F15/F16) | PIRELLI | Scorpion Verde Run Flat | 255/55 R 18 109 V XL R-F | ete | *
BMW X5 / X6 (F15/F16) | CONTINENTAL | ContiSportContact 5 Run Flat | 255/50 R 19 107 W XL R-F | ete | *
BMW X5 / X6 (F15/F16) | GOODYEAR | Eagle F1 Asymmetric SUV Run Flat | 255/50 R 19 107 W XL R-F | ete | *
BMW X5 / X6 (F15/F16) | PIRELLI | Scorpion Verde Run Flat | 255/50 R 19 107 W XL R-F | ete | *
BMW X5 / X6 (F15/F16) | CONTINENTAL | ContiSportContact 5 Run Flat | 285/45 R 19 111 W XL R-F | ete | *
BMW X5 / X6 (F15/F16) | GOODYEAR | Eagle F1 Asymmetric SUV Run Flat | 285/45 R 19 111 W XL R-F | ete | *
BMW X5 / X6 (F15/F16) | PIRELLI | Scorpion Verde Run Flat | 285/45 R 19 111 W XL R-F | ete | *
BMW X5 / X6 (F15/F16) | CONTINENTAL | ContiSportContact 5 Run Flat | 275/40 R 20 106 W XL R-F | ete | *
BMW X5 / X6 (F15/F16) | DUNLOP | SP Sport Maxx GT Run Flat | 275/40 R 20 106 W XL R-F | ete | *
BMW X5 / X6 (F15/F16) | PIRELLI | P Zero Run Flat | 275/40 R 20 106 W XL R-F | ete | *
BMW X5 / X6 (F15/F16) | CONTINENTAL | ContiSportContact 5 Run Flat | 315/35 R 20 110 W XL R-F | ete | *
BMW X5 / X6 (F15/F16) | DUNLOP | SP Sport Maxx GT Run Flat | 315/35 R 20 110 W XL R-F | ete | *
BMW X5 / X6 (F15/F16) | PIRELLI | P Zero Run Flat | 315/35 R 20 110 W XL R-F | ete | *
BMW X5 / X6 (F15/F16) | DUNLOP | SP Sport Maxx GT Run Flat | 285/35 R 21 105 Y XL R-F | ete | *
BMW X5 / X6 (F15/F16) | PIRELLI | P Zero Run Flat | 285/35 R 21 105 Y XL R-F | ete | *
BMW X5 / X6 (F15/F16) | DUNLOP | SP Sport Maxx GT Run Flat | 325/30 R 21 108 Y XL R-F | ete | *
BMW X5 / X6 (F15/F16) | PIRELLI | P Zero Run Flat | 325/30 R 21 108 Y XL R-F | ete | *
BMW X1 (F48) | BRIDGESTONE | Turanza T001 I | 225/55 R 17 97 W | ete | *
BMW X1 (F48) | GOODYEAR | EfficientGrip Performance | 225/55 R 17 97 W | ete | *
BMW X1 (F48) | PIRELLI | Cinturato P7 | 225/55 R 17 97 W | ete | *
BMW X1 (F48) | BRIDGESTONE | Turanza T001 I Run Flat | 225/55 R 17 97 W R-F | ete | *
BMW X1 (F48) | PIRELLI | Cinturato P7 Run Flat | 225/55 R 17 97 W R-F | ete | *
BMW X1 (F48) | BRIDGESTONE | Turanza T001 | 225/50 R 18 99 W XL | ete | *
BMW X1 (F48) | PIRELLI | Cinturato P7 | 225/50 R 18 99 W XL | ete | *
BMW X1 (F48) | PIRELLI | P Zero | 225/50 R 18 99 W XL | ete | *
BMW X1 (F48) | BRIDGESTONE | Turanza T001 Run Flat | 225/50 R 18 95 W R-F | ete | *
BMW X1 (F48) | PIRELLI | Cinturato P7 Run Flat | 225/50 R 18 95 W R-F | ete | *
BMW X1 (F48) | BRIDGESTONE | Potenza S001 Run Flat | 225/45 R 19 92 W R-F | ete | *
BMW X1 (F48) | DUNLOP | SP Sport Maxx RT2 Run Flat | 225/45 R 19 92 W R-F | ete | *
BMW X1 (F48) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 19 92 W R-F | ete | *
BMW Série 7 (G11/G12) | MICHELIN | Primacy 3 | 225/60 R 17 99 Y | ete | *
BMW Série 7 (G11/G12) | BRIDGESTONE | Potenza S001 | 245/50 R 18 100 Y | ete | *
BMW Série 7 (G11/G12) | PIRELLI | Cinturato P7 | 245/50 R 18 100 Y | ete | *
BMW Série 7 (G11/G12) | BRIDGESTONE | Potenza S001 Run Flat | 245/50 R 18 100 Y R-F | ete | *
BMW Série 7 (G11/G12) | HANKOOK | Ventus S1 evo 2 Run Flat | 245/50 R 18 100 Y R-F | ete | *
BMW Série 7 (G11/G12) | MICHELIN | Primacy 3 Run Flat | 245/50 R 18 100 Y R-F | ete | *
BMW Série 7 (G11/G12) | PIRELLI | Cinturato P7 Run Flat | 245/50 R 18 100 Y R-F | ete | *
BMW Série 7 (G11/G12) | MICHELIN | Primacy 3 | 245/45 R 19 102 Y XL | ete | *
BMW Série 7 (G11/G12) | PIRELLI | P Zero | 245/45 R 19 102 Y XL | ete | *
BMW Série 7 (G11/G12) | BRIDGESTONE | Potenza S001 Run Flat | 245/45 R 19 98 Y R-F | ete | *
BMW Série 7 (G11/G12) | HANKOOK | Ventus S1 evo 2 Run Flat | 245/45 R 19 98 Y R-F | ete | *
BMW Série 7 (G11/G12) | MICHELIN | Primacy 3 Run Flat | 245/45 R 19 98 Y R-F | ete | *
BMW Série 7 (G11/G12) | PIRELLI | P Zero Run Flat | 245/45 R 19 98 Y R-F | ete | *
BMW Série 7 (G11/G12) | BRIDGESTONE | Potenza S001 Run Flat | 275/40 R 19 101 Y R-F | ete | *
BMW Série 7 (G11/G12) | HANKOOK | Ventus S1 evo 2 Run Flat | 275/40 R 19 101 Y R-F | ete | *
BMW Série 7 (G11/G12) | MICHELIN | Primacy 3 Run Flat | 275/40 R 19 101 Y R-F | ete | *
BMW Série 7 (G11/G12) | PIRELLI | P Zero Run Flat | 275/40 R 19 101 Y R-F | ete | *
BMW Série 7 (G11/G12) | BRIDGESTONE | Potenza S001 Run Flat | 245/40 R 20 99 Y XL R-F | ete | *
BMW Série 7 (G11/G12) | PIRELLI | P Zero Run Flat | 245/40 R 20 99 Y XL R-F | ete | *
BMW Série 7 (G11/G12) | BRIDGESTONE | Potenza S001 Run Flat | 275/35 R 20 102 Y XL R-F | ete | *
BMW Série 7 (G11/G12) | PIRELLI | P Zero Run Flat | 275/35 R 20 102 Y XL R-F | ete | *
BMW Série 7 (G11/G12) | MICHELIN | Pilot Super Sport | 245/40 ZR 20 99 Y XL | ete | *
BMW Série 7 (G11/G12) | MICHELIN | Pilot Super Sport | 275/35 ZR 20 102 Y XL | ete | *
BMW Série 7 (G11/G12) | PIRELLI | P Zero Run Flat | 245/35 R 21 96 Y XL R-F | ete | *
BMW Série 7 (G11/G12) | PIRELLI | P Zero Run Flat | 275/30 R 21 98 Y XL R-F | ete | *
Mini (F55/F56/F57) | DUNLOP | Sport BluResponse | 175/65 R 15 84 H | ete | *
Mini (F55/F56/F57) | HANKOOK | Kinergy Eco | 175/65 R 15 84 H | ete | *
Mini (F55/F56/F57) | MICHELIN | Energy Saver | 175/65 R 15 84 H | ete | *
Mini (F55/F56/F57) | HANKOOK | Ventus Prime 2 | 195/55 R 16 87 W | ete | *
Mini (F55/F56/F57) | MICHELIN | Energy Saver | 195/55 R 16 87 W | ete | *
Mini (F55/F56/F57) | GOODYEAR | EfficientGrip Performance Run Flat | 195/55 R 16 87 W R-F | ete | *
Mini (F55/F56/F57) | HANKOOK | Ventus Prime 2 Run Flat | 195/55 R 16 87 W R-F | ete | *
Mini (F55/F56/F57) | PIRELLI | Cinturato P1 Run Flat | 195/55 R 16 87 W R-F | ete | *
Mini (F55/F56/F57) | DUNLOP | Sport Maxx RT | 205/45 R 17 88 W XL | ete | *
Mini (F55/F56/F57) | MICHELIN | Primacy 3 | 205/45 R 17 88 W XL | ete | *
Mini (F55/F56/F57) | DUNLOP | Sport Maxx RT Run Flat | 205/45 R 17 88 W XL R-F | ete | *
Mini (F55/F56/F57) | HANKOOK | Ventus S1 evo 2 Run Flat | 205/45 R 17 88 W XL R-F | ete | *
Mini (F55/F56/F57) | PIRELLI | Cinturato P7 Run Flat | 205/45 R 17 88 W XL R-F | ete | *
Mini (F55/F56/F57) | PIRELLI | P Zero | 205/45 R 17 88 Y XL | ete | *
Mini (F55/F56/F57) | DUNLOP | Sport Maxx RT Run Flat | 205/40 R 18 86 W XL R-F | ete | *
Mini (F55/F56/F57) | PIRELLI | Cinturato P7 Run Flat | 205/40 R 18 86 W XL R-F | ete | *
Mini Clubman (F54) | MICHELIN | Energy Saver+ | 205/55 R 16 91 V | ete | *
Mini Clubman (F54) | PIRELLI | Cinturato P7 | 205/55 R 16 91 V | ete | *
Mini Clubman (F54) | BRIDGESTONE | Turanza ER300A Ecopia | 205/55 R 16 91 W | ete | *
Mini Clubman (F54) | HANKOOK | Ventus Prime 2 | 205/55 R 16 91 W | ete | *
Mini Clubman (F54) | BRIDGESTONE | Turanza ER300A Ecopia Run Flat | 205/55 R 16 91 W R-F | ete | *
Mini Clubman (F54) | BRIDGESTONE | Turanza T001 | 225/45 R 17 94 W XL | ete | *
Mini Clubman (F54) | DUNLOP | Sport Maxx RT2 | 225/45 R 17 94 W XL | ete | *
Mini Clubman (F54) | BRIDGESTONE | Turanza T001 Run Flat | 225/45 R 17 91 W R-F | ete | *
Mini Clubman (F54) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 17 91 W R-F | ete | *
Mini Clubman (F54) | BRIDGESTONE | Potenza S001 Run Flat | 225/40 R 18 92 Y XL R-F | ete | *
Mini Clubman (F54) | PIRELLI | Cinturato P7 Run Flat | 225/40 R 18 92 Y XL R-F | ete | *
Mini Clubman (F54) | MICHELIN | Pilot Super Sport | 225/40 ZR 18 92 Y XL | ete | *
Mini Clubman (F54) | BRIDGESTONE | Potenza S001 Run Flat | 225/35 R 19 88 Y XL R-F | ete | *
Mini Clubman (F54) | PIRELLI | P Zero Run Flat | 225/35 R 19 88 Y XL R-F | ete | *
Mini Countryman (F60) | BRIDGESTONE | Turanza T001 | 205/65 R 16 95 W | ete | *
Mini Countryman (F60) | DUNLOP | Sport BluResponse | 205/65 R 16 95 W | ete | *
Mini Countryman (F60) | KUMHO | Ecowing ES01 KH27 | 205/65 R 16 95 W | ete | *
Mini Countryman (F60) | BRIDGESTONE | Turanza T001 I | 225/55 R 17 97 W | ete | *
Mini Countryman (F60) | CONTINENTAL | ContiPremiumContact 5 | 225/55 R 17 97 W | ete | *
Mini Countryman (F60) | GOODYEAR | EfficientGrip Performance | 225/55 R 17 97 W | ete | *
Mini Countryman (F60) | PIRELLI | Cinturato P7 | 225/55 R 17 97 W | ete | *
Mini Countryman (F60) | BRIDGESTONE | Turanza T001 I Run Flat | 225/55 R 17 97 W R-F | ete | *
Mini Countryman (F60) | MICHELIN | Primacy 3 Run Flat | 225/55 R 17 97 W R-F | ete | *
Mini Countryman (F60) | PIRELLI | Cinturato P7 Run Flat | 225/55 R 17 97 W R-F | ete | *
Mini Countryman (F60) | BRIDGESTONE | Turanza T001 | 225/50 R 18 99 W XL | ete | *
Mini Countryman (F60) | PIRELLI | P Zero | 225/50 R 18 99 W XL | ete | *
Mini Countryman (F60) | BRIDGESTONE | Turanza T001 Run Flat | 225/50 R 18 95 W R-F | ete | *
Mini Countryman (F60) | PIRELLI | Cinturato P7 Run Flat | 225/50 R 18 95 W R-F | ete | *
Mini Countryman (F60) | BRIDGESTONE | Potenza S001 Run Flat | 225/45 R 19 92 W R-F | ete | *
Mini Countryman (F60) | DUNLOP | Sport Maxx RT2 Run Flat | 225/45 R 19 92 W R-F | ete | *
Mini Countryman (F60) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 19 92 W R-F | ete | *
Mini Countryman (F60) | PIRELLI | P Zero | 225/45 R 19 96 W XL | ete | *
Mini Countryman / Paceman (R60/R61) | BRIDGESTONE | Dueler H/P Sport Ecopia | 205/60 R 16 92 H | ete | *
Mini Countryman / Paceman (R60/R61) | CONTINENTAL | ContiPremiumContact 2 | 205/60 R 16 92 H | ete | *
Mini Countryman / Paceman (R60/R61) | MICHELIN | Energy Saver | 205/60 R 16 92 H | ete | *
Mini Countryman / Paceman (R60/R61) | MICHELIN | Energy Saver | 205/60 R 16 92 V | ete | *
Mini Countryman / Paceman (R60/R61) | CONTINENTAL | ContiPremiumContact 2 | 205/55 R 17 91 V | ete | *
Mini Countryman / Paceman (R60/R61) | DUNLOP | SP Sport FastResponse | 205/55 R 17 91 V | ete | *
Mini Countryman / Paceman (R60/R61) | PIRELLI | Cinturato P7 | 205/55 R 17 91 V | ete | *
Mini Countryman / Paceman (R60/R61) | CONTINENTAL | ContiPremiumContact 2 Run Flat | 205/55 R 17 91 V R-F | ete | *
Mini Countryman / Paceman (R60/R61) | BRIDGESTONE | Dueler H/P Sport Run Flat | 205/55 R 17 91 V R-F | ete | *
Mini Countryman / Paceman (R60/R61) | PIRELLI | Cinturato P7 Run Flat | 205/55 R 17 91 V R-F | ete | *
Mini Countryman / Paceman (R60/R61) | MICHELIN | Primacy 3 | 205/55 R 17 91 W | ete | *
Mini Countryman / Paceman (R60/R61) | BRIDGESTONE | Dueler H/P Sport Run Flat | 225/45 R 18 91 V R-F | ete | *
Mini Countryman / Paceman (R60/R61) | CONTINENTAL | ContiSportContact 5 Run Flat | 225/45 R 18 91 V R-F | ete | *
Mini Countryman / Paceman (R60/R61) | GOODYEAR | EfficientGrip Run Flat | 225/45 R 18 91 V R-F | ete | *
Mini Countryman / Paceman (R60/R61) | PIRELLI | Cinturato P7 Run Flat | 225/45 R 18 91 V R-F | ete | *
Mini Countryman / Paceman (R60/R61) | PIRELLI | P Zero | 225/45 R 18 91 W | ete | *
BMW Série 5 (G30/G31/G38) | MICHELIN | Pilot Super Sport | 245/35 R 20 95 Y XL | ete | *
BMW Série 5 (G30/G31/G38) | MICHELIN | Pilot Super Sport | 275/30 R 20 97 Y XL | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | MICHELIN | Energy Saver | 205/60 R 16 92 V | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | CONTINENTAL | ContiPremiumContact 5 | 205/60 R 16 92 V | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | HANKOOK | Ventus S1 evo 2 | 205/60 R 16 92 V | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | KUMHO | Ecowing ES01 KH27 | 205/60 R 16 92 V | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | BRIDGESTONE | Turanza T001 Run Flat | 205/60 R 16 92 V R-F | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | CONTINENTAL | ContiPremiumContact 5 Run Flat | 205/60 R 16 92 V R-F | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | GOODYEAR | EfficientGrip Performance Run Flat | 205/60 R 16 92 V R-F | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | HANKOOK | Ventus S1 evo 2 Run Flat | 205/60 R 16 92 V R-F | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | PIRELLI | Cinturato P7 Run Flat | 205/60 R 16 92 W R-F | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | MICHELIN | Primacy 3 | 205/55 R 17 91 W | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | BRIDGESTONE | Turanza T001 | 205/55 R 17 91 W | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | HANKOOK | Ventus S1 evo 2 | 205/55 R 17 91 W | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | KUMHO | Ecowing ES01 KH27 | 205/55 R 17 91 W | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | BRIDGESTONE | Turanza T001 Run Flat | 205/55 R 17 91 W R-F | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | GOODYEAR | EfficientGrip Performance Run Flat | 205/55 R 17 91 W R-F | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | MICHELIN | Primacy 3 Run Flat | 205/55 R 17 91 W R-F | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | BRIDGESTONE | Potenza S001 Run Flat | 225/45 R 18 91 W R-F | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | MICHELIN | Primacy 3 Run Flat | 225/45 R 18 91 W R-F | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | PIRELLI | P Zero | 225/45 R 18 91 W | ete | *
BMW Série 2 Active Tourer / Gran Tourer (F45/F46) | CONTINENTAL | ContiSportContact 5 Run Flat | 225/40 R 19 89 W R-F | ete | *
BMW i3 (I01) | BRIDGESTONE | Ecopia EP500 | 155/70 R 19 84 Q | ete | *
BMW i3 (I01) | BRIDGESTONE | Ecopia EP500 | 175/60 R 19 86 Q | ete | *
BMW i3 (I01) | BRIDGESTONE | Ecopia EP500 | 155/60 R 20 80 Q | ete | *
BMW i3 (I01) | BRIDGESTONE | Ecopia EP500 | 175/55 R 20 85 Q | ete | *
BMW i3 (I01) | BRIDGESTONE | Ecopia EP500 | 175/55 R 20 89 Q XL | ete | *
BMW i8 (I12) | BRIDGESTONE | Potenza S001 I | 195/50 R 20 93 W XL | ete | *
BMW i8 (I12) | BRIDGESTONE | Potenza S001 I | 215/45 R 20 95 W XL | ete | *
BMW i8 (I12) | BRIDGESTONE | Potenza S001 | 215/45 R 20 95 W XL | ete | *
BMW i8 (I12) | BRIDGESTONE | Potenza S001 | 245/40 R 20 99 W XL | ete | *
BMW i8 (I12) | BRIDGESTONE | Potenza S001 II | 245/40 R 20 99 W XL | ete | *
Audi A1 (8X) | BRIDGESTONE | Potenza S001 | 215/40 R 17 87 W XL | ete | AO
Audi A3 (8V) | CONTINENTAL | ContiSportContact 5P | 235/35 R 19 91 Y XL | ete | AO
Audi A6 (4G) | GOODYEAR | Eagle F1 Asymmetric | 255/40 R 19 100 Y XL | ete | AO
Audi A7 (4G) | GOODYEAR | Eagle F1 Asymmetric | 255/40 R 19 100 Y XL | ete | AO
Audi Q2 (GA) | BRIDGESTONE | Turanza T001 | 215/50 R 18 92 W | ete | AO
Audi Q7 / SQ7 (4M) | CONTINENTAL | ContiSportContact 5 SUV | 285/40 R 21 109 Y XL | ete | AO
Audi Q7 (4M) | HANKOOK | Ventus S1 evo SUV | 285/35 R 22 106 Y XL | ete | AO
Audi A6 (4A) | PIRELLI | P Zero | 255/40 R 20 101 Y XL | ete | AO
Audi A5 (F5) | CONTINENTAL | WinterContact TS 850 P | 205/60 R 16 92 H M+S | hiver | AO
Audi A6 (4G) sauf allroad | PIRELLI | Winter Sottozero Serie II | 225/60 R 16 98 H M+S | hiver | AO
Audi A7 (4G) | PIRELLI | Winter Sottozero Serie II | 225/55 R 17 97 H M+S | hiver | AO
Audi Q2 (GA) | BRIDGESTONE | Blizzak LM001 | 215/55 R 17 94 V M+S | hiver | AO
Audi A4 (F4) | DUNLOP | SP Winter Sport 3D | 205/60 R 16 92 H M+S | hiver | AO
Audi A3, A3 Sportback (8V) | BRIDGESTONE | Blizzak LM32 | 205/55 R 16 91 H M+S | hiver | AO
Audi Q2 (GA) | MICHELIN | Alpin 5 | 205/60 R 16 92 H M+S | hiver | AO
Audi Q5 (FY) | CONTINENTAL | WinterContact TS 850 P SUV | 235/65 R 17 104 H M+S | hiver | AO
Audi A1 (8X) | MICHELIN | Alpin A4 | 185/60 R 15 88 H XL M+S | hiver | AO
Maserati Ghibli (2013–, avant, jantes 18") | PIRELLI | P Zero | 235/50 ZR 18 101 Y XL | ete |
Maserati Ghibli (2013–, arrière, jantes 18") | PIRELLI | P Zero | 275/45 ZR 18 107 Y XL | ete |
Maserati Ghibli (2013–, avant, jantes 19") | PIRELLI | P Zero | 245/45 ZR 19 98 Y | ete |
Maserati Ghibli (2013–, arrière, jantes 19") | PIRELLI | P Zero | 275/40 ZR 19 101 Y | ete |
Maserati Ghibli (2013–, avant, jantes 20") | PIRELLI | P Zero | 245/40 ZR 20 99 Y XL | ete |
Maserati Ghibli (2013–, arrière, jantes 20") | PIRELLI | P Zero | 285/35 ZR 20 100 Y | ete |
Maserati Ghibli (2013–, avant, jantes 21") | PIRELLI | P Zero | 245/35 ZR 21 96 Y XL | ete |
Maserati Ghibli (2013–, arrière, jantes 21") | PIRELLI | P Zero | 285/30 ZR 21 100 Y XL | ete |
Maserati Quattroporte (2013–, avant, jantes 19") | PIRELLI | P Zero | 245/45 ZR 19 98 Y | ete |
Maserati Quattroporte (2013–, arrière, jantes 19") | PIRELLI | P Zero | 275/40 ZR 19 101 Y | ete |
Maserati Quattroporte (2013–, avant, jantes 20") | PIRELLI | P Zero | 245/40 ZR 20 99 Y XL | ete |
Maserati Quattroporte (2013–, arrière, jantes 20") | PIRELLI | P Zero | 285/35 ZR 20 100 Y | ete |
Maserati Quattroporte (2013–, avant, jantes 21") | PIRELLI | P Zero | 245/35 ZR 21 96 Y XL | ete |
Maserati Quattroporte (2013–, arrière, jantes 21") | PIRELLI | P Zero | 285/30 ZR 21 100 Y XL | ete |
Maserati Levante (2016–, tous, jantes 18") | PIRELLI | Scorpion Verde | 255/60 R 18 112 W XL | ete |
Maserati Levante (2016–, avant, jantes 19") | PIRELLI | P Zero | 265/50 R 19 110 Y XL | ete |
Maserati Levante (2016–, arrière, jantes 19") | PIRELLI | P Zero | 295/45 R 19 113 Y XL | ete |
Maserati Levante (2016–, avant, jantes 20") | PIRELLI | P Zero | 265/45 R 20 108 Y XL | ete |
Maserati Levante (2016–, arrière, jantes 20") | PIRELLI | P Zero | 295/40 R 20 110 Y XL | ete |
Maserati Levante (2016–, avant, jantes 21") | PIRELLI | P Zero | 265/40 R 21 105 Y XL | ete |
Maserati Levante (2016–, arrière, jantes 21") | PIRELLI | P Zero | 295/35 R 21 107 Y XL | ete |
Maserati Quattroporte (2013–, avant, jantes 19") | PIRELLI | Winter Sottozero 3 | 245/45 R 19 98 W M+S | hiver |
Maserati Quattroporte (2013–, arrière, jantes 19") | PIRELLI | Winter Sottozero 3 | 275/40 R 19 101 W M+S | hiver |
Maserati Quattroporte (2013–, avant, jantes 20") | PIRELLI | Winter Sottozero 3 | 245/40 R 20 99 W XL M+S | hiver |
Maserati Quattroporte (2013–, arrière, jantes 20") | PIRELLI | Winter Sottozero 3 | 285/35 R 20 100 W M+S | hiver |
Maserati Quattroporte (2013–, avant, jantes 21") | PIRELLI | Winter Sottozero 3 | 245/35 R 21 96 W XL M+S | hiver |
Maserati Quattroporte (2013–, arrière, jantes 21") | PIRELLI | Winter Sottozero 3 | 285/30 R 21 100 W XL M+S | hiver |
Subaru WRX STI (2017-, Japon et export) | YOKOHAMA | Advan Sport V105 | 245/35 R 19 89 W | ete |
Subaru Impreza (2016-, Japon) | YOKOHAMA | Advan Sport V105 | 225/40 R 18 88 W | ete |
Subaru Impreza (2016-, Australie) | YOKOHAMA | Advan Sport V105 | 225/40 R 18 92 W | ete |
Audi RS 5 Coupé (2017-, jantes 19" de série) | HANKOOK | Ventus S1 evo 2 | 265/35 R 19 98 Y XL | ete |
Audi RS 4 Avant (2018-, jantes 19" de série) | HANKOOK | Ventus S1 evo 2 | 265/35 R 19 98 Y XL | ete |
Audi RS 5 Coupé (2017-, jantes 20" en option) | HANKOOK | Ventus S1 evo 2 | 275/30 R 20 97 Y XL | ete |
Toyota Esquire (2014-, Japon) | YOKOHAMA | BluEarth E52 | 195/65 R 15 91 S | ete |
Lexus IS (2013-) | YOKOHAMA | BluEarth E51 | 225/45 R 17 91 W | ete |
Mazda3 (2019-) | YOKOHAMA | BluEarth-GT AE51 | 205/60 R 16 92 V | ete |
BMW X3 / X4 (G01/G02, dès 07/2019) | YOKOHAMA | Advan Sport V107 | 225/60 R 18 104 W | ete |
Mercedes-AMG GLE 53 4MATIC+ Coupé (2019-, avant, jantes 22") | YOKOHAMA | Advan Sport V107 | 285/40 ZR 22 110 Y | ete |
Mercedes-AMG GLE 63 4MATIC+ / Coupé (2020-, avant, jantes 22") | YOKOHAMA | Advan Sport V107 | 285/40 ZR 22 110 Y | ete |
Mercedes-AMG GLE 53 4MATIC+ Coupé (2019-, arrière, jantes 22") | YOKOHAMA | Advan Sport V107 | 325/35 ZR 22 114 Y | ete |
Mercedes-AMG GLE 63 4MATIC+ / Coupé (2020-, arrière, jantes 22") | YOKOHAMA | Advan Sport V107 | 325/35 ZR 22 114 Y | ete |
Mercedes-AMG GLE 53 4MATIC+ Coupé (2019-, jantes 20") | YOKOHAMA | Advan Sport V107 | 275/50 ZR 20 113 Y | ete |
Mercedes-AMG GLE 63 4MATIC+ / Coupé (2020-, jantes 20") | YOKOHAMA | Advan Sport V107 | 275/50 ZR 20 113 Y | ete |
Mercedes-AMG GLS 63 4MATIC+ (2019-, avant) | YOKOHAMA | Advan Sport V107 | 285/45 ZR 22 114 Y | ete |
Mercedes-AMG GLS 63 4MATIC+ (2019-, arrière) | YOKOHAMA | Advan Sport V107 | 325/40 ZR 22 114 Y | ete |
Mercedes-AMG GLB 35 4MATIC (12/2019-, jantes 21") | YOKOHAMA | Advan Sport V107 | 255/35 ZR 21 98 Y | ete |
BMW X3 (G01, dès 11/2017) | HANKOOK | Ventus S1 evo 2 SUV | 225/60 R 18 104 W XL | ete |
Mercedes-AMG CLE 53 4MATIC+ Coupé (2023-, avant, jantes 19") | YOKOHAMA | Advan Sport V107 | 265/40 ZR 19 102 Y | ete |
Mercedes-AMG CLE 53 4MATIC+ Coupé (2023-, arrière, jantes 19") | YOKOHAMA | Advan Sport V107 | 295/35 ZR 19 104 Y | ete |
BMW iX3 (G08, 2021-) | YOKOHAMA | Advan Sport V107 | 245/50 R 19 105 W | ete | *
Mazda CX-90 (2023-, Australie) | YOKOHAMA | Advan V61 | 265/55 R 19 109 V | ete |
Mazda CX-60 (2022-) | YOKOHAMA | Advan V61 | 235/60 R 18 103 V | ete |
Mazda CX-60 (2022-) | YOKOHAMA | Advan V61 | 235/60 R 18 107 V | ete |
Mazda CX-60 (2022-) | YOKOHAMA | Geolandar X-CV | 235/60 R 18 103 H | ete |
Lexus RX (5e gén., 2022-, hors Japon) | YOKOHAMA | Advan V61 | 235/60 R 19 103 V | ete |
Volkswagen ID.7 (2023-, jantes 21") | CONTINENTAL | EcoContact 7 S | 235/40 R 21 98 H XL | ete |
Volkswagen ID.7 (2023-, jantes 21") | CONTINENTAL | EcoContact 7 S | 265/35 R 21 101 H XL | ete |
Volkswagen ID. Buzz (2022-) | CONTINENTAL | EcoContact 6 Q | 235/55 R 19 105 T XL | ete |
Volkswagen ID. Buzz (2022-) | CONTINENTAL | EcoContact 6 Q | 255/50 R 19 107 T XL | ete |
Volkswagen ID. Buzz (2022-) | CONTINENTAL | EcoContact 6 Q | 235/50 R 20 104 T XL | ete |
Volkswagen ID. Buzz (2022-) | CONTINENTAL | EcoContact 6 Q | 265/45 R 20 108 T XL | ete |
Volkswagen ID. Buzz (2022-, avant, jantes 21", hors Cargo) | HANKOOK | Ventus S1 evo 3 ev | HL 235/45 R 21 104 T XL | ete |
Volkswagen ID. Buzz (2022-, arrière, jantes 21", hors Cargo) | HANKOOK | Ventus S1 evo 3 ev | HL 265/40 R 21 108 T XL | ete |
"""


def pneus_marques_complements():
    res = construire(LISTE, HOMOLOGATIONS)
    for d in res:  # marquage réel sur le flanc : ALP (code interne ALPINA, distinct d'Alpine)
        d["marquages"] = " ".join("ALP" if m == "ALPINA" else m for m in d["marquages"].split())
    return res
