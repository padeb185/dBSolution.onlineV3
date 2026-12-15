# -*- coding: utf-8 -*-
"""
Subaru — bulletins officiels Subaru of America « Paint Coding Information » (déposés auprès de la NHTSA), millésimes
2014 à 2026 (2022 : bulletin 13-104-21 non publié sur le site de la NHTSA, non repris). Le code (3 caractères) figure
sur la plaque VIN. Correspondance des modèles nord-américains : Legacy & Outback → Outback (et Legacy BM) ;
Impreza, WRX & STI → Impreza et WRX ; (XV) Crosstrek → XV puis Crosstrek ; Trailseeker → E-Outback (À vérifier) ;
Forester, BRZ, Tribeca, Solterra, Uncharted identiques. Ascent : absent du référentiel.
Années : millésimes US où la couleur figure (première et dernière occurrence) ; les générations sont choisies par
leurs années. Fautes de frappe des bulletins corrigées (« Autum », « Greem », « Metalic », « Twighlight »,
« Mahoganey », « Silca ») ; K1X parfois nommé « Crystal White Silica » (2015) : nom usuel « Crystal White Pearl ».
Finition déduite du nom (Pearl, Silica, Mica → nacrée ; Metallic → métallisée) ; teinte : classement CarsCosts.
"""
from . import Cible, Couleur

SRC = {
    2014: "https://static.nhtsa.gov/odi/tsbs/2013/SB-10065796-3639.pdf",
    2015: "https://static.nhtsa.gov/odi/tsbs/2014/SB-10068359-0699.pdf",
    2016: "https://static.nhtsa.gov/odi/tsbs/2015/SB-10092442-2280.pdf",
    2017: "https://static.nhtsa.gov/odi/tsbs/2016/MC-10182596-9999.pdf",
    2018: "https://static.nhtsa.gov/odi/tsbs/2017/MC-10117550-9999.pdf",
    2019: "https://static.nhtsa.gov/odi/tsbs/2018/MC-10143881-9999.pdf",
    2020: "https://static.nhtsa.gov/odi/tsbs/2019/MC-10163527-0001.pdf",
    2021: "https://static.nhtsa.gov/odi/tsbs/2020/MC-10179430-0001.pdf",
    2023: "https://static.nhtsa.gov/odi/tsbs/2022/MC-10215434-0001.pdf",
    2024: "https://static.nhtsa.gov/odi/tsbs/2023/MC-10241806-0001.pdf",
    2025: "https://static.nhtsa.gov/odi/tsbs/2024/MC-11005599-0001.pdf",
    2026: "https://static.nhtsa.gov/odi/tsbs/2025/MC-11022304-0001.pdf",
}

# Groupes des bulletins → modèles du référentiel CarsCosts (toutes générations ; tri par années)
GROUPES = {
    "forester": [Cible("Forester", "")],
    "impreza": [Cible("Impreza", ""), Cible("WRX", "")],
    "outback": [Cible("Outback", ""), Cible("Legacy", "")],
    "crosstrek": [Cible("XV", ""), Cible("Crosstrek", "")],
    "brz": [Cible("BRZ", "")],
    "tribeca": [Cible("Tribeca", "")],
    "solterra": [Cible("Solterra", "")],
    "uncharted": [Cible("Uncharted", "")],
    "trailseeker": [Cible("E-Outback", "")],
    "wrx": [Cible("WRX", "")],
}

BULLETINS = {
    2014: {
        "forester": "H5Q H4Q F9H D4S 61K 37J G1U H2Q",
        "impreza": "J8U H5Q H3Q 37J 61K 02C F9T D4S G1U H2Q",
        "outback": "K6U K7U F4T D4S 37J G5U G1U H1Q H2Q",
        "tribeca": "JV9 EH3 EH6 GE2 GE8 H2Q",
        "crosstrek": "J9U J8U D4S 61K 37J G1U H2Q G2U H6Q",
        "brz": "02C D4S 61K C7P 37J D6S",
    },
    2015: {
        "forester": "H5Q H4Q D4S 61K 37J G1U H2Q J8U",
        "impreza": "K1X K7X J8U H5Q H3Q 37J 61K D4S G1U H2Q C7P",
        "outback": "K1X K3X K4X K6U K7U D4S G1U H1Q H2Q",
        "crosstrek": "K1X J9U J8U D4S 61K 37J G1U H2Q G2U H6Q",
        "brz": "K1X G1U K7X D4S 61K C7P",
    },
    2016: {
        "forester": "J8U K1X H5Q H4Q D4S 61K G1U H2Q",
        "impreza": "M3Y M7Y M2Y K3X K1X K7X J8U H5Q H3Q 61K D4S G1U H2Q C7P",
        "outback": "K1X K3X K4X K6U K7U D4S G1U H1Q H2Q",
        "crosstrek": "M3Y K1X J9U J8U D4S 61K G1U H2Q H6Q",
        "brz": "M3Y M7Y K1X G1U K7X D4S",
    },
    2017: {
        "forester": "M4Y J8U K1X H5Q D4S 61K G1U H2Q",
        "impreza": "NAA NAC M3Y M7Y M2Y K3X K1X K7X J8U H5Q H3Q 61K D4S G1U H2Q C7P",
        "outback": "C1S K1X K3X K4X K6U K7U D4S G1U H1Q H2Q",
        "crosstrek": "M3Y K1X J9U J8U D4S 61K G1U H2Q H6Q",
        "brz": "NAD M3Y M7Y K1X G1U K7X D4S",
    },
    2018: {
        "forester": "P9Y M4Y J8U K1X H5Q D4S 61K G1U H2Q",
        "impreza": "PAF P9Y M7Y K7X K3X K1X J8U 61K D4S G1U H2Q",
        "outback": "P9Y M1Y M2Y P8Y K1X K4X K7U D4S G1U H1Q",
        "crosstrek": "P9Y PAK K1X J8U D4S 61K G1U H2Q",
        "brz": "P9Y M3Y 61K M7Y K1X G1U K7X D4S",
    },
    2019: {
        "forester": "SBC SAZ M4Y J8U K1X D4S 61K G1U M1Y M2Y",
        "impreza": "PAF P8Y M7Y K7X K3X K1X NAC M2Y D4S G1U M1Y NAA 61K",
        "outback": "SAM SAL M1Y M2Y P8Y K1X K4X K7U D4S G1U",
        "crosstrek": "SCA PAF PAK K1X J8U D4S 61K G1U H2Q",
        "brz": "PAF M3Y 61K M7Y K1X G1U K7X D4S",
    },
    2020: {
        "forester": "P8Y SBC SAZ M4Y J8U K1X D4S G1U M1Y M2Y",
        "impreza": "M6Y TAQ PAF P8Y M7Y K7X K3X K1X M2Y D4S G1U NAA",
        "outback": "TAP SAM SAL M1Y P8Y K1X K7U D4S G1U",
        "crosstrek": "SCA PAF PAK K1X J8U D4S 61K G1U H2Q",
        "brz": "M6Y P8Y K1X G1U K7X D4S",
    },
    2021: {
        "forester": "P8Y SBC SAZ M4Y J8U K1X D4S G1U M1Y M2Y",
        "impreza": "TAQ PAF P8Y M7Y K7X K3X K1X M2Y D4S G1U NAA",
        "outback": "UCD TAP SAM SAL M1Y P8Y K1X D4S G1U",
        "crosstrek": "UCG SCA PAF PAK K1X J8U D4S 61K G1U H2Q",
        "brz": "P8Y K1X G1U K7X D4S",
    },
    2023: {
        "forester": "UCD WCJ P8Y SAZ K1X D4S G1U M1Y WCH UAT TAP",
        "impreza": "WCL TAQ PAF P8Y M7Y K7X K3X K1X M2Y D4S G1U NAA M6Y WCH DCK",
        "outback": "XAU XAS TAP M1Y P8Y K1X D4S G1U UCD",
        "crosstrek": "UCG SCA PAF K1X D4S H6Q P8Y M7Y SAZ G1U",
        "brz": "P8Y K1X G1U K7X D4S WCH DCK",
        "solterra": "3U5 202 1L5 8Y9 089",
    },
    2024: {
        "forester": "UCD WCJ P8Y SAZ K1X D4S G1U M1Y WCH UAT TAP",
        "impreza": "XDA WCL P8Y M7Y K7X K3X K1X M2Y D4S G1U NAA M6Y WCH DCK",
        "outback": "XAU XAS TAP M1Y P8Y K1X D4S G1U UCD",
        "crosstrek": "XCF XAX XDB UCG K1X D4S H6Q P8Y M7Y SAZ G1U",
        "brz": "P8Y K1X G1U K7X D4S WCH DCK",
        "solterra": "3U5 202 1L5 8Y9 089",
    },
    2025: {
        "forester": "TAP XAU P8Y YFA K1X D4S G1U M1Y WCH UAT ZDC",
        "impreza": "ZDD XDA P8Y M7Y K7X K1X D4S G1U M6Y WCH DCK",
        "outback": "XAU XAS TAP M1Y P8Y K1X D4S G1U UAT",
        "crosstrek": "NAA K1X D4S P8Y M7Y G1U ZDC WCH XAX XCF XDB",
        "brz": "P8Y K1X G1U K7X D4S WCH DCK",
        "solterra": "3U5 202 1L5 8Y9 089",
    },
    2026: {
        "forester": "TAP XAU P8Y YFA K1X D4S G1U M1Y WCH UAT ZDC",
        "outback": "YFA 1CQ WCH M1Y P8Y K1X D4S G1U UAT",
        "impreza": "NAA K1X D4S P8Y M7Y G1U UAT WCH 1CU XCF 1CR",
        "crosstrek": "NAA K1X D4S P8Y M7Y G1U UAT WCH 1CU XCF 1CR",
        "brz": "P8Y K1X G1U K7X D4S WCH DCK C2Z ZDD M6Y",
        "wrx": "P8Y K1X G1U K7X D4S WCH DCK C2Z ZDD M6Y",
        "solterra": "3U5 218 1L5 8Y9 089 8X8",
        "trailseeker": "UCD ZDC WCH D4S P8Y K1X",
        "uncharted": "4Z6 6Y1 1H5 218 089",
    },
}

# code : (nom officiel, teinte CarsCosts)
NOMS = {
    "P8Y": ("Magnetite Gray Metallic", "gris_anthracite"), "SBC": ("Jasper Green Metallic", "vert_olive"),
    "SAZ": ("Horizon Blue Pearl", "bleu"), "M4Y": ("Sepia Bronze Metallic", "bronze"),
    "J8U": ("Quartz Blue Pearl", "bleu"), "K1X": ("Crystal White Pearl", "blanc_nacre"),
    "D4S": ("Crystal Black Silica", "noir"), "G1U": ("Ice Silver Metallic", "argent"),
    "M1Y": ("Crimson Red Pearl", "rouge_fonce"), "M2Y": ("Dark Blue Pearl", "bleu_fonce"),
    "M6Y": ("Ceramic White", "blanc"), "TAQ": ("Ocean Blue Pearl", "bleu"),
    "PAF": ("Cool-Gray Khaki", "gris"), "M7Y": ("Pure Red", "rouge"), "K7X": ("WR Blue Pearl", "bleu"),
    "K3X": ("Lapis Blue Pearl", "bleu_fonce"), "NAA": ("Lithium Red", "rouge"),
    "TAP": ("Autumn Green Metallic", "vert_bouteille"), "SAM": ("Cinnamon Brown Pearl", "marron"),
    "SAL": ("Abyss Blue Pearl", "bleu_fonce"), "K7U": ("Tungsten Metallic", "gris"),
    "SCA": ("Lagoon Blue Pearl", "turquoise"), "PAK": ("Sunshine Orange", "orange"),
    "61K": ("Dark Gray Metallic", "gris_anthracite"), "H2Q": ("Venetian Red Pearl", "rouge_fonce"),
    "UCD": ("Brilliant Bronze Metallic", "bronze"), "WCJ": ("Cascade Green Metallic", "vert"),
    "WCH": ("Sapphire Blue Pearl", "bleu"), "UAT": ("Geyser Blue", "bleu_clair"),
    "XDA": ("Oasis Blue Pearl", "turquoise"), "WCL": ("Solar Orange Pearl", "orange"),
    "DCK": ("Ignition Red", "rouge"), "XAU": ("Dark Mahogany Brown Pearl", "marron"),
    "XAS": ("Cosmic Blue Pearl", "bleu_fonce"), "XCF": ("Alpine Green", "vert"),
    "XAX": ("Sun Blaze Orange Pearl", "orange"), "XDB": ("Offshore Blue Metallic", "bleu"),
    "UCG": ("Plasma Yellow", "jaune"), "H6Q": ("Desert Khaki", "vert_olive"),
    "H5Q": ("Jasmine Green", "vert"), "NAC": ("Island Blue Pearl", "bleu"), "M3Y": ("Hyper Blue", "bleu"),
    "H3Q": ("Deep Sea Blue Pearl", "bleu_fonce"), "C7P": ("Lightning Red", "rouge"),
    "C1S": ("Brilliant Brown Pearl", "marron"), "K4X": ("Wilderness Green Metallic", "vert_bouteille"),
    "K6U": ("Carbide Gray", "gris"), "H1Q": ("Twilight Blue Metallic", "bleu_fonce"),
    "J9U": ("Plasma Green", "vert_clair"), "NAD": ("Charlesite Yellow", "jaune"),
    # Solterra (codes Toyota)
    "3U5": ("Elemental Red Pearl", "rouge"), "202": ("Galactic Black", "noir"),
    "1L5": ("Smoked Carbon", "gris_anthracite"), "8Y9": ("Harbor Mist Gray Pearl", "gris"),
    "089": ("Cosmic White Pearl", "blanc_nacre"),
    # millésimes 2014-2016 et 2018
    "H4Q": ("Burnished Bronze", "bronze"), "F9H": ("Marine Blue Pearl", "bleu_fonce"),
    "37J": ("Satin White Pearl", "blanc_nacre"), "02C": ("WR Blue Pearl", "bleu"),
    "F9T": ("Plasma Blue Silica", "bleu"), "F4T": ("Cypress Green Pearl", "vert_bouteille"),
    "G5U": ("Deep Indigo Pearl", "bleu_fonce"), "G2U": ("Tangerine Orange Pearl", "orange"),
    "D6S": ("Sterling Silver Metallic", "argent"), "P9Y": ("Heritage Blue", "bleu_fonce"),
    # Tribeca 2014
    "JV9": ("Carbide Gray", "gris"), "EH3": ("Crystal Black Silica", "noir"), "EH6": ("Satin White Pearl", "blanc_nacre"),
    "GE2": ("Ice Silver Metallic", "argent"), "GE8": ("Deep Indigo Pearl", "bleu_fonce"),
    # millésimes 2025-2026
    "YFA": ("River Rock Pearl", "gris"), "ZDC": ("Daybreak Blue Pearl", "bleu_clair"),
    "ZDD": ("Galaxy Purple Pearl", "violet"), "1CQ": ("Deep Emerald Pearl", "vert_bouteille"),
    "1CU": ("Sand Dune Pearl", "beige"), "1CR": ("Citron Yellow", "jaune"), "C2Z": ("Sunrise Yellow", "jaune"),
    "218": ("Astro Black Mica", "noir"), "8X8": ("Midnight Tide Mica", "bleu_fonce"),
    "4Z6": ("Habanero Orange Metallic", "orange"), "6Y1": ("Coastal Wolf Gray Metallic", "gris"),
    "1H5": ("Metropolis Gray Metallic", "gris"),
}


def finition(nom):
    n = nom.lower()
    if "pearl" in n or "silica" in n or "mica" in n:
        return "nacree"
    if "metallic" in n:
        return "metallisee"
    return "unie"


def _construire():
    """Une fiche par (modèle du référentiel, code) : années = premier et dernier millésime où elle figure."""
    vus = {}
    for annee, groupes in sorted(BULLETINS.items()):
        for groupe, codes in groupes.items():
            for cible in GROUPES[groupe]:
                for code in codes.split():
                    entree = vus.setdefault((cible.modele, code), {"annees": [], "groupes": set(), "cible": cible})
                    if annee not in entree["annees"]:
                        entree["annees"].append(annee)
                    entree["groupes"].add(groupe)
    res = []
    for (modele, code), e in sorted(vus.items()):
        nom, teinte = NOMS[code]
        annees = sorted(e["annees"])
        res.append(Couleur("Subaru", code, nom, teinte, finition(nom), [e["cible"]], SRC[annees[-1]],
                           annees=(annees[0], annees[-1]),
                           remarques="Millésimes US cités : " + ", ".join(str(a) for a in annees) + ".",
                           a_verifier=(["Trailseeker (marché nord-américain) rapproché de l'E-Outback européen."]
                                       if "trailseeker" in e["groupes"] else [])))
    return res


COULEURS = _construire()

# --- Brochures Subaru Australie (copie australiancar.reviews) et Subaru Canada (subaru.ca) : noms anglais, sans code ---
COULEURS += [
    Couleur("Subaru", "", nom, teinte, fin, [Cible(*cible)], src, annees=(annee, None), remarques=" ".join(x for x in (libelle, rem) if x))
    for cible, src, libelle, annee, lignes in [
        (("Forester", "SH", "1"), "https://australiancar.reviews/_pdfs/subaru_forester_sh_brochure_201101.pdf",
         "Brochure Subaru Forester Australie MY11, 2011 (copie publiée par australiancar.reviews).", 2011, [
            ("Spark silver metallic", "argent", "metallisee", ""), ("Steel silver metallic", "gris", "metallisee", ""),
            ("Obsidian black pearl", "noir", "nacree", ""), ("Marine blue pearl", "bleu_fonce", "nacree", ""),
            ("Camellia red pearl", "rouge_fonce", "nacree", ""), ("Satin white pearl", "blanc_nacre", "nacree", ""),
            ("Sky blue metallic", "bleu_clair", "metallisee", "Pas sur Forester XT ni S-EDITION."), ("Dark grey metallic", "gris_anthracite", "metallisee", ""),
        ]),
        (("Outback", "BP", "1"), "https://www.subaru.ca/Content/7907/media/en-ca/download/Outback2008_Brochure.pdf",
         "Brochure Subaru Outback 2008 (Subaru Canada) ; type déduit du nom.", 2007, [
            ("Deep Bronze Metallic", "bronze", "metallisee", "Pas sur 2.5XT."), ("Diamond Grey Metallic", "gris", "metallisee", "2.5i seulement."),
            ("Harvest Gold Metallic", "or", "metallisee", ""), ("Newport Blue Pearl", "bleu_fonce", "nacree", ""),
            ("Obsidian Black Pearl", "noir", "nacree", "2.5XT et 3.0R seulement."), ("Quartz Silver Metallic", "argent", "metallisee", ""),
        ]),
    ] for nom, teinte, fin, rem in lignes
]
