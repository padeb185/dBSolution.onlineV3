# -*- coding: utf-8 -*-
"""
Pneus des véhicules anciens (« ancêtres », années 1930-1990), y compris les tailles que les listes modernes ne savent
pas écrire (voir voiture_pneus/dimension.py) :
  - radial sans série : « 125 R 15 », « 5,50 R 16 » (hauteur vide) ;
  - jante métrique : « 125 R 400 », « 165 R 400 » (jante en mm) ; TRX « 190/65 R 390 » ;
  - diagonal : « 6.00-16 », « 5,50-18 », « 130/140-40 » (hauteur et indices vides : tables de charge).
  - à talons (beaded edge / clincher) : « 895 x 135 », « 30 x 3 1/2 » (diamètre extérieur x section).

Sources consultées en décembre 2026 :
- Pirelli Collezione (gamme Pirelli des pneus d'époque, véhicules 1930-2000) : brochure « Pirelli Tyre Range for
  Classic & Vintage cars » (2019, diffusée par Longstone Tyres) et communiqués Pirelli. La brochure associe à chaque
  dimension les véhicules d'époque concernés (CODE « PC ») ; ce sont les applications indiquées par Pirelli, pas
  forcément une monte d'usine. Lignes dont l'association dimension / véhicules est ambiguë dans la brochure : non
  reprises (165R400 / 175R400 hors Alfa Romeo 2600 SZ, liste commune 145R13 / 145R14 / 165R14, 185R15 / 185R16 hors
  Aston Martin).
- Michelin Classic : « Classic Tyres 2021-2022 Collection Databook » (Michelin) pour les dimensions et indices
  (CODE « MC », sans véhicule : le catalogue ne donne pas d'application) ; montes d'origine Citroën, Porsche, De Tomaso
  et Maserati d'après le spécialiste Longstone Tyres et Design911 (CODE « ORI »).
- Porsche 356 (pré-A 5.00/5.25-16 ; 356 A / B / C et Speedster 1600 en 5.60-15 diagonal, Firestone, Metzeler,
  Continental ou Dunlop selon les voitures, option radiale Pirelli Cinturato CA67 165 HR 15 ; 356 A Carrera 1956 en
  Continental Record 5.90-15) : Longstone Tyres (page Porsche 356). Marque non précisée : manufacturier « Autre ».
- Porsche 550 Spyder : Dunlop diagonaux 5.00/5.25-16 (ressource « All things Original 550 Spyder », citée par
  Speedster Owners) ; gamme d'époque non nommée.
- VW Coccinelle 1200 / 1300 / 1500 et Karmann Ghia : 5.60-15 diagonal ; option radiale 155 SR 15 à partir de 1971
  (Vintage Tyres), Michelin X 155 TR 15 monté en usine sur certaines voitures (Longstone Tyres). Super Beetle
  175/70 R 15 Cinturato CN36 : voir la ligne Pirelli Collezione.
- Michelin Classic, site officiel (michelin.co.uk/classic, fiches de gamme consultées le 22/12/2026) : gammes absentes
  du Databook 2021-2022 (XAS FF, MXV3-A, X M+S 244, Pilot Sport, Pilot Sport PS2, Primacy 3 et Pilot Exalto PE2
  « DT ») avec dimension et indices tels que publiés ; véhicules indiqués par Michelin dans la fiche de gamme
  (Dodge Viper 1992-2002 et Corvette C4 pour le Pilot Sport PS2, Ferrari Testarossa pour le Pilot Sport, Alpine A310 V6 /
  GTA pour le MXW, BMW 635 CSi pour le TRX GT-B, Jaguar XK 150 pour le Pilote X) : applications indiquées par Michelin,
  pas forcément une monte d'usine. Non repris faute d'indices publiés : Pilot SX MXX3 205/55 ZR 16 et 245/45 ZR 16
  (Porsche 964, 993, 930), Pilot Sport 275/35 ZR 18, 345/35 ZR 18 et 235/45 ZR 17.
- Véhicules d'avant 1915 à pneus à talons (CODE « REP ») : la dimension est celle d'époque, le pneu cité est une
  reproduction conseillée aujourd'hui par un spécialiste, pas la marque montée à l'époque. Longstone Tyres (pages
  Ford Model T, Rolls-Royce Silver Ghost, 26 - 3, Bugatti Type 13 ; consultées le 23/12/2026) : Model T 30 x 3 avant et
  30 x 3 1/2 arrière (Wards Riverside), Silver Ghost 895 x 135 (Ensign Chevron Cord), De Dion-Bouton Vis-à-vis 26 x 3
  (Ensign), Bugatti Brescia Type 13 / 23 de 1920-1926 710 x 90 (Ensign Chevron Cord). Coker Tire (fiches produit relayées
  par JEGS et SHDP) : Firestone Non Skid 28 x 3 pour Buick 1904, Cadillac 1903-1906, Ford 1904 ; Excelsior 28 x 3 pour
  Cadillac Model A 1904 et Model K 1906, Ford Model AC et Model C 1904 ; Firestone Non Skid 34 x 4 pour Buick 1908-1918 et
  Cadillac 1908-1911 (applications données par marque et année, pas par modèle : à vérifier).
  Même source : Excelsior 28 x 3 aussi pour Oldsmobile Model 6C 1904 et Model B 1905-1906 ; Firestone Clincher
  Smooth 30 x 3 pour Ford Model T 1909-1925.
- Années 1910-1930, pneus à talons (CODE « REP ») : Vintage Tyres (vintagetyres.com, fiches Ensign Chevron Cord 710x90,
  760x90, 810x90, 815x105, 820x120, 880x120, 895x135 et Waymaster Cord 715x115, consultées le 23/12/2026) : chaque fiche
  donne la liste des voitures à roues à talons pour lesquelles la taille convient ; noms de modèles repris tels que
  publiés (« C0 », « D0 », « GI »…). La fiche 815x105 écrit « 815x115 » dans sa phrase : titre et caractéristiques
  (815x105) retenus. Pages « vehicle-make » du même site (monte standard) : Lancia Lambda 765x105 de 1921 à 1926, Delage
  DE 765x105 puis 815x105, Delage DI / DIS, Voisin C1 et Vauxhall 30-98 (jusqu'en 1927) en 820x120, avec l'Excelsior
  Beaded Edge proposé dans ces tailles.
- Années 1930-1950 (CODE « REP ») : pages modèle de Longstone Tyres consultées le 23/12/2026 (Rolls-Royce 20/25, 25/30,
  Phantom 1, 2, 3, Silver Wraith ; Delage D6, D8 ; Jaguar). Monte d'époque indiquée : 20/25 en 600-19, Phantom I en
  700-21, Phantom III et Delage D8 en 700-18, Silver Wraith 6.50x17 (1946-1953) puis 7.50x16, Delage D6 600x19 puis
  550x18 (D6-11) puis 600/650-17. Pneus conseillés repris : Michelin D.R., Ensign B5 / F4, Lucas Custom Classic,
  Pirelli Stella Bianca, Dunlop RS5 600H16 (« crossply option for XKs »). Non repris faute de gamme nommée : « 7.00-18
  Bedford » (Phantom III, Delage D8), Firestone 7.00 x 18 et 7.50 x 16, Lucas 32x4½ / 525x21 / 600x20 (Rolls-Royce 20 HP).
- Années 1930-1950, lot 2 (Longstone Tyres, pages modèle consultées le 23/12/2026) : Derby Bentley (3½ en 5.25X18
  India d'origine, 4¼ en 5.50X18 puis 6.00/6.50-17), Bentley 3 Litre / 4½ / 6½, Bentley MkVI (« original equipment …
  670 H 16 Dunlop RS5 », la même page disant aussi 650/670X16 India à l'origine et RS5 sur la R-Type : code ORI à
  vérifier), Bugatti Type 57, Morgan 4/4, BMW d'avant-guerre (303 en 525-16, 328 en 550-16), Aston Martin DB2 (600-16
  d'origine) et DB2/4, Aston Martin d'avant-guerre, Land Rover (6.00 x 16 Avon Traction Mileage), Morris Minor (5.20-14
  Dunlop D75 d'origine sur Minor 1000 / Traveller), Lagonda LG45, M45 et 3 Litre. Non repris faute de gamme : Firestone
  et Lucas 5.25 x 21 (Bentley 3 Litre, 4½), Lucas 440/450x21 (Aston Martin), radiaux 155 / 165 R15 de la MG TD.
- Années 1930-1950, lot 3 (Longstone Tyres, pages modèle et pages produit consultées le 23/12/2026) : Alfa Romeo 6C
  (5.50-18 Stella Bianca, « it was OE »), Riley 9 (400/450-19), Bugatti Type 35 (710-90 à talons puis 450-19 dès 1925),
  Type 37, Type 40, MG TB / TC, Triumph Roadster (575-16 d'origine, 600-16 conseillé), Alvis Speed 25 et 4.3 Litre,
  Mercedes 170 V (5.50-16) et 170 S (640-15), Austin 12/4 ; listes « ideal tyre for » des fiches Michelin D.R.
  4.00/4.50 x 19 et 4.75/5.00 x 19. Non repris faute de gamme nommée : pneus « Longstone » 3.50 x 19 (Austin Seven),
  4.00/4.50 x 19 et 400/450x18 (Austin Ten), Lucas 5.50 x 19 et 5.25/5.50 x 17, Excelsior 4.75/5.00x17 (Mercedes 170 H) ;
  Blockley (Talbot-Lago T26 en 6.00x18, Alfa Romeo 6C 2300 / 2500 en 550x18, Riley RM, Bugatti Type 43) : fabricant
  cité par son propre site, sans gamme nommée.
- Années 1930-1950, lot 4 (Longstone Tyres, pages modèle consultées le 23/12/2026) : Jaguar SS100 (5.50-18), Mark V
  et Mark VII (670 H 16 Dunlop RS5, « we believe OE » pour la Mark VII), Jowett Javelin, Bristol 401 (600-16 d'origine),
  Lancia Aprilia (140-40 en 1937-1939 puis 165-400), Fiat Topolino (4.00-15 puis 4.25-15, équivalent radial 125 SR 15
  Michelin X), Ferrari 166 (« originally equipped 5.90 X 15 Dunlop RS5 »), Porsche 356 pré-A (500-16 ou 525-16), VW
  Coccinelle (5.60-15 ; 155 TR 15 X ou 165 SR 15 XZX conseillés), Rover P5 (640 H 15 Avon Super Safety d'origine).
  Coker Tire (fiche BFGoodrich Silvertown 600-16, tableau des véhicules) : modèles américains repris tels que listés.
  Non repris faute de gamme : Excelsior et Waymaster 4.00/4.25 x 15 (Topolino), BF Goodrich 650-16 et 700-16,
  Firestone 6.00-16.
- Années 1930-1950, lot 5 (consulté le 23/12/2026). Coker Tire : fiches BFGoodrich Silvertown 600-16, 650-16 et
  700-16 ; les tableaux de véhicules sont établis PAR DIMENSION (le même tableau figure sous les fiches Firestone,
  Coker Classic et Excelsior) : ils indiquent la dimension d'époque, pas la marque montée en usine. Longstone Tyres :
  Austin A40 Devon / Dorset / Somerset, Hillman Minx, Austin A90 / A70, Standard Flying 14 / Vanguard, Austin 7 Ruby
  (« original Ruby tyres were 400X17 Dunlop "90" »), Allard L / P1 (6.25-16 d'origine, plus fabriqué) et J2 (600-16),
  Jeep Willys MB et CJ-2A / 3A / 3B (6.00-16 NDT, marque Lucas sur la fiche produit), Austin-Healey 100 (Dunlop RS4,
  hors période). Non repris faute de gamme : Firestone 6.00-16 / 6.50-16 / 7.00-16 (série « Firestone Classic »),
  pneus de marque propre « Longstone » (Austin 7 3.50-19, Ruby 4.00/4.25-17, Austin Ten 4.00/4.50-18).
- Années 1930-1950, lot 6 (consulté le 23/12/2026). Longstone Tyres : Citroën Traction (150/160 x 40 SCSS pour les
  10 et 11 CV), 9CV, 2CV (125 R 400, ou 135 R 400), Renault 4CV (135 R 400 avant 1956, puis 135 SR 15 ZX), Peugeot 203
  (155 R 400 avant 1954, puis 155-15), Sunbeam-Talbot 90, Wolseley 6/80 (600-15 d'origine, seul un Dunlop Racing existe
  encore, non repris), Mercedes 300 SL (hors période). Coker Tire : fiches BFGoodrich Silvertown 650-16 (suite), 670-15,
  760-15 et 820-15 ; tableaux PAR DIMENSION, limités ici aux années jusqu'au début des années 1950.
- Années 1930-1950, lot 7 (consulté le 23/12/2026). Longstone Tyres : Rover P3 (525-17 / 550-17, puis 575-16 sur
  certaines 1949), Humber Snipe / Hawk / Super Snipe, Delahaye 175 et 148, Ford Prefect (450-17 de 1938 à 1945, puis
  500-16) et Anglia, Maserati 3500 GT (« at first Maserati fitted 6.50-16 PIRELLI STELLA BIANCA », hors période, pneu
  non refabriqué à ce jour). Vintage Tyres : Delahaye 135 (550-18 dans les années 1930, 600-17 après-guerre ;
  Excelsior Comp H 550-18 listé). Non repris faute de gamme : Avon 5.25/5.50 x 17 (Rover P3), Lucas 5.25/5.50 x 17
  (Armstrong Siddeley Lancaster / Typhoon / Whitley), Lucas 4.75/5.00 x 19 (Ford Model A), Excelsior 640-15 (Rover P4).
- Années 1930-1950, lot 8 (consulté le 23/12/2026). Coker Tire (fiche cokertire 700-17 « Tire Series Firestone
  Balloon », listes « Fits » des références 708000 et 709061 / 709065 relayées par SHDP et JEGS, fiche JEGS 700-19) :
  modèles repris tels que listés ; « Lincoln Continental » cité pour 1930-1932 non repris (anachronique). Longstone
  Tyres : Talbot Baby et M67, Mercedes Nürburg / Typ 500 (650-20), Fiat 508 Balilla (« left the factory on a 400x17 or
  425x17 PIRELLI STELLA BIANCA », plus fabriqué dans ces dimensions), Morris Eight (450 x 17), Fiat 1200 (hors période).
  Non repris faute de gamme : pneus « Longstone » (Singer Nine, Austin Ten, Balilla), Lucas 5.25/5.50 x 17 et Excelsior
  4.75/5.00 x 17 (Mercedes 170 de 1935 et 170 H). Talbot-Lago T26 : aucune recommandation publiée.
- Années 1930-1950, lot 9 (consulté le 23/12/2026). Références Coker relayées par SHDP (listes « Fits ») : Firestone
  Balloon 700-18 (72577 / 72585), 750-18 (72827), 650-19 (72572 / 72573), 700-19 (74447), 700-20 (77262 / 77265) ;
  Firestone 550/600-19 (72161 / 72162, fiche décrite « Deluxe Champion »). Lucas Classic Tires : Ford Model A,
  440/450-21 en 1928-1929 puis 475-19, pneus « LUCAS Olympic Tread ». Non repris faute de gamme : Firestone 525/550-17
  et 600/650-17 (série « Firestone Classic »), Excelsior 600/650-18, Lester 600-19 ; Excelsior Comp H 700-18 (pneu de
  compétition).
- Années 1930-1950, lot 10 (consulté le 23/12/2026). Références Coker relayées par SHDP : Firestone Balloon 700-21
  (789801 à 789803), 700-20 (77260, suite de la liste) ; Firestone 550-18 (713900 / 713910, liste « Fits »). Pour le
  550-18, la gamme « Deluxe Champion » et la Bentley Derby viennent de Vintage Tyres (fiche Firestone 550-18), la
  liste de véhicules de Coker : recoupement de deux sources. Non repris faute de gamme : Lucas 525/550-18 (Ford 1932),
  Firestone 475/500-20 ; Firestone Balloon 650-18 (fiche sans liste de véhicules).
- Années 1930-1950, lot 11 (consulté le 23/12/2026). Firestone 500/525-16 : nommé « Deluxe Champion » par Coker
  (relais SHDP / Chevelle Depot, liste « Fits » de la référence 635960) et par Vintage Tyres (Porsche 356 pré-A,
  Austin A40, Jowett Javelin, Singer SM Roadster, Hillman Minx). Coker BFGoodrich Silvertown 650-16 et 600-16 : suite
  des tableaux par dimension (dont « Import » : Bentley Mark VI, Rolls-Royce Silver Dawn). Longstone : Lancia Ardea
  série 4 (145 R 400) et Lambda. Vintage Tyres : Jaguar Mark V (670-16). Non repris : Ensign F4 14/15/16 x 50 (Lambda,
  format non géré), Firestone / Excelsior / Lester 525/550-17 sans gamme, Riley RM, Vanguard, Triumph 1800 (dimension
  seule). Sources épuisées pour Hotchkiss, Vauxhall, SS Jaguar, Lancia Augusta / Astura.
- Années 1930-1950, lot 12 et fin de la période (consulté le 23/12/2026). Coker : BFGoodrich Silvertown 710-15
  (tableau par dimension), suite du tableau 600-16 ; Goodyear Super Cushion 710-15 (« direct OE fitment on 1948
  through 1952 cars », marques citées sans modèle). Longstone : Volvo PV444 / 544 (590-15 ou 550-16), Panhard Dyna,
  Renault Frégate, liste Michelin pour Citroën (13 x 45 DR pour C4 et B14, 14 x 45 DR « original equipment » de la
  C6, 130/140 x 40 SCSS pour 8CV, 7A, 7B). Non repris faute de gamme : Firestone 550-16 et 600-16 (« pie crust »,
  série « Firestone Classic ») malgré de bonnes listes (Ford V8-60, Jowett Jupiter, Austin A70, Mercedes 170…).
- Années 1910-1930, lot 2 (consulté le 23/12/2026). Coker / JEGS, fiches Firestone Non Skid haute pression (« This
  tire fits … ») : 32x4, 33x4, 33x4.5, 33x5, 35x5, 36x4, 36x4.5, 37x5 ; marques et années citées, sans modèle.
  Longstone : Morris Bullnose (Oxford 710 x 90, Cowley 26x3, Oxford 1924-26 en 4.75/5.00 x 19), Austin 12 (765 x 105
  de 1921 à 1925), Bugatti Type 35 (710-90 d'origine), Rolls-Royce Silver Ghost tardive et New Phantom (700-21),
  Alvis 12/70 (Dunlop D2/103). Non repris faute de gamme : Lucas 32 x 4½ (Rolls-Royce 20 HP), 31 x 4 et 4.40/4.50 x 21
  (Alvis 12/40, Austin 12/4), 5.25 x 21 (Lagonda 2 Litre), 4.75/5.00 x 20 (Alvis Silver Eagle) ; pneus « Longstone ».
- Années 1910-1930, lot 3 et fin de la période (consulté le 23/12/2026). Longstone : Bentley 8 Litre (700-21),
  Peugeot 172 / 177 / 201 / 202, Citroën 5CV (700x80 jusqu'à mi-1924, 715-115 sur la 2 places), Mercedes SS (700X20),
  Isotta Fraschini 8B, fiche 6.50/7.00 x 20 Michelin D.R. (« tyre of choice » pour 370 Mannheim, 770, Hispano J12,
  Matford). Vintage Tyres : Bentley 6½ / Speed Six (700-21). Non repris faute de gamme : Firestone et Lucas 5.25 x 21
  (Bentley 3 Litre tardive et 4½, Vauxhall 14-40) ; BFGoodrich Silvertown Cord (aucun véhicule sur les fiches).
- Années 1950-1960, lot 1 (Longstone Tyres et Vintage Tyres, consultés le 23/12/2026) : Austin-Healey 100 / 3000
  (5.90 X 15 Dunlop RS5 d'origine ; la source donne aussi RS4 pour les BN1 / BN2) et Sprite, Triumph TR2 à TR6,
  Jaguar Mark 2, Mercedes Ponton / 190 SL / Heckflosse, Borgward Isabella, Alfa Romeo 1900 (Stella Bianca 6.00-16
  d'origine puis 165-400) / Giulietta / Giulia, Renault Dauphine, Peugeot 403, Saab 93, Rolls-Royce Silver Cloud et
  Bentley S (820-15 Avon Turbospeed d'origine). Les pneus dont les indices ne figuraient pas déjà au référentiel
  n'ont pas été saisis (pas d'indices inventés).
- Années 1950-1960, lot 2 (Longstone Tyres, cinturato.net, revue Alfieri relayée par Borrani, consultés le
  23/12/2026) : MG Magnette ZA / TD / TF, Ferrari 250 (Stella Bianca 6.00-16 de série sur les premières, puis
  Cinturato 185 VR 16, 185 VR 15 à partir de 1960), Maserati 3500 GT, BMW 507, Fiat 8V, Mini 1959 (« Tubeless
  520 - 10 Dunlop C41 »), Lotus Elite, Austin A30 / A35, Vauxhall Velox / Cresta / Victor, Sunbeam Rapier, Standard
  Ten, Jensen, AC, VW Type 3, NSU Prinz. Non repris faute de gamme : Firestone 5.60 x 15 (Karmann Ghia, DKW 3=6,
  Rapier), Camac ; MGA (dimension seule). Pneus radiaux absents du référentiel non saisis faute d'indices.
- Années 1950-1960, lot 3 (Longstone Tyres, consulté le 23/12/2026) : Jaguar Mark IX et Type S (640 H 15 Dunlop
  RS5 d'origine), Alfa Romeo 2600 / 2000, Austin Cambridge, Wolseley 15/60, Morris Oxford, Morris Minor (145 HR 14
  Cinturato), Daimler Conquest / SP250. Vérification faite dans tout le référentiel : Pirelli CA67 145 R 15 et
  155 R 13, CN54 125 R 12, CN36 165 R 13 et Dunlop SP44 145 R 10 n'y existent pas ; leurs véhicules (MG Magnette ZA,
  Standard Ten, Fiat Nuova 500, NSU Prinz, Borgward Isabella, Vauxhall Victor, BMW Isetta) restent sans ces pneus,
  faute d'indices dans la source.
- Années 1950-1960, lot 4 (Longstone Tyres, consulté le 23/12/2026) : Porsche 356 A / B / C, Rover P5 / P6,
  Triumph Herald (5.20-13 Dunlop C41 d'origine) et 1300, Riley 1.5, Wolseley 1500, Hillman Minx, Singer Gazelle,
  Simca Ariane / Chambord / 1300-1500, BMW 503, BMW 507 (600-16 Continental Super Record d'origine), Austin A40
  Farina, A95 / A99 / A110 Westminster (750-13 Dunlop RS5 d'origine sur A110 Mk2), Fiat 1100 Familiare. Longstone
  donne deux montes pour l'A99 (6.40-15 sur une page, 7.00-14 sur l'autre) : à vérifier sur le véhicule.
  Non repris : Pirelli CA67 155 R 13 (absent du référentiel) pour Herald break, Triumph 1300 et Fiat 1100 R.
- Années 1950-1960, lot 5 (Longstone Tyres, consulté le 23/12/2026) : rattachements seulement — VW Karmann Ghia,
  Sunbeam Alpine / Harrington, Triumph Vitesse / Roadster / Stag, Alvis TA14 / TA21 / TB21 / TC21 / TE21, Bristol
  406 / 407, Mercedes 300 SL, Ford Anglia 100E / 105E, Ford Popular 100E / 103E, Daimler Majestic Major. Non repris :
  Firestone 5.60 x 15 (Karmann Ghia) et Lucas 5.25/5.50 x 17 (gamme non nommée), Avon Turbosteel 670 R 16 (radial sans
  indices), Pirelli CN36 165 R 13 (absent du référentiel : Sunbeam Alpine III à V).
- Années 1910-1930, lot 4 (Longstone Tyres et Vintage Tyres, consultés le 23/12/2026) : Vauxhall 30-98 (880 x 120
  Ensign Chevron Cord), Frazer Nash 1925-1927 (710 x 90), Salmson AL (26 x 3), Amilcar M (12 x 45 Michelin DR),
  Austin Seven 1926-1935 (Avon Sidecar Triple Duty 350-19, Vintage Tyres), Waymaster Thirty 450-19 (fiche Vintage
  Tyres : Riley 9, MG Midget / Magna, Lea-Francis, Lagonda Rapier, Bugatti 35 / 37 / 40, Frazer Nash). Non repris :
  pneus de marque Longstone (3.50 x 19, 4.00/4.50 x 19) et Lucas / Firestone 5.25 x 21, 32 x 4 1/2, 31 x 4 — aucune
  gamme nommée ; Ensign 3-Stud 450-19 (pneu de course).
- Années 1910-1930, lot 5 (décision de l'utilisateur du 23/12/2026 : accepter les pneus sans gamme nommée, la gamme
  reprenant alors le nom de la marque, et le pneu de course Ensign 3-Stud) : Longstone 3.50 x 19 et 4.00/4.50 x 19,
  Lucas 5.25 x 21, 32 x 4 1/2, 31 x 4 et 6.00 x 20, Firestone 5.25 x 21 (pages Longstone Tyres). Fabricant LONGSTONE
  ajouté à FabricantPneus. Ensign 26 x 3 à talons : liste de la fiche Vintage Tyres « Ensign Beaded Edge Universal »
  (Austin 7 1923-24, AC, Morris Cowley, Rover 8 hp, Singer 10 hp, Wolseley 7 hp) et page Morgan trois-roues.
- Années 1910-1930, lot 6 (Longstone Tyres, consulté le 23/12/2026 ; règle « gamme = marque » quand la gamme n'est
  pas nommée) : Lucas 4.40/4.50 x 21, 5.25/5.50 x 18, 5.25/5.50 x 17, 4.75/5.00 x 20, 5.50 x 19, 4.75/5.00 x 19 et
  4.50 x 18 ; Longstone 4.00/4.50 x 18 et 4.00/4.25 x 17 ; Bedford 7.00-18 (Rolls-Royce Phantom III ; BEDFORD ajouté
  à FabricantPneus). Les « Lucas | Lucas » 4,40/4,50-21 et 4,75/5,00-19 sont peut-être les mêmes pneus que les
  « Lucas | Olympic » de même dimension (source différente, identité non vérifiée) : gardés séparés.
- Années 1910-1930, lot 7 (pages par dimension et pages modèle Longstone Tyres, consultées le 23/12/2026) : Firestone
  4.75/5.00 x 19 (Austin 12/4, Morris Oxford, Ford A), Lucas 6.00/6.50 x 18 (Austin 20 six cylindres), Lucas et
  B.F.Goodrich 5.50 x 20 (Vauxhall 20-60), Ensign Chevron Cord 820 x 120 (Delage DIS, Sunbeam 20/60), Excelsior
  765 x 105 (Le Zèbre Z 10), Longstone 4.00/4.50 x 19 (Morris Cowley Bullnose et Bugatti 35 en 27 x 4.40).
- Années 1910-1930, lot 8 (Longstone Tyres et Vintage Tyres, consultés le 23/12/2026) : Vauxhall 23-60 (880 x 120,
  5.25 x 21, 500 x 23 Lucas), Renault Primaquatre (11/12 x 45 Waymaster Thirty), Vivastella et Primastella (7.00 x 17
  Firestone, Ensign B5), Ensign B5 450/475/500-20 (fiche Vintage Tyres : Austin 12/4, Alvis Silver Eagle / Firebird /
  Firefly 12, Mercedes 370, Riley Stelvio), Alvis 12/50, Vauxhall 12-6 et 12-4. Le « Firestone | Firestone | 7,00-17 »
  est peut-être le même pneu que le « Firestone | Balloon | 7,00-17 » (identité non vérifiée) : gardés séparés.
- Années 1930-1940, reprise par décennie, lot 1 (fiches produit Vintage Tyres « ideal tyre for … » et pages modèle
  Longstone Tyres, consultées le 23/12/2026) : Ensign B5 (17, 18, 19 pouces) et F4 525/550/600-20, Avon Supreme
  525/550-17, Waymaster Thirty (17, 18, 19, 21 pouces, 11/12 x 45 et 13/14 x 45), Waymaster BL100 475/500-18 ;
  Renault Celtaquatre / Nervasport, Citroën 9CV / 10CV (Michelin SCSS, DR). Les listes Vintage Tyres étant coupées
  dans les extraits, seuls les modèles lus sont repris.
- Années 1930-1940, lot 2 (fiches produit Vintage Tyres lues en entier, 23/12/2026) : listes complétées pour
  Waymaster Thirty 525/550-18 et 13/14 x 45, BL100 475/500-18 ; nouveaux Avon Supreme 525/550-18, Waymaster BL100
  450-18, 450-17, 400/425-17 et 400/425/440-15, Waymaster Thirty 525/550/600-19, Avon Tourist 600-16 ; listes Avon
  Tourist 450-17, 550-16, 500/525-16 et Ensign F4 600/650-17.
- Années 1930-1940, lot 3 (fiches produit Vintage Tyres et Longstone Tyres, 23/12/2026) : Waymaster Premium 500/525-16,
  550-16, 575/600-16, 640-15 et 500/520-14 ; Ensign F4 600-21, 700-21 et 14/15/16 x 50 ; Michelin Double Rivet 550-18,
  12 x 45, 14 x 45, 15/16 x 45, 550/600-21 ; Avon Supreme 13/14 x 45. Excelsior Comp H : fiches sans liste de voitures.
- Années 1930-1940, lot 4 (fiches produit Vintage Tyres et Longstone Tyres, 23/12/2026) : Excelsior (gamme non
  nommée : 450-18, 475/500-17, 475/500-18, 525/550-18, 525/550-19, 600/650-18, 500/525-21, 600-16), Firestone Deluxe
  Champion 600-16, 550-16, 500/525-16, 670-16, 750-16, 650-20, Michelin Double Rivet (listes « fits cars including »),
  Michelin SCSS, Pirelli Stella Bianca 600-16 et 550-16.
- Années 1930-1940, lot 5 (Vintage Tyres, fiches produit et pages par véhicule, 23/12/2026) : Firestone Deluxe
  Champion 700-19 et 650-16, Excelsior 500/525-16, 650-16 et 525/550-17, BFGoodrich 650-16 ; listes complétées sur
  Waymaster Thirty 450-19 et 475/500-19, Waymaster BL100 475/500-18, Avon Supreme 525/550-17.
- Années 1930-1940, lot 6 (pages « par véhicule » de Vintage Tyres, 23/12/2026) : seuls les pneus dont la taille
  correspond à la monte d'origine annoncée par la page sont saisis (Alvis, Austin, SS Jaguar 100, MG SA, Lagonda V12,
  Riley Pathfinder). Firestone 600-19, 525/550-17, 550-18, 440/450-21 : gamme non nommée par la page.
- Années 1930-1940, lot 7 (pages « par véhicule » de Vintage Tyres et pages modèle Longstone, 23/12/2026) : Bentley
  de Derby, 4.5 Litre et 8 Litre, Lagonda M45 / LG45, Rolls-Royce 20/25, 25/30 et Phantom III, Morris Six et Eight.
- Années 1930-1940, lot 8 (pages « par véhicule » de Vintage Tyres et pages modèle Longstone, 23/12/2026) : MG TA / TB,
  Wolseley 6/80, Aston Martin First Series et Standard Sports, Ford Pilot, Vauxhall Cadet, 25 GY / GL, Velox / Cresta E.
- Années 1940-1950, lot 1 (pages « par véhicule » de Vintage Tyres et pages modèle Longstone, 23/12/2026) : Austin A70,
  A125 / A135, Bentley Mark VI / R Type, Jaguar Mark V / VII (Dunlop RS5 670-16 d'origine selon Longstone), Rolls-Royce
  Silver Wraith, Sunbeam-Talbot 90, Morris Oxford, Renault 4CV. « (remplacement radial) » = radial conseillé à la
  place du diagonal d'origine.
- Années 1940-1950, lot 2 (Vintage Tyres et Longstone, 23/12/2026) : Camac BC110 560-15, Avon Turbospeed 600-16,
  Michelin Pilote X 600 R 16 88 W et Michelin X 185 R 16 92 S (radiaux de remplacement), pneus de Land Rover Series I,
  Excelsior 400/425-15 (Fiat Topolino).
- Années 1940-1950, lot 3 (fiches produit Vintage Tyres et pages modèle Longstone, 23/12/2026) : Camac BC110 520-13,
  560-13, 590-13, 640-13 ; Avon Turbospeed 590-15, 670-15, 670-16 ; Michelin X 155 R 400 83 S, 185 R 400 91 S,
  5,50 R 16 84 H, 155 R 15, 165 R 400, 185 R 16 (listes « fits cars including »).
- Années 1950-1960, lot 6 (fiches produit Vintage Tyres et pages Longstone, 23/12/2026) : Michelin X 125 R 400,
  145 R 400, 155 R 400, 125 R 15, 155 R 14, 155 R 15 ; Waymaster Premium 640-15 et 500/520-14 ; Avon Turbospeed 820-15
  (monte d'origine Rolls-Royce / Bentley) et 890-15 ; Camac BC110 520-10 et 550-12.
- Années 1950-1960, lot 7 (fiches produit Vintage Tyres, 23/12/2026) : Michelin XAS / XAS FF / XZX / XWX, Pirelli
  Cinturato CA67 155 R 15, 165 R 15, 165 R 14, Dunlop SP Sport Aquajet 185 R 15 91 V, Avon Turbosteel 185 R 15 93 V et
  185 R 16 93 V (indices lus dans les titres des fiches).
- Années 1960-1970, lot 1 (fiches produit Vintage Tyres et Longstone, 23/12/2026) : Michelin XAS 180 R 15, XAS FF
  165 R 13, XZX 145/70 R 12, XVS-P, XWX 185/70 R 15, 205/70 R 15, 225/70 R 15 ; Pirelli Cinturato CN36 175/70 R 13,
  185/70 R 13, 175/70 R 15, 185/70 R 15, CN12 205/70 R 15, CN72 205 R 15.
- Années 1960-1970, lot 2 (fiches produit Vintage Tyres, 23/12/2026) : Michelin TRX 190/55 R 340 et TRX-B (190/65,
  200/60, 220/55, 240/55 R 390), Dunlop SP Sport Aquajet 155 R 13, 185/70 R 13, 165/70 R 10, Dunlop Sport Classic
  185/70 R 13. Le Cinturato CN72 205 R 15 saisi « 97 W » au lot 1 est ramené à « 97 V » (pneu déjà présent ; les
  revendeurs britanniques l'annoncent 97W).
- Années 1970-1980, lot 1 (fiches produit Vintage Tyres et Longstone, 23/12/2026) : Pirelli Cinturato CN36 (185/70 R 14,
  205/70 R 14, 215/60 R 15), CN12 (215/70 R 15, 255/60 R 15), P7 (15 et 16 pouces), P5 (215/70 R 15, 225/65 R 15),
  Michelin XWX 205/70 R 14 et 205 R 14, TRX-B 240/55 R 415.
- Repassage États-Unis, General Motors (23/12/2026) : page Longstone « Cadillac DeVille » : Michelin XVS 235/70 HR 15 comme
  équivalent radial du 8.00-15 (1963-1964). Eldorado (235/70 R 15 sans pneu nommé) et Sixty Special 1938-1941
  (7.50 x 16 Firestone sans gamme) : non repris.
- Repassage Opel / Vauxhall (23/12/2026) : page Longstone « Opel Commodore » : Pirelli Cinturato CA67 165 HR 14 avant 1972,
  Michelin XAS 175 HR 14 après 1972.
- Repassage Renault (23/12/2026) : page Longstone « Renault 18 » : monte standard 155 R 13 (Michelin XAS FF conseillé) ;
  montes 165 R 13 (XAS FF) et 175/70 R 13 (Pirelli Cinturato CN36) signalées comme fréquentes.
- Repassage Volkswagen (23/12/2026) : pages Longstone « Volkswagen Scirocco » (155 R 13 de 1975 à 1982 : Michelin XAS FF ;
  175/70 R 13 de 1983 à 1985 : Pirelli Cinturato CN36) et « Volkswagen Type 4 » (155 HR 15 Cinturato CA67 ; break : 165 SR 15
  Michelin XZX). Pirelli CA67 155 R 13 absent du référentiel : non repris.
- Repassage Peugeot (23/12/2026) : pages Longstone « Peugeot 204 » et « Peugeot 304 » : Pirelli Cinturato CA67 145 HR 14
  conseillé pour les deux (la 204 berline montait d'origine du 135 R 14 Michelin X, plus fabriqué : non repris).
- Années 1970-1980, lot 2 (Vintage Tyres, Longstone, Michelin Classic, 23/12/2026) : Pirelli Cinturato CA67 145 R 13,
  145 R 14, 185 R 16 (rattaché au pneu existant 93 V ; Vintage Tyres l'annonce 92V), Michelin XVS, XDX 185/70 R 13,
  MX 145 R 12, Dunlop Sport Classic 185 R 15, 195/70 R 14, 205/70 R 15, Avon Turbosteel 235/70 R 15, Avon Textile
  205 R 15.
- Années 1980-1990, lot 1 (Vintage Tyres, Longstone, Borrani, Michelin Classic, Coker, Stuckey, 23/12/2026) :
  Pirelli P700-Z (Audi Quattro, Sport Quattro, BMW Z1, M3 E30), Michelin MXW, MXV3-A, Pilot SX MXX3 245/45 R 16,
  Dunlop Sport Classic 215/70 R 15, 215/60 R 15, 205/60 R 13, 185/70 R 15, 205/70 R 14.
- Années 1980-1990, lot 2 (Longstone, Vintage Tyres, Coker, 23/12/2026) : Avon Turbospeed CR27 255/60 R 16,
  Pirelli P Zero 225/50 R 16 et P Zero Asimmetrico 255/50 R 16 (Ferrari), Dunlop Sport Classic 175 R 14, 185 R 14,
  185/70 R 14, Michelin TRX-B 220/55 R 390.
- Années 1980-1990, lot 3 (Vintage Tyres, Longstone, 23/12/2026) : Avon Turbospeed CR27 255/65 R 15,
  Michelin TRX 210/55 R 390 (Citroën CX 25 GTi Turbo), Michelin Pilot Exalto PE2
  (185/60 R 14, 185/55 R 14, 185/55 R 15, 195/50 R 15), Vredestein Sprint Classic 185/70 R 14 et 185 R 14.
- Années 1980-1990, lot 4 (Vintage Tyres, Longstone, 23/12/2026) : Vredestein Sprint Classic 195/70 R 14,
  205/70 R 14, 175 R 14, 165 R 14 ; Michelin Pilot Exalto PE2 195/55 R 15.
- Années 1980-1990, lot 5 (Vintage Tyres, Antique Tyres, 23/12/2026) : Vredestein Sprint Classic 205/70 R 15,
  215/70 R 15, 185 R 15, 185/70 R 15, 205/60 R 13.
- Années 1980-1990, lot 6 (Longstone, Vintage Tyres, Coker, 23/12/2026) : Avon Turbospeed CR27 195/55 R 13
  (Renault 5 GT Turbo), Avon CR227 235/65 R 16 (Bentley Brooklands), Michelin TRX GT-B 240/45 R 415, Pilot Exalto
  PE2 175/60 R 14.
- Années 1980-1990, lot 7 (Yokohama Europe, Kwik Fit, 23/12/2026) : Yokohama A008P 205/55 R 16 et 245/45 R 16
  (Porsche 911 Turbo 930).
- Années 1990-2000, lot 1 (brochure Pirelli Collezione Porsche, bulletin Porsche pneus homologués, 23/12/2026) :
  Pirelli P Zero Rosso Asimmetrico 225/50 R 16 (N5). Fin de l'enchaînement par décennie.
- Années 2000-2010, lot 1 (Discount Tire, Tyrepower, bulletin Lotus, Tiresize, 23/12/2026) : Yokohama Advan
  Neova AD07 (Lotus Elise / Exige Série 2), Bridgestone Potenza S-02 205/55 et 225/50 R 16 (Honda S2000 AP1).
- Années 2000-2010, Ferrari (Pirelli Collezione et catalogue Pirelli par dimension, 23/12/2026) : P Zero Rosso
  295/35 R 18 (550 et 575M Maranello, arrière).
Les données anciennes sont indicatives : à vérifier sur la plaque ou la notice du véhicule.

Format : "<véhicules> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
import re

HOMOLOGATIONS = {
    "ORI": "Monte d'origine (véhicule d'époque)",
    "PC": "Pirelli Collezione (application d'époque)",
    "MC": "Michelin Classic (catalogue)",
    "REP": "Dimension d'époque, pneu de reproduction conseillé (spécialiste)",
}

LISTE = """
Citroën 2CV (1949-1960) | MICHELIN | X | 125 R 400 69 S | ete | ORI
Citroën 2CV (1960-1990) ; Citroën Ami 6 ; Citroën Dyane | MICHELIN | X | 125 R 15 68 S | ete | ORI
Citroën DS / ID (1955-1965) (avant) | MICHELIN | X | 165 R 400 87 S | ete | ORI
Citroën DS / ID (1955-1965) (arrière) | MICHELIN | X | 155 R 400 83 S | ete | ORI
Citroën DS19 (1965-1969) (avant) ; Citroën DS Pallas (avant, jusqu'en 1973) | MICHELIN | XAS | 180 R 15 89 H | ete | ORI
Citroën DS19 (1965-1969) (arrière) | MICHELIN | XAS | 155 R 15 82 H | ete | ORI
Citroën DS Pallas (1973-1975) | MICHELIN | XVS-P | 185 R 15 93 H | ete | ORI
Citroën GS | MICHELIN | XZX | 145 R 15 78 S | ete | ORI
Citroën SM | MICHELIN | XWX | 205/70 R 15 90 W | ete | ORI
Porsche 911 (1968-) ; Porsche 924 ; De Tomaso Pantera (avant) ; Maserati Merak (avant) | MICHELIN | XWX | 185/70 R 15 89 V | ete | ORI
Porsche 550 Spyder | DUNLOP | Diagonal (époque) | 5.00/5.25-16 | ete | ORI
Porsche 356 (pré-A, 1948-1955) ; Porsche 356 Speedster 1500 (pré-A) | AUTRE | Diagonal (époque) | 5.00-16 | ete | ORI
Porsche 356 (pré-A, 1948-1955) | AUTRE | Diagonal (époque) | 5.25-16 | ete | ORI
Porsche 356 A (1956-1959) ; Porsche 356 B (1959-1963) ; Porsche 356 C (1964-1965) ; Porsche 356 Speedster 1600 (1956-1958) ; VW Coccinelle 1200 / 1300 / 1500 ; VW Karmann Ghia | AUTRE | Diagonal (époque) | 5.60-15 | ete | ORI
Porsche 356 A Carrera (1956) | CONTINENTAL | Record | 5.90-15 | ete | ORI
Porsche 356 A (option radiale) ; Porsche 356 B (option radiale) ; Porsche 356 C (option radiale) ; Porsche 356 Speedster 1600 (option radiale) | PIRELLI | Cinturato CA67 | 165 R 15 86 H | ete | ORI
VW Coccinelle (option radiale à partir de 1971 ; Michelin X monté en usine sur certaines) | MICHELIN | X | 155 R 15 82 T | ete | ORI

Alfa Romeo 1900 ; Alfa Romeo 2000 ; Alfa Romeo 2600 ; Aston Martin DB2 ; Citroën Traction Avant ; Ferrari 250 GT ; Lancia Aurelia ; Lancia Flaminia | PIRELLI | Cinturato CA67 | 165 R 400 87 H | ete | PC
Alfa Romeo 2600 SZ | PIRELLI | Cinturato CA67 | 175 R 400 89 H | ete | PC
Austin-Healey Sprite | PIRELLI | Cinturato CA67 | 145 R 13 74 H | ete | PC
Fiat 1500 | PIRELLI | Cinturato CA67 | 145 R 14 76 H | ete | PC
Alfa Romeo Alfetta ; Alfa Romeo Giulia ; Alfa Romeo Spider | PIRELLI | Cinturato CA67 | 165 R 14 84 H | ete | PC
Alfa Romeo Duetto ; Alfa Romeo Giulia ; Alfa Romeo Giulietta ; Lancia Appia ; Lancia Flavia ; Lotus Elite ; MG MGA ; Morgan 4/4 ; Peugeot 403 ; Peugeot 404 ; Porsche 914 ; Triumph TR2 ; Triumph TR3 ; VW Coccinelle (Beetle) ; VW Karmann Ghia | PIRELLI | Cinturato CA67 | 155 R 15 82 H | ete | PC
Alfa Romeo Giulietta ; Daimler SP 250 ; Ferrari 166 ; Ferrari 212 ; Lancia Flavia ; MG MGA ; MG MGC ; Morgan Plus 4 ; Porsche 356 ; Porsche 911 ; Porsche 912 ; Triumph TR4 ; Triumph TR5 ; Triumph TR6 ; Volvo Amazon ; Volvo P1800 | PIRELLI | Cinturato CA67 | 165 R 15 86 H | ete | PC
Aston Martin DB4 ; Aston Martin DB5 ; Aston Martin DB6 | PIRELLI | Cinturato CA67 | 185 R 15 91 V | ete | PC
Aston Martin DB2 ; Aston Martin DB4 | PIRELLI | Cinturato CA67 | 185 R 16 93 V | ete | PC
Aston Martin DB6 MK2 ; Aston Martin DBS ; Bentley T1 ; Ferrari 330 ; Ferrari 365 ; Ferrari 500 Superfast ; Iso Rivolta Grifo ; Lamborghini 350 GT ; Lamborghini 400 GT ; Lamborghini Espada ; Lamborghini Islero ; Lamborghini Miura P400 ; Maserati Quattroporte 4200 ; Maserati 5000 GT ; Maserati Ghibli ; Maserati Mexico ; Maserati Mistral ; Maserati Sebring ; Rolls-Royce Silver Shadow I | PIRELLI | Cinturato CN72 | 205 R 15 97 V | ete | PC
Ford Capri ; Ford Cortina ; Ford Escort ; Lotus Elan ; Triumph Dolomite Sprint ; Triumph Spitfire ; Triumph TR7 | PIRELLI | Cinturato CN36 | 175/70 R 13 82 V | ete | PC
Alfa Romeo Giulietta 1800 ; Ford Capri ; Ford Cortina ; Ford Escort ; Lancia Beta Montecarlo ; Lotus Eclat ; Opel Manta | PIRELLI | Cinturato CN36 | 185/70 R 13 86 V | ete | PC
Alfa Romeo Alfetta ; Alfa Romeo Alfetta GTV ; Alfa Romeo Giulia ; Alfa Romeo GT Junior ; Alfa Romeo GTV ; Alfa Romeo Spider ; Lancia Gamma ; Lancia Gamma Coupé | PIRELLI | Cinturato CN36 | 185/70 R 14 86 V | ete | PC
Ferrari 208 ; Ferrari 308 ; Ferrari Dino 246 ; Ferrari Dino 308 ; Fiat Dino ; Lamborghini Urraco ; Mercedes-Benz 280 ; Mercedes-Benz 300 ; Mercedes-Benz 350 ; Mercedes-Benz 380 ; Mercedes-Benz 450 ; Mercedes-Benz 500 | PIRELLI | Cinturato CN36 | 205/70 R 14 89 W | ete | PC
Alfa Romeo Giulietta ; Daimler SP 250 ; Fiat 2300 Coupé ; Lancia Flavia ; MG MGA ; MG MGC ; Porsche 356 ; Porsche 911 ; Porsche 912 ; Porsche 914 ; Triumph TR4 ; Triumph TR5 ; Triumph TR6 ; Volvo Amazon ; Volvo P1800 | PIRELLI | Cinturato CN36 | 165/80 R 15 87 V N5 | ete | PC
VW Coccinelle (Beetle) | PIRELLI | Cinturato CN36 | 175/70 R 15 86 W | ete | PC
MG MGC ; Porsche 356 ; Porsche 911 ; Porsche 912 ; Porsche 914 ; Porsche 924 ; Porsche 944 ; Triumph TR4 ; Triumph TR5 ; Triumph TR6 ; Volvo P1800 | PIRELLI | Cinturato CN36 | 185/70 R 15 89 W N5 | ete | PC
Porsche 911 ; Porsche 914 ; Porsche 924 ; Porsche 944 | PIRELLI | Cinturato CN36 | 215/60 R 15 94 W N5 | ete | PC
Aston Martin DB4 ; Aston Martin DB5 ; Aston Martin DB6 ; Citroën SM ; Jaguar E-Type Série 3 ; Jaguar Mark X ; Jaguar XJ6 ; Jaguar XJ12 ; Jaguar XJS ; Jensen Interceptor | PIRELLI | Cinturato CN12 | 205/70 R 15 90 W | ete | PC
Ferrari 365 ; Ferrari 400 ; Ferrari 512 ; Jaguar XJS V12 ; Jaguar XJ V12 ; Lamborghini 350 GT ; Lamborghini 400 GT ; Lamborghini Espada ; Lamborghini Islero ; Lamborghini Jarama ; Lamborghini Miura P400S ; Lamborghini Miura SV ; Maserati Bora ; Maserati Ghibli ; Maserati Indy | PIRELLI | Cinturato CN12 | 215/70 R 15 98 W | ete | PC
Aston Martin Vantage ; Lamborghini Miura SV | PIRELLI | Cinturato CN12 | 255/60 R 15 102 W | ete | PC
Alfa Romeo 1900 ; Aston Martin DB2 ; Aston Martin DB4 ; Aston Martin DB Mk III ; Ferrari 250 GT ; Ferrari 340 ; Jaguar Mark VII ; Jaguar Mark VIII ; Jaguar XK120 ; Jaguar XK140 ; Jaguar XK150 ; Maserati 300S ; Maserati A6 | PIRELLI | Stella Bianca | 6.00-16 | ete | PC
Ferrari 250 GTO | PIRELLI | Stelvio Corsa | 215/70 R 15 98 W | ete | PC
Ferrari 250 GTO | PIRELLI | Stelvio Corsa | 225/70 R 15 100 W | ete | PC
Jaguar E-Type ; Jaguar XJ6 ; Jaguar XJ12 ; Jaguar XJS | PIRELLI | P5 | 205/70 R 15 96 W J | ete | PC
Jaguar XJ12 ; Jaguar XJS V12 | PIRELLI | P5 | 215/70 R 15 98 W J | ete | PC
Jaguar XJ40 | PIRELLI | P5 | 225/65 R 15 99 W J | ete | PC
Lamborghini Countach ; Porsche 930 | PIRELLI | Cinturato P7 | 205/50 R 15 86 Y | ete | PC
Lamborghini Countach ; Lancia Stratos ; Porsche 930 | PIRELLI | Cinturato P7 | 225/50 R 15 91 Y | ete | PC
De Tomaso Pantera ; Lancia Stratos ; Porsche 911 | PIRELLI | Cinturato P7 | 285/40 R 15 92 Y | ete | PC
De Tomaso Pantera ; Lamborghini Countach ; Lancia Stratos | PIRELLI | Cinturato P7 | 345/35 R 15 95 Y | ete | PC
Ferrari 208 Turbo ; Ferrari 308 ; Ferrari 328 ; Ferrari Mondial ; Porsche 911 ; Porsche 924 ; Porsche 944 | PIRELLI | Cinturato P7 | 205/55 R 16 91 Y N4 | ete | PC
Ferrari 208 Turbo ; Ferrari 308 ; Ferrari 328 ; Ferrari Mondial ; Porsche 911 ; Porsche 928 ; Porsche 944 | PIRELLI | Cinturato P7 | 225/50 R 16 92 Y N4 | ete | PC
Porsche 911 ; Porsche 928 ; Porsche 944 | PIRELLI | Cinturato P7 | 245/45 R 16 94 Y N4 | ete | PC
Audi Quattro | PIRELLI | P700-Z | 215/50 ZR 15 88 Y AO | ete | PC
Audi Sport Quattro | PIRELLI | P700-Z | 235/45 ZR 15 88 Y AO | ete | PC
BMW M3 (E30) ; BMW Z1 | PIRELLI | P700-Z | 225/45 R 16 89 Y | ete | PC

 | MICHELIN | X | 125 R 12 62 S | ete | MC
 | MICHELIN | MX | 145 R 12 72 S | ete | MC
 | MICHELIN | XZX | 145/70 R 12 69 S | ete | MC
 | MICHELIN | ZX | 6,40 R 13 87 S | ete | MC
 | MICHELIN | X | 7,25 R 13 90 S | ete | MC
 | MICHELIN | X | 155 R 14 80 T | ete | MC
 | MICHELIN | X | 125 R 15 68 S | ete | MC
 | MICHELIN | ZX | 135 R 15 72 S | ete | MC
 | MICHELIN | M+S 89 | 135 R 15 72 Q | 4saisons | MC
 | MICHELIN | XZX | 145 R 15 78 S | ete | MC
 | MICHELIN | X | 155 R 15 82 T | ete | MC
 | MICHELIN | XZX | 165 R 15 86 S | ete | MC
 | MICHELIN | X | 125 R 400 69 S | ete | MC
 | MICHELIN | X | 135 R 400 73 S | ete | MC
 | MICHELIN | X | 145 R 400 79 S | ete | MC
 | MICHELIN | X | 155 R 400 83 S | ete | MC
 | MICHELIN | X | 165 R 400 87 S | ete | MC
 | MICHELIN | X | 185 R 400 91 S | ete | MC
 | MICHELIN | X | 5,50 R 16 84 H | ete | MC
 | MICHELIN | X | 185 R 16 92 S | ete | MC
 | MICHELIN | Pilote X | 6,00 R 16 88 W | ete | MC
 | MICHELIN | XAS | 145 R 13 74 H | ete | MC
 | MICHELIN | XAS | 155 R 13 78 H | ete | MC
 | MICHELIN | XAS | 165 R 13 82 H | ete | MC
 | MICHELIN | XAS | 185 R 13 88 H | ete | MC
 | MICHELIN | XAS | 165 R 14 84 H | ete | MC
 | MICHELIN | XAS | 175 R 14 88 H | ete | MC
 | MICHELIN | MXV-P | 185 R 14 90 H | ete | MC
 | MICHELIN | XAS | 185/70 R 14 88 V | ete | MC
 | MICHELIN | XAS | 155 R 15 82 H | ete | MC
 | MICHELIN | XAS | 165 R 15 86 V | ete | MC
 | MICHELIN | XAS | 180 R 15 89 H | ete | MC
 | MICHELIN | XVS-P | 185 R 15 93 H | ete | MC
 | MICHELIN | XVS | 185 R 15 93 V | ete | MC
 | MICHELIN | XVS | 235/70 R 15 101 H | ete | MC
 | MICHELIN | XWX | 205 R 14 89 W | ete | MC
 | MICHELIN | XWX | 205/70 R 14 89 W | ete | MC
 | MICHELIN | XWX | 215/70 R 14 92 W | ete | MC
 | MICHELIN | XWX | 185/70 R 15 89 V | ete | MC
 | MICHELIN | XWX | 205/70 R 15 90 W | ete | MC
 | MICHELIN | XWX | 215/70 R 15 90 W | ete | MC
 | MICHELIN | XWX | 225/70 R 15 92 W | ete | MC
 | MICHELIN | MXW | 255/45 R 15 93 W | ete | MC
 | MICHELIN | XDX-B | 185/70 R 13 86 V | ete | MC
 | MICHELIN | XDX-B | 205/70 R 13 91 V | ete | MC
 | MICHELIN | TRX-B | 190/55 R 340 81 V | ete | MC
 | MICHELIN | TRX-B | 220/55 R 365 92 V | ete | MC
 | MICHELIN | TRX-B | 190/65 R 390 89 H | ete | MC
 | MICHELIN | TRX-B | 210/55 R 390 91 V | ete | MC
 | MICHELIN | TRX-B | 220/55 R 390 88 W | ete | MC
 | MICHELIN | TRX-B | 200/60 R 390 90 V | ete | MC
 | MICHELIN | TRX-B | 240/55 R 390 89 W | ete | MC
 | MICHELIN | TRX GT-B | 240/45 R 415 94 W | ete | MC
 | MICHELIN | TRX-B | 240/55 R 415 94 W | ete | MC
 | MICHELIN | SCSS | 130/140-40 | ete | MC
 | MICHELIN | SCSS | 150/140-40 | ete | MC
 | MICHELIN | DR | 6,50/7,00-17 | ete | MC
 | MICHELIN | DR | 12-45 | ete | MC
 | MICHELIN | DR | 13-45 | ete | MC
 | MICHELIN | DR | 14-45 | ete | MC
 | MICHELIN | DR | 15/16-45 | ete | MC
 | MICHELIN | DR | 4,75/5,25-18 | ete | MC
 | MICHELIN | DR | 5,50-18 | ete | MC
 | MICHELIN | DR | 6,00/6,50-18 | ete | MC
 | MICHELIN | DR | 4,00/4,50-19 | ete | MC
 | MICHELIN | DR | 4,75/5,00-19 | ete | MC
 | MICHELIN | DR | 5,25/6,00-19 | ete | MC
 | MICHELIN | DR | 6,50/7,00-20 | ete | MC
 | MICHELIN | DR | 5,50/6,00-21 | ete | MC
 | MICHELIN | DR | 7,00-21 | ete | MC

Dodge Viper (1992-2002) ; Chevrolet Corvette C4 | MICHELIN | Pilot Sport PS2 | 275/40 ZR 17 98 Y | ete | MC
Dodge Viper (1992-2002) | MICHELIN | Pilot Sport PS2 | 335/35 ZR 17 106 Y | ete | MC
Ferrari Testarossa | MICHELIN | Pilot Sport | 225/50 ZR 16 92 Y | ete | MC
Ferrari Testarossa | MICHELIN | Pilot Sport | 255/50 ZR 16 99 Y | ete | MC
Alpine A310 V6 (arrière) ; Alpine GTA V6 (arrière) ; Alpine GTA V6 Turbo (arrière) | MICHELIN | MXW | 255/45 R 15 93 W | ete | MC
BMW 635 CSi | MICHELIN | TRX GT-B | 240/45 R 415 94 W | ete | MC
Jaguar XK 150 | MICHELIN | Pilote X | 6,00 R 16 88 W | ete | MC
 | MICHELIN | XAS FF | 145 R 13 74 H | ete | MC
 | MICHELIN | XAS FF | 155 R 13 78 H | ete | MC
 | MICHELIN | XAS FF | 165 R 13 82 H | ete | MC
 | MICHELIN | XAS FF | 185 R 13 88 H | ete | MC
 | MICHELIN | XAS FF | 155 R 15 82 H | ete | MC
 | MICHELIN | MXV3-A | 195/60 R 14 86 V | ete | MC
 | MICHELIN | MXV3-A | 195/65 R 14 89 V | ete | MC
 | MICHELIN | X M+S 244 | 205 R 16 104 T REINF | 4saisons | MC
 | MICHELIN | Primacy 3 | 195/60 R 15 88 V DT | ete | MC
 | MICHELIN | Primacy 3 | 205/60 R 15 91 W DT | ete | MC
 | MICHELIN | Primacy 3 | 235/60 R 16 100 W DT | ete | MC
 | MICHELIN | Pilot Exalto PE2 | 175/60 R 13 77 H DT | ete | MC
 | MICHELIN | Pilot Exalto PE2 | 175/65 R 13 80 T DT | ete | MC
 | MICHELIN | Pilot Exalto PE2 | 185/60 R 13 80 H DT | ete | MC
 | MICHELIN | Pilot Exalto PE2 | 195/55 R 13 80 V DT | ete | MC
 | MICHELIN | Pilot Exalto PE2 | 165/60 R 14 75 H DT | ete | MC
 | MICHELIN | Pilot Exalto PE2 | 175/60 R 14 79 H DT | ete | MC
 | MICHELIN | Pilot Exalto PE2 | 185/55 R 14 80 V DT | ete | MC
 | MICHELIN | Pilot Exalto PE2 | 185/60 R 14 82 V DT | ete | MC
 | MICHELIN | Pilot Exalto PE2 | 185/55 R 15 82 V DT | ete | MC
 | MICHELIN | Pilot Exalto PE2 | 195/50 R 15 82 V DT | ete | MC
 | MICHELIN | Pilot Exalto PE2 | 195/55 R 15 85 V DT | ete | MC

Ford Model T (1908-1927) (avant) | WARDS_RIVERSIDE | Clincher | 30 x 3 | ete | REP
Ford Model T (1908-1927) (arrière) | WARDS_RIVERSIDE | Clincher | 30 x 3 1/2 | ete | REP
Rolls-Royce Silver Ghost | ENSIGN | Chevron Cord | 895 x 135 | ete | REP
Bugatti Type 13 Brescia (1920-1926) ; Bugatti Type 23 (1920-1926) | ENSIGN | Chevron Cord | 710 x 90 | ete | REP
De Dion-Bouton Vis-à-vis | ENSIGN | Beaded Edge | 26 x 3 | ete | REP
Buick (1904) ; Cadillac (1903-1906) ; Ford (1904) | FIRESTONE | Non Skid | 28 x 3 | ete | REP
Cadillac Model A (1904) ; Cadillac Model K (1906) ; Ford Model AC (1904) ; Ford Model C (1904) ; Oldsmobile Model 6C (1904) ; Oldsmobile Model B (1905-1906) | EXCELSIOR | Beaded Edge | 28 x 3 | ete | REP
Ford Model T (1909-1925) | FIRESTONE | Clincher Smooth | 30 x 3 | ete | REP
Buick (1908-1918) ; Cadillac (1908-1911) | FIRESTONE | Non Skid | 34 x 4 | ete | REP

Bugatti Brescia ; Bugatti Type 35 ; Aston Martin First Series ; Aston Martin Standard ; Aston Martin Touring Sports ; Peugeot 163 ; Peugeot 173 | ENSIGN | Chevron Cord | 710 x 90 | ete | REP
Alvis 10hp ; Alvis 11hp ; Alvis 12hp ; Armstrong Siddeley 14 ; Benz R2 ; De Dion-Bouton 1D ; De Dion-Bouton 1E ; De Dion-Bouton IS ; De Dion-Bouton IT ; De Dion-Bouton IV ; De Dion-Bouton IW ; Delage AM ; Delage B1 ; Delage BK ; Delage C0 ; Fiat 501 ; Humber 11hp ; Lea-Francis 12 ; Lea-Francis 14 ; Mercedes 16/20 ; Mercedes 12/40 ; Panhard et Levassor 12/16 ; Panhard et Levassor 10 ; Peugeot 163 ; Renault 10hp ; Renault 13.9hp ; Riley 11hp ; Riley 11/40 | ENSIGN | Chevron Cord | 760 x 90 | ete | REP
Darracq 12hp ; Hispano-Suiza 8hp | ENSIGN | Chevron Cord | 810 x 90 | ete | REP
Armstrong Siddeley 18 ; Benz W10 ; Benz W11 ; Benz W12 ; Benz W13 ; Benz 14 ; De Dion-Bouton IB ; De Dion-Bouton IL ; De Dion-Bouton IM ; Delage DE ; Fiat 1T ; Humber 15hp ; Hupmobile R ; Itala 56 ; Mercedes 8/22 ; Renault 12hp ; Rover 12hp ; Sunbeam 14hp ; Sunbeam 14/40 ; Talbot 12hp ; Talbot 14hp ; Talbot 16hp ; Vauxhall 14hp ; Vauxhall 14/40 ; Wolseley 15hp ; Wolseley 14hp ; Wolseley 16/35 ; Wolseley 15/40 | ENSIGN | Chevron Cord | 815 x 105 | ete | REP
Alfa Romeo RL ; Alfa Romeo RLT ; Alfa Romeo RLSS ; Alfa Romeo ES ; Alfa Romeo 22/70 ; Alfa Romeo 22/90 ; Armstrong Siddeley Thirty ; Austin 20 ; Bentley 3 Litre ; Benz Gr3 ; Benz Gr4 ; Benz Gr5 ; Benz 16 ; Benz 16/40 ; Bugatti Type 30 ; Daimler 16 ; Daimler 20 ; Daimler 21 ; Daimler 25 ; Darracq V20 ; Darracq 18hp ; Darracq 18/36 ; Darracq DS ; Delage 14hp ; Delage D1 ; Delahaye 64N ; Delahaye 84 ; Delahaye 84N ; Delahaye 94 Sports ; Fiat 505 ; Fiat 507 ; Hispano-Suiza 16hp ; Hotchkiss AM ; Hotchkiss AM2 ; Humber 15hp ; Humber 15/40 ; Itala 16/20 ; Itala 17/30 ; Itala 50 ; Itala 51 ; Itala Sports 57 ; Mercedes 16/45 ; Mercedes 10/35 ; Mercedes 16/60 ; Panhard et Levassor 18/30 ; Panhard et Levassor 14/20 ; Peugeot 153 ; Peugeot 175 ; Renault 12hp ; Renault 18hp ; Renault 17.9hp ; Renault 21 ; Standard 11/14 ; Sunbeam 16hp ; Sunbeam 24hp ; Sunbeam 16/40 ; Sunbeam 24/60 ; Sunbeam 16/50 ; Sunbeam 20/60 ; Sunbeam 3 Litre ; Talbot 18/55 ; Vauxhall 30/98 ; Voisin C1 ; Wolseley 20hp | ENSIGN | Chevron Cord | 820 x 120 | ete | REP
Benz G20 ; Benz G21 ; Benz G22 ; Benz G23 ; Benz DS2 ; Benz DS3 ; Benz 24 ; Benz 24/60 ; Daimler Twenty ; Daimler Light Thirty ; Daimler 35 ; De Dion-Bouton HD ; De Dion-Bouton HG ; De Dion-Bouton HF ; De Dion-Bouton IF ; De Dion-Bouton IN ; De Dion-Bouton IR ; Delage D0 ; Delage GS ; Delahaye 43 ; Delahaye 82 ; Hispano-Suiza 30hp ; Hotchkiss AF ; Hudson Super Six ; Mercedes 25 ; Panhard et Levassor 28/40 ; Renault 18hp ; Talbot 25hp ; Talbot 36hp ; Talbot 25/50 ; Vauxhall 25hp ; Vauxhall 23/60 | ENSIGN | Chevron Cord | 880 x 120 | ete | REP
Alfa Romeo GI ; Armstrong Siddeley Thirty ; Daimler Thirty ; Daimler 21 ; Daimler 20 ; Daimler 35 ; De Dion-Bouton JK ; Delage C0 ; Delage D0 ; Delage 24hp ; Delage 40/50 ; Delahaye 82 ; Fiat 510 ; Fiat 512 ; Fiat 519 ; Fiat 520 ; Hispano-Suiza H6 ; Hispano-Suiza 30hp ; Hispano-Suiza 37.2 ; Hotchkiss AH ; Hotchkiss AK ; Hotchkiss AL ; Isotta Fraschini 8 ; Itala 26/40 ; Lancia Kappa ; Lancia Dikappa ; Lancia Trikappa ; Mercedes 28/95 ; Mercedes 24/100 ; Mercedes 33/140 ; Mercedes 33/180 ; Mercedes 36/220 ; Panhard et Levassor 40/50 ; Panhard et Levassor 28/40 ; Peugeot 156 ; Peugeot 174 ; Renault 45hp ; Sunbeam 24/70 ; Voisin C1 ; Voisin C3 ; Voisin C5 ; Wolseley 24/30 ; Wolseley 24/55 | ENSIGN | Chevron Cord | 895 x 135 | ete | REP
Citroën 5CV Trèfle ; Peugeot 172 ; Renault 8.3hp ; Fiat 509 ; De Dion-Bouton JP ; Amilcar Sports | WAYMASTER | Cord | 715 x 115 | ete | REP
Lancia Lambda (1921-1926) ; Delage DE (première monte) | EXCELSIOR | Beaded Edge | 765 x 105 | ete | REP
Delage DE (seconde monte) | EXCELSIOR | Beaded Edge | 815 x 105 | ete | REP
Vauxhall 30-98 (1913-1927) ; Delage DI ; Delage DIS ; Voisin C1 (1919-1924) | EXCELSIOR | Beaded Edge | 820 x 120 | ete | REP

Rolls-Royce 20/25 (1929-1936) ; Rolls-Royce 25/30 (1936-1938) ; Delage D6 (premières, roues de 19 pouces) | MICHELIN | DR | 5,25/6,00-19 | ete | REP
Rolls-Royce Phantom I (1925-1929) ; Rolls-Royce Phantom II (premières voitures) | MICHELIN | DR | 7,00-21 | ete | REP
Rolls-Royce Phantom II (roues de 20 pouces) | MICHELIN | DR | 6,50/7,00-20 | ete | REP
Rolls-Royce Silver Wraith (1946-1953) ; Delage D6 (roues de 17 pouces) | MICHELIN | DR | 6,50/7,00-17 | ete | REP
Delage D6-11 (roues de 18 pouces) | MICHELIN | DR | 5,50-18 | ete | REP
Delage D6-11 (roues de 18 pouces) | PIRELLI | Stella Bianca | 5,50-18 | ete | REP
Rolls-Royce 20/25 (1929-1936) ; Rolls-Royce Phantom II (roues de 19 pouces, à partir de 1933 environ) | ENSIGN | B5 | 6,50/7,00-19 | ete | REP
Rolls-Royce Phantom I (1925-1929) | ENSIGN | F4 | 7,00-21 | ete | REP
Rolls-Royce Silver Wraith (1946-1953) | ENSIGN | F4 | 6,00/6,50-17 | ete | REP
Rolls-Royce 20/25 (1929-1936) ; Rolls-Royce 25/30 (1936-1938) | LUCAS | Custom Classic | 6,50-19 | ete | REP
Jaguar XK120 | DUNLOP | RS5 | 6,00-16 | ete | REP

Bentley 3½ Litre (Derby, 1933-1937) ; Bentley 4¼ Litre (Derby, dès 1936) ; Bugatti Type 57 (1934-1940) | PIRELLI | Stella Bianca | 5,50-18 | ete | REP
Bugatti Type 57 (1934-1940) | MICHELIN | DR | 5,50-18 | ete | REP
Bentley 4¼ Litre (Derby, dernières voitures) | ENSIGN | F4 | 6,00/6,50-17 | ete | REP
Bentley 4½ Litre Blower (1931) ; Bentley 6½ Litre | MICHELIN | DR | 5,50/6,00-21 | ete | REP
Bentley 3 Litre (premières voitures, roues à talons) | EXCELSIOR | Beaded Edge | 820 x 120 | ete | REP
Bentley Mark VI (1946-1952) ; Bentley R-Type | DUNLOP | RS5 | 6,70-16 | ete | ORI
Morgan 4/4 (avant 1959 : « flat rad » jusqu'en 1950 et Series 2 de 1955-1960) | PIRELLI | Stella Bianca | 5,00/5,25-16 | ete | REP
BMW 303 (1933) ; BMW 315 ; BMW 319 ; BMW 329 | PIRELLI | Stella Bianca | 5,00/5,25-16 | ete | REP
BMW 328 ; BMW 327 ; Frazer Nash-BMW 328 | PIRELLI | Stella Bianca | 5,50-16 | ete | REP
Aston Martin DB2 (1950-1953) ; Aston Martin DB2/4 (1953-1957) | PIRELLI | Stella Bianca | 6,00-16 | ete | REP
Aston Martin Third Series ; Aston Martin Ulster ; Aston Martin 2 Litre | ENSIGN | D2/103 | 5,25/5,50-18 | ete | REP
Land Rover Series I (premières, 1948) | AVON | Traction Mileage | 6,00-16 | ete | REP
Morris Minor 1000 ; Morris Minor Traveller | DUNLOP | D75 | 5,20-14 | ete | ORI
Lagonda LG45 (1936-1937) | MICHELIN | DR | 6,00/6,50-18 | ete | REP
Lagonda M45 ; Lagonda 3 Litre (roues de 19 pouces, à partir de 1933) | MICHELIN | DR | 5,25/6,00-19 | ete | REP

Alfa Romeo 6C | PIRELLI | Stella Bianca | 5,50-18 | ete | REP
Riley 9 (1926-1938) ; Bugatti Type 40 (1926-1930) ; Bugatti Type 35 (usage routier) ; Bugatti Type 37 ; MG TA ; MG TC (1945-1950) ; DKW F7 ; Salmson GS ; BNC ; Frazer Nash | MICHELIN | DR | 4,00/4,50-19 | ete | REP
Bugatti Type 37 (1925-1933) ; MG TB (1939-1940) ; MG TC (1945-1950) | ENSIGN | B5 | 4,50-19 | ete | REP
Bugatti Type 35 (à partir de 1925, course) ; Bugatti Type 37 (course) ; Bugatti Type 40 (course) ; MG TC (circuit) | ENSIGN | 3-Stud Racing | 4,50-19 | ete | REP
Bugatti Type 35 ; Bugatti Type 43 ; Bugatti Type 51 ; Austin 12/4 ; MG Mk 4 ; Ford Model A (1930) | MICHELIN | DR | 4,75/5,00-19 | ete | REP
Austin 12/4 (selon l'année et la jante) | EXCELSIOR | Beaded Edge | 765 x 105 | ete | REP
Austin 12/4 (selon l'année et la jante) | DUNLOP | B5 | 4,50/4,75/5,00-20 | ete | REP
Triumph Roadster 1800 (1946-1948) ; Triumph Roadster 2000 (1948-1949) | PIRELLI | Stella Bianca | 6,00-16 | ete | REP
Triumph Roadster 1800 (1946-1948) ; Triumph Roadster 2000 (1948-1949) | MICHELIN | X | 185 R 16 92 S | ete | REP
Alvis Speed 25 (1936-1940) | ENSIGN | B5 | 5,25/5,50/6,00-19 | ete | REP
Alvis Speed 25 (1936-1940) ; Alvis 4.3 Litre | MICHELIN | DR | 5,25/6,00-19 | ete | REP
Mercedes-Benz 170 V (W136, 1935-1955) | MICHELIN | X | 5,50 R 16 84 H | ete | REP
Mercedes-Benz 170 S (1952) | AVON | Super Safety | 6,40-15 | ete | REP

Jaguar SS100 (1936-1939) | PIRELLI | Stella Bianca | 5,50-18 | ete | REP
Jaguar Mark V (1948-1951) ; Jaguar Mark VII (1951-1956) | DUNLOP | RS5 | 6,70-16 | ete | REP
Jaguar Mark VII (1951-1956) | AVON | Turbospeed | 6,70-16 | ete | REP
Jowett Javelin (1947-1953) | AVON | Tourist | 5,00/5,25-16 | ete | REP
Jowett Javelin (1947-1953, conduite sportive) ; Porsche 356 pré-A (1948-1955) | PIRELLI | Stella Bianca | 5,00/5,25-16 | ete | REP
Bristol 401 (1948-1953) | PIRELLI | Stella Bianca | 6,00-16 | ete | REP
Bristol 401 (1948-1953) | PIRELLI | Cinturato CA67 | 185 R 16 93 V | ete | REP
Lancia Aprilia (1937-1939) | MICHELIN | SCSS | 130/140-40 | ete | REP
Lancia Aprilia (1938-1950) ; Lancia Aurelia (premières) | MICHELIN | X | 165 R 400 87 S | ete | REP
Lancia Aprilia (1938-1950) | PIRELLI | Cinturato CA67 | 165 R 400 87 H | ete | REP
Fiat 500 Topolino (équivalent radial) | MICHELIN | X | 125 R 15 68 S | ete | REP
Ferrari 166 (1948-1953) | DUNLOP | RS5 | 5,90-15 | ete | ORI
Ferrari 166 (1948-1953, équivalent radial) | MICHELIN | XAS | 180 R 15 89 H | ete | REP
Ferrari 166 (1948-1953, carrosserie étroite) | PIRELLI | Cinturato CA67 | 155 R 15 82 H | ete | REP
Ferrari 166 (1948-1953, carrosserie étroite) | MICHELIN | XAS | 165 R 15 86 V | ete | REP
VW Coccinelle (monte 5.60-15) | MICHELIN | XZX | 165 R 15 86 S | ete | REP
Rover P5 (1958-1973) | AVON | Super Safety | 6,40-15 | ete | ORI
Buick 40 (1934-1935) ; Chevrolet Deluxe (1937-1939) ; Chevrolet Master / Master 85 (1937-1940) ; Chevrolet Special Deluxe (1940-1942) ; Chevrolet Master Deluxe (1940-1942) ; Chevrolet Stylemaster série 1500 (1946-1948) ; Chrysler Royal et Windsor 6 cylindres (1937-1942) ; DeSoto 6 cylindres (1936-1942) ; Dodge D Six (1933-1942) ; Dodge Custom 6 (1946-1947) ; Oldsmobile (1939-1942) ; Oldsmobile Special séries 66 / 68 (1940-1942) ; Packard Six 1800 (1940) ; Plymouth P-Six (1933-1942) ; Pontiac 6 cylindres (1935-1938) ; Terraplane Deluxe (1934-1938) ; Willys (1933) | BFGOODRICH | Silvertown | 6,00-16 | ete | REP

Essex 8 cylindres (1933) ; Ford V8 (1935-1942) ; Ford 8 (1946-1951) ; Graham (1934-1940) ; Graham 80 (1939-1941) ; Graham Supercharger (1941) ; Hotchkiss 615 (1936) ; Hudson Six (1935-1947) ; Hudson Custom Six (1936-1938) ; Pontiac Deluxe (1939-1941) ; Pontiac Streamliner (1946-1947) ; Pontiac Torpedo (1941-1948) ; Reo (1935-1936) ; Studebaker Dictator 6 (1935-1937) ; Studebaker Commander 6 (1938-1942) | BFGOODRICH | Silvertown | 6,00-16 | ete | REP
Auburn (1934-1935) ; Buick 40 (1936-1938) ; Buick 40 Special (1936-1941) ; Buick 40B Special (1941) ; Buick 50 Super (1940-1942) ; Buick Super (1947) ; Buick Special (1946-1949) ; Chrysler Airstream Deluxe C8 (1935-1936) ; Packard Six 1700 (1937-1939) ; Packard One-Twenty 1801 (1940) ; Packard Standard 8 (1948) ; Pontiac 8 cylindres (1935-1937) ; Pontiac Deluxe (1937-1940) ; Pontiac Streamliner (1941-1948) ; Studebaker President 8 (1936-1940) | BFGOODRICH | Silvertown | 6,50-16 | ete | REP
Auburn 8 Supercharged (1936) ; Buick 50 (1934-1935) ; Buick 80 (1936) ; Buick Roadmaster (1936-1939) ; Cadillac V8-60 (1936-1937) ; Cadillac V8-60 Special (1938-1940) ; Cadillac séries 60S / 62 (1936-1940) ; Cadillac V8-61 / 62 (1939-1940) ; Chrysler Airflow C9 (1934-1936) ; Chrysler Imperial 8 (1939-1940) ; LaSalle série 50 (1934-1940) ; Lincoln Continental V12 (1940-1941) ; Lincoln Zephyr V12 (1936-1941) ; Nash Ambassador Eight (1937-1940) ; Oldsmobile série L Eight (1934-1938) ; Oldsmobile 8 cylindres (1936-1938) ; Packard 120 (1935-1940) ; Packard Super 8 (1939-1942) ; Studebaker Commander 8 B (1934) ; Studebaker President 1C (1934-1935) ; Studebaker President 8 (1941) | BFGOODRICH | Silvertown | 7,00-16 | ete | REP
Austin A40 Devon et Dorset (1947-1952) ; Austin A40 Somerset (1952-1954) ; Hillman Minx Phase et Aero Minx (avant 1955) | AVON | Tourist | 5,00/5,25-16 | ete | REP
Austin A90 ; Austin A70 Hereford ; Standard Flying 14 ; Standard Vanguard (avant 1949) | MICHELIN | X | 5,50 R 16 84 H | ete | REP
Standard Vanguard (après 1949) | MICHELIN | XZX | 165 R 15 86 S | ete | REP
Austin 7 Ruby ; Austin 7 Pearl | DUNLOP | 90 | 4,00-17 | ete | ORI
Allard L (1946-1950, monte d'origine 6.25-16) ; Allard P1 (1949-1952, monte d'origine 6.25-16) ; Allard J2 (1950-1952) | PIRELLI | Stella Bianca | 6,00-16 | ete | REP
Allard L (1946-1950) ; Allard J2 (1950-1952) | PIRELLI | Cinturato CA67 | 185 R 16 93 V | ete | REP
Jeep Willys MB ; Jeep CJ-2A ; Jeep CJ-3A ; Jeep CJ-3B | LUCAS | NDT Bar Grip | 6,00-16 | ete | REP
Austin-Healey 100 (1953-1956) | DUNLOP | RS4 | 5,90-15 | ete | ORI

Citroën Traction Avant 10 CV et 11 CV (avant-guerre et début d'après-guerre) | MICHELIN | SCSS | 150/160-40 | ete | REP
Citroën 9CV (équivalent radial, monte des Traction d'après-guerre) | MICHELIN | X | 165 R 400 87 S | ete | REP
Citroën 2CV (premières, capot ondulé) | MICHELIN | X | 125 R 400 69 S | ete | REP
Citroën 2CV (premières, roues de 400 mm, option) ; Renault 4CV (avant 1956) | MICHELIN | X | 135 R 400 73 S | ete | REP
Renault 4CV (à partir de 1956) | MICHELIN | ZX | 135 R 15 72 S | ete | REP
Peugeot 203 (avant 1954) | MICHELIN | X | 155 R 400 83 S | ete | REP
Peugeot 203 (après 1954) | MICHELIN | X | 155 R 15 82 T | ete | REP
Peugeot 203 (après 1954) | PIRELLI | Cinturato CA67 | 155 R 15 82 H | ete | REP
Sunbeam-Talbot 90 (1948-1954) | MICHELIN | X | 5,50 R 16 84 H | ete | REP
Wolseley 6/80 (1948-1954, monte d'origine 6.00-15) ; Rover P5 (équivalent radial) | MICHELIN | XAS | 180 R 15 89 H | ete | REP
Mercedes-Benz 300 SL (1954, monte d'origine 6.70-15) | AVON | Turbospeed | 6,70-15 | ete | REP
Mercedes-Benz 300 SL | PIRELLI | Cinturato CA67 | 185 R 15 91 V | ete | REP
Hudson Commodore (1941) ; Hudson (1941-1942) ; Hupmobile 8 (1934-1939) ; Nash Advanced 8 (1934-1936) ; Nash Ambassador 8 série 80 (1935-1942) ; Oldsmobile (1934-1942) ; Oldsmobile Dynamic série 70 Six (1940) ; Oldsmobile Dynamic 8 séries 76 / 78 (1946-1947) ; Plymouth 6 Deluxe 7 places (1937-1942) | BFGOODRICH | Silvertown | 6,50-16 | ete | REP
Chrysler Royal et Windsor C38 6 cylindres (1946-1947) ; DeSoto Deluxe / Custom 6 (1946-1947) ; Dodge D 6 cylindres (1947-1954) ; Mercury V8 (1942) ; Ford Custom 6 / 8 (1949-1951) ; Plymouth Station Wagon (1949-1951) ; Plymouth Suburban (1949-1951) ; Studebaker Commander 6 16A (1947-1949) ; Willys Station Wagon (1947-1952) ; Chevrolet Station Wagon 9 places (1950-1956) | BFGOODRICH | Silvertown | 6,70-15 | ete | REP
Buick Super (1948-1958) ; Chrysler Royal et Windsor C48 6 cylindres (1948-1950) ; DeSoto Deluxe (1948-1952) ; Dodge Station Wagon (1949-1950) ; Packard Deluxe / Super 8 (1949-1950) ; Studebaker Commander 6 (1950) | BFGOODRICH | Silvertown | 7,60-15 | ete | REP
Buick Roadmaster (1948-1949) ; Buick (1950) ; Cadillac (1948-1949) ; Packard Custom 8 (1949-1950) ; Packard Super 8 (1949-1950) | BFGOODRICH | Silvertown | 8,20-15 | ete | REP

Rover P3 60 et 70 (1949, monte 5.75-16) ; Humber Snipe (après 1948) ; Humber Hawk (premières) | PIRELLI | Stella Bianca | 6,00-16 | ete | REP
Rover P3 60 et 70 (1949, monte 5.75-16) | PIRELLI | Cinturato CA67 | 185 R 16 93 V | ete | REP
Rover P3 60 et 70 (1949, monte 5.75-16) ; Humber Snipe (avant 1948) ; Humber Hawk I, II, III | MICHELIN | X | 185 R 16 92 S | ete | REP
Humber Super Snipe | AVON | Turbospeed | 6,70-15 | ete | REP
Humber Super Snipe ; Humber Hawk IV, V, VI | PIRELLI | Cinturato CA67 | 185 R 15 91 V | ete | REP
Delahaye 175 (1948-1951) | MICHELIN | DR | 6,00/6,50-18 | ete | REP
Delahaye 148 | MICHELIN | DR | 6,50/7,00-17 | ete | REP
Delahaye 135 (années 1930, monte 5.50-18) | EXCELSIOR | Comp H | 5,50-18 | ete | REP
Ford Prefect E93A (1938-1945) | AVON | Tourist | 4,50-17 | ete | REP
Ford Prefect (1945-1953, E493A) ; Ford Anglia (1953-1954, certaines) | AVON | Tourist | 5,00/5,25-16 | ete | REP
Maserati 3500 GT (premières) | PIRELLI | Stella Bianca | 6,50-16 | ete | ORI

Auburn 12-160A (1932) ; Auburn 12-161A (1933) ; Auburn 12-165 (1933) ; Buick séries 80 et 90 (1933) ; Cadillac 355 C (1933) ; Cadillac 355 D (1934-1935) ; LaSalle 345B (1932) ; LaSalle 345C (1933) ; Nash Ambassador (1934) ; Packard 900 (1932) ; Packard 1001 et 1002 (1933) ; Packard 1100 à 1106 (1934) ; Packard 1200 à 1205 (1935) ; Packard 1400 (1936) ; Studebaker President Speedway 92 (1933) | FIRESTONE | Balloon | 7,00-17 | ete | REP
Cadillac 370 D (1934-1935) ; Cadillac 452 D (1934-1935) ; Chrysler Series CG (1931) ; Chrysler Imperial Custom CL (1932-1933) ; Chrysler Imperial Airflow (1936) ; Chrysler Custom (1937) ; Franklin Airman (1934) ; Lincoln Model K (1935-1938) ; Packard 1005 et 1006 (1933) ; Packard 1107 et 1108 (1934) ; Packard 1207 et 1208 (1935) ; Packard 1407 et 1408 (1936) ; Duesenberg (1935-1937) ; Pierce-Arrow (1933-1938) | FIRESTONE | Balloon | 7,50-17 | ete | REP
Buick (1930) ; Cadillac (1930-1931) ; Packard (1930-1932) ; Cunningham ; Duesenberg | FIRESTONE | Balloon | 7,00-19 | ete | REP
Talbot Baby (1936-1940 ou 1951-1953, selon l'année) | MICHELIN | DR | 4,75/5,25-18 | ete | REP
Talbot Baby (1936-1940 ou 1951-1953, selon l'année) | MICHELIN | DR | 5,50-18 | ete | REP
Talbot M67 (1927-1930) | MICHELIN | DR | 5,25/6,00-19 | ete | REP
Mercedes-Benz Nürburg 500 W08 (1931-1933) ; Mercedes-Benz Typ 500 W08 (1932-1939) | MICHELIN | DR | 6,50/7,00-20 | ete | REP
Fiat 508 Balilla (1932-1937, selon version) | PIRELLI | Stella Bianca | 4,00-17 | ete | ORI
Fiat 508 Balilla (1932-1937, selon version) | PIRELLI | Stella Bianca | 4,25-17 | ete | ORI
Morris Eight (1935-1948) | AVON | Tourist | 4,50-17 | ete | REP
Fiat 1200 Granluce ; Fiat 1200 TV Spider (monte 5.20-14) | WAYMASTER | Premium | 5,00/5,20-14 | ete | REP

Buick séries 80 et 90 (1932) ; Chrysler Imperial série 80 L (1929-1930) ; LaSalle 345A (1931) ; Lincoln KA (1932-1934) ; Lincoln KB (1932-1934) ; Marmon Sixteen (1931-1933) ; Nash Ambassador (1933) ; Pierce-Arrow Model A et Model B (1930) ; Stutz DV-32 (1932-1934) ; Stutz SV-16 (1932-1934) | FIRESTONE | Balloon | 7,00-18 | ete | REP
Lincoln KB (1932-1934) | FIRESTONE | Balloon | 7,50-18 | ete | REP
Buick série 50 (1930) ; Buick série 60 (1930-1931) ; Buick séries 80 et 90 (1931) ; Franklin 135 et 137 (1929) ; Franklin 145 et 147 (1930) ; Franklin Series 15 Deluxe (1931) ; Franklin Airman (1932-1933) ; Graham Standard (1930) ; Hupmobile H et U (1930-1931) ; LaSalle 328 (1929) ; LaSalle 340 (1930) ; LaSalle 345A (1931) ; Marmon Big Eight (1930) ; Pierce-Arrow Model C (1930) ; Studebaker President Eight (1928-1929) ; Studebaker President FE (1930) ; Studebaker President 80 et 90 (1931) | FIRESTONE | Balloon | 6,50-19 | ete | REP
Cadillac 452 V16 (1930) ; Packard 740 et 745 (1930) ; Packard 840 (1931) ; Packard 903 et 904 (1932) | FIRESTONE | Balloon | 7,00-19 | ete | REP
Cadillac 341 A (1928) ; Cadillac 341 B (1929) ; Marmon E-75 (1927) ; Packard 633 et 645 (1929) | FIRESTONE | Balloon | 7,00-20 | ete | REP
Auburn 6-66 (1927) ; Buick série 40 (1930) ; Chrysler Six CM (1931) ; DeSoto CF (1930-1931) ; Franklin 130 (1929) ; Gardner 120 et 125 (1929) ; Gardner 148 (1931) ; Studebaker Commander (1928-1930) ; Studebaker Commander Eight (1929) ; Studebaker Dictator (1928-1930) ; Stutz LA (1931) ; Stutz LAA (1932-1933) ; Willys-Knight 66B (1930) | FIRESTONE | Deluxe Champion | 5,50/6,00-19 | ete | REP
Ford Model A (1930-1931, monte 4.75-19) | LUCAS | Olympic | 4,75/5,00-19 | ete | REP
Ford Model A (1928-1929) | LUCAS | Olympic | 4,40/4,50-21 | ete | REP

Bentley 8 Litre (1931) ; Locomobile 48 et 90 (1926-1927) ; Pierce-Arrow 33 (1926) ; Pierce-Arrow 36 (1927-1928) ; Pierce-Arrow 80 (1927) ; Stearns-Knight 6-S (1926) ; Stearns-Knight D-6-85 (1927) | FIRESTONE | Balloon | 7,00-21 | ete | REP
Stearns-Knight F-6-85 (1928) ; Stearns-Knight G-8 (1927) ; Stearns-Knight H (1928) ; Stearns-Knight H-8-90 (1929-1930) ; Stearns-Knight J (1928) ; Stearns-Knight J-8-90 (1930) ; Studebaker Big Six (1925-1926) ; Studebaker President (1927) | FIRESTONE | Balloon | 7,00-20 | ete | REP
Bentley 3½ et 4¼ Derby ; Auburn 6-80 (1929) ; Bugatti Type 57 (1934-1936) ; Buick série 50 (1932) ; Chevrolet Confederate (1932) ; Chevrolet Eagle (1933) ; Chrysler 65 (1929) ; Chrysler 66, 70 et CD (1931) ; Chrysler CI (1932) ; Ford Model B (1932) ; Gardner 148 (1931) ; Graham Standard (1930-1931) ; Hudson T et U (1930-1932) ; Hupmobile B-216 (1932) ; Jordan 80 (1931) ; MG SA (1936) ; Mercedes-Benz 200 (1934) ; Mercedes-Benz 370 Mannheim (1932-1934) ; Nash 880 (1931) ; Nash Special (1933) | FIRESTONE | Deluxe Champion | 5,50-18 | ete | REP

Austin A40 Devon / Dorset (1947-1949) ; Austin A40 Somerset (1952-1954) ; Ford Anglia (1953-1954) ; Jensen Interceptor (1950) ; Jowett Javelin (1950-1953) ; Hillman Minx ; Singer SM Roadster ; Porsche 356 pré-A ; Fiat 1500 (1936) ; Bristol 405 (1955-1958) ; Morgan 4/4 Series II (1955-1959) ; Morgan Plus Four (1957-1958) | FIRESTONE | Deluxe Champion | 5,00/5,25-16 | ete | REP
Bentley Mark VI (1946-1952) ; Rolls-Royce Silver Dawn (1949-1955) ; Graham (1934-1935) ; Graham 77 Supercharger (1938) ; Hudson 8 cylindres (1934-1935) ; Hudson Country Club Eight (1939-1940) ; Reo (1934-1936) ; Studebaker Dictator A (1934, option) ; Studebaker Commander 1-B (1935) | BFGOODRICH | Silvertown | 6,50-16 | ete | REP
Auburn (1934-1937) ; Hudson Super 6 / 8 (1946-1947) ; Hupmobile 6 cylindres (1934-1939) ; LaFayette 6 cylindres (1935-1940) ; Nash LaFayette (1936-1940) ; Nash Ambassador 6 (1937-1942) ; Nash Ambassador 600 (1946-1947) ; Oldsmobile F-35 (1935) ; Oldsmobile Special (1946-1947) ; Oldsmobile Deluxe (1948) | BFGOODRICH | Silvertown | 6,00-16 | ete | REP
Lancia Ardea série 4 | MICHELIN | X | 145 R 400 79 S | ete | REP
Lancia Lambda (roues converties en 19 pouces) | MICHELIN | DR | 5,25/6,00-19 | ete | REP
Jaguar Mark V (1946-1951) | AVON | Turbospeed | 6,70-16 | ete | REP

Chevrolet Convertible Coupe (1950-1953) ; Hudson (1951-1952) ; Kaiser K (1948-1950) ; Mercury V8 (1949-1952) ; Nash Ambassador 6 série 60 (1948-1949) ; Nash Ambassador 6 (1950-1956) ; Oldsmobile (1949-1950) ; Pontiac (1949-1956) ; Pontiac Delivery 6 / 8 (1949-1953) ; Mercedes-Benz 300 / 300 B (1951-1955) | BFGOODRICH | Silvertown | 7,10-15 | ete | REP
Hudson, Studebaker, Pontiac, Buick, Mercury (grandes berlines 1948-1952) | GOODYEAR | Super Cushion | 7,10-15 | ete | REP
Terraplane Deluxe (1934-1938) ; Willys Deluxe (1941) ; Jeep CJ-2A (1948) ; Jeep CJ-3A (1950-1952) ; Jeep CJ-3B (1953) | BFGOODRICH | Silvertown | 6,00-16 | ete | REP
Volvo PV444 / PV544 (monte 5.90-15) | MICHELIN | XZX | 165 R 15 86 S | ete | REP
Volvo PV444 / PV544 (monte 5.50-16) | MICHELIN | X | 5,50 R 16 84 H | ete | REP
Panhard Dyna (1948-1959) | MICHELIN | X | 145 R 400 79 S | ete | REP
Renault Frégate | MICHELIN | X | 165 R 400 87 S | ete | REP
Citroën 8CV ; Citroën 7A ; Citroën 7B | MICHELIN | SCSS | 130/140-40 | ete | REP
Citroën C4 ; Citroën B14 | MICHELIN | DR | 13-45 | ete | REP
Citroën C6 | MICHELIN | DR | 14-45 | ete | ORI

Cadillac (1922-1925) ; Lincoln (1921-1926) ; Packard (1920-1923) | FIRESTONE | Non Skid | 33 x 5 | ete | REP
Cadillac (1918-1921) ; Packard (1917-1924) | FIRESTONE | Non Skid | 35 x 5 | ete | REP
Buick (1919-1923) ; Chevrolet (1918-1921) ; Dodge (1914-1921) | FIRESTONE | Non Skid | 33 x 4 | ete | REP
Dodge (1922-1924) ; Oldsmobile (1917-1923) | FIRESTONE | Non Skid | 32 x 4 | ete | REP
Oldsmobile (1920) ; Packard Single Six (1921-1923) ; Buick série 23 (1923) ; Studebaker EG et EK (1920-1924) | FIRESTONE | Non Skid | 33 x 4 1/2 | ete | REP
Buick (1910-1913) ; Cadillac (1906-1914) ; Oldsmobile (1910-1913) ; Packard (1908-1910) | FIRESTONE | Non Skid | 36 x 4 | ete | REP
Hudson (1913-1915) ; Packard (1908-1916) ; Buick (1916) | FIRESTONE | Non Skid | 36 x 4 1/2 | ete | REP
Cadillac (1917) ; Packard (1912-1916) | FIRESTONE | Non Skid | 37 x 5 | ete | REP
Morris Oxford Bullnose (avant 1924) ; Bugatti Type 35 (1924, jantes à talons) | ENSIGN | Chevron Cord | 710 x 90 | ete | REP
Morris Cowley Bullnose (avant 1924) | ENSIGN | Beaded Edge | 26 x 3 | ete | REP
Morris Oxford Bullnose (1924-1926) | MICHELIN | DR | 4,75/5,00-19 | ete | REP
Austin 12 tourer (1921-1925) | EXCELSIOR | Beaded Edge | 765 x 105 | ete | REP
Rolls-Royce Silver Ghost (dernières, roues de 21 pouces) ; Rolls-Royce New Phantom (1925-1929) | MICHELIN | DR | 7,00-21 | ete | REP
Alvis 12/70 (1937-1940, conduite sportive) | DUNLOP | D2/103 | 5,25/5,50-17 | ete | REP

Bentley 6½ Litre et Speed Six (1926-1930) ; Bentley 8 Litre | MICHELIN | DR | 7,00-21 | ete | REP
Peugeot 201 (1929-1937) ; Peugeot 202 (1938-1949) | MICHELIN | SCSS | 130/140-40 | ete | REP
Peugeot 202 (1938-1949, équivalent radial) | MICHELIN | X | 145 R 400 79 S | ete | REP
Peugeot 172 Quadrilette (1923-1924) | MICHELIN | DR | 12-45 | ete | REP
Peugeot 177 (1924-1929) | MICHELIN | DR | 13-45 | ete | REP
Citroën 5CV Type C (jusqu'à mi-1924, monte 700 x 80) | ENSIGN | Beaded Edge | 26 x 3 | ete | REP
Citroën 5CV Type C (2 places, monte 715 x 115) | WAYMASTER | Cord | 715 x 115 | ete | REP
Mercedes-Benz SS (1928-1933) ; Mercedes-Benz 370 Mannheim W10 ; Mercedes-Benz 770 ; Hispano-Suiza J12 ; Matford ; Isotta Fraschini Tipo 8B (1935-1938) | MICHELIN | DR | 6,50/7,00-20 | ete | REP

Austin-Healey 100/6 ; Austin-Healey 3000 (1959-1967) | DUNLOP | RS5 | 5,90-15 | ete | ORI
Austin-Healey 3000 (1959-1967) | AVON | Turbospeed | 5,90-15 | ete | REP
Austin-Healey 100/4 ; Austin-Healey 100/6 ; Austin-Healey 3000 (1959-1967) | MICHELIN | XAS | 180 R 15 89 H | ete | REP
Austin-Healey Sprite Mk1 (1958-1961, monte 5.20-13) ; Austin-Healey Sprite Mk2 à Mk4 (1961-1971) | PIRELLI | Cinturato CA67 | 145 R 13 74 H | ete | REP
Triumph TR2 ; Triumph TR3 ; Alfa Romeo Giulietta Tipo 750 et 101 (1954-1965) ; Alfa Romeo Giulietta Spider (1955-1965) ; Alfa Romeo Giulia (jusqu'en 1969) ; Saab 93 (monte 155-15) | PIRELLI | Cinturato CA67 | 155 R 15 82 H | ete | REP
Triumph TR4 à TR6 ; Peugeot 403 (1955-1966) | PIRELLI | Cinturato CA67 | 165 R 15 86 H | ete | REP
Triumph TR4 à TR6 | MICHELIN | XAS | 165 R 15 86 V | ete | REP
Jaguar Mark 2 ; Jaguar Type E séries 1 et 2 | PIRELLI | Cinturato CA67 | 185 R 15 91 V | ete | REP
Mercedes-Benz 220 W180 Ponton (1956-1960) ; Mercedes-Benz 190 SL (1955-1963) ; Mercedes-Benz 190 C W110 (1961-1965) ; Mercedes-Benz 180 (1953-1962) | MICHELIN | ZX | 6,40 R 13 87 S | ete | REP
Mercedes-Benz 220 S / SE W111 (1959-1965) ; Mercedes-Benz 230 S (1965-1968) ; Mercedes-Benz 300 SE W112 (1961-1965) | MICHELIN | X | 7,25 R 13 90 S | ete | REP
Alfa Romeo 1900 (premières) | PIRELLI | Stella Bianca | 6,00-16 | ete | ORI
Alfa Romeo 1900 (à partir de 1952) | PIRELLI | Cinturato CA67 | 165 R 400 87 H | ete | REP
Alfa Romeo Giulia (après 1969) | PIRELLI | Cinturato CA67 | 165 R 14 84 H | ete | REP
Renault Dauphine (1956-1967) ; Renault Ondine ; Renault 8 ; Renault 8 Gordini | MICHELIN | ZX | 135 R 15 72 S | ete | REP
Renault Dauphine Gordini ; Renault Floride ; Renault Caravelle ; Saab 93 (1955-1960) | MICHELIN | XZX | 145 R 15 78 S | ete | REP
Peugeot 403 (1955-1966) | MICHELIN | XZX | 165 R 15 86 S | ete | REP
Saab 93 (monte 155-15) | MICHELIN | XAS FF | 155 R 15 82 H | ete | REP
Rolls-Royce Silver Cloud (1955-1965) ; Bentley S1, S2, S3 (1955-1965) | AVON | Turbospeed | 8,20-15 | ete | ORI

MG Magnette ZA ; MG TF (1953-1955) | MICHELIN | X | 155 R 15 82 T | ete | REP
MG TD (1950-1953) | PIRELLI | Cinturato CA67 | 165 R 15 86 H | ete | REP
MG TD (1950-1953) ; VW Type 3 (1500 / 1600) | MICHELIN | XZX | 165 R 15 86 S | ete | REP
Ferrari 250 Europa, GT Boano, Ellena, Tour de France, Cabriolet série 1, Coupé Pininfarina, California LWB | PIRELLI | Stella Bianca | 6,00-16 | ete | ORI
Ferrari 250 GT (années 1950, roues de 16 pouces) ; Maserati 3500 GT ; BMW 507 ; Fiat 8V ; Aston Martin DB Mark III ; Jensen Interceptor (années 1950) | PIRELLI | Cinturato CA67 | 185 R 16 93 V | ete | REP
Ferrari 250 GT (roues Borrani de 400 mm) | PIRELLI | Cinturato CA67 | 175 R 400 89 H | ete | REP
Ferrari 250 GT/E ; Ferrari 250 GT Cabriolet série 2 ; Ferrari 250 GT Lusso ; Jensen 541 S et R ; AC Cobra | PIRELLI | Cinturato CA67 | 185 R 15 91 V | ete | REP
Mini (1959, Austin Seven / Morris Mini-Minor) | DUNLOP | C41 | 5,20-10 | ete | ORI
Lotus Elite Type 14 (1957-1963) | PIRELLI | Cinturato CA67 | 155 R 15 82 H | ete | REP
Austin A30 ; Austin A35 (monte 5.20-13) | PIRELLI | Cinturato CA67 | 145 R 13 74 H | ete | REP
Vauxhall Velox (1948-1949) | AVON | Tourist | 5,00/5,25-16 | ete | REP
Vauxhall Velox (à partir de 1950) ; Vauxhall Cresta E | AVON | Turbospeed | 5,90-15 | ete | REP
Vauxhall Velox (à partir de 1950) | MICHELIN | XAS | 180 R 15 89 H | ete | REP
Vauxhall Cresta PA (1958, monte 5.90-14) | PIRELLI | Cinturato CA67 | 165 R 14 84 H | ete | REP
Vauxhall Cresta PA (1958, monte 5.90-14) | MICHELIN | XAS | 165 R 14 84 H | ete | REP
Vauxhall Velox / Cresta PC Estate (monte 7.00-14) | MICHELIN | MXV-P | 185 R 14 90 H | ete | REP
Vauxhall Victor FC 101 ; Sunbeam Rapier (série IV, avant 1971) ; Standard Ten ; Standard Pennant | MICHELIN | XAS FF | 155 R 13 78 H | ete | REP
Jensen 541 (années 1950, monte 5.50-16) ; AC Ace | MICHELIN | X | 5,50 R 16 84 H | ete | REP

Jaguar Mark IX (1958-1961, monte 6.00-16) | PIRELLI | Stella Bianca | 6,00-16 | ete | REP
Jaguar Type S (1963, première monte) | DUNLOP | RS5 | 6,40-15 | ete | ORI
Jaguar Type S (1963-1968) | PIRELLI | Cinturato CA67 | 185 R 15 91 V | ete | REP
Alfa Romeo 2600 (1962-1968) | PIRELLI | Cinturato CA67 | 165 R 400 87 H | ete | ORI
Alfa Romeo 2600 (1962-1968, alternative) | MICHELIN | X | 165 R 400 87 S | ete | REP
Alfa Romeo 2600 SZ | PIRELLI | Cinturato CA67 | 175 R 400 89 H | ete | ORI
Alfa Romeo 2000 ; Austin A55 Cambridge Mk2 (1959, monte 5.90-14) ; Austin Cambridge A55 / A60 (après 1960) ; Wolseley 15/60 ; Morris Oxford séries V et VI ; Austin 1800 et 2200 | PIRELLI | Cinturato CA67 | 165 R 14 84 H | ete | REP
Austin Cambridge A55 / A60 (avant 1960) ; Morris Oxford MO et série II (1948-1956) | PIRELLI | Cinturato CA67 | 155 R 15 82 H | ete | REP
Morris Oxford MO et série II (1948-1956) | MICHELIN | X | 155 R 15 82 T | ete | REP
Morris Oxford série III ; Morris Oxford Traveller série IV (1956-1960) | PIRELLI | Cinturato CA67 | 165 R 15 86 H | ete | REP
Morris Minor 1000 ; Morris Minor Traveller | PIRELLI | Cinturato CA67 | 145 R 14 76 H | ete | REP
Daimler Conquest ; Daimler Conquest Roadster ; Daimler Century (1953-1958) | AVON | Turbospeed | 6,70-15 | ete | REP
Daimler SP250 Dart | MICHELIN | XAS | 180 R 15 89 H | ete | REP

Porsche 356 A ; Porsche 356 B ; Porsche 356 C (après 1955, jantes 15 pouces) | PIRELLI | Cinturato CA67 | 165 R 15 86 H | ete | REP
Porsche 356 (jantes 15 pouces) ; Lancia Flavia 2000 | PIRELLI | Cinturato CN36 | 165/80 R 15 87 V | ete | REP
Rover P5 (1958-1973) ; Austin A99 / A110 Westminster (1959-1968, monte 6.40-15) | MICHELIN | XAS | 180 R 15 89 H | ete | REP
Rover P6 2000 / 2000 SC / 2000 TC ; Rover P6 2200 SC / 2200 TC ; Wolseley 15/60 | PIRELLI | Cinturato CA67 | 165 R 14 84 H | ete | ORI
Triumph Herald (1959-1971, première monte) | DUNLOP | C41 | 5,20-13 | ete | ORI
Triumph Herald (1959-1971) ; Austin A40 Farina (1958-1967) | PIRELLI | Cinturato CA67 | 145 R 13 74 H | ete | REP
Triumph Herald break ; Triumph 1300 (1965-1970) | MICHELIN | XAS FF | 155 R 13 78 H | ete | REP
Riley 1.5 (1957-1965) ; Wolseley 1500 (1957-1965) | PIRELLI | Cinturato CA67 | 145 R 14 76 H | ete | REP
Riley 1.5 (1957-1965) ; Wolseley 1500 (1957-1965) ; Fiat 1100 Familiare (monte 5.60-14) | MICHELIN | X | 155 R 14 80 T | ete | REP
Riley 1.5 (1957-1965, monte 5.20-14) | WAYMASTER | Premium | 5,00/5,20-14 | ete | REP
Hillman Minx séries I à IIIC (1955-1963) | PIRELLI | Cinturato CA67 | 155 R 15 82 H | ete | REP
Hillman Minx séries I à IIIC (1955-1963) | MICHELIN | X | 155 R 15 82 T | ete | REP
Hillman Hunter ; Hillman Minx IV, V, VI ; Hillman Super Minx ; Singer Gazelle (jantes 13 pouces) ; Simca 1300 / 1500 / 1301 / 1501 (1963-1975) | MICHELIN | XAS FF | 165 R 13 82 H | ete | REP
Simca Ariane (1957-1963) ; Simca Chambord (1958-1966) | PIRELLI | Cinturato CA67 | 165 R 15 86 H | ete | REP
BMW 503 (monte 6.40-15) ; Austin A95 Westminster (1957-1959) | PIRELLI | Cinturato CA67 | 185 R 15 91 V | ete | REP
BMW 507 (1956-1960, première monte) | CONTINENTAL | Super Record | 6,00-16 | ete | ORI
Austin A95 Westminster (1957-1959, monte 6.70-15) | AVON | Turbospeed | 6,70-15 | ete | REP
Austin A110 Westminster Mk2 (première monte) | DUNLOP | RS5 | 7,50-13 | ete | ORI
Austin A110 Westminster Mk2 | MICHELIN | X | 7,25 R 13 90 S | ete | REP
Austin A99 Westminster (monte 7.00-14) | MICHELIN | MXV-P | 185 R 14 90 H | ete | REP

Volkswagen Karmann Ghia Type 14 (1955-1974, monte 5.60-15) ; Sunbeam Harrington Alpine | PIRELLI | Cinturato CA67 | 165 R 15 86 H | ete | REP
Volkswagen Karmann Ghia Type 14 (1955-1974, monte 5.60-15) | PIRELLI | Cinturato CA67 | 155 R 15 82 H | ete | REP
Sunbeam Alpine séries I et II ; Triumph Vitesse (1962-1971) | MICHELIN | XAS FF | 155 R 13 78 H | ete | REP
Alvis TE21 (1963-1966) ; Alvis TC21/100 Grey Lady ; Mercedes-Benz 300 SL W198 (1954-1963) | PIRELLI | Cinturato CA67 | 185 R 15 91 V | ete | REP
Alvis TB21 ; Alvis TC21/100 Grey Lady (monte 6.00-15) | AVON | Super Safety | 6,40-15 | ete | REP
Alvis TA21 (1950-1953) | DUNLOP | RS5 | 6,40-15 | ete | REP
Alvis TC21/100 Grey Lady | MICHELIN | XAS | 180 R 15 89 H | ete | REP
Alvis TA14 ; Triumph Roadster 1800 et 2000 (1946-1949) ; Bristol 406 (1958-1961) ; Bristol 407 (1961-1963) | PIRELLI | Stella Bianca | 6,00-16 | ete | REP
Alvis TA14 ; Bristol 406 (1958-1961) ; Bristol 407 (1961-1963) | PIRELLI | Cinturato CA67 | 185 R 16 93 V | ete | REP
Ford Anglia 100E (1953-1959) ; Ford Anglia 105E (1959-1967) ; Ford Popular 100E (1959-1962) | PIRELLI | Cinturato CA67 | 145 R 13 74 H | ete | REP
Ford Popular 103E (1953-1959) | AVON | Tourist | 4,50-17 | ete | REP
Triumph Stag (1970-1976) | MICHELIN | MXV-P | 185 R 14 90 H | ete | REP
Daimler Majestic Major (1960-1968) | BFGOODRICH | Silvertown | 7,00-16 | ete | REP

Vauxhall 30-98 (premières voitures, monte 880 x 120) | ENSIGN | Chevron Cord | 880 x 120 | ete | REP
Frazer Nash Fast Tourer ; Frazer Nash Super Sports ; Frazer Nash Boulogne (1925-1927, jantes à talons) | ENSIGN | Chevron Cord | 710 x 90 | ete | REP
Salmson AL (1920-1921, monte 700 x 80) | ENSIGN | Beaded Edge | 26 x 3 | ete | REP
Amilcar M (1928-1935) | MICHELIN | DR | 12-45 | ete | REP
Austin Seven (1926-1935, monte 3.50-19) | AVON | Sidecar Triple Duty | 3,50-19 | ete | REP
Riley 9 ; Riley Brooklands ; MG Midget (avant-guerre) ; MG Magna ; Lea-Francis 1.5 Litre ; Lagonda Rapier ; Bugatti Type 35 ; Bugatti Type 37 ; Bugatti Type 40 ; Frazer Nash (années 1930) | WAYMASTER | Thirty | 4,50-19 | ete | REP

Austin Seven (avant 1936, monte 3.50-19) ; Salmson AL (roues de 19 pouces à base creuse) ; GN (roues à base creuse) | LONGSTONE | Longstone | 3,50-19 | ete | REP
Amilcar CGS ; Frazer Nash chain gang (route) ; Riley 9 (1926-1938) ; MG (années 1930, monte 4.00-19 ou 4.50-19) | LONGSTONE | Longstone | 4,00/4,50-19 | ete | REP
Bentley 3 Litre (dernières voitures, roues de 21 pouces) ; Lagonda 14/60 ; Lagonda 2 Litre (1925-1933) ; Lagonda 3 Litre (jusqu'en 1933) ; Vauxhall 30-98 (roues de 21 pouces) | LUCAS | Lucas | 5,25-21 | ete | REP
Bentley 3 Litre (roues de 21 pouces à base creuse) | FIRESTONE | Firestone | 5,25-21 | ete | REP
Rolls-Royce 20 HP (début des années 1920, roues de 23 pouces) | LUCAS | Lucas | 32 x 4 1/2 | ete | REP
Rolls-Royce 20 HP (roues de 20 pouces) | LUCAS | Lucas | 6,00-20 | ete | REP
Vauxhall 30-98 (roues de 23 pouces) | LUCAS | Lucas | 31 x 4 | ete | REP
Frazer Nash chain gang (course) | ENSIGN | 3-Stud Racing | 4,50-19 | ete | REP
Austin Seven (1923-1924) ; AC 12 hp et Six (1920-1923) ; Morris Cowley (1922-1923) ; Rover 8 hp (1923-1925) ; Singer 10 hp (1922-1924) ; Wolseley 7 hp (1922-1924) ; Morgan trois-roues (1923-1927) ; GN (après 1918, jantes à talons) | ENSIGN | Beaded Edge | 26 x 3 | ete | REP

Aston Martin First Series ; Aston Martin Second Series (1932-1933) ; Aston Martin New International ; Austin 12/4 Heavy (1926-1928) | LUCAS | Lucas | 4,40/4,50-21 | ete | REP
Bentley 3½ Litre (Derby) | LUCAS | Lucas | 5,25/5,50-18 | ete | REP
Lea-Francis (fin des années 1930) ; Rover 10 ; Rover 12 HP ; Rover 14 HP ; Rover 16 HP (monte 5.25-17 ou 5.50-17) | LUCAS | Lucas | 5,25/5,50-17 | ete | REP
Bentley 4½ Litre ; Austin 20 ; Vauxhall 14-40 (1922-1927) | LUCAS | Lucas | 5,25-21 | ete | REP
Bentley 4½ Litre (atmosphérique, monte 5.25-21) | FIRESTONE | Firestone | 5,25-21 | ete | REP
Austin 12/4 (1928-1933) ; Alvis Silver Eagle (1928-1931, monte 5.25-20) | LUCAS | Lucas | 4,75/5,00-20 | ete | REP
Alvis Silver Eagle (1928-1931, monte plus large) | LUCAS | Lucas | 6,00-20 | ete | REP
Alvis Speed 25 (1936-1940) | LUCAS | Lucas | 5,50-19 | ete | REP
Austin 12 (après 1933) | LUCAS | Lucas | 4,75/5,00-19 | ete | REP
Austin 10 (monte 4.50-18) ; Singer 9 (années 1930) | LUCAS | Lucas | 4,50-18 | ete | REP
Austin 10/4 (monte 4.50-18) ; Singer 9 (première moitié des années 1930) ; Morgan trois-roues ; Morris 8 fourgonnette (1934-1939, monte 4.00-18) | LONGSTONE | Longstone | 4,00/4,50-18 | ete | REP
Austin 7 Ruby ; Morris 8 fourgonnette (1945-1946, monte 4.00-17) | LONGSTONE | Longstone | 4,00/4,25-17 | ete | REP
Morris Minor (1928-1934, arbre à cames en tête) | LONGSTONE | Longstone | 3,50-19 | ete | REP
Rolls-Royce Phantom III (1936-1939) | BEDFORD | Bedford | 7,00-18 | ete | REP
Wolseley Hornet Six (1930-1936, monte 5.25-16) | AVON | Tourist | 5,00/5,25-16 | ete | REP
Wolseley Hornet Six (1930-1936, versions sportives, monte 5.25-16) | PIRELLI | Stella Bianca | 5,00/5,25-16 | ete | REP
Wolseley Hornet Six (1930-1936, monte 4.75-18) | MICHELIN | DR | 4,75/5,25-18 | ete | REP

Austin 12/4 (monte 4.75-19) ; Morris Oxford (monte 4.75-19) ; Ford Model A (monte 4.75-19) | FIRESTONE | Firestone | 4,75/5,00-19 | ete | REP
Morris Oxford (après les jantes à talons, monte 4.75-19) ; Ford Model A (monte 4.75-19) ; MG Mk IV | LUCAS | Lucas | 4,75/5,00-19 | ete | REP
Morris Cowley Bullnose (monte 27 x 4.40) ; Bugatti Type 35 (route, monte 27 x 4.40) | LONGSTONE | Longstone | 4,00/4,50-19 | ete | REP
Austin 20 six cylindres (1932-1938, monte 6.00-18) | MICHELIN | DR | 6,00/6,50-18 | ete | REP
Austin 20 six cylindres (1932-1938, monte 6.00-18) | LUCAS | Lucas | 6,00/6,50-18 | ete | REP
Austin 20/6 (châssis long, roues de 20 pouces) | LUCAS | Lucas | 6,00-20 | ete | REP
Vauxhall 20-60 (monte 5.50-19) | MICHELIN | DR | 5,25/6,00-19 | ete | REP
Vauxhall 20-60 (roues de 20 pouces, monte 5.50-20) | LUCAS | Lucas | 5,50-20 | ete | REP
Vauxhall 20-60 (roues de 20 pouces, monte 5.50-20) | BFGOODRICH | BFGoodrich | 5,50-20 | ete | REP
Vauxhall 14-40 (1922-1927) | FIRESTONE | Firestone | 5,25-21 | ete | REP
Le Zèbre Type Z 10 | EXCELSIOR | Beaded Edge | 765 x 105 | ete | REP
Delage DIS (1924) ; Sunbeam 20/60 ; Bentley 3 Litre (jantes à talons) ; Vauxhall 30-98 | ENSIGN | Chevron Cord | 820 x 120 | ete | REP

Vauxhall 23-60 (1922-1923, premières voitures, monte 880 x 120) | ENSIGN | Chevron Cord | 880 x 120 | ete | REP
Vauxhall 23-60 (roues de 21 pouces) | LUCAS | Lucas | 5,25-21 | ete | REP
Vauxhall 23-60 (roues de 23 pouces) | LUCAS | Lucas | 5,00-23 | ete | REP
Renault Primaquatre (1931-1941, monte 12 x 45) | WAYMASTER | Thirty | 11/12-45 | ete | REP
Renault Vivastella (1929-1939, monte 6.50/7.00-17) ; Renault Primastella (monte 7.00-17) | FIRESTONE | Firestone | 7,00-17 | ete | REP
Renault Vivastella (1929-1939, monte 6.50/7.00-17) | ENSIGN | B5 | 7,00-17 | ete | REP
Renault Vivastella (1929-1939) | MICHELIN | DR | 6,50/7,00-17 | ete | REP
Austin 12/4 ; Alvis Silver Eagle ; Alvis Firebird ; Alvis Firefly 12 ; Mercedes-Benz 370 ; Riley Stelvio | ENSIGN | B5 | 4,50/4,75/5,00-20 | ete | REP
Alvis 12/50 | FIRESTONE | Firestone | 4,75/5,00-20 | ete | REP
Alvis 12/50 | LUCAS | Lucas | 4,75/5,00-20 | ete | REP
Vauxhall 12-6 Light Six (1933-1938) | AVON | Tourist | 5,50-16 | ete | REP
Vauxhall 12-4 (1939-1946) | AVON | Tourist | 5,00/5,25-16 | ete | REP

Rolls-Royce 20/25 ; Rolls-Royce 25/30 | ENSIGN | B5 | 5,25/5,50/6,00-19 | ete | REP
Delage D8-100 ; Voisin C30 ; Packard (années 1930) ; Studebaker President 8 | ENSIGN | B5 | 7,00-17 | ete | REP
Lagonda 4.5 Litre ; Austin 20 (monte 6.00-18) ; Alfa Romeo 8C 2300 ; Delage D8-15 ; Talbot 75 ; Talbot 95 ; Talbot 105 ; Hotchkiss 620 | ENSIGN | B5 | 6,00/6,50-18 | ete | REP
Rolls-Royce Phantom II (roues de 19 pouces) ; Armstrong Siddeley Special ; Hupmobile (début des années 1930) | ENSIGN | B5 | 6,50/7,00-19 | ete | REP
Rolls-Royce 20 HP (roues de 20 pouces) ; Alvis Speed 20 (monte 5.25-20) ; Bugatti Type 46 ; Bugatti Type 50 ; Daimler Double Six ; Itala 65 Sports ; Voisin C14 ; Voisin C23 | ENSIGN | F4 | 5,25/5,50/6,00-20 | ete | REP
AC 2 Litre Saloon ; Armstrong Siddeley Hurricane ; Armstrong Siddeley Typhoon ; Armstrong Siddeley Whitley ; Armstrong Siddeley Lancaster ; Delage DI-12 ; Delage D6-60 ; Humber 12 ; Morris Oxford Six ; Rover 10 ; Rover 12 ; Rover 14 ; Rover 16 ; Standard Flying 16 ; Standard Flying 20 ; Vauxhall Big Six ; Lea-Francis | AVON | Supreme | 5,25/5,50-17 | ete | REP
AC 2 Litre ; Armstrong Siddeley Hurricane ; Armstrong Siddeley Lancaster ; Armstrong Siddeley Typhoon ; Armstrong Siddeley Whitley ; Morris Oxford Six ; Rover 14 ; Standard 16 ; Vauxhall Big Six | WAYMASTER | Thirty | 5,25/5,50-17 | ete | REP
Alfa Romeo 6C 1750 (17/75, 17/85, 17/95) ; Aston Martin Le Mans ; Aston Martin Ulster ; Aston Martin Third Series ; Bugatti Type 49 ; Bugatti Type 57 ; Bentley 3½ Litre (Derby) ; Daimler 15 hp ; Darracq MF75 ; Darracq H78 ; Delage D8-15 Sports | WAYMASTER | Thirty | 5,25/5,50-18 | ete | REP
Delage D4 ; Standard 12 | WAYMASTER | Thirty | 4,75/5,00-17 | ete | REP
AC Ace (années 1930) ; Armstrong Siddeley 15 ; Austin 12 ; Bugatti Type 51 ; Bugatti Type 54 ; Bugatti Type 55 ; Daimler 15 hp ; Lea-Francis 1.5 Litre ; Lea-Francis 2 Litre ; Lea-Francis 12/40 ; Lea-Francis 16/70 ; MG Magnette K1 / K2 / K3 ; Morris Cowley ; Morris Major Six ; Riley Alpine Six ; Singer Le Mans | WAYMASTER | Thirty | 4,75/5,00-19 | ete | REP
Bentley 4½ Litre ; Austin 20 ; Armstrong Siddeley 20 ; Sunbeam 3 Litre ; Sunbeam Super Sports ; Sunbeam 20/60 | WAYMASTER | Thirty | 5,00/5,25-21 | ete | REP
Amilcar N ; Bugatti Type 57S ; Citroën C4 ; Citroën C6 ; Delage D6-11 ; Delahaye 107 ; Delahaye 122 ; Horch 803 ; Itala 65 Sports ; Lancia Astura ; Lancia Artena ; Peugeot 177 ; Peugeot 183 ; Renault 14/45 | WAYMASTER | Thirty | 13/14-45 | ete | REP
Delahaye 109 ; Peugeot 172 M ; Peugeot 190 ; Peugeot 201 ; Renault Mona 6 ; Renault Monastella ; Renault Primaquatre | WAYMASTER | Thirty | 11/12-45 | ete | REP
Armstrong Siddeley 12 ; Humber 12 ; Morris Ten-Four ; Morris Ten-Six ; Renault Primaquatre (dès 1933) ; Renault Monaquatre (dès 1933) ; Renault Celtaquatre ; Riley 12 ; Riley 14 ; Riley Alpine Six ; Riley 1.5 Litre (avant-guerre) ; Riley 6/12 ; Riley 6/15 ; Riley MPH ; Riley 15 ; Rover 12 ; Rover 14 ; Standard 9 ; Standard 12 ; Standard 16 ; Triumph 10 ; Wolseley Hornet | WAYMASTER | BL100 | 4,75/5,00-18 | ete | REP
Renault Celtaquatre (1934-1938) ; Citroën 9CV (Traction) | MICHELIN | SCSS | 130/140-40 | ete | REP
Renault Nervasport (1932-1935) | MICHELIN | DR | 15/16-45 | ete | REP
Renault Nervasport (1932-1935) ; Citroën 10CV Rosalie | MICHELIN | SCSS | 150/160-40 | ete | REP

Fiat 527 ; Mercedes-Benz 370 ; Morris Oxford Six ; Panhard et Levassor 18/50 ; Renault Primastella ; Renault Vivastella ; Rover Meteor ; Singer Le Mans ; Standard 16 ; Standard 20 | WAYMASTER | Thirty | 5,25/5,50-18 | ete | REP
Alfa Romeo 6C 1750 (17/75, 17/85, 17/95) ; Aston Martin Le Mans ; Aston Martin Ulster ; Aston Martin Third Series ; Bugatti Type 49 ; Bugatti Type 57 ; Bentley 3½ Litre (Derby) ; Daimler 15 hp ; Darracq MF75 ; Darracq H78 ; Delage D8-15 Sports ; Fiat 527 ; Mercedes-Benz 370 ; Morris Oxford Six ; Panhard et Levassor 18/50 ; Renault Primastella ; Renault Vivastella ; Rover Meteor ; Singer Le Mans ; Standard 16 ; Standard 20 | AVON | Supreme | 5,25/5,50-18 | ete | REP
Singer 14 | WAYMASTER | BL100 | 4,75/5,00-18 | ete | REP
Renault Viva 6 ; Renault Vivastella ; Renault Nervastella ; Renault Primastella ; Talbot-Lago Baby | WAYMASTER | Thirty | 13/14-45 | ete | REP
Austin 10 ; Fiat 524 ; Hillman Minx (années 1930) ; Rover 10 ; Singer 9 ; Standard 10 ; Wolseley 9 | WAYMASTER | BL100 | 4,50-18 | ete | REP
Morris 8 ; Standard 9 ; Ford Popular 103E ; Ford Model Y ; Fiat 508 Balilla ; Austin 7 (derniers modèles) | WAYMASTER | BL100 | 4,50-17 | ete | REP
Morris 8 ; Standard 9 ; Ford Popular 103E ; Ford Model Y ; Fiat 508 Balilla ; Austin 7 (derniers modèles) | AVON | Tourist | 4,50-17 | ete | REP
Fiat 500 Topolino ; Simca 5 | WAYMASTER | BL100 | 4,00/4,25/4,40-15 | ete | REP
Austin 7 (derniers modèles) ; Fiat 508 Balilla | WAYMASTER | BL100 | 4,00/4,25-17 | ete | REP
Rolls-Royce 20/25 ; Rolls-Royce 25/30 ; Alvis Speed 20 ; Alvis Crested Eagle ; Alvis 3.5 Litre ; Invicta 4.5 Litre ; Lagonda 3 Litre ; Lagonda 4.5 Litre ; Talbot 105 ; Talbot 110 ; Armstrong Siddeley 17 ; Armstrong Siddeley 20 ; Austin 16 ; Austin 18 ; Daimler 20 hp ; Hillman 14 ; Hillman 16 ; Hillman 20 ; Hillman Wizard | WAYMASTER | Thirty | 5,25/5,50/6,00-19 | ete | REP
BMW 328 ; Fiat 509 ; Salmson | WAYMASTER | Thirty | 4,50-19 | ete | REP
Alvis TA14 ; Riley RMA ; Riley RMB ; Riley RMC ; Riley RMD ; Riley RME ; Riley RMF ; Citroën Light 12 et Big 12 (Traction britannique) ; Hudson Six ; Singer 16 ; Triumph Gloria Six ; Rover P3 ; Standard Vanguard I et II | AVON | Tourist | 6,00-16 | ete | REP
Austin A70 Hampshire / Hereford ; Austin A90 Atlantic ; Jowett Jupiter ; Singer SM1500 ; Standard Vanguard III ; Sunbeam 90 ; Sunbeam Mk III ; Sunbeam Alpine (1953) ; Sunbeam Rapier I à IIIA | AVON | Tourist | 5,50-16 | ete | REP
Frazer Nash 34 ; Frazer Nash 40 ; Frazer Nash 45 ; Frazer Nash 55 ; Singer SM Roadster | AVON | Tourist | 5,00/5,25-16 | ete | REP
Rolls-Royce 25/30 (dernières) ; Rolls-Royce Silver Wraith (années 1940) ; Daimler Light Straight Eight ; Darracq M67 ; Darracq M75 ; Darracq M78 ; Darracq H78 ; Delage D6 ; Delage D8 ; Hotchkiss 620 ; Mercedes-Benz 290 ; Mercedes-Benz 380 | ENSIGN | F4 | 6,00/6,50-17 | ete | REP

Austin A40 Devon ; Austin A40 Dorset ; Austin A40 Somerset ; Jowett Javelin ; Singer SM Roadster ; Frazer Nash 34 ; Frazer Nash 40 ; Frazer Nash 45 ; Frazer Nash 55 ; Hillman Minx | WAYMASTER | Premium | 5,00/5,25-16 | ete | REP
Morris Minor berline et Traveller ; Riley 1.5 ; Wolseley 1500 ; Fiat 1100 | WAYMASTER | Premium | 5,00/5,20-14 | ete | REP
Riley RMA ; Riley RMB ; Riley RMC ; Riley RMD ; Riley RME ; Riley RMF ; Rover P3 ; Standard Vanguard ; Citroën Traction Avant (modèles britanniques) ; Singer 16 ; Alvis TA14 | WAYMASTER | Premium | 5,75/6,00-16 | ete | REP
Triumph Roadster ; Austin A70 Hampshire ; Austin A70 Hereford ; Austin A90 Atlantic ; Jowett Jupiter ; Singer SM1500 ; Singer Hunter ; Standard Vanguard III ; Sunbeam 90 ; Sunbeam Mk III ; Sunbeam Rapier I à IIIA | WAYMASTER | Premium | 5,50-16 | ete | REP
Rover P4 ; Volvo Amazon break ; Standard Vanguard III ; Armstrong Siddeley Sapphire 234 ; Armstrong Siddeley Sapphire 236 ; Austin A90 Westminster ; Austin A95 Westminster ; Austin A105 Westminster ; Daimler Conquest Roadster ; Renault Frégate ; Wolseley 6/90 | WAYMASTER | Premium | 6,40-15 | ete | REP
Bentley 6½ Litre ; Bentley 8 Litre ; Rolls-Royce Phantom I ; Rolls-Royce Silver Ghost (dernières) | ENSIGN | F4 | 7,00-21 | ete | REP
Hispano-Suiza H6 ; Hispano-Suiza 37.2 ; Delahaye 112 ; Darracq DUS ; Darracq TL ; Daimler 20/70 ; Daimler 25/85 ; Daimler Double-Six 30 ; Hudson Super Six ; Hupmobile E ; Sunbeam Straight Eight ; Sunbeam 20/60 ; Sunbeam 25 ; Sunbeam 30 | ENSIGN | F4 | 6,00-21 | ete | REP
De Dion-Bouton LA ; Delahaye 92 ; Delahaye 108 Sports ; Lancia Lambda ; Lancia Dilambda ; Panhard et Levassor 11/15 ; Panhard et Levassor 14/20 ; Panhard et Levassor 16/45 ; Panhard et Levassor 18/50 ; Panhard et Levassor 20/60 ; Renault Light 6 ; Renault 14/45 ; Renault Viva 6 ; Renault Vivastella | ENSIGN | F4 | 14/15/16-50 | ete | REP
Bugatti Type 57 ; Alfa Romeo 6C 1750 Turismo ; Bentley 3½ Litre ; Bentley 4¼ Litre ; Darracq H78 ; Chrysler Six ; Talbot-Lago Baby ; Lancia Astura ; Horch 820 ; Rover 2 Litre ; Rover Meteor ; Riley Big Four | MICHELIN | DR | 5,50-18 | ete | REP
Delahaye 126 ; Hispano-Suiza K6 | MICHELIN | DR | 15/16-45 | ete | REP
Citroën C6 ; Delage D6-11 ; Delahaye 102 ; Delahaye 107 ; Delahaye 110 ; Delahaye 123 ; Renault Vivastella | MICHELIN | DR | 14-45 | ete | REP
Bentley 4½ Litre ; Delahaye 112 ; Delage DM | MICHELIN | DR | 5,50/6,00-21 | ete | REP
Peugeot 201 ; Renault Monaquatre ; Renault Monasix ; Renault Primaquatre | MICHELIN | DR | 12-45 | ete | REP
Amilcar N ; Bugatti Type 57S ; Citroën C4 ; Citroën C6 ; Delage D6-11 ; Delahaye 107 ; Delahaye 122 ; Horch 803 ; Itala 65 Sports ; Lancia Astura ; Lancia Artena ; Peugeot 177 ; Peugeot 183 ; Renault 14/45 ; Renault Viva 6 | AVON | Supreme | 13/14-45 | ete | REP

Alfa Romeo 6C 1750 (17/75, 17/85, 17/95) ; Aston Martin Le Mans ; Aston Martin Ulster ; Aston Martin Third Series ; Bugatti Type 49 ; Bugatti Type 57 ; Singer Le Mans ; Standard 16 ; Standard 20 | EXCELSIOR | Excelsior | 5,25/5,50-18 | ete | REP
Lagonda 4.5 Litre ; Austin 20 (monte 6.00-18) ; Alfa Romeo 8C 2300 ; Delage D8-15 ; Talbot 75 ; Talbot 95 ; Talbot 105 ; Hotchkiss 620 | EXCELSIOR | Excelsior | 6,00/6,50-18 | ete | REP
Delage D4 ; Standard 12 | EXCELSIOR | Excelsior | 4,75/5,00-17 | ete | REP
Austin 10 ; Fiat 524 ; Hillman Minx (années 1930) ; Rover 10 ; Singer 9 ; Standard 10 ; Wolseley 9 | EXCELSIOR | Excelsior | 4,50-18 | ete | REP
Austin 20 ; Armstrong Siddeley 20 ; Sunbeam 3 Litre ; Sunbeam Super Sports ; Sunbeam 20/60 | EXCELSIOR | Excelsior | 5,00/5,25-21 | ete | REP
Alvis TA14 ; Riley RMA ; Riley RMB ; Riley RMC ; Riley RMD ; Riley RME ; Riley RMF | EXCELSIOR | Excelsior | 6,00-16 | ete | REP
Standard 16 ; Triumph 10 ; Wolseley Hornet | EXCELSIOR | Excelsior | 4,75/5,00-18 | ete | REP
Hupmobile (années 1930) | EXCELSIOR | Excelsior | 5,25/5,50-19 | ete | REP
Alvis TA14 ; Riley RMA ; Riley RMB ; Riley RMC ; Riley RMD ; Riley RME ; Riley RMF ; Citroën Light 12 et Big 12 (Traction britannique) ; Hudson Six ; Singer 16 ; Triumph Gloria Six ; Rover P3 ; Standard Vanguard I et II | FIRESTONE | Deluxe Champion | 6,00-16 | ete | REP
Austin A70 Hampshire / Hereford ; Austin A90 Atlantic ; Jowett Jupiter ; Singer SM1500 ; Standard Vanguard III ; Sunbeam 90 ; Sunbeam Mk III ; Sunbeam Alpine (1953) ; Sunbeam Rapier I à IIIA | FIRESTONE | Deluxe Champion | 5,50-16 | ete | REP
Porsche 356 pré-A ; Austin A40 Devon / Dorset / Somerset ; Jowett Javelin ; Singer SM Roadster ; Hillman Minx | FIRESTONE | Deluxe Champion | 5,00/5,25-16 | ete | REP
Armstrong Siddeley Thirty ; Mercedes-Benz SS ; Mercedes-Benz 350 ; Mercedes-Benz 460 ; Mercedes-Benz 500 | FIRESTONE | Deluxe Champion | 6,50-20 | ete | REP
Daimler Regina ; Daimler DK400 ; Rolls-Royce Silver Wraith | FIRESTONE | Deluxe Champion | 7,50-16 | ete | REP
Daimler Majestic ; Riley Pathfinder ; AC Ace (option occasionnelle) ; AC Aceca (option occasionnelle) | FIRESTONE | Deluxe Champion | 6,70-16 | ete | REP
Alfa Romeo 8C 2300 ; Delage D8-15 N ; Talbot 105 ; Talbot 3.5 Litre ; Sunbeam 25 ; Delahaye 175 | MICHELIN | DR | 6,00/6,50-18 | ete | REP
Riley 12 ; Riley MPH ; Riley Alpine Six ; Rover 12 ; Standard 12 ; Wolseley Hornet (années 1930) ; Aston Martin Le Mans ; Bugatti Type 49 ; Mercedes-Benz 170 V (W136) ; Talbot-Lago Baby ; Fiat 514 ; Delaunay-Belleville | MICHELIN | DR | 4,75/5,25-18 | ete | REP
Amilcar N ; Citroën B14 ; Renault Primastella | MICHELIN | DR | 13-45 | ete | REP
Alvis Speed 20 ; Alfa Romeo 6C 1750 GT (17/90) ; Delage D5 | MICHELIN | DR | 5,25/6,00-19 | ete | REP
Rolls-Royce Silver Wraith ; Delage D6 ; Voisin C30 | MICHELIN | DR | 6,50/7,00-17 | ete | REP
Mercedes-Benz 500 ; Mercedes-Benz SS ; Daimler Double Six (années 1930) ; Isotta Fraschini 8B | MICHELIN | DR | 6,50/7,00-20 | ete | REP
MG Magnette K1 ; Singer 12 ; AC Ace (années 1930) ; Bugatti Type 54 ; Lea-Francis 2 Litre | MICHELIN | DR | 4,75/5,00-19 | ete | REP
Citroën 8CV ; Peugeot 201 ; Renault Celtaquatre | MICHELIN | SCSS | 130/140-40 | ete | REP
Citroën 10CV ; Citroën 11 UA ; Citroën Traction 7 ; Citroën Traction 11 ; Citroën Traction 15 ; Peugeot 301 ; Peugeot 401 ; Peugeot 402 ; Delahaye 138 ; Renault Nervasport | MICHELIN | SCSS | 150/160-40 | ete | REP
Alfa Romeo 1900 ; Alfa Romeo 2000 ; Alfa Romeo 2600 ; Ferrari 250 ; Ferrari 340 ; Maserati 300S ; Maserati A6 ; Maserati 3500 GT ; Maserati Mistral ; Jaguar XK120 ; Jaguar XK140 ; Jaguar XK150 ; Aston Martin DB2 ; Aston Martin DB2/4 ; Aston Martin DB Mk III ; Aston Martin DB4 | PIRELLI | Stella Bianca | 6,00-16 | ete | REP
Frazer Nash-BMW ; BMW 501 ; Sunbeam Alpine (1953) | PIRELLI | Stella Bianca | 5,50-16 | ete | REP

Rolls-Royce Phantom II ; Armstrong Siddeley Special ; Hupmobile (début des années 1930) | FIRESTONE | Deluxe Champion | 7,00-19 | ete | REP
Austin A40 Devon / Dorset / Somerset ; Jowett Javelin ; Singer SM Roadster ; Frazer Nash-BMW 34, 40, 45, 55 ; Hillman Minx ; Renault Monaquatre (1935-1936) | EXCELSIOR | Excelsior | 5,00/5,25-16 | ete | REP
Armstrong Siddeley Sapphire 346 ; AC 2 Litre (1950-1958) | EXCELSIOR | Excelsior | 6,50-16 | ete | REP
Armstrong Siddeley Sapphire 346 ; AC 2 Litre (1950-1958) | FIRESTONE | Deluxe Champion | 6,50-16 | ete | REP
Armstrong Siddeley Sapphire 346 ; AC 2 Litre (1950-1958) | BFGOODRICH | BFGoodrich | 6,50-16 | ete | REP
AC 2 Litre (1947-1949) ; Alvis 12/70 | EXCELSIOR | Excelsior | 5,25/5,50-17 | ete | REP
MG série T | WAYMASTER | Thirty | 4,50-19 | ete | REP
Delage D1-12 | AVON | Supreme | 5,25/5,50-17 | ete | REP

Alvis Crested Eagle (1933-1940) ; Alvis Speed 20 SB / SC / SD ; Austin Heavy Twelve (1933-1939, monte 5.25-19) | WAYMASTER | Thirty | 5,25/5,50/6,00-19 | ete | REP
Alvis Crested Eagle (1933-1940) | FIRESTONE | Firestone | 6,00-19 | ete | REP
Alvis Speed 20 SB / SC / SD ; Alvis 3.5 Litre ; Alvis Speed 25 ; Alvis 4.3 Litre ; Austin Heavy Twelve (1933-1939, monte 5.25-19) | EXCELSIOR | Excelsior | 5,25/5,50-19 | ete | REP
Alvis Speed 20 SD ; Alvis 3.5 Litre ; Alvis Speed 25 ; Alvis 4.3 Litre | BFGOODRICH | BFGoodrich | 5,50-19 | ete | REP
Alvis Speed 20 SB / SC ; Austin Heavy Twelve (1933-1939, monte 5.25-19) | MICHELIN | DR | 5,25/6,00-19 | ete | REP
Alvis Speed 20 SA ; Alvis Silver Eagle (1930-1934) | ENSIGN | F4 | 5,25/5,50/6,00-20 | ete | REP
Alvis 12/70 | WAYMASTER | Thirty | 5,25/5,50-17 | ete | REP
Alvis 12/70 | AVON | Supreme | 5,25/5,50-17 | ete | REP
Alvis 12/70 | FIRESTONE | Firestone | 5,25/5,50-17 | ete | REP
Alvis Firefly ; Alvis Firefly 12 ; Alvis Firebird ; Alvis FWD 12/75 ; Austin Heavy Twelve (1929-1932) | EXCELSIOR | Excelsior | 4,75/5,00-20 | ete | REP
Alvis Firefly ; Alvis Firefly 12 ; Alvis Firebird ; Alvis FWD 12/75 ; Alvis 12/60 | FIRESTONE | Firestone | 4,75/5,00-20 | ete | REP
Alvis 12/50 TF ; Alvis 12/50 TH (1927) | FIRESTONE | Firestone | 4,40/4,50-21 | ete | REP
Alvis 12/50 ; Alvis 12/60 ; Austin Heavy Twelve (1929-1932) | ENSIGN | B5 | 4,50/4,75/5,00-20 | ete | REP
SS Jaguar 100 | EXCELSIOR | Excelsior | 5,25/5,50-18 | ete | REP
SS Jaguar 100 | BFGOODRICH | BFGoodrich | 5,50-18 | ete | REP
SS Jaguar 100 | FIRESTONE | Firestone | 5,50-18 | ete | REP
MG SA | WAYMASTER | Thirty | 5,25/5,50-18 | ete | REP
MG SA | MICHELIN | DR | 5,50-18 | ete | REP
Austin 12/4 ; Austin 12/6 ; Austin Heavy Twelve (1933-1939, monte 4.75-19) | EXCELSIOR | Excelsior | 4,75/5,00-19 | ete | REP
Austin 12/4 ; Austin 12/6 ; Austin Heavy Twelve (1933-1939, monte 4.75-19) | WAYMASTER | Thirty | 4,75/5,00-19 | ete | REP
Austin 12/6 ; Austin Heavy Twelve (1933-1939, monte 4.75-19) | FIRESTONE | Firestone | 4,75/5,00-19 | ete | REP
Austin 12/6 | MICHELIN | DR | 4,75/5,00-19 | ete | REP
Austin Ten (1932-1933) | EXCELSIOR | Excelsior | 3,50/4,00-19 | ete | REP
Lagonda V12 | MICHELIN | DR | 6,00/6,50-18 | ete | REP
Riley Pathfinder (1953-1955) ; Riley 2.6 | FIRESTONE | Deluxe Champion | 6,50-16 | ete | REP

Bentley 3.5 Litre ; Bentley 4.25 Litre | WAYMASTER | Thirty | 5,25/5,50-18 | ete | REP
Bentley 3.5 Litre ; Bentley 4.25 Litre | EXCELSIOR | Excelsior | 5,25/5,50-18 | ete | REP
Bentley 3.5 Litre ; Bentley 4.25 Litre | FIRESTONE | Firestone | 5,50-18 | ete | REP
Bentley 4.5 Litre | WAYMASTER | Thirty | 5,00/5,25-21 | ete | REP
Lagonda M45 ; Lagonda M45R Rapide ; Lagonda LG45 ; Lagonda LG45R Rapide | EXCELSIOR | Excelsior | 6,00/6,50-18 | ete | REP
Lagonda M45 ; Lagonda M45R Rapide ; Lagonda LG45 ; Lagonda LG45R Rapide | ENSIGN | B5 | 6,00/6,50-18 | ete | REP
Lagonda M45 ; Lagonda M45R Rapide | MICHELIN | DR | 6,00/6,50-18 | ete | REP
Lagonda M45 ; Lagonda M45R Rapide | WAYMASTER | Thirty | 5,25/5,50/6,00-19 | ete | REP
Lagonda M45 ; Lagonda M45R Rapide | FIRESTONE | Firestone | 6,00-19 | ete | REP
Rolls-Royce 25/30 | ENSIGN | B5 | 6,50/7,00-19 | ete | REP
Rolls-Royce Phantom III | FIRESTONE | Firestone | 7,00-18 | ete | REP
Morris Six (1948-1954) | WAYMASTER | Premium | 6,40-15 | ete | REP
Morris Six (1948-1954) | AVON | Super Safety | 6,40-15 | ete | REP
Morris 8 fourgonnette (1930-1933) | LONGSTONE | Longstone | 4,00/4,50-19 | ete | REP
Morris 8 fourgonnette (1934-1939) | LONGSTONE | Longstone | 4,00/4,50-18 | ete | REP
Morris 8 fourgonnette (1945-1946) | LONGSTONE | Longstone | 4,00/4,25-17 | ete | REP

MG TA | ENSIGN | B5 | 4,50-19 | ete | REP
Wolseley 6/80 | EXCELSIOR | Excelsior | 6,40-15 | ete | REP
Wolseley 6/80 | FIRESTONE | Firestone | 6,40-15 | ete | REP
Wolseley 6/80 | WAYMASTER | Premium | 6,40-15 | ete | REP
Wolseley 6/80 | AVON | Super Safety | 6,40-15 | ete | REP
Aston Martin First Series (1928-1932) | FIRESTONE | Firestone | 4,40/4,50-21 | ete | REP
Aston Martin First Series (1928-1932) | LUCAS | Lucas | 4,40/4,50-21 | ete | REP
Aston Martin First Series (1927) | EXCELSIOR | Beaded Edge | 710 x 90 | ete | REP
Aston Martin Standard Sports (1921-1925) | DUNLOP | Chevron | 710 x 90 | ete | REP
Ford Pilot (1947-1951) ; Aston Martin DB2 | AVON | Turbospeed | 6,00-16 | ete | REP
Ford Pilot (1947-1951) | FIRESTONE | Deluxe Champion | 6,00-16 | ete | REP
Ford Pilot (1947-1951) | PIRELLI | Stella Bianca | 6,00-16 | ete | REP
Vauxhall Velox E | AVON | Turbospeed | 5,90-15 | ete | REP
Vauxhall 25 GY ; Vauxhall 25 GL | AVON | Turbospeed | 6,70-16 | ete | REP
Vauxhall Cadet (1930-1933) | MICHELIN | DR | 4,75/5,00-19 | ete | REP

Austin A70 Hampshire | EXCELSIOR | Excelsior | 5,50-16 | ete | REP
Austin A125 Sheerline ; Austin A135 Princess ; Bentley R Type | AVON | Turbospeed | 6,70-16 | ete | REP
Bentley R Type | BFGOODRICH | BFGoodrich | 6,50-16 | ete | REP
Bentley R Type | DUNLOP | RS5 | 6,70-16 | ete | ORI
Sunbeam-Talbot 90 | FIRESTONE | Deluxe Champion | 5,50-16 | ete | REP
Sunbeam-Talbot 90 | WAYMASTER | Premium | 5,50-16 | ete | REP
Morris Oxford MO ; Morris Oxford Series II ; Morris Oxford Series III | AVON | Turbospeed | 5,90-15 | ete | REP
Morris Oxford Series III / IV (1957-1959) | FIRESTONE | Firestone | 5,60-15 | ete | REP
Morris Oxford MO à Series IV (remplacement radial) | VREDESTEIN | Sprint Classic | 155 R 15 82 S | ete | REP
Morris Oxford MO à Series IV (remplacement radial) | VREDESTEIN | Sprint Classic | 165 R 15 86 H | ete | REP
Renault 4CV (roues métriques) ; Citroën 2CV (premiers modèles) | MICHELIN | X | 135 R 400 73 S | ete | REP

MGA ; Morgan Plus 4 ; Morgan 4/4 ; Porsche 356 A ; Porsche 356 B ; Volkswagen Coccinelle ; Volkswagen Karmann Ghia ; Austin A40 Cambridge ; Austin A55 Cambridge ; Lancia Appia ; Saab 95 ; Singer Gazelle ; Vauxhall Wyvern ; Wolseley 15/50 ; Morris Oxford Series III / IV (1957-1959) | CAMAC | BC110 | 5,60-15 | ete | REP
Jaguar XK120 ; Jaguar XK140 ; Jaguar XK150 ; Aston Martin DB2/4 ; Aston Martin DB4 ; Bristol 401 ; Bristol 403 ; Bristol 405 ; Bristol 406 ; Bristol 407 ; Bristol 408 ; Bristol 409 ; BMW 507 ; Ferrari 275 ; Ferrari 375 ; Maserati 300S ; Maserati Mistral ; Maserati Sebring ; Standard Vanguard I et II | AVON | Turbospeed | 6,00-16 | ete | REP
Standard Vanguard I et II ; Triumph Renown | PIRELLI | Stella Bianca | 6,00-16 | ete | REP
Jaguar XK120 ; Jaguar XK140 ; Jaguar XK150 (remplacement radial) ; Standard Vanguard I et II (remplacement radial) ; Ford Pilot (remplacement radial) ; Aston Martin DB2 (remplacement radial) ; Maserati 3500 GT (remplacement radial) | MICHELIN | Pilote X | 6,00 R 16 88 W | ete | REP
Jaguar XK120 (remplacement radial) | MICHELIN | X | 185 R 16 92 S | ete | REP
Hillman Minx Phase III à VII (1948-1953, roues de 16 pouces) | EXCELSIOR | Excelsior | 5,00/5,25-16 | ete | REP
Land Rover Series I 86 | AVON | Traction Mileage | 6,00-16 | ete | REP
Land Rover Series I 86 | FIRESTONE | NDT Military | 6,00-16 | ete | REP
Land Rover Series I 109 (1957-1958) | FIRESTONE | NDT Military | 7,50-16 | ete | REP
Fiat 500 Topolino A / B / C | EXCELSIOR | Excelsior | 4,00/4,25-15 | ete | REP
Fiat 500 Topolino A / B / C | WAYMASTER | BL100 | 4,00/4,25/4,40-15 | ete | REP

Austin A55 Cambridge ; Simca 1300 ; Simca 1500 ; Simca 1301 ; Simca 1501 ; Sunbeam Alpine | CAMAC | BC110 | 5,90-13 | ete | REP
Austin A30 ; Austin A35 ; Austin A40 Farina ; Austin-Healey Sprite ; Ford Anglia 100E ; Ford Anglia 105E ; Ford Anglia 123E ; Ford Prefect 100E ; Ford Prefect 107E ; Ford Cortina Mk1 ; Ford Cortina Mk2 ; MG Midget ; Triumph Herald ; Triumph Spitfire ; Standard 8 | CAMAC | BC110 | 5,20-13 | ete | REP
Austin A30 Countryman ; Austin A35 Countryman ; Ford Anglia break ; Ford Cortina Mk1 Super ; Ford Cortina Mk1 GT ; Ford Cortina Mk2 1600 ; Sunbeam Alpine Mk1 ; Triumph Vitesse ; Singer Gazelle ; Singer Vogue ; Standard 10 ; Standard Pennant | CAMAC | BC110 | 5,60-13 | ete | REP
Simca Vedette ; Vauxhall Velox ; Mercedes-Benz 190 | CAMAC | BC110 | 6,40-13 | ete | REP
Aston Martin DB5 ; Aston Martin DB6 ; Jensen Interceptor Mk1 ; Jensen FF Mk1 ; Jensen C-V8 ; Rover P5B ; Bristol 410 ; Bristol 411 ; Riley 2.6 ; Simca Vedette | AVON | Turbospeed | 6,70-15 | ete | REP
Rolls-Royce Silver Dawn ; Armstrong Siddeley Sapphire 346 ; Armstrong Siddeley Star Sapphire ; AC 2 Litre ; Austin A110 ; Austin A120 ; Bentley Mark VI ; Jaguar Mark VIIM ; Maserati 3500 GT ; Daimler Regency ; Daimler One-O-Four ; Daimler Majestic ; Riley Pathfinder ; AC Ace (option occasionnelle) ; AC Aceca (option occasionnelle) | AVON | Turbospeed | 6,70-16 | ete | REP
Austin-Healey 100 ; Austin-Healey 100/6 ; Daimler SP250 ; MGA ; MG TF ; MG Magnette ZA ; MG Magnette ZB ; Porsche 356 ; Triumph TR2 ; Triumph TR3 ; Triumph TR3A ; Triumph TR4 ; Volvo Amazon ; Morgan Plus 4 Plus ; Standard Vanguard III ; Standard Sportsman ; Standard Vanguard Luxury Six ; Simca Aronde ; Wolseley 4/44 | AVON | Turbospeed | 5,90-15 | ete | REP
Alfa Romeo 1900 ; Alfa Romeo 2000 ; Citroën Traction Avant (à partir de 1946) ; Citroën DS (jusqu'en 1965) ; Citroën ID (jusqu'en 1965) ; Lancia Flaminia | MICHELIN | X | 165 R 400 87 S | ete | REP
Alfa Romeo Giulia (jusqu'en 1966) ; Volkswagen Coccinelle ; Singer Gazelle | MICHELIN | X | 155 R 15 82 T | ete | REP
Renault Juvaquatre | MICHELIN | X | 155 R 400 83 S | ete | REP
Citroën Traction 15 Six | MICHELIN | X | 185 R 400 91 S | ete | REP
Jaguar XK140 ; Jaguar XK150 ; Aston Martin DB2/4 ; Aston Martin DB4 ; Bristol 405 ; Bristol 406 ; Bristol 407 ; Bristol 409 ; Maserati 3500 GT | MICHELIN | X | 185 R 16 92 S | ete | REP
AC Ace (remplacement radial) ; Sunbeam Alpine (1953, remplacement radial) ; Triumph Roadster (remplacement radial) | MICHELIN | X | 5,50 R 16 84 H | ete | REP
Vauxhall Wyvern (1949-1951) | AVON | Tourist | 5,00/5,25-16 | ete | REP
Vauxhall Wyvern (1950-1957) | FIRESTONE | Firestone | 5,60-15 | ete | REP

Rosengart LR | MICHELIN | X | 145 R 400 79 S | ete | REP
Peugeot 203 (jusqu'en 1954) | MICHELIN | X | 155 R 400 83 S | ete | REP
Peugeot 203 (à partir de 1955) | MICHELIN | X | 155 R 15 82 T | ete | REP
Simca Aronde | MICHELIN | X | 155 R 14 80 T | ete | REP
Morris Minor Traveller | WAYMASTER | Premium | 5,00/5,20-14 | ete | REP
Rolls-Royce Phantom (roues de 15 pouces) | AVON | Turbospeed | 8,90-15 | ete | REP
Bentley S2 ; Bentley S3 ; Bentley Continental S | AVON | Turbospeed | 8,20-15 | ete | ORI
Mini ; Riley Elf ; Wolseley Hornet (1961-1969) ; BMW Isetta 600 | CAMAC | BC110 | 5,20-10 | ete | REP
Ford Escort Mk1 (tout premiers modèles) ; Hillman Imp ; Singer Chamois ; Austin 1100 ; Austin 1300 ; Vauxhall Viva HA | CAMAC | BC110 | 5,50-12 | ete | REP

Porsche 356 ; Porsche 901 ; Porsche 912 ; Porsche 914 ; Porsche 914/6 | MICHELIN | XAS | 165 R 15 86 V | ete | REP
Lotus Elite ; Porsche 356 ; Volvo P1800 (premiers modèles) ; Alfa Romeo Giulia ; Alfa Romeo Giulietta ; Porsche 914 ; Citroën DS 19 (arrière) ; Citroën ID 19 (arrière) ; MGA ; Peugeot 403 ; Peugeot 404 | MICHELIN | XAS FF | 155 R 15 82 H | ete | REP
NSU Ro 80 ; Volvo 244 ; Peugeot 504 coupé ; Peugeot 504 cabriolet ; Peugeot 505 ; Citroën CX ; Triumph Stag ; BMW 2000 ; BMW 2500 ; BMW 3.0 CS ; Fiat 1400 ; Fiat 1900 ; Fiat 2300 ; Mercedes-Benz 230 ; Mercedes-Benz 240 ; Mercedes-Benz 250 ; Mercedes-Benz 300 D ; Datsun 240Z ; Datsun 260Z | MICHELIN | XAS | 175 R 14 88 H | ete | REP
BMW 1800 ; BMW 2000 ; Lancia Fulvia | MICHELIN | XAS | 165 R 14 84 H | ete | REP
Panhard 24 ; Panhard PL 17 ; Panhard Dyna ; Renault 8 ; Renault 10 ; Renault Ondine ; Renault Dauphine ; Alpine A110 | MICHELIN | XZX | 145 R 15 78 S | ete | REP
Porsche 356 ; Porsche 912 ; Alfa Romeo Giulietta ; Daimler SP250 ; Lancia Flavia ; MGC ; Morgan 4/4 ; Morgan Plus 4 ; Reliant Sabre Six ; Reliant Scimitar GT ; Triumph TR4A ; Triumph TR5 ; Triumph TR6 ; TVR Vixen ; TVR Grantura ; Volvo Amazon ; Volvo P1800 ; Austin-Healey 100 (remplacement radial) ; Austin-Healey 100/6 (remplacement radial) ; Austin-Healey 3000 (remplacement radial) ; MGA (remplacement radial) ; MG TD (remplacement radial) ; MG TF (remplacement radial) ; Triumph TR2 (remplacement radial) ; Triumph TR3 (remplacement radial) ; Triumph TR4 (remplacement radial) ; Renault Frégate (remplacement radial) ; Peugeot 403 (remplacement radial) ; Peugeot 404 (remplacement radial) | MICHELIN | XZX | 165 R 15 86 S | ete | REP
Porsche 911 (premiers modèles) | PIRELLI | Cinturato CA67 | 165 R 15 86 H | ete | REP
Porsche 356 ; Volkswagen Karmann Ghia ; Peugeot 203 ; Saab 96 ; Volkswagen Coccinelle ; Volvo P1800 (premiers modèles) | PIRELLI | Cinturato CA67 | 155 R 15 82 H | ete | REP
Lancia Fulvia ; MGB ; BMW 1500 ; BMW 1600 ; BMW 1800 ; BMW 2000 | PIRELLI | Cinturato CA67 | 165 R 14 84 H | ete | REP
Jaguar Type E Série 1 ; Jaguar Type E Série 2 | DUNLOP | SP Sport Aquajet | 185 R 15 91 V | ete | ORI
Jaguar Mk1 ; Jaguar Mk2 ; AC Cobra 289 ; Bristol 410 ; Bristol 411 ; Rover P4 ; Morgan Plus 8 ; TVR Tuscan ; Aston Martin DB5 ; Aston Martin DB6 ; Citroën DS 21 ; Citroën DS 23 ; BMW 2600 ; BMW 3200 ; Ferrari 250 GT | DUNLOP | SP Sport Aquajet | 185 R 15 91 V | ete | REP
AC Cobra 289 ; Jaguar Type E Série 1 ; Jaguar Type E Série 1.5 ; Jaguar Type E Série 2 ; Morgan Plus 8 ; Bristol 410 ; Bristol 411 ; TVR Tuscan (1967-1971) ; Alvis TE21 ; Alvis TF21 ; Jaguar Mk2 ; Jensen C-V8 ; Jensen Interceptor Mk1 ; Rover P5B | AVON | Turbosteel | 185 R 15 93 V | ete | REP
Jaguar XK120 (remplacement radial) ; Jaguar XK140 (remplacement radial) ; Jaguar XK150 (remplacement radial) ; Bristol 401 (remplacement radial) ; Bristol 403 (remplacement radial) ; Bristol 405 (remplacement radial) ; Bristol 406 (remplacement radial) ; Bristol 407 (remplacement radial) ; Bristol 408 (remplacement radial) ; Aston Martin DB2 (remplacement radial) ; Aston Martin DB2/4 (remplacement radial) ; Aston Martin DB Mk III (remplacement radial) ; Aston Martin DB4 (remplacement radial) | AVON | Turbosteel | 185 R 16 93 V | ete | REP
Mercedes-Benz 450 SEL ; Lamborghini Countach (arrière) | MICHELIN | XWX | 215/70 R 14 92 W | ete | REP

Citroën DS (après 1965) ; Citroën ID (après 1965) | MICHELIN | XAS | 180 R 15 89 H | ete | REP
Mini 1275 ; Innocenti 90 ; Innocenti 650 ; Suzuki Alto | MICHELIN | XZX | 145/70 R 12 69 S | ete | REP
Aston Martin V8 ; Maserati Indy 4900 | MICHELIN | XWX | 225/70 R 15 92 W | ete | REP
Porsche 911 | MICHELIN | XWX | 185/70 R 15 89 V | ete | ORI
Jaguar XJ6 ; Jaguar XJ-S ; Jaguar Type E Série 3 V12 ; Maserati Merak (arrière) | MICHELIN | XWX | 205/70 R 15 90 W | ete | REP
BMW 2600 ; BMW 3200 ; Citroën DS ; Citroën ID | MICHELIN | XVS-P | 185 R 15 93 H | ete | REP
Ford Capri ; Ford Corsair ; Lotus Elan +2 ; Vauxhall Victor ; Vauxhall Ventora | MICHELIN | XAS FF | 165 R 13 82 H | ete | REP
Lotus Europa (avant) ; Volkswagen Golf GTI Mk1 ; Panther Lima | PIRELLI | Cinturato CN36 | 175/70 R 13 82 V | ete | REP
Porsche 911 | PIRELLI | Cinturato CN36 | 185/70 R 15 89 W | ete | REP
BMW série 02 ; BMW 2002 Turbo | PIRELLI | Cinturato CN36 | 185/70 R 13 86 V | ete | REP
Saab 99 ; Saab 900 | PIRELLI | Cinturato CN36 | 175/70 R 15 86 W | ete | REP
Jaguar XJ6 (1979-1987) ; Jaguar XJ12 (1972-1981) ; Jaguar XJ-S (1975-1981) ; Jensen Interceptor Mk3 ; Jensen SP ; Jensen FF Mk3 ; Maserati Mexico ; Maserati Merak ; Maserati Kyalami ; Triumph TR6 (taille en option) | PIRELLI | Cinturato CN12 | 205/70 R 15 90 W | ete | REP
AC Cobra 427 (1966-1967) ; AC 428 (1965-1973) ; Aston Martin DB6 Mk2 ; Aston Martin DBS ; Bentley T1 ; Bristol 412 ; Bristol 603 ; Daimler DS420 ; Ferrari 330 ; Ferrari 365 ; Ferrari 500 Superfast ; Lamborghini 350 GT ; Lamborghini 400 GT ; Lamborghini Espada | PIRELLI | Cinturato CN72 | 205 R 15 97 V | ete | REP

Alpine A310 (avant) ; Renault 5 Turbo (avant) ; Renault 5 Turbo 2 (avant) ; Alfa Romeo Alfasud Ti | MICHELIN | TRX | 190/55 R 340 81 V | ete | REP
BMW 525 ; BMW 528 ; BMW 535 ; BMW 635 CSi ; BMW 728 ; BMW 735i ; Ferrari 208 ; Ferrari 308 ; Ferrari Mondial 3.2 (avant) | MICHELIN | TRX-B | 220/55 R 390 93 W | ete | REP
BMW 518 ; BMW 520 ; BMW 525 ; BMW 528 ; BMW 728 ; Mercedes-Benz 200 ; Mercedes-Benz 220 ; Mercedes-Benz 240 ; Mercedes-Benz 300 | MICHELIN | TRX-B | 200/60 R 390 90 V | ete | REP
Ferrari Mondial 3.2 (arrière) ; Ferrari Mondial 8 ; Ferrari Mondial Cabriolet | MICHELIN | TRX-B | 240/55 R 390 89 W | ete | REP
Citroën CX ; Ford Granada ; Mercedes-Benz 200 ; Mercedes-Benz 220 ; Mercedes-Benz 240 ; Peugeot 504 coupé ; Renault 30 TX | MICHELIN | TRX-B | 190/65 R 390 89 H | ete | REP
Mini ; Mini Cooper ; Mini Cooper S ; Mini 1275 GT (jusqu'en 1973) ; Riley Elf ; Wolseley Hornet (1961-1969) | DUNLOP | SP Sport Aquajet | 165/70 R 10 72 S | ete | REP
Triumph TR7 ; Triumph TR8 ; Jensen-Healey ; Ford Cortina ; Lotus Eclat ; Mazda RX-7 ; BMW 1602 ; BMW 2002 ; Talbot Sunbeam Lotus ; Opel Manta B | DUNLOP | SP Sport Aquajet | 185/70 R 13 82 V | ete | REP
Lotus Elan Sprint | DUNLOP | SP Sport Aquajet | 155 R 13 78 H | ete | REP
Triumph TR7 ; Triumph TR8 ; Jensen-Healey ; Lotus Eclat ; Mazda RX-7 ; BMW 1602 ; BMW 2002 ; Opel Manta B | DUNLOP | Sport Classic | 185/70 R 13 86 V | ete | REP
Porsche 911 Turbo (930) (avant) | PIRELLI | Cinturato P7 | 205/50 R 15 86 Y | ete | REP
Porsche 911 Turbo (930) (arrière) ; Lamborghini Countach 5000 QV (avant) | PIRELLI | Cinturato P7 | 225/50 R 15 91 Y | ete | REP
Citroën SM ; Jaguar XJ6 ; Jaguar XJ12 ; Jaguar Type E ; Maserati Merak (arrière) | PIRELLI | P5 | 205/70 R 15 96 W | ete | REP

Porsche 924 ; Alfa Romeo Spider (option) ; Alfa Romeo GT Junior (option) ; Alfa Romeo Sprint (option) ; MGB (option) ; Rover P6 (option) ; Lancia Fulvia S2 (option) ; Lancia Fulvia S3 (option) ; Renault 16 (option) ; Audi 100 (option) | PIRELLI | Cinturato CN36 | 185/70 R 14 86 V | ete | REP
Ferrari 308 GT4 ; Ferrari 308 GTB ; Ferrari 308 GTS | PIRELLI | Cinturato CN36 | 205/70 R 14 89 W | ete | REP
Porsche 911 Carrera RS 2.7 (arrière) ; Porsche 911 Carrera 3.2 (arrière) ; Porsche 924 (option) ; Porsche 944 (option) | PIRELLI | Cinturato CN36 | 215/60 R 15 94 W | ete | REP
Lamborghini Miura ; Jaguar XJ12 ; Jaguar XJ-S | PIRELLI | Cinturato CN12 | 215/70 R 15 98 W | ete | REP
Lamborghini Miura SV (arrière) ; Aston Martin V8 Vantage | PIRELLI | Cinturato CN12 | 255/60 R 15 102 W | ete | ORI
De Tomaso Pantera (arrière) | PIRELLI | Cinturato CN12 | 255/60 R 15 102 W | ete | REP
Lamborghini Countach LP500 S (arrière) ; Lamborghini Countach 5000 QV (arrière) ; Lancia Stratos Groupe 4 (arrière) ; De Tomaso Pantera GT5 (arrière) ; De Tomaso Pantera GT5-S (arrière) | PIRELLI | Cinturato P7 | 345/35 R 15 95 Y | ete | REP
Maserati Karif (arrière) ; TVR 390 ; TVR 400 ; TVR 420 ; De Tomaso Pantera GTS (avant) | PIRELLI | Cinturato P7 | 225/50 R 15 91 Y | ete | REP
De Tomaso Pantera GT5 (avant) | PIRELLI | Cinturato P7 | 285/40 R 15 92 Y | ete | ORI
Porsche 911 Turbo (1986, avant) ; Porsche 924 S (option) ; Porsche 944 (avant) ; Ferrari 328 (avant) | PIRELLI | Cinturato P7 | 205/55 R 16 91 Y | ete | REP
Porsche 911 Turbo (930) (arrière) ; Porsche 911 Carrera 2 (arrière) ; Porsche 911 Carrera 4 (arrière) ; Porsche 968 (arrière) ; Porsche 944 (arrière) ; Porsche 928 (avant) ; Ferrari 328 (arrière) | PIRELLI | Cinturato P7 | 225/50 R 16 92 Y | ete | REP
Porsche 911 Turbo (1986, arrière) ; Porsche 928 (arrière) | PIRELLI | Cinturato P7 | 245/45 R 16 94 Y | ete | REP
Lamborghini Miura ; Lamborghini Jarama ; Maserati Bora ; Maserati Ghibli ; Jaguar XJ12 ; Jaguar XJ-S V12 | PIRELLI | P5 | 215/70 R 15 98 W | ete | REP
Jaguar XJ40 (roues de 15 pouces) | PIRELLI | P5 | 225/65 R 15 99 W | ete | ORI
BMW 730 ; BMW 733i ; Mercedes-Benz 280 ; Mercedes-Benz 300 ; Mercedes-Benz 350 ; Mercedes-Benz 450 ; Ferrari Dino 206 ; Ferrari Dino 246 ; Ferrari 308 ; Lamborghini Countach (avant) | MICHELIN | XWX | 205/70 R 14 89 W | ete | REP
Ferrari 275 GTB/4 ; Ferrari 330 GTC ; Ferrari 330 GTS ; Maserati Indy 4200 ; Maserati Indy 4700 ; Jaguar Mk X | MICHELIN | XWX | 205 R 14 89 W | ete | REP
Ferrari 400i ; Ferrari 512 BB ; Ferrari 412 | MICHELIN | TRX-B | 240/55 R 415 94 W | ete | REP

Bristol 401 ; Bristol 403 ; Bristol 405 ; Bristol 406 ; Bristol 407 ; Bristol 408 ; Bristol 409 ; Ferrari 250 ; Maserati Mistral ; Maserati 5000 GT ; Jaguar XK120 ; Jaguar XK140 ; Jaguar XK150 ; Jaguar Mark IX | PIRELLI | Cinturato CA67 | 185 R 16 93 V | ete | REP
Lotus Elan ; Lotus Seven ; MG Midget ; Triumph Spitfire | PIRELLI | Cinturato CA67 | 145 R 13 74 H | ete | REP
Lancia Fulvia ; Riley 1.5 ; Morris Minor | PIRELLI | Cinturato CA67 | 145 R 14 76 H | ete | REP
Ferrari 250 GT ; Jaguar Type E ; Aston Martin DB5 ; Aston Martin DB6 ; Jensen C-V8 ; Jensen Interceptor Mk1 ; Jensen FF ; Citroën DS | MICHELIN | XVS | 185 R 15 93 V | ete | REP
Bentley Mulsanne ; Rolls-Royce Camargue ; Rolls-Royce Corniche ; Rolls-Royce Silver Shadow | MICHELIN | XVS | 235/70 R 15 101 H | ete | REP
Aston Martin DB4 ; Aston Martin DB5 ; Aston Martin DB6 ; Jaguar Type E Série 1 ; Jaguar Type E Série 2 ; Rover P4 ; Wolseley 6/90 | DUNLOP | Sport Classic | 185 R 15 93 W | ete | REP
Alfa Romeo Montreal ; BMW 3.0 CSL ; BMW série 6 ; Datsun 260Z ; Datsun 280Z ; Morgan Plus 8 | DUNLOP | Sport Classic | 195/70 R 14 91 V | ete | REP
Citroën SM ; Daimler Double Six ; Jensen Interceptor ; Jaguar Type E Série 3 | DUNLOP | Sport Classic | 205/70 R 15 96 W | ete | REP
Rolls-Royce Silver Shadow ; Rolls-Royce Silver Spirit ; Rolls-Royce Silver Spur ; Rolls-Royce Corniche ; Bentley T1 ; Bentley T2 ; Bentley Eight ; Bentley Mulsanne ; Bentley Mulsanne S ; Aston Martin Lagonda ; Aston Martin V8 ; Panther De Ville | AVON | Turbosteel | 235/70 R 15 101 V | ete | REP
Rolls-Royce Silver Shadow I (option radiale) ; Aston Martin DBS (option radiale) | AVON | Textile | 205 R 15 97 V | ete | ORI
AC Cobra 427 (1966-1967) ; AC 428 (1965-1973) ; Aston Martin DBS V8 ; Bentley T1 ; Bristol 412 ; Bristol 603 ; Daimler DS420 ; Lamborghini Espada | AVON | Textile | 205 R 15 97 V | ete | REP
Alpine A310 (avant) ; BMW 2002 tii ; Fiat 124 Spider ; Opel Ascona ; Opel Manta | MICHELIN | XDX | 185/70 R 13 86 V | ete | REP
Fiat 600 ; Seat 600 ; BMW 700 ; Simca 1000 ; Ford Fiesta | MICHELIN | MX | 145 R 12 72 S | ete | REP

Audi Quattro | PIRELLI | P700-Z | 215/50 R 15 88 Y | ete | ORI
Lotus Excel | PIRELLI | P700-Z | 215/50 R 15 88 Y | ete | REP
Audi Sport Quattro | PIRELLI | P700-Z | 235/45 R 15 88 Y | ete | ORI
BMW M3 E30 ; Ford Escort RS Cosworth | PIRELLI | P700-Z | 225/45 R 16 89 Y | ete | REP
Alpine V6 GT (arrière) ; Alpine V6 Turbo (arrière) | MICHELIN | MXW | 255/45 R 15 93 W | ete | ORI
Alfa Romeo 75 Twin Spark ; Alfa Romeo 75 V6 ; Alfa Romeo 75 1.8 Turbo ; Audi 80 ; Audi 90 ; Citroën BX GTI 16 S ; Fiat Croma ; Opel Ascona ; Opel Astra GSi ; Opel Calibra ; Opel Manta B ; Opel Vectra ; Peugeot 405 Mi16 | MICHELIN | MXV3-A | 195/60 R 14 86 V | ete | REP
Renault Espace 2 ; Renault Nevada ; Toyota Picnic 2.0 | MICHELIN | MXV3-A | 195/65 R 14 89 V | ete | REP
Porsche 911 Carrera (arrière) ; Porsche 911 SC (arrière) ; Porsche 930 (arrière) ; Porsche 911 Turbo (arrière) ; Porsche 944 S2 (arrière) ; Porsche 944 Turbo (arrière) | MICHELIN | Pilot SX MXX3 | 245/45 R 16 94 Y | ete | REP
Jaguar XJ-S ; Jaguar XJ12 ; Lamborghini Espada ; Lamborghini Jarama S ; Maserati Ghibli ; Maserati Khamsin ; Maserati Merak ; Maserati Bora ; Panther De Ville ; Daimler Sovereign ; Daimler Double Six | DUNLOP | Sport Classic | 215/70 R 15 98 W | ete | REP
Porsche 911 Carrera 3.2 (arrière) ; Porsche 928 | DUNLOP | Sport Classic | 215/60 R 15 94 V | ete | REP
Ford Capri 2.8i | DUNLOP | Sport Classic | 205/60 R 13 86 V | ete | REP
Porsche 911E (1968-1977) ; Porsche 911S (1968-1977) ; Porsche 911 Carrera RS 2.7 (avant) ; Porsche 911 Carrera 1974-1975 (avant) ; Porsche 911 Carrera 3.0 1976-1977 (avant) ; Porsche 911 SC 3.0 (avant) | DUNLOP | Sport Classic | 185/70 R 15 89 V | ete | REP
Bitter CD ; Ferrari Dino ; Ferrari 308 ; Fiat Dino ; Opel Diplomat ; Mercedes-Benz SL R107 | DUNLOP | Sport Classic | 205/70 R 14 95 W | ete | REP

Bentley Continental R ; Bentley Turbo R | AVON | Turbospeed CR27 | 255/60 R 16 103 W | ete | ORI
Aston Martin Lagonda Série 4 ; Jaguar XJ40 V12 (option) | AVON | Turbospeed CR27 | 255/60 R 16 103 W | ete | REP
Ferrari Testarossa (arrière, jantes 16) ; Ferrari 512 TR (arrière) ; Ferrari 288 GTO (arrière) ; Ferrari 512 M (arrière) | PIRELLI | P Zero Asimmetrico | 255/50 R 16 99 Y | ete | REP
Ferrari Testarossa (avant, jantes 16) ; Ferrari 512 TR (avant) ; Ferrari 288 GTO (avant) ; Ferrari 512 M (avant) | PIRELLI | P Zero | 225/50 R 16 92 Y | ete | REP
BMW 2000 C ; BMW série 5 ; Mercedes-Benz 230 ; NSU Ro 80 ; Triumph Stag ; Opel Monza | DUNLOP | Sport Classic | 175 R 14 88 H | ete | REP
Ford Granada ; Mercedes-Benz 280 ; Mercedes-Benz 300 ; Ferrari Dino 206 ; Fiat 130 | DUNLOP | Sport Classic | 185 R 14 91 H | ete | REP
BMW 1800 ; BMW 2000 ; Fiat Dino | DUNLOP | Sport Classic | 185/70 R 14 88 H | ete | REP

Bentley Turbo R (1985-1993) ; Bentley Continental Turbo ; Rolls-Royce Silver Spur ; Rolls-Royce Corniche S | AVON | Turbospeed CR27 | 255/65 R 15 106 V | ete | REP
Citroën CX 25 GTi Turbo | MICHELIN | TRX-B | 210/55 R 390 91 V | ete | ORI
Peugeot 205 GTI 1.6 ; Peugeot 205 CTI 1.6 ; Peugeot 205 CTI 1.9 ; Lancia Dedra ; Lancia Delta HF 4WD ; Mazda 323 ; Mazda MX-5 ; Nissan Sunny | MICHELIN | Pilot Exalto PE2 | 185/60 R 14 82 V | ete | REP
Ford Escort RS1600i ; Ford Escort RS Turbo ; Ford Puma ; Ford Capri 280 Brooklands ; Mazda MX-5 ; Alpine GTA V6 (avant) ; Alpine GTA V6 Turbo (avant) ; Volkswagen Golf III GTI ; Volkswagen Corrado ; Volkswagen Golf II G60 ; Volkswagen Golf GTI 16S ; Alfa Romeo 145 ; Alfa Romeo 146 ; Fiat Tipo 16V | MICHELIN | Pilot Exalto PE2 | 195/50 R 15 82 V | ete | REP
Lotus Elise S1 ; MG F ; MG TF ; Peugeot 205 GTI 1.9 ; Peugeot 309 GTI ; Peugeot 206 GTI ; Peugeot 206 S16 ; Renault Clio RSi 16V ; Renault Clio Williams ; Renault Clio RS 172 ; Renault Clio RS 182 ; Smart Roadster ; Volkswagen Corrado G60 ; Volkswagen Golf G60 | MICHELIN | Pilot Exalto PE2 | 185/55 R 15 82 V | ete | REP
Citroën Saxo VTS ; Citroën Saxo VTR ; Fiat Punto GT Turbo ; Ford Fiesta III RS Turbo ; Lancia Delta I HF Turbo ; Peugeot 106 S16 ; Seat Arosa ; Volkswagen Lupo GTI | MICHELIN | Pilot Exalto PE2 | 185/55 R 14 80 V | ete | REP
Alfa Romeo Giulia ; Alfa Romeo 90 ; Volvo 240 ; Citroën CX ; Audi 100 Coupé ; Datsun Bluebird ; Datsun Silvia ; Datsun Skyline ; Datsun Laurel ; Peugeot 505 ; Porsche 924 ; Wolseley 18/22 | VREDESTEIN | Sprint Classic | 185/70 R 14 88 V | ete | REP
Mercedes-Benz 230 SL ; Mercedes-Benz 280 SL (Pagode) ; Mercedes-Benz 280 SL R107 ; Rover P6 V8 ; Rover SD1 V8 ; Triumph Stag ; Reliant Scimitar GTE ; TVR 1600M ; TVR 2500M ; TVR 3000M ; Peugeot 604 ; Porsche 914/6 ; Renault 30 | VREDESTEIN | Sprint Classic | 185 R 14 90 H | ete | REP

BMW 628 CSi ; BMW 630 CS ; BMW 633 CSi ; BMW 635 CSi ; BMW 3.0 CSL ; Mercedes-Benz 280 SL R107 ; Morgan Plus 8 ; Alfa Romeo Montreal ; Alfa Romeo GTV6 ; TVR 3000M Turbo ; TVR Taimar Turbo ; Vauxhall Royale ; Datsun 240Z (option) ; MGB GT V8 (option) ; Rover SD1 V8 (option) ; Triumph Stag (option) ; Peugeot 504 (option) | VREDESTEIN | Sprint Classic | 195/70 R 14 91 V | ete | REP
Ferrari Dino 246 ; Ferrari 308 GT4 ; Ferrari 308 GTB ; Ferrari 308 GTS | VREDESTEIN | Sprint Classic | 205/70 R 14 95 V | ete | REP
Datsun 240Z ; MGB GT V8 ; Rover SD1 ; Triumph Stag ; Lancia Fulvia Coupé HF ; NSU Ro 80 ; Peugeot 504 ; Peugeot 505 ; Peugeot 604 ; Renault 30 ; BMW 2000 ; BMW 2500 ; BMW 3.0 CS ; Fiat 1400 ; Fiat 1900 ; Fiat 2300 ; Mercedes-Benz 230 ; Toyota Celica ; Toyota Corona | VREDESTEIN | Sprint Classic | 175 R 14 88 H | ete | REP
Alfa Romeo Spider ; Alfa Romeo Giulia ; Lancia Fulvia ; MGB ; Wolseley 16/60 ; Riley 4/68 ; Riley 4/72 | VREDESTEIN | Sprint Classic | 165 R 14 84 H | ete | REP
Alfa Romeo 75 ; Alfa Romeo 145 ; Alfa Romeo 146 ; Alfa Romeo 155 ; Citroën Xantia 2.0 16V ; Citroën Xsara 16V ; Citroën ZX 16V ; Fiat Barchetta ; Fiat Coupé ; Fiat Bravo 20V ; Fiat Marea ; Ford Sierra RS Cosworth | MICHELIN | Pilot Exalto PE2 | 195/55 R 15 85 V | ete | REP

Jaguar XJ6 (1979-1987) ; Jaguar XJ12 (1972-1981) ; Jaguar XJ-S (1975-1981) ; Jensen Interceptor Mk3 ; Jensen SP ; Jensen FF Mk3 ; Maserati Mexico ; Maserati Kyalami ; Triumph TR6 (option) ; Citroën SM ; Jaguar XJ6 (1968-1979, remplace ER70 VR 15) ; Jaguar Type E Série 3 (remplace ER70 VR 15) ; Panther J72 (remplace ER70 VR 15) | VREDESTEIN | Sprint Classic | 205/70 R 15 96 W | ete | REP
Jaguar XJ-S ; Jaguar XJ12 ; Lamborghini Espada ; Lamborghini Jarama S ; Maserati Ghibli ; Maserati Khamsin ; Maserati Merak ; Maserati Bora ; Panther De Ville ; Daimler Sovereign ; Daimler Double Six | VREDESTEIN | Sprint Classic | 215/70 R 15 98 W | ete | REP
AC Ace ; AC Aceca ; AC Greyhound ; Jensen 541 ; Jensen C-V8 ; AC Cobra 289 ; Jaguar Type E Série 1.5 ; Jaguar Type E Série 2 ; Morgan Plus 8 ; Bristol 410 ; Bristol 411 ; Jensen Interceptor Mk1 ; TVR Tuscan (première) | VREDESTEIN | Sprint Classic | 185 R 15 91 V | ete | REP
Porsche 911E (1968-1977) ; Porsche 911S (1968-1977) ; Porsche 911 Carrera RS 2.7 (avant) ; Porsche 911 Carrera 1974-1975 (avant) ; Porsche 911 Carrera 3.0 1976-1977 (avant) ; Porsche 911 SC 3.0 (avant) ; Volvo P1800 ; Volvo P1800S ; Volvo P1800ES ; Maserati Merak (avant) ; Porsche 924 Turbo ; Porsche 912E | VREDESTEIN | Sprint Classic | 185/70 R 15 89 H | ete | REP
Ford Capri 2.8i ; Vauxhall Chevette HS | VREDESTEIN | Sprint Classic | 205/60 R 13 86 V | ete | REP

Renault 5 GT Turbo | AVON | Turbospeed CR27 | 195/55 R 13 80 V | ete | ORI
Bentley Brooklands (1996-1998) | AVON | CR227 | 235/65 R 16 103 V | ete | ORI
Ferrari Testarossa (1984-1986, avant) | MICHELIN | TRX GT-B | 240/45 R 415 94 W | ete | ORI
BMW M635 CSi ; Ferrari 512 BB | MICHELIN | TRX GT-B | 240/45 R 415 94 W | ete | REP
Peugeot 106 Rallye ; Peugeot 106 XSi ; Renault Clio RSi ; Renault Clio II 16V ; Mazda 121 ; Skoda Felicia ; Toyota Starlet ; Daihatsu Charade | MICHELIN | Pilot Exalto PE2 | 175/60 R 14 79 H | ete | REP

Porsche 911 Turbo (930) (avant) | YOKOHAMA | A008P | 205/55 R 16 91 W | ete | ORI
Porsche 911 Turbo (930) (arrière) | YOKOHAMA | A008P | 245/45 R 16 94 W | ete | ORI

Porsche 911 Turbo 3.3 (1978-1985) ; Porsche 964 Carrera 2 (arrière, version étroite) ; Porsche 964 Carrera 4 (arrière, version étroite) | PIRELLI | P Zero Rosso Asimmetrico | 225/50 R 16 92 Y | ete | REP

Lotus Elise Série 2 (avant) ; Lotus Exige Série 2 (avant) | YOKOHAMA | Advan Neova AD07 | 175/55 R 16 80 W | ete | ORI
Lotus Elise Série 2 (arrière) ; Lotus Exige Série 2 (arrière) | YOKOHAMA | Advan Neova AD07 | 225/45 R 17 91 W | ete | ORI
Honda S2000 AP1 (avant) | BRIDGESTONE | Potenza S-02 | 205/55 R 16 91 W | ete | REP
Honda S2000 AP1 (arrière) | BRIDGESTONE | Potenza S-02 | 225/50 R 16 92 W | ete | REP

Porsche Boxster 986 (arrière) | PIRELLI | P Zero Rosso Asimmetrico | 225/50 R 16 92 Y | ete | REP

Ferrari 550 Maranello (arrière) ; Ferrari 575M Maranello (arrière) | PIRELLI | P Zero Rosso | 295/35 R 18 99 Y | ete | REP

Peugeot 204 (1965-1976) ; Peugeot 304 (1969-1980) | PIRELLI | Cinturato CA67 | 145 R 14 76 H | ete | REP
Volkswagen Scirocco (1975-1982) | MICHELIN | XAS FF | 155 R 13 78 H | ete | REP
Volkswagen Scirocco (1983-1985) | PIRELLI | Cinturato CN36 | 175/70 R 13 82 V | ete | REP
Volkswagen Type 4 (411 / 412) | PIRELLI | Cinturato CA67 | 155 R 15 82 H | ete | REP
Volkswagen Type 4 (411 / 412 Variant) | MICHELIN | XZX | 165 R 15 86 S | ete | REP
Renault 18 (1978-1986) | MICHELIN | XAS FF | 155 R 13 78 H | ete | REP
Renault 18 (1978-1986, monte 165 R 13) | MICHELIN | XAS FF | 165 R 13 82 H | ete | REP
Renault 18 (1978-1986, monte 175/70 R 13) | PIRELLI | Cinturato CN36 | 175/70 R 13 82 V | ete | REP
Opel Commodore (1967-1971) | PIRELLI | Cinturato CA67 | 165 R 14 84 H | ete | REP
Opel Commodore (1972-1982) | MICHELIN | XAS | 175 R 14 88 H | ete | REP
Cadillac DeVille (1963-1964, équivalent radial du 8.00-15) | MICHELIN | XVS | 235/70 R 15 101 H | ete | REP
"""

# 185/70 R 15 89 W N5 | 215/50 ZR 15 88 Y AO | 190/65 R 390 89 H (TRX, jante en mm)
RE_SERIE = re.compile(r"^(\d{3})/(\d{2})\s*(Z?)R\s*(\d{2,3})\s+(\d{2,3})\s*([A-Z])\b\s*(.*)$")
# 125 R 15 68 S | 165 R 400 87 S | 5,50 R 16 84 H (radial sans série)
RE_SANS_SERIE = re.compile(r"^(\d{3}|\d[.,]\d\d)\s*R\s*(\d{2,3})\s+(\d{2,3})\s*([A-Z])\b\s*(.*)$")
# 895 x 135 | 30 x 3 1/2 (à talons : diamètre extérieur x section ; largeur = section, jante = diamètre extérieur)
RE_TALON = re.compile(r"^(\d{2,3})\s*[x×]\s*(\d{1,3}(?:\s\d/\d)?)\s*(.*)$")
# 6.00-16 | 4,75/5,25-18 | 12-45 (diagonal, tables de charge)
RE_DIAGONAL = re.compile(r"^([\d.,/]+)-(\d{2,3})\s*(.*)$")


def analyser_ancien(dimension):
    texte = dimension.strip()
    m = RE_SERIE.match(texte)
    if m:
        l, h, zr, j, charge, vitesse, reste = m.groups()
        return {"pneus_largeur": l, "pneus_hauteur": h, "pneus_jante": j, "indice_charge": charge,
                "indice_vitesse": vitesse, "marquages": " ".join(reste.split() + (["ZR"] if zr else []))}
    m = RE_SANS_SERIE.match(texte)
    if m:
        l, j, charge, vitesse, reste = m.groups()
        return {"pneus_largeur": l.replace(",", "."), "pneus_hauteur": "", "pneus_jante": j, "indice_charge": charge,
                "indice_vitesse": vitesse, "marquages": " ".join(reste.split())}
    m = RE_TALON.match(texte)
    if m:
        diametre, section, reste = m.groups()
        return {"pneus_largeur": section, "pneus_hauteur": "", "pneus_jante": diametre, "indice_charge": "",
                "indice_vitesse": "", "marquages": " ".join(["DIAGONAL", "TALONS"] + reste.split())}
    m = RE_DIAGONAL.match(texte)
    if m:
        l, j, reste = m.groups()
        return {"pneus_largeur": l.replace(",", "."), "pneus_hauteur": "", "pneus_jante": j, "indice_charge": "",
                "indice_vitesse": "", "marquages": " ".join(["DIAGONAL"] + reste.split())}
    return None


def pneus_ancetres():
    res = {}
    for ligne in LISTE.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 6:
            continue
        vehicules, manufacturier, gamme, dimension, saison, code = champs
        d = analyser_ancien(dimension)
        if not d:
            continue
        cle = (manufacturier, gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"],
               d["indice_charge"], d["indice_vitesse"], code)
        liste = [v.strip() for v in vehicules.split(";") if v.strip()]
        if cle in res:
            deja = res[cle]["vehicules"].split(" ; ") if res[cle]["vehicules"] else []
            res[cle]["vehicules"] = " ; ".join(deja + [v for v in liste if v not in deja])
            continue
        res[cle] = {"manufacturier": manufacturier, "nom_type": gamme, "type_pneus": saison, **d,
                    "numero_oem": "", "homologation": HOMOLOGATIONS[code], "vehicules": " ; ".join(liste)}
    return list(res.values())
