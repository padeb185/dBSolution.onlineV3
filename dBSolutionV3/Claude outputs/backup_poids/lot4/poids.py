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
