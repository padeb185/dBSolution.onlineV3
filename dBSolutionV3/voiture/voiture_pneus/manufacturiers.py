# -*- coding: utf-8 -*-
"""
Manufacturiers de pneus : groupe propriétaire de la marque (marché européen) et pays d'origine.
Clés = valeurs de maintenance.choices.FabricantPneus. Groupe vide = indépendant ou non vérifié.
Sources : communiqués des groupes (ex. vente de Dunlop par Goodyear à Sumitomo Rubber, effective
le 7 mai 2025 ; Avon dans le portefeuille Goodyear depuis le rachat de Cooper en 2021).
"""
MANUFACTURIERS = {
    # Michelin
    "MICHELIN": ("Michelin", "France"), "BFGOODRICH": ("Michelin", "États-Unis"), "KLEBER": ("Michelin", "France"),
    "KORMORAN": ("Michelin", "Pologne"), "RIKEN": ("Michelin", "Serbie"), "TIGAR": ("Michelin", "Serbie"),
    "TAURUS": ("Michelin", "Hongrie"), "ACHILLES": ("Michelin", "Indonésie"),
    # Continental
    "CONTINENTAL": ("Continental", "Allemagne"), "UNIROYAL": ("Continental", "Allemagne"),
    "SEMPERIT": ("Continental", "Autriche"), "BARUM": ("Continental", "Tchéquie"),
    "GENERAL_TIRE": ("Continental", "États-Unis"), "GISLAVED": ("Continental", "Suède"),
    "VIKING": ("Continental", "Norvège"), "MATADOR": ("Continental", "Slovaquie"), "MABOR": ("Continental", "Portugal"),
    "HOOSIER": ("Continental", "États-Unis"),
    # Goodyear
    "GOODYEAR": ("Goodyear", "États-Unis"), "FULDA": ("Goodyear", "Allemagne"), "DEBICA": ("Goodyear", "Pologne"),
    "SAVA": ("Goodyear", "Slovénie"), "KELLY": ("Goodyear", "États-Unis"), "COOPER": ("Goodyear", "États-Unis"),
    "AVON": ("Goodyear", "Royaume-Uni"), "MASTERCRAFT": ("Goodyear", "États-Unis"),
    "MICKEY_THOMPSON": ("Goodyear", "États-Unis"),
    # Bridgestone
    "BRIDGESTONE": ("Bridgestone", "Japon"), "FIRESTONE": ("Bridgestone", "États-Unis"),
    "DAYTON": ("Bridgestone", "États-Unis"), "SEIBERLING": ("Bridgestone", "États-Unis"),
    "LASSA": ("Brisa (Bridgestone / Sabancı)", "Turquie"),
    # Pirelli
    "PIRELLI": ("Pirelli", "Italie"), "FORMULA": ("Pirelli", "Italie"),
    # Sumitomo Rubber
    "SUMITOMO": ("Sumitomo Rubber", "Japon"), "FALKEN": ("Sumitomo Rubber", "Japon"),
    "DUNLOP": ("Sumitomo Rubber", "Royaume-Uni"),
    # Asie
    "YOKOHAMA": ("Yokohama", "Japon"), "ALLIANCE": ("Yokohama", "Israël"), "MITAS": ("Yokohama", "Tchéquie"),
    "TOYO": ("Toyo Tires", "Japon"), "NITTO": ("Toyo Tires", "Japon"),
    "HANKOOK": ("Hankook", "Corée du Sud"), "LAUFENN": ("Hankook", "Corée du Sud"),
    "NEXEN": ("Nexen", "Corée du Sud"), "ROADSTONE": ("Nexen", "Corée du Sud"),
    "KUMHO": ("Kumho", "Corée du Sud"), "MARSHAL": ("Kumho", "Corée du Sud"),
    "MAXXIS": ("Cheng Shin (Maxxis)", "Taïwan"), "CST": ("Cheng Shin (Maxxis)", "Taïwan"),
    "KENDA": ("Kenda", "Taïwan"), "NANKANG": ("Nankang", "Taïwan"), "FEDERAL": ("Federal", "Taïwan"),
    "GITI": ("Giti", "Singapour"), "GT_RADIAL": ("Giti", "Singapour"),
    "WESTLAKE": ("Zhongce Rubber (ZC Rubber)", "Chine"), "GOODRIDE": ("Zhongce Rubber (ZC Rubber)", "Chine"),
    "CHAOYANG": ("Zhongce Rubber (ZC Rubber)", "Chine"),
    "LINGLONG": ("Linglong", "Chine"), "LEAO": ("Linglong", "Chine"),
    "SAILUN": ("Sailun", "Chine"), "ROADX": ("Sailun", "Chine"),
    "TRIANGLE": ("Triangle", "Chine"), "DOUBLE_COIN": ("Double Coin", "Chine"), "AEOLUS": ("Aeolus", "Chine"),
    "APOLLO": ("Apollo Tyres", "Inde"), "VREDESTEIN": ("Apollo Tyres", "Pays-Bas"),
    "CEAT": ("CEAT", "Inde"), "BKT": ("Balkrishna Industries", "Inde"),
    # Europe / autres
    "NOKIAN": ("Nokian Tyres", "Finlande"), "NORDMAN": ("Nokian Tyres", "Finlande"),
    "PETLAS": ("Petlas", "Turquie"), "CORDIANT": ("Cordiant", "Russie"), "MOMO": ("MOMO", "Italie"),
    "ESA_TECNICA": ("ESA-Tecnica", "Italie"), "PREMIORRI": ("Premiorri", "Ukraine"),
    "RADAR": ("Omni United", "Singapour"), "ZEETEX": ("Zenith", "Émirats arabes unis"),
    "HERCULES": ("Hercules", "États-Unis"), "ATTURO": ("Atturo", "États-Unis"), "LEXANI": ("Lexani", "États-Unis"),
    "DAVANTI": ("Davanti", "Royaume-Uni"), "IMPERIAL": ("Imperial", "Belgique"), "MINERVA": ("Minerva", "Belgique"),
}


def infos(code):
    groupe, pays = MANUFACTURIERS.get(code, ("", ""))
    return {"groupe": groupe, "pays": pays}
