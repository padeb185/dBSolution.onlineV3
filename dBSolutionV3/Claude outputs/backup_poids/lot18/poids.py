"""
Poids (masse à vide, kg) des variantes du référentiel : sert au calcul des taxes (simulateur d'achat).

    from voiture.voiture_modele.data.poids import poids_variante
    poids_variante("Toyota", ligne)  ->  1286  ou  None

Valeurs sourcées, saisies par marque dans POIDS :
    "Marque": [(modele, generation, phase, variante, poids_kg, source), ...]
generation / phase : "" pour « toutes ». source : clé de SOURCES.
Quand le document donne une fourchette (selon l'équipement), la valeur retenue est la plus basse :
celle de la version de base. La masse d'une voiture précise figure sur son certificat de conformité
(masse en ordre de marche) et prime toujours ; elle peut dépasser cette valeur de plusieurs dizaines de kilos.
Aucune valeur n'est estimée : une variante sans source reste vide.

Chargement : python manage.py populate_voitures --all   (champ poids_kg).
"""

SOURCES = {
    "toyota_ch_ycross": ("Toyota Suisse, liste de prix Yaris Cross, valable dès le 01.05.2026 (Leergewicht 1'286 – 1'312 kg, traction)",
                         "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_Yaris_Cross_de_05.pdf"),
    "toyota_ch_ccross": ("Toyota Suisse, liste de prix Corolla Cross, valable dès le 01.05.2025 (Leergewicht 2.0 : 1'514 – 1'619 kg, traction et intégrale confondues)",
                         "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/preislisten/PL_Corolla_Cross_de.pdf"),
    "toyota_ch_rav4": ("Toyota Suisse, liste de prix RAV4, valable dès le 27.07.2026 (Leergewicht par transmission)",
                       "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_RAV4_HEV_PHEV_de_07.pdf"),
    # --- Lot 1 (24 déc. 2026) : listes de prix Toyota Suisse et Toyota Deutschland
    "toyota_ch_yaris": ("Toyota Suisse, liste de prix Yaris, valable dès le 09.02.2026 (Leergewicht 116 PS : 1'210 – 1'215 kg ; 130 PS : 1'230 – 1'248 kg)",
                        "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_Yaris_de_02.pdf"),
    "toyota_ch_ycross_awd": ("Toyota Suisse, liste de prix Yaris Cross, valable dès le 01.05.2026 (Leergewicht AWD-i 1'375 – 1'429 kg, sans distinction de puissance)",
                             "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_Yaris_Cross_de_05.pdf"),
    "toyota_ch_chr": ("Toyota Suisse, liste de prix C-HR Hybrid, valable dès le 01.05.2026 (Leergewicht 1,8 l traction 1'535 kg ; 2,0 l intégrale 1'627 kg, annoncée 198 PS)",
                      "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_C-HR_HEV_de_05.pdf"),
    "toyota_ch_chr_phev": ("Toyota Suisse, liste de prix C-HR Plug-in Hybrid 223 PS, valable dès le 01.05.2026 (Leergewicht 1'745 – 1'765 kg)",
                           "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_C-HR_PHEV_de_05.pdf"),
    "toyota_ch_chrplus": ("Toyota Suisse, liste de prix C-HR+, valable dès le 01.02.2026 (Leergewicht traction 224 PS 1'961 kg ; intégrale 343 PS 2'065 – 2'104 kg)",
                          "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_C-HR+_de_02.pdf"),
    "toyota_ch_corolla": ("Toyota Suisse, liste de prix Corolla Hatchback, valable dès le 01.05.2025 (Leergewicht 1,8 : 1'426 – 1'440 kg ; 2,0 : 1'468 – 1'500 kg ; carrosserie 5 portes)",
                          "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/preislisten/PL_Corolla_de.pdf"),
    "toyota_ch_prius": ("Toyota Suisse, liste de prix Prius (fichier daté 01.01.2026 ; Leergewicht 1'628 – 1'655 kg, 2,0 l)",
                        "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_Prius_de_01_01_26.pdf"),
    "toyota_ch_aygox_hev": ("Toyota Suisse, liste de prix Aygo X Hybrid (fichier daté 05.01.2026 ; Leergewicht 1'169 – 1'183 kg)",
                            "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_AYGO_X_HEV_de_05_01_26.pdf"),
    "toyota_ch_lc48v": ("Toyota Suisse, liste de prix Land Cruiser 48V, valable dès le 01.06.2026 (Leergewicht 2'489 – 2'650 kg)",
                        "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_Land_Cruiser_48V_de_06_01.pdf"),
    "toyota_ch_hilux_bev": ("Toyota Suisse, liste de prix Hilux Electric (Leergewicht 2'496 – 2'530 kg)",
                            "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_Hilux_BEV_de.pdf"),
    "toyota_ch_rav4_phev": ("Toyota Suisse, liste de prix RAV4, valable dès le 02.03.2026 (Leergewicht 2,5 PHEV AWD imprimé « 1'976 – 1'955 » : valeur basse retenue)",
                            "https://de.toyota.ch/content/dam/toyota/nmsc/switzerland/pdf_preislisten/PL_RAV4_HEV_PHEV_de_03.pdf"),
    "toyota_de_highlander": ("Toyota Deutschland, Preise und Fakten Highlander, état juillet 2024 (Leergewicht 2.015 – 2.130 kg, conducteur de 75 kg compris)",
                             "https://toyota.de/content/dam/toyota/nmsc/germany/downloads/highlander/Toyota_Highlander_PL_07_24_e.pdf"),
    "toyota_de_bz4x": ("Toyota Deutschland, Preise und Fakten bZ4X, état janvier 2025 (Leergewicht traction 204 PS 1.970 – 2.045 kg ; intégrale 218 PS 2.085 – 2.140 kg)",
                       "https://toyota.de/content/dam/toyota/nmsc/germany/downloads/bz4x/Toyota_bZ4X_PL_01_25_e.pdf"),
    "toyota_de_hilux": ("Toyota Deutschland, Preise und Fakten Hilux, état juillet 2024 (Leergewicht 2,4 l Diesel 150 PS 2.110 – 2.290 kg, conducteur de 75 kg compris)",
                        "https://www.toyota.de/content/dam/toyota/nmsc/germany/downloads/hilux/Toyota_Hilux_PL_07_24_n.pdf"),
    # --- Lot 2 (24 déc. 2026) : « Preise und Fakten » Lexus Deutschland, état avril 2024 (poids avec conducteur de 75 kg)
    "lexus_de_lbx": ("Lexus Deutschland, Preise und Fakten LBX, état avril 2024 (Leergewicht traction 1.280 – 1.350 kg ; E-FOUR 1.365 – 1.415 kg ; conducteur de 75 kg compris)",
                     "https://www.lexus.de/content/dam/lexus/nmsc/germany/lexus-besitzer/broschueren-herunterladen/aktuelle-preislisten-2024/Preisliste_LBX.pdf"),
    "lexus_de_nx": ("Lexus Deutschland, Preise und Fakten NX, état avril 2024 (Leergewicht NX 350h traction 1.805 – 1.885 kg ; NX 450h+ 2.065 – 2.125 kg ; conducteur de 75 kg compris)",
                    "https://www.lexus.de/content/dam/lexus/nmsc/germany/lexus-besitzer/broschueren-herunterladen/aktuelle-preislisten-2024/Preisliste_NX.pdf"),
    "lexus_de_rx": ("Lexus Deutschland, Preise und Fakten RX, état avril 2024 (Leergewicht RX 350h 2.040 – 2.140 kg ; RX 450h+ 2.185 – 2.315 kg ; RX 500h 2.175 – 2.265 kg ; conducteur de 75 kg compris)",
                    "https://www.lexus.de/content/dam/lexus/nmsc/germany/new-cars/rx/Preisliste_RX_April24.pdf"),
    "lexus_de_ux": ("Lexus Deutschland, Preise und Fakten UX, état avril 2024, copie hébergée par auto motor und sport (Leergewicht UX 300h traction 1.495 – 1.575 kg ; conducteur de 75 kg compris)",
                    "https://professional.auto-motor-und-sport.de/static-download/news/12649685/Preisliste_UX_April24_screen.pdf"),
    # --- Lot 3 (24 déc. 2026) : fiches « Technické údaje » de l'importateur Volkswagen Slovaquie (masse en ordre de marche réelle par moteur)
    "vw_sk_golf": ("Volkswagen Slovaquie, Technické údaje Golf (fichier Golf_202505 ; « Pohotovostná hmotnosť skutočná » par moteur, boîte indiquée par la fiche)",
                   "https://www.vw.sk/dam/files/download/a7394819ed86397f93a429a7476afbe972a3cdc0/fb643c97263f914ae15b43309cf59cf3/3d8ceeed-e9af-440b-9503-e58a9da3694e/Golf_202505dis"),
    "vw_sk_tiguan": ("Volkswagen Slovaquie, Technické údaje Tiguan (fichier Tiguan_202501 ; « Skutočná pohotovostná hmotnosť » par moteur, DSG ; 2.0 TSI et TDI 193 en 4MOTION)",
                     "https://www.vw.sk/dam/files/download/7edc2e2964142b0e98b755d58d51919cc802101d/4722f37039419b6682ebdcf1df93f296/a27b3c55-5bcb-4f76-9160-5810236e7e5d/Tiguan_202501"),
    "vw_sk_passat": ("Volkswagen Slovaquie, Technické údaje Passat Variant (fichier PassatVariant_202501 ; « Skutočná pohotovostná hmotnosť » par moteur, DSG ; 2.0 TSI 265 et TDI 193 en 4MOTION)",
                     "https://www.vw.sk/dam/files/download/3f16d4757627bc3b5f44fa1610a77b5dd4f1600e/9fd785f4e2e2b65ee47d27a7e1c21362/66181d90-ae9b-4f3d-b8af-5c6886d50ec3/PassatVariant_202501"),
    "vw_sk_polo": ("Volkswagen Slovaquie, Technické údaje Polo (fichier Polo_202505 ; 1.0 TSI 95 boîte manuelle 1218 kg ; Polo GTI DSG 1408 kg)",
                   "https://www.vw.sk/dam/files/download/5baeccac3e3d62b618962b62d312799df9e58193/7888e92a2a483e42260c56d7d9531123/fdcadfc8-86ca-45c9-ab22-bebb12633692/Polo_202505"),
    "vw_sk_troc": ("Volkswagen Slovaquie, Technické údaje T-Roc (fichier T-Roc_202509), copie hébergée par le concessionnaire Gabriel (1.5 eTSI 116 et 150 DSG : 1493 kg)",
                   "https://www.gabriel.sk/wp-content/uploads/2026/01/T-Roc_202509.pdf"),
    # --- Lot 4 (24 déc. 2026) : suite des fiches « Technické údaje » de Volkswagen Slovaquie
    "vw_sk_id7": ("Volkswagen Slovaquie, Technické údaje ID.7 (fichier id7-202408 ; « Skutočná hmotnosť » : Pro 2189 kg, Pro S 2235 kg, GTX 2340 kg)",
        "https://www.vw.sk/dam/files/download/c519873dcde397435d8a6a1fe35ba235bf45c705/4e2971e29e1189c4b9cb17800475501a/6b4cadc1-000b-40dc-b5de-9ff65371e4a4/id7-202408"),
    "vw_sk_id3": ("Volkswagen Slovaquie, Technické údaje ID.3 (fichier id3-202408 ; Pure 170 k 1793 kg, Pro 231 k 1822 kg, Pro S 231 k 1981 kg, GTX 286 k 1994 kg)",
        "https://www.vw.sk/dam/files/download/00fc8a50239712e826fee89ae9ce8c8252f42515/ab537a1d81bb339dd87bbd1731ad699f/acdbedd6-1fcf-4d52-b56a-836bf8e65ec3/id3-202408"),
    "vw_sk_id5": ("Volkswagen Slovaquie, Technické údaje ID.5 (fichier ID5_202501 ; Pure 1975 kg, Pro 286 k 2144 kg, GTX 340 k 2256 kg)",
        "https://www.vw.sk/dam/files/download/c96ae30bac3af615d11f872d1c99afb667c32057/2db88673f07ecb7cc36e6bf2eac6d773/95d7bfca-b25d-49d0-8176-ae2ecd3a5651/ID5_202501"),
    "vw_sk_id4": ("Volkswagen Slovaquie, Technické údaje ID.4 (fichier ID4_202501 ; Pure 170 k 1985 kg, Pro 286 k 2155 kg, Pro 4MOTION 2244 kg, GTX 4MOTION 340 k 2271 kg)",
        "https://www.vw.sk/dam/files/download/dd1e771db06104c50e88f69d50b880c2141cb9b4/899ff88929b9b408dc26909bbea358f4/4810bc4d-c8d8-497b-97a5-4c1d9cca5243/ID4_202501"),
    "vw_sk_touareg": ("Volkswagen Slovaquie, Technické údaje Touareg (fichier touareg-202401 ; eHybrid 381 k 2479 kg, 3.0 TDI 231 k 2161 kg, 3.0 TDI 286 k 2179 kg)",
        "https://www.vw.sk/dam/files/download/98b8ff56de172f3bfb17e132ead912a84b408e6a/7da7b49e88c0135aaeedc03bf3ffa51b/5be770fd-4260-4d44-a816-3d1feda4872f/touareg-202401"),
    "vw_sk_taigo": ("Volkswagen Slovaquie, Technické údaje Taigo (fichier taigo-202405 ; 1.5 TSI 150 k DSG 1337 kg)",
        "https://www.vw.sk/dam/files/download/9e9e15a33c5e7c74e68c56c7c76d15c3e683c670/875b92f5d5a97a3be98ce8417fcc3ea5/dcec6c01-bcc9-4f31-9f09-faf7d53d22c7/taigo-202405"),
    "vw_sk_tayron": ("Volkswagen Slovaquie, Technické údaje Tayron (fichier tayron-202501), copie hébergée par le concessionnaire Gabriel (1.5 eTSI 150 k DSG 1683 kg ; autres moteurs sans valeur)",
        "https://gabriel.sk/wp-content/uploads/2025/02/tayron-202501.pdf"),
    # --- Lot 5 (24 déc. 2026) : fiches « Technical data » Škoda Storyboard (poids avec conducteur de 75 kg, valeur basse)
    "skoda_td_kodiaq": ("Škoda Storyboard, Technical data Kodiaq, 3.4.2024 (Kerb weight incl. driver 75 kg, 5 places : 1.5 TSI 110 kW 1661–1819 ; 2.0 TDI 110 kW 1730–1933 ; 2.0 TDI 142 kW 4×4 1798–2000 ; iV 150 kW 1913–2084)",
                        "https://cdn.skoda-storyboard.com/2024/04/TD-Kodiaq-en_eda330ec.pdf"),
    "skoda_td_octavia": ("Škoda Storyboard, Technická data Octavia, 23.6.2025 (pohotovostní hmotnost s řidičem 75 kg, liftback : 1,5 TSI 85 et 110 kW manuelle 1361 ; mHEV DSG 1389 ; 2,0 TSI 150 kW 4×4 1536 ; RS 195 kW 1528 ; 2,0 TDI 85 kW 1434 ; 2,0 TDI 110 kW DSG 1462)",
                         "https://cdn.skoda-storyboard.com/2025/06/TD-Octavia-cz_f35d2142.pdf"),
    # --- Lot 6 (24 déc. 2026) : fiches « Technical data » Škoda Storyboard, électriques (poids avec conducteur de 75 kg, valeur basse)
    "skoda_td_elroq": ("Škoda Storyboard, Technical data Elroq, 5.5.2025 (Kerb weight incl. driver 75 kg : Elroq 50 1949–2089 ; 60 1978–2115 ; 85 2119–2256 ; RS 2229–2342 ; la fiche du 23.4.2026 donne des valeurs plus élevées)",
                       "https://cdn.skoda-storyboard.com/2025/06/Skoda_Elroq_Technical_data_d5686460.pdf"),
    "skoda_td_enyaq": ("Škoda Storyboard, Technical data Enyaq, 9.5.2025 (Kerb weight incl. driver 75 kg, SUV : Enyaq 60 2002–2160 ; 85 2141–2304 ; 85x 2230–2384 ; RS 2236–2377)",
                       "https://cdn.skoda-storyboard.com/2025/06/Enyaq_rs_technical_data_EN_d0e03b1f.pdf"),
    # --- Lot 7 (24 déc. 2026) : fiches « Technical data » Škoda Storyboard, générations précédentes (version de base, conducteur de 75 kg compris)
    "skoda_td_kodiaq_2021": ("Škoda Storyboard, Technical data Kodiaq, 28.6.2021 (Kerb weight incl. driver, 5 places : 1.5 TSI 110 kW manuelle 1569–1778 ; 2.0 TSI 140 kW 4×4 DSG 1720–1922 ; 2.0 TDI 110 kW DSG 1701–1910 ; 2.0 TDI 147 kW 4×4 DSG 1765–1967)",
                             "https://cdn.skoda-storyboard.com/2021/06/TD_KODIAQ_en.pdf"),
    "skoda_td_superb_2019": ("Škoda Storyboard, Technical data Superb, 9.9.2019 (Kerb weight incl. driver, liftback, version de base : 1.5 TSI 110 kW manuelle 1455 ; 2.0 TSI 140 kW DSG 1535 ; 2.0 TSI 200 kW 4×4 1645 ; 2.0 TDI 110 kW manuelle 1555 ; iV 160 kW 1730–1861)",
                             "https://cdn.skoda-storyboard.com/2019/09/TD-SUPERB-iV-en.pdf"),
    # --- Lot 8 (24 déc. 2026) : fiches techniques du centre de presse SEAT / CUPRA (masse en ordre de marche avec conducteur)
    "cupra_td_terramar": ("CUPRA media center, Technical Data Terramar (MY25, sans date ; « In running order with driver » : 1.5 mHEV 110 kW 1638 kg ; 2.0 195 kW 4Drive 1750 kg ; 1.5 e-Hybrid 200 kW 1904 kg ; mise en page du PDF confuse, valeurs rattachées par position : à vérifier)",
                          "https://seat-cupra-mediacenter.com/content/dam/seat-media-center/models-all-brands/cupra-models/cupra-terramar/technical-data/Techninal-Data-CUPRA-Terramar.pdf"),
    "cupra_td_formentor": ("CUPRA media center, Technical Specifications Formentor, 16/05/2023, données provisoires (« In running order with driver » : 2.0 TSI 245 kW 4Drive 1641 kg ; 1.5 e-Hybrid 200 kW 1742 kg) : à vérifier",
                           "https://smc.prod.aem-cloud.seat.com/content/dam/seat-media-center/models-all-brands/cupra-models/cupra-formentor/technical-data/Technical_Data_CUPRA_Formentor.pdf"),
    # --- Lot 9 (24 déc. 2026) : fiches « Technical Specifications » du centre de presse SEAT (masse avec conducteur)
    "seat_ts_ateca": ("SEAT media center, Technische Daten New SEAT Ateca (sans date ; « Leergewicht mit Fahrer » : 1.0 TSI 115 1280 kg ; 1.4 TSI 150 ACT 1359 kg ; 2.0 TSI 190 4Drive DSG 1536 kg ; 2.0 TDI 190 DSG 4Drive 1589 kg)",
                      "https://mundoseat.seat.com/mediacenter_netstor/seat-media-center/global_site/documents/Ateca/de/Technical_Specifications_SEAT_ATECA_DE.pdf"),
    "seat_ts_arona": ("SEAT media center, Technical Specifications SEAT Arona (sans date ; « In running order with driver » : 1.0 EcoTSI 95 manuelle 1165 kg ; 1.0 EcoTSI 115 manuelle 1187 kg ; DSG 1210 kg)",
                      "https://mundoseat.seat.com/mediacenter_netstor/seat-media-center/global_site/img/Models/Arona/GD2/TS_New_SEAT_Arona_EN.pdf"),
    # --- Lot 10 (24 déc. 2026) : Audi MediaCenter / audi.com, « Technical data » (poids à vide SANS conducteur ; avec conducteur = + 75 kg)
    "audi_td_a5": ("Audi, Technical data A5 Sedan (Unladen weight without driver : TFSI 110 kW 1695 ; TFSI 150 kW 1695 ; TFSI quattro 200 kW 1835 ; TDI 150 kW 1820 ; TDI quattro 1885)",
                   "https://www.audi.com/en/a5-sedan-904/technical-data"),
    "audi_td_q5": ("Audi MediaCenter, Technical data Q5 SUV (Unladen weight without driver : TFSI 150 kW 1835 ; TFSI quattro 150 kW 1895 ; TDI quattro 150 kW 1955)",
                   "https://www.audi-mediacenter.com/en/q5-608/technical-data"),
    "audi_td_q5_ehybrid": ("Audi MediaCenter, fiche Q5 SUV TFSI e-hybrid quattro S tronic 220 kW, état 15.12.2025 (Unladen weight without driver 2150 kg ; avec conducteur 2225 kg)",
                           "https://uploads.audi-mediacenter.com/system/production/car_motorizations/1548/file_en/ec9616cd2c73cb00175d058be145bf8ad1e396ec/eTD-Audi-Q5-SUV-TFSI-e-hybrid-quattro-S_tronic-220kW_251215.pdf"),
    # --- Lot 11 (24 déc. 2026) : Audi MediaCenter, « Technical data » des générations arrêtées (poids à vide SANS conducteur)
    "audi_td_a6_c8": ("Audi MediaCenter, Technical data A6 Sedan (until 2025) (Unladen weight without driver : 35 TDI 1640 ; 40 TDI 1640 ; 50 TDI quattro 1825 ; 45 TFSI 1645 ; 55 TFSI quattro 1770)",
                      "https://www.audi-mediacenter.com/en/a6-sedan-30/technical-data"),
    "audi_td_a4_b9": ("Audi MediaCenter, Technical data A4 Sedan (until 2024) (Unladen weight without driver : 30 TDI 1475 ; 35 TDI 1485 ; 40 TDI 1500 ; 35 TFSI 1470 ; 40 TFSI 1485 ; 45 TFSI quattro 1570)",
                      "https://www.audi-mediacenter.com/en/a4-sedan-until-2024-16/technical-data"),
    # --- Lot 12 (24 déc. 2026) : Audi MediaCenter, suite (poids à vide SANS conducteur)
    "audi_td_a5_f5": ("Audi MediaCenter, Technical data A5 Sportback (until 2024) (Unladen weight without driver : 35 TDI 1520 ; 40 TDI 1530 ; 35 TFSI 1510 ; 40 TFSI 1515 ; 45 TFSI quattro 1595 ; carrosserie Sportback)",
                      "https://audi-mediacenter.com/en/a5-sportback-24/technical-data"),
    "audi_td_a6_tfsie": ("Audi MediaCenter, Technical data A6 Sedan TFSI e (until 2025) (Unladen weight without driver : 50 TFSI e et 55 TFSI e quattro 2010 kg)",
                         "https://www.audi-mediacenter.com/en/a6-sedan-tfsi-e-until-2025-572/technical-data"),
    "audi_td_q5_tfsie": ("Audi MediaCenter, Technical data Q5 TFSI e (Unladen weight without driver : 50 et 55 TFSI e quattro 2075 kg)",
                         "https://www.audi-mediacenter.com/en/q5-tfsi-e-530/technical-data"),
    "audi_td_q5_35tdi": ("Audi MediaCenter, fiche Q5 35 TDI S tronic 120 kW MHEV, état 02.04.2024 (Unladen weight without driver 1740 kg ; avec conducteur 1815 kg)",
                         "https://uploads.audi-mediacenter.com/system/production/car_motorizations/1119/file_en/7f879fa689e6211fe8e08cf0057f508e5cdd9b5b/eTD-Audi-Q5-35-TDI-S_tronic-120kW-MHEV_240402.pdf"),
    # --- Lot 13 (24 déc. 2026) : Audi MediaCenter, suite (poids à vide SANS conducteur)
    "audi_td_q5_fy": ("Audi MediaCenter, Technical data Q5 SUV (until 2024) (Unladen weight without driver : 40 TFSI quattro 1755 ; 45 TFSI quattro 1760)",
                      "https://www.audi-mediacenter.com/en/q5-suv-until-2024-1012/technical-data"),
    "audi_td_q3_f3": ("Audi MediaCenter, Technical data Q3 (until 2025) (Unladen weight without driver : 35 TFSI manuelle 1450 ; 35 TFSI S tronic 1495 ; 40 TFSI quattro 1620 ; 35 TDI S tronic 1580)",
                      "https://audi-mediacenter.com/en/q3-44/technical-data"),
    "audi_td_a3_tfsie": ("Audi MediaCenter, Technical data A3 Sportback TFSI e (Unladen weight without driver : 40 TFSI e 1550 ; 45 TFSI e 1610)",
                         "https://audi-mediacenter.com/en/a3-sportback-tfsi-e-678/technical-data"),
    "audi_td_a3_tfsie_200": ("Audi MediaCenter, fiche A3 Sportback TFSI e 200 kW, état 21.08.2025 (Unladen weight without driver 1610 kg)",
                             "https://uploads.audi-mediacenter.com/system/production/car_motorizations/1183/file_en/9c8d39ef4ae84402a0683333ddabb044fa2f2d6b/eTD-Audi-A3-Sportback-TFSIe-200kW_250821.pdf"),
    "audi_td_a3_tfsie_150": ("Audi MediaCenter, fiche A3 Sportback TFSI e 150 kW, état 29.09.2025 (Unladen weight without driver 1600 kg)",
                             "https://uploads.audi-mediacenter.com/system/production/car_motorizations/1125/file_en/745e988131fb9490711f426d4f1d74581b3c34b8/eTD-Audi-A3-Sportback-TFSIe-150kW_250929.pdf"),
    "audi_td_a1": ("Audi MediaCenter, Technical data A1 Sportback (Unladen weight without driver : 25 TFSI manuelle 1100 kg)",
                   "https://www.audi-mediacenter.com/en/a1-sportback-2/technical-data"),
    # --- Lot 14 (24 déc. 2026) : Audi MediaCenter, suite (poids à vide SANS conducteur)
    "audi_td_a3_8y": ("Audi MediaCenter, Technical data A3 Sportback (Unladen weight without driver : TFSI 85 kW manuelle 1285 ; TFSI 110 kW manuelle 1290 ; S tronic MHEV 1325 ; TDI 85 kW 1355 ; TDI S tronic 110 kW 1410)",
                      "https://audi-mediacenter.com/en/a3-sportback-8/technical-data"),
    "audi_td_a1_gb": ("Audi MediaCenter, Technical data A1 Sportback (Unladen weight without driver : 25 TFSI 1100 ; 30 TFSI manuelle 1115 ; 35 TFSI S tronic 1180 ; 40 TFSI 152 kW 1290)",
                      "https://www.audi-mediacenter.com/en/a1-sportback-2/technical-data"),
    "audi_td_q2": ("Audi MediaCenter, Technical data Q2 (Unladen weight without driver : 30 TFSI 85 kW 1255 ; 35 TFSI 110 kW 1295 ; 30 TDI 85 kW 1365 ; 40 TFSI quattro 1460)",
                   "https://audi-mediacenter.com/en/q2-209/technical-data"),
    "audi_td_q8": ("Audi MediaCenter, Technical data Q8 SUV (Unladen weight without driver : 50 TDI quattro 210 kW 2160 ; 55 TFSI quattro 250 kW 2100)",
                   "https://audi-mediacenter.com/en/q8-421/technical-data"),
    "audi_td_q3_2025": ("Audi MediaCenter, Technical data Q3 SUV, nouvelle génération (Unladen weight without driver : TDI S tronic 110 kW 1625 ; TFSI S tronic 110 kW 1560 ; TFSI quattro 150 kW 1660 ; TFSI quattro 195 kW 1675)",
                        "https://www.audi-mediacenter.com/en/q3-suv-1057/technical-data"),
    # --- Lot 15 (24 déc. 2026) : Audi MediaCenter, suite (poids à vide SANS conducteur)
    "audi_td_q6": ("Audi MediaCenter, Technische Daten Q6 e-tron (Leergewicht ohne Fahrer : Q6 SUV e-tron 185 kW 2125 ; performance 225 kW 2200)",
                   "https://www.audi-mediacenter.com/de/q6-suv-e-tron-897/technische-daten"),
    "audi_td_q6_quattro": ("Audi MediaCenter, fiche Q6 SUV e-tron quattro 285 kW, état 07.05.2024 (Unladen weight without driver 2325 kg)",
                           "https://uploads.audi-mediacenter.com/system/production/car_motorizations/1377/file_en/36274eb3cc996694bc7a28731326badea17e9ac9/eTD-Audi-Q6-SUV-e-tron-quattro-285kW_240507.pdf"),
    "audi_td_q4": ("Audi MediaCenter, Technical data Q4 e-tron (Unladen weight without driver : Q4 SUV e-tron 150 kW 1965 ; quattro performance 250 kW 2170)",
                   "https://www.audi-mediacenter.com/en/q4-e-tron-784/technical-data"),
    "audi_td_q7": ("Audi MediaCenter, Technical data Q7 (until 2026) (Unladen weight without driver, 5 places : TDI 170 kW 2100 ; TDI 210 kW 2100)",
                   "https://www.audi-mediacenter.com/en/q7-suv-50/technical-data"),
    "audi_td_q7_tfsi": ("Audi MediaCenter, Technical data Q7 (Unladen weight without driver : 55 TFSI quattro 250 kW 5 places 2055 ; TDI 7 places 2180)",
                        "https://audi-mediacenter.com/en/q7-50/technical-data"),
    "audi_td_a6_etron": ("Audi, Technical data A6 Sportback e-tron (Unladen weight without driver : A6 Sportback e-tron 210 kW 2100 kg)",
                         "https://www.audi.com/en/a6-sportback-e-tron-909/technical-data"),
    "audi_td_a7": ("Audi MediaCenter, Technical data A7 Sportback (Unladen weight without driver : 40 TDI 1695 ; 40 TDI quattro 1765 ; 50 TDI quattro 1880)",
                   "https://audi-mediacenter.com/en/a7-sportback-36/technical-data"),
    # --- Lot 16 (24 déc. 2026) : Audi MediaCenter, fin de la gamme courante, S et RS (poids à vide SANS conducteur)
    "audi_td_a6_c9": ("Audi MediaCenter, Technical data A6 Sedan (Unladen weight without driver : TFSI 150 kW 1770 ; TFSI quattro 270 kW 1980 ; TDI 150 kW 1910 ; TDI quattro 1980)",
                      "https://www.audi-mediacenter.com/en/a6-sedan-1018/technical-data"),
    "audi_td_a7_tfsi": ("Audi MediaCenter, Technical data A7 Sportback (Unladen weight without driver : 55 TFSI quattro 250 kW 1815 ; 45 TFSI 195 kW 1700)",
                        "https://audi-mediacenter.com/en/a7-sportback-36/technical-data"),
    "audi_td_q4_perf": ("Audi MediaCenter, Technical data Q4 e-tron (Unladen weight without driver : Q4 SUV e-tron performance 210 kW 2090 kg)",
                        "https://www.audi-mediacenter.com/en/q4-e-tron-784/technical-data"),
    "audi_td_s5": ("Audi MediaCenter, fiche S5 Sedan TFSI 270 kW, état 03.02.2026 (Unladen weight without driver 1950 kg ; carrosserie berline)",
                   "https://uploads.audi-mediacenter.com/system/production/car_motorizations/1400/file_en/b5107039c5bd555ac6ccfc005391958cc913a7f1/eTD-Audi-S5-Sedan-TFSI_260203.pdf"),
    "audi_td_rs3": ("Audi MediaCenter, Technical data RS 3 Sportback (Unladen weight without driver : RS 3 Sportback TFSI 294 kW 1565 kg)",
                    "https://audi-mediacenter.com/en/rs-3-sportback-15/technical-data"),
    "audi_td_rsq3": ("Audi MediaCenter, dossier RS Q3 / RS Q3 Sportback (Unladen weight without driver : RS Q3 TFSI 294 kW 1715 kg)",
                     "https://audi-mediacenter.com/en/the-new-audi-rs-q3-and-the-new-audi-rs-q3-sportback-compact-power-packs-12492"),
    # --- Lot 17 (24 déc. 2026) : BMW PressClub, « Technical specifications » (poids DIN = SANS conducteur ; EU = + 75 kg)
    "bmw_ts_g60": ("BMW PressClub, Specifications of the BMW 5 Series Sedan, valid from 03/2025 (poids DIN/EU : 520i 1725/1800 ; 520d 1775/1850 ; 530e 2005/2080 ; 550e xDrive 2155/2230 ; i5 eDrive40 2130/2205 ; i5 xDrive40 2280/2355 ; i5 M60 xDrive 2305/2380)",
                   "https://www.press.bmwgroup.com/global/article/attachment/T0443474EN/629035"),
    "bmw_ts_g45": ("BMW PressClub, Technical specifications BMW X3, 09/2026 (poids DIN/EU : X3 30e xDrive 2065/2140 ; X3 20d xDrive 1890/1965 ; X3 20 xDrive 155 kW 1830/1905)",
                   "https://www.press.bmwgroup.com/global/article/attachment/T0461075EN/655780"),
}

POIDS = {
    "Toyota": [
        ("Yaris Cross", "XP210", "2", "1.5 Hybrid 116", 1286, "toyota_ch_ycross"),
        ("Corolla Cross", "XG10", "1", "2.0 Hybrid 197", 1514, "toyota_ch_ccross"),
        ("RAV4", "XA60", "1", "2.5 Hybrid 185", 1709, "toyota_ch_rav4"),
        ("RAV4", "XA60", "1", "2.5 Hybrid AWD-i 194", 1775, "toyota_ch_rav4"),
        ("Yaris", "XP210", "2", "1.5 Hybrid 116", 1210, "toyota_ch_yaris"),
        ("Yaris", "XP210", "2", "1.5 Hybrid 130", 1230, "toyota_ch_yaris"),
        ("Yaris Cross", "XP210", "2", "1.5 Hybrid AWD-i 116", 1375, "toyota_ch_ycross_awd"),
        ("C-HR", "AX20", "1", "1.8 Hybrid 140", 1535, "toyota_ch_chr"),
        ("C-HR", "AX20", "1", "2.0 Hybrid AWD-i 197", 1627, "toyota_ch_chr"),
        ("C-HR", "AX20", "1", "2.0 Plug-in Hybrid 223", 1745, "toyota_ch_chr_phev"),
        ("C-HR+", "C-HR+", "1", "C-HR+ 224", 1961, "toyota_ch_chrplus"),
        ("C-HR+", "C-HR+", "1", "C-HR+ AWD 343", 2065, "toyota_ch_chrplus"),
        ("Corolla", "E210", "2", "1.8 Hybrid 140", 1426, "toyota_ch_corolla"),
        ("Corolla", "E210", "2", "2.0 Hybrid 196", 1468, "toyota_ch_corolla"),
        ("Prius", "XW60", "1", "2.0 Plug-in Hybrid 223", 1628, "toyota_ch_prius"),
        ("Aygo X", "AB70", "2", "1.5 Hybrid 116", 1169, "toyota_ch_aygox_hev"),
        ("Land Cruiser", "J250", "1", "2.8 D-4D Hybrid 48V 204", 2489, "toyota_ch_lc48v"),
        ("Hilux", "AN220", "1", "Hilux Électrique 196", 2496, "toyota_ch_hilux_bev"),
        ("RAV4", "XA60", "1", "2.5 Plug-in Hybrid AWD-i 309", 1955, "toyota_ch_rav4_phev"),
        ("Highlander", "XU70", "1", "2.5 Hybrid AWD-i 248", 2015, "toyota_de_highlander"),
        ("bZ4X", "XEAM10", "1", "bZ4X FWD 204", 1970, "toyota_de_bz4x"),
        ("bZ4X", "XEAM10", "1", "bZ4X AWD 218", 2085, "toyota_de_bz4x"),
        ("Hilux", "AN120", "2", "2.4 D-4D 150", 2110, "toyota_de_hilux"),
    ],
    "Lexus": [
        ("LBX", "MAYH10", "1", "LBX 1.5 Hybride 136", 1280, "lexus_de_lbx"),
        ("NX", "AZ20", "1", "NX 350h 2.5 Hybride 244", 1805, "lexus_de_nx"),
        ("NX", "AZ20", "1", "NX 450h+ 2.5 PHEV 309", 2065, "lexus_de_nx"),
        ("RX", "ALA10", "1", "RX 350h 2.5 Hybride 250", 2040, "lexus_de_rx"),
        ("RX", "ALA10", "1", "RX 450h+ 2.5 PHEV 309", 2185, "lexus_de_rx"),
        ("RX", "ALA10", "1", "RX 500h 2.4 Turbo Hybride 371", 2175, "lexus_de_rx"),
        ("UX", "MZAA10", "2", "UX 300h 2.0 Hybride 199", 1495, "lexus_de_ux"),
    ],
    "Volkswagen": [
        ("Golf", "Mk8", "2", "1.5 TSI 116", 1333, "vw_sk_golf"),
        ("Golf", "Mk8", "2", "1.5 eTSI 116", 1359, "vw_sk_golf"),
        ("Golf", "Mk8", "2", "1.5 eTSI 150", 1401, "vw_sk_golf"),
        ("Golf", "Mk8", "2", "2.0 TDI 116", 1413, "vw_sk_golf"),
        ("Golf", "Mk8", "2", "2.0 TDI 150", 1479, "vw_sk_golf"),
        ("Golf", "Mk8", "2", "GTI 2.0 TSI 265", 1500, "vw_sk_golf"),
        ("Golf", "Mk8", "2", "eHybrid 204", 1661, "vw_sk_golf"),
        ("Tiguan", "CT1", "1", "1.5 eTSI 130", 1619, "vw_sk_tiguan"),
        ("Tiguan", "CT1", "1", "1.5 eTSI 150", 1639, "vw_sk_tiguan"),
        ("Tiguan", "CT1", "1", "2.0 TSI 204", 1748, "vw_sk_tiguan"),
        ("Tiguan", "CT1", "1", "2.0 TSI 265", 1777, "vw_sk_tiguan"),
        ("Tiguan", "CT1", "1", "eHybrid 204", 1898, "vw_sk_tiguan"),
        ("Tiguan", "CT1", "1", "eHybrid 272", 1922, "vw_sk_tiguan"),
        ("Tiguan", "CT1", "1", "2.0 TDI 150", 1721, "vw_sk_tiguan"),
        ("Tiguan", "CT1", "1", "2.0 TDI 193", 1810, "vw_sk_tiguan"),
        ("Passat", "B9", "1", "1.5 eTSI 150", 1582, "vw_sk_passat"),
        ("Passat", "B9", "1", "2.0 TSI 204", 1678, "vw_sk_passat"),
        ("Passat", "B9", "1", "2.0 TSI 265", 1780, "vw_sk_passat"),
        ("Passat", "B9", "1", "eHybrid 204", 1859, "vw_sk_passat"),
        ("Passat", "B9", "1", "eHybrid 272", 1876, "vw_sk_passat"),
        ("Passat", "B9", "1", "2.0 TDI 150", 1698, "vw_sk_passat"),
        ("Passat", "B9", "1", "2.0 TDI 193", 1782, "vw_sk_passat"),
        ("Polo", "AW", "2", "1.0 TSI 95", 1218, "vw_sk_polo"),
        ("Polo", "AW", "2", "GTI 2.0 TSI 207", 1408, "vw_sk_polo"),
        ("T-Roc", "A2", "1", "1.5 eTSI 116", 1493, "vw_sk_troc"),
        ("T-Roc", "A2", "1", "1.5 eTSI 150", 1493, "vw_sk_troc"),
        ("ID.7", "ED", "1", "Pro 286", 2189, "vw_sk_id7"),
        ("ID.7", "ED", "1", "Pro S 286", 2235, "vw_sk_id7"),
        ("ID.7", "ED", "1", "GTX 340", 2340, "vw_sk_id7"),
        ("ID.3", "E1", "2", "Pure 170", 1793, "vw_sk_id3"),
        ("ID.3", "E1", "2", "Pro S 231", 1981, "vw_sk_id3"),
        ("ID.3", "E1", "2", "GTX 286", 1994, "vw_sk_id3"),
        ("ID.5", "E3", "1", "Pro 286", 2144, "vw_sk_id5"),
        ("ID.5", "E3", "1", "GTX 340", 2256, "vw_sk_id5"),
        ("ID.4", "E2", "2", "Pure 170", 1985, "vw_sk_id4"),
        ("ID.4", "E2", "2", "Pro 286", 2155, "vw_sk_id4"),
        ("ID.4", "E2", "2", "GTX 340", 2271, "vw_sk_id4"),
        ("Touareg", "CR", "2", "3.0 TDI 231", 2161, "vw_sk_touareg"),
        ("Touareg", "CR", "2", "3.0 TDI 286", 2179, "vw_sk_touareg"),
        ("Touareg", "CR", "2", "eHybrid 381", 2479, "vw_sk_touareg"),
        ("Taigo", "CS", "1", "1.5 TSI 150", 1337, "vw_sk_taigo"),
        ("Tayron", "CT2", "1", "1.5 eTSI 150", 1683, "vw_sk_tayron"),
    ],
    "Skoda": [
        ("Kodiaq", "PS", "1", "1.5 eTSI 150", 1661, "skoda_td_kodiaq"),
        ("Kodiaq", "PS", "1", "2.0 TDI 150", 1730, "skoda_td_kodiaq"),
        ("Kodiaq", "PS", "1", "2.0 TDI 193", 1798, "skoda_td_kodiaq"),
        ("Kodiaq", "PS", "1", "iV 204", 1913, "skoda_td_kodiaq"),
        ("Octavia", "NX", "2", "1.5 TSI 115", 1361, "skoda_td_octavia"),
        ("Octavia", "NX", "2", "1.5 TSI 150", 1361, "skoda_td_octavia"),
        ("Octavia", "NX", "2", "1.5 eTSI 150", 1389, "skoda_td_octavia"),
        ("Octavia", "NX", "2", "2.0 TSI 204", 1536, "skoda_td_octavia"),
        ("Octavia", "NX", "2", "RS 2.0 TSI 265", 1528, "skoda_td_octavia"),
        ("Octavia", "NX", "2", "2.0 TDI 115", 1434, "skoda_td_octavia"),
        ("Octavia", "NX", "2", "2.0 TDI 150", 1462, "skoda_td_octavia"),
        ("Kodiaq", "NS", "2", "1.5 TSI 150", 1569, "skoda_td_kodiaq_2021"),
        ("Kodiaq", "NS", "2", "2.0 TSI 190", 1720, "skoda_td_kodiaq_2021"),
        ("Kodiaq", "NS", "2", "2.0 TDI 150", 1701, "skoda_td_kodiaq_2021"),
        ("Kodiaq", "NS", "2", "2.0 TDI 200", 1765, "skoda_td_kodiaq_2021"),
        ("Superb", "3V", "2", "1.5 TSI 150", 1455, "skoda_td_superb_2019"),
        ("Superb", "3V", "2", "2.0 TSI 190", 1535, "skoda_td_superb_2019"),
        ("Superb", "3V", "2", "2.0 TSI 272", 1645, "skoda_td_superb_2019"),
        ("Superb", "3V", "2", "iV 218", 1730, "skoda_td_superb_2019"),
        ("Superb", "3V", "2", "2.0 TDI 150", 1555, "skoda_td_superb_2019"),
        ("Elroq", "MEB", "E", "50 170", 1949, "skoda_td_elroq"),
        ("Elroq", "MEB", "E", "60 204", 1978, "skoda_td_elroq"),
        ("Elroq", "MEB", "E", "85 286", 2119, "skoda_td_elroq"),
        ("Elroq", "MEB", "E", "RS 340", 2229, "skoda_td_elroq"),
        ("Enyaq", "MEB", "2", "60 204", 2002, "skoda_td_enyaq"),
        ("Enyaq", "MEB", "2", "85 286", 2141, "skoda_td_enyaq"),
        ("Enyaq", "MEB", "2", "85x 286", 2230, "skoda_td_enyaq"),
        ("Enyaq", "MEB", "2", "RS 340", 2236, "skoda_td_enyaq"),
    ],
    "Cupra": [
        ("Terramar", "KH8", "1", "1.5 eTSI 150", 1638, "cupra_td_terramar"),
        ("Terramar", "KH8", "1", "VZ 2.0 TSI 4Drive 265", 1750, "cupra_td_terramar"),
        ("Terramar", "KH8", "1", "VZ 1.5 e-Hybrid 272", 1904, "cupra_td_terramar"),
        ("Formentor", "KM", "2", "VZ 2.0 TSI 4Drive 333", 1641, "cupra_td_formentor"),
        ("Formentor", "KM", "2", "VZ 1.5 e-Hybrid 272", 1742, "cupra_td_formentor"),
    ],
    "SEAT": [
        ("Ateca", "KH7", "1", "1.0 TSI 115", 1280, "seat_ts_ateca"),
        ("Ateca", "KH7", "1", "1.4 TSI 150", 1359, "seat_ts_ateca"),
        ("Ateca", "KH7", "1", "2.0 TSI 190", 1536, "seat_ts_ateca"),
        ("Ateca", "KH7", "1", "2.0 TDI 190", 1589, "seat_ts_ateca"),
        ("Arona", "KJ7", "1", "1.0 TSI 95", 1165, "seat_ts_arona"),
        ("Arona", "KJ7", "1", "1.0 TSI 115", 1187, "seat_ts_arona"),
    ],
    "Audi": [
        ("A5", "B10", "1", "TFSI 150", 1695, "audi_td_a5"),
        ("A5", "B10", "1", "TFSI 204", 1695, "audi_td_a5"),
        ("A5", "B10", "1", "TFSI quattro 272", 1835, "audi_td_a5"),
        ("A5", "B10", "1", "TDI 204", 1820, "audi_td_a5"),
        ("Q5", "GU", "1", "TFSI 204", 1835, "audi_td_q5"),
        ("Q5", "GU", "1", "TDI 204", 1955, "audi_td_q5"),
        ("Q5", "GU", "1", "e-hybrid quattro 299", 2150, "audi_td_q5_ehybrid"),
        ("A6", "C9", "1", "TFSI 204", 1770, "audi_td_a6_c9"),
        ("A6", "C9", "1", "TFSI quattro 367", 1980, "audi_td_a6_c9"),
        ("A6", "C9", "1", "TDI 204", 1910, "audi_td_a6_c9"),
        ("A7", "4K", "1", "55 TFSI 340", 1815, "audi_td_a7_tfsi"),
        ("Q4 e-tron", "FZ", "2", "Q4 e-tron 286", 2090, "audi_td_q4_perf"),
        ("Q6 e-tron", "PPE", "1", "Q6 e-tron 252", 2125, "audi_td_q6"),
        ("Q6 e-tron", "PPE", "1", "Q6 e-tron performance 326", 2200, "audi_td_q6"),
        ("Q6 e-tron", "PPE", "1", "Q6 e-tron quattro 387", 2325, "audi_td_q6_quattro"),
        ("Q4 e-tron", "FZ", "2", "Q4 e-tron 204", 1965, "audi_td_q4"),
        ("Q4 e-tron", "FZ", "2", "Q4 e-tron quattro performance 340", 2170, "audi_td_q4"),
        ("Q7", "4M", "2", "45 TDI 231", 2100, "audi_td_q7"),
        ("Q7", "4M", "2", "50 TDI 286", 2100, "audi_td_q7"),
        ("Q7", "4M", "2", "55 TFSI 340", 2055, "audi_td_q7_tfsi"),
        ("A6 e-tron", "PPE", "1", "A6 e-tron 286", 2100, "audi_td_a6_etron"),
        ("A7", "4K", "1", "40 TDI 204", 1695, "audi_td_a7"),
        ("A7", "4K", "1", "50 TDI 286", 1880, "audi_td_a7"),
        ("A3", "8Y", "2", "30 TFSI 116", 1285, "audi_td_a3_8y"),
        ("A3", "8Y", "2", "35 TFSI 150", 1290, "audi_td_a3_8y"),
        ("A3", "8Y", "2", "35 TDI 150", 1410, "audi_td_a3_8y"),
        ("A1", "GB", "1", "30 TFSI 116", 1115, "audi_td_a1_gb"),
        ("A1", "GB", "1", "35 TFSI 150", 1180, "audi_td_a1_gb"),
        ("Q2", "GA", "2", "35 TFSI 150", 1295, "audi_td_q2"),
        ("Q2", "GA", "2", "30 TDI 116", 1365, "audi_td_q2"),
        ("Q8", "4M", "2", "50 TDI 286", 2160, "audi_td_q8"),
        ("Q8", "4M", "2", "55 TFSI 340", 2100, "audi_td_q8"),
        ("Q3", "F3-III", "1", "TDI 150", 1625, "audi_td_q3_2025"),
        ("Q3", "F3-III", "1", "TFSI 150", 1560, "audi_td_q3_2025"),
        ("Q3", "F3-III", "1", "TFSI quattro 265", 1675, "audi_td_q3_2025"),
        ("Q5", "FY", "2", "40 TFSI 204", 1755, "audi_td_q5_fy"),
        ("Q5", "FY", "2", "45 TFSI 265", 1760, "audi_td_q5_fy"),
        ("Q3", "F3", "1", "35 TFSI 150", 1450, "audi_td_q3_f3"),
        ("Q3", "F3", "1", "40 TFSI 190", 1620, "audi_td_q3_f3"),
        ("Q3", "F3", "1", "35 TDI 150", 1580, "audi_td_q3_f3"),
        ("A3", "8Y", "1", "40 TFSI e 204", 1550, "audi_td_a3_tfsie"),
        ("A3", "8Y", "1", "45 TFSI e 245", 1610, "audi_td_a3_tfsie"),
        ("A3", "8Y", "2", "TFSI e 272", 1610, "audi_td_a3_tfsie_200"),
        ("A3", "8Y", "2", "TFSI e 204", 1600, "audi_td_a3_tfsie_150"),
        ("A1", "GB", "1", "25 TFSI 95", 1100, "audi_td_a1"),
        ("A5", "F5", "2", "35 TFSI 150", 1510, "audi_td_a5_f5"),
        ("A5", "F5", "2", "40 TFSI 204", 1515, "audi_td_a5_f5"),
        ("A5", "F5", "2", "45 TFSI 265", 1595, "audi_td_a5_f5"),
        ("A5", "F5", "2", "35 TDI 163", 1520, "audi_td_a5_f5"),
        ("A5", "F5", "2", "40 TDI 204", 1530, "audi_td_a5_f5"),
        ("A6", "C8", "1", "50 TFSI e 299", 2010, "audi_td_a6_tfsie"),
        ("A6", "C8", "1", "55 TFSI e 367", 2010, "audi_td_a6_tfsie"),
        ("Q5", "FY", "2", "50 TFSI e 299", 2075, "audi_td_q5_tfsie"),
        ("Q5", "FY", "2", "55 TFSI e 367", 2075, "audi_td_q5_tfsie"),
        ("Q5", "FY", "2", "35 TDI 163", 1740, "audi_td_q5_35tdi"),
        ("A6", "C8", "1", "35 TDI 163", 1640, "audi_td_a6_c8"),
        ("A6", "C8", "1", "40 TDI 204", 1640, "audi_td_a6_c8"),
        ("A6", "C8", "1", "50 TDI 286", 1825, "audi_td_a6_c8"),
        ("A6", "C8", "1", "45 TFSI 265", 1645, "audi_td_a6_c8"),
        ("A6", "C8", "1", "55 TFSI 340", 1770, "audi_td_a6_c8"),
        ("A4", "B9", "2", "30 TDI 136", 1475, "audi_td_a4_b9"),
        ("A4", "B9", "2", "35 TDI 163", 1485, "audi_td_a4_b9"),
        ("A4", "B9", "2", "40 TDI 204", 1500, "audi_td_a4_b9"),
        ("A4", "B9", "2", "35 TFSI 150", 1470, "audi_td_a4_b9"),
        ("A4", "B9", "2", "40 TFSI 204", 1485, "audi_td_a4_b9"),
        ("A4", "B9", "2", "45 TFSI 265", 1570, "audi_td_a4_b9"),
    ],
    "Audi S": [
        ("S5", "B10", "1", "S5 367", 1950, "audi_td_s5"),
    ],
    "Audi RS": [
        ("RS3", "8Y", "1", "RS3 400", 1565, "audi_td_rs3"),
        ("RS Q3", "F3", "1", "RS Q3 400", 1715, "audi_td_rsq3"),
    ],
    "BMW": [
        ("Série 5", "G60", "1", "520i 208", 1725, "bmw_ts_g60"),
        ("Série 5", "G60", "1", "520d 197", 1775, "bmw_ts_g60"),
        ("Série 5", "G60", "1", "530e 299", 2005, "bmw_ts_g60"),
        ("Série 5", "G60", "1", "550e 489", 2155, "bmw_ts_g60"),
        ("i5", "G60", "1", "eDrive40 340", 2130, "bmw_ts_g60"),
        ("i5", "G60", "1", "xDrive40 394", 2280, "bmw_ts_g60"),
        ("i5", "G60", "1", "M60 601", 2305, "bmw_ts_g60"),
        ("X3", "G45", "1", "30e xDrive 299", 2065, "bmw_ts_g45"),
        ("X3", "G45", "1", "20d xDrive 197", 1890, "bmw_ts_g45"),
    ],
}


def _cle(texte):
    return " ".join(str(texte or "").lower().split())


_INDEX = None


def _index():
    index = {}
    for marque, lignes in POIDS.items():
        for modele, generation, phase, variante, kg, _source in lignes:
            index[(_cle(marque), _cle(modele), _cle(generation), _cle(phase), _cle(variante))] = int(kg)
    return index


def poids_variante(marque, d):
    """Poids en kg d'une ligne du référentiel (format MODELES) ; None si inconnu."""
    global _INDEX
    if not d.get("variante"):
        return None
    if _INDEX is None:
        _INDEX = _index()
    m, mo, v = _cle(marque), _cle(d.get("modele")), _cle(d.get("variante"))
    g, p = _cle(d.get("generation")), _cle(d.get("phase"))
    for cle in ((m, mo, g, p, v), (m, mo, g, "", v), (m, mo, "", "", v)):
        if cle in _INDEX:
            return _INDEX[cle]
    return None


def couverture(modeles):
    """(variantes avec poids, variantes) du référentiel."""
    total = remplies = 0
    for marque, lignes in modeles.items():
        for d in lignes:
            if d.get("variante"):
                total += 1
                remplies += 1 if poids_variante(marque, d) else 0
    return remplies, total
