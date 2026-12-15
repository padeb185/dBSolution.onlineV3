# -*- coding: utf-8 -*-
"""
Suzuki — « Prijzen & specificaties » officielles de Suzuki Nederland (media.prd.suzuki.nl/media/documents/…),
rubrique « Kleuren » : code peinture Suzuki à trois caractères (26U, ZCE, ZNL…), celui de l'étiquette du
véhicule, imprimé à côté du nom. Relues en décembre 2026.
Les bicolores ont leur propre code (ex. FFZ = Grandeur Grey Pearl Metallic + toit Bluish Black Pearl) : en
remarque de la teinte de caisse ; une teinte qui n'existe qu'en bicolore est reprise sous son code bicolore.
Swift : la liste du 1er mars 2026 donne la rangée des codes sans les relier aux noms ; seuls ZMV (« Super Pearl
Black », référence d'accessoire) et ZWP (« Burning Red Pearl Metallic ») sont reliés explicitement → repris seuls.
Finition : White 26U → unie ; « Pearl » → nacrée ; « Metallic » seul → métallisée ; « Pearl Metallic » → nacrée.
Rapprochement : Vitara (1er août 2025) → LY phase 2 ; S-Cross (août 2025) → JY phase 2 ; e Vitara (1er janvier
2026) → YY8 ; Swift (1er mars 2026) → AZH.
"""
from . import Cible, Couleur

NL = "https://media.prd.suzuki.nl/media/documents/{}"


def finition(nom):
    n = nom.lower()
    if "pearl" in n:
        return "nacree"
    if "metallic" in n or "mica" in n:  # « Mica » (Swace, Across : codes Toyota) → métallisée
        return "metallisee"
    return "unie"


# clé : (cibles, fichier, libellé, année, [(code, nom, teinte, remarque)])
LISTES = {
    "vitara": ([Cible("Vitara", "LY", "2")], "Suzuki_Vitara_Prijs-specificatieslijst_aug2025_A.pdf",
               "Suzuki Vitara prijzen per 1 augustus 2025", 2025, [
        ("26U", "White", "blanc", "De série."),
        ("ZNL", "Cool White Pearl Metallic", "blanc_nacre", ""),
        ("ZZZ", "Titan Dark Grey Pearl Metallic", "gris_anthracite", ""),
        ("ZCE", "Cosmic Black Pearl Metallic", "noir", ""),
        ("ZCC", "Silky Silver Metallic", "argent", ""),
        ("A9H", "Bright Red & Cosmic Black Pearl Metallic", "rouge", "Bicolore seulement (Select et Style)."),
        ("DBH", "Solar Yellow Pearl Metallic & Cosmic Black Pearl Metallic", "jaune", "Bicolore seulement (Select et Style)."),
        ("A9N", "Savanna Ivory Metallic & Cosmic Black Pearl Metallic", "creme", "Bicolore seulement (Select et Style)."),
        ("FC2", "Sphere Blue Pearl Metallic & Cosmic Black Pearl Metallic", "bleu", "Bicolore seulement (Select et Style)."),
        ("DBF", "Ice Grayish Blue Metallic & Cosmic Black Pearl Metallic", "bleu_clair", "Bicolore seulement (Select et Style)."),
    ]),
    "s_cross": ([Cible("S-Cross", "JY", "2")], "Suzuki_S-Cross_Prijs-specificatielijst_aug2025.pdf",
                "Suzuki S-Cross prijs- en specificatielijst augustus 2025", 2025, [
        ("26U", "White", "blanc", "De série."), ("ZNL", "Cool White Pearl", "blanc_nacre", ""),
        ("ZQ5", "Energetic Red Pearl", "rouge", ""), ("ZCC", "Silky Silver Metallic", "argent", ""),
        ("ZQ3", "Canyon Brown Pearl", "marron", ""), ("ZZZ", "Titan Dark Gray Pearl Metallic", "gris_anthracite", ""),
        ("ZCE", "Cosmic Black Pearl Metallic", "noir", ""), ("ZQ4", "Sphere Blue Pearl", "bleu", ""),
    ]),
    "e_vitara": ([Cible("e Vitara", "YY8")], "Suzuki_e_VITARA_Prijs-specificatielijst_jan2026_bijgewerkt_per_15dec2025.pdf",
                 "Suzuki e VITARA prijzen per 1 januari 2026", 2026, [
        ("ZHJ", "Arctic White Pearl", "blanc_nacre", "Bicolore toit Bluish Black Pearl : E5G (Style)."),
        ("WBH", "Celestial Blue Pearl Metallic", "bleu", ""),
        ("WBF", "Grandeur Grey Pearl Metallic", "gris", "Bicolore toit Bluish Black Pearl : FFZ (Style)."),
        ("WB3", "Bluish Black Pearl", "noir", ""),
        ("WA1", "Land Breeze Green Pearl Metallic", "vert", "Bicolore toit Bluish Black Pearl : FDC (Style)."),
        ("WBE", "Splendid Silver Pearl Metallic", "argent", "Bicolore toit Bluish Black Pearl : E85 (Style)."),
        ("E86", "Opulent Red Pearl Metallic / toit Bluish Black Pearl", "rouge", "Bicolore seulement (Style)."),
    ]),
    "swift": ([Cible("Swift", "AZH")], "Suzuki_Swift_Voorraadmodellen_Prijs-specificatieslijst_mrt2026.pdf",
              "Suzuki Swift voorraadmodellen prijzen per 1 maart 2026", 2026, [
        ("ZMV", "Super Black Pearl", "noir", ""),
        ("ZWP", "Burning Red Pearl Metallic", "rouge", "Teinte « 3-laags / premium »."),
    ]),
}

# --- Extension 2000+ (décembre 2026) : listes Suzuki Nederland plus anciennes ou d'autres modèles ---------------
LISTES.update({
    "ignis_mf": ([Cible("Ignis", "MF", "1")], "Suzuki_Ignis_prijs-specificatielijst_per1mrt2024_bijgewerkt_per1juli2024_j3ZyujZ.pdf",
                 "Prijs- en specificatielijst Suzuki Ignis per 1 maart 2024, bijgewerkt per 1 juli 2024", 2024, [
        ("ZYL", "Caravan Ivory Pearl Metallic", "creme", ""), ("ZZL", "Tough Khaki Pearl Metallic", "vert_olive", ""),
        ("ZVR", "Pure White Pearl", "blanc_nacre", ""), ("ZNC", "Premium Silver Metallic", "argent", ""),
        ("ZMV", "Super Black Pearl", "noir", "Bicolore : DWY."), ("ZWP", "Burning Red Pearl Metallic", "rouge", "Bicolore : DWZ."),
        ("ZWD", "Flame Orange Pearl Metallic", "orange", "Teinte de série ; bicolore : CA1."),
        ("ZWG", "Speedy Blue Metallic", "bleu", "Bicolore : D7Z."), ("ZMW", "Mineral Gray Metallic", "gris", "Bicolore : CFK."),
    ]),
    "jimny_jb74": ([Cible("Jimny", "JB74", "1")], "Suzuki_Jimny_specificatieprijslijst_prijzen_per_26_sept_2022_bijgewerkt_per_26_NgHjLhw.pdf",
                   "Specificatieprijslijst Suzuki Jimny, prijzen per 26 september 2022", 2022, [
        ("26U", "White", "blanc", "Teinte de série."), ("ZVL", "Medium Gray", "gris", ""),
        ("Z2S", "Silky Silver Metallic", "argent", ""), ("ZZC", "Jungle Green", "vert_olive", ""),
        ("ZVR", "Pure White Pearl", "blanc_nacre", ""), ("ZJ3", "Blueish Black Pearl", "noir", ""),
        ("CZW", "Brisk Blue Metallic", "bleu", "Uniquement en bicolore, toit Blueish Black Pearl (code bicolore)."),
        ("2BW", "Chiffon Ivory Metallic", "creme", "Uniquement en bicolore, toit Blueish Black Pearl (code bicolore)."),
        ("DG5", "Kinetic Yellow", "jaune", "Uniquement en bicolore, toit Blueish Black Pearl (code bicolore)."),
    ]),
    "swace": ([Cible("Swace", "E210", "1")], "Suzuki_Swace_prijs-specificatielijst_per1jan2025_bijgewerkt_per16dec2024.pdf",
              "Prijs- en specificatielijst Suzuki Swace per 1 januari 2025, bijgewerkt per 16 december 2024", 2025, [
        ("040", "Super White", "blanc", "Teinte de série."), ("089", "Platinum White Pearl Metallic", "blanc_nacre", ""),
        ("1J6", "Precious Silver", "argent", "Teinte métallisée (option payante)."), ("6X1", "Oxide Bronze Metallic", "bronze", ""),
        ("8X8", "Dark Blue Mica", "bleu_fonce", ""), ("1L0", "Silver Metallic", "argent", ""), ("209", "Black Mica", "noir", ""),
    ]),
    "across": ([Cible("Across", "AXAH54", "1")], "Suzuki_Across_prijs-specificatielijst_per10okt2024_bijgewerkt_per1nov2024_K.pdf",
               "Prijs- en specificatielijst Suzuki Across per 10 oktober 2024, bijgewerkt per 1 november 2024", 2024, [
        ("089", "Platinum White Pearl Metallic", "blanc_nacre", ""), ("1G3", "Gray Metallic", "gris", "Sans supplément."),
        ("3T3", "Sensual Red Mica", "rouge", ""), ("1D6", "Silver Metallic", "argent", "Sans supplément."),
        ("218", "Attitude Black Mica", "noir", "Sans supplément."), ("8X8", "Dark Blue Mica", "bleu_fonce", "Sans supplément."),
    ]),
})

_BI = "Uniquement en bicolore, toit Cosmic Black Pearl Metallic (code bicolore)."
LISTES.update({
    "swift_az": ([Cible("Swift", "AZ", "1")], "Suzuki_Swift_specificatieprijslijst_feb2021.pdf",
                 "Specificatieprijslijst Suzuki Swift per 1 februari 2021", 2021, [
        ("ZNB", "Fervent Red", "rouge", "De série en Comfort, Select et Style ; pas sur Sport."),
        ("ZVR", "Pure White Pearl Metallic", "blanc_nacre", ""), ("ZMV", "Super Black Pearl Metallic", "noir", ""),
        ("ZWG", "Speedy Blue Metallic", "bleu", "Bicolore toit noir : C7R."), ("ZMW", "Mineral Gray Metallic", "gris", ""),
        ("ZNC", "Premium Silver Metallic", "argent", ""), ("ZWP", "Burning Red Pearl Metallic", "rouge", "Bicolore toit noir : D7Z."),
        ("ZFT", "Champion Yellow", "jaune", "Swift Sport seulement."),
        ("D8A", "Rush Yellow Metallic", "jaune", "Uniquement en bicolore, toit Premium Silver Metallic (code bicolore)."),
        ("CFK", "Flame Orange Pearl Metallic", "orange", "Uniquement en bicolore, toit Super Black Pearl Metallic (code bicolore)."),
    ]),
    "vitara_ly1": ([Cible("Vitara", "LY", "1")], "Suzuki_Vitara_specificatieprijslijst_jan2021.pdf",
                   "Specificatieprijslijst Suzuki Vitara per 1 januari 2021", 2021, [
        ("26U", "White", "blanc", "Teinte de série."), ("ZCE", "Cosmic Black Pearl Metallic", "noir", ""),
        ("ZCC", "Silky Silver 2 Metallic", "argent", ""), ("ZCF", "Bright Red 5", "rouge", "Bicolore toit noir : A9H."),
        ("ZCD", "Galactic Gray Metallic", "gris", "Bicolore toit noir : A9G."), ("ZNL", "Cool White Pearl Metallic", "blanc_nacre", ""),
        ("DBH", "Solar Yellow Pearl Metallic", "jaune", _BI), ("A9L", "Atlantis Turquoise Pearl Metallic", "turquoise", _BI),
        ("A9N", "Savanna Ivory Metallic", "creme", _BI), ("DBF", "Ice Grayish Blue Metallic", "bleu_clair", _BI),
    ]),
    "scross_jy1": ([Cible("S-Cross", "JY", "1")], "Suzuki_SCross_specificatieprijslijst_jan2021.pdf",
                   "Specificatieprijslijst Suzuki S-Cross per 1 januari 2021, bijgewerkt per 15 december 2020", 2021, [
        ("26U", "White", "blanc", "Teinte de série."), ("ZQ6", "Mineral Gray Metallic 3", "gris", ""),
        ("ZQ4", "Sphere Blue Pearl Metallic", "bleu", ""), ("ZCC", "Silky Silver Metallic 2", "argent", ""),
        ("ZNL", "Cool White Pearl Metallic", "blanc_nacre", ""), ("ZQ3", "Canyon Brown Pearl Metallic", "marron", ""),
        ("ZCD", "Galactic Gray Metallic", "gris", ""), ("ZCE", "Cosmic Black Pearl Metallic", "noir", ""),
        ("ZQ5", "Energetic Red Pearl Metallic", "rouge", ""),
    ]),
})

# --- Archives Suzuki Nederland (générations précédentes, 2016-2018) ---
LISTES.update({
    "swift_fz": ([Cible("Swift", "FZ", "1")], "Suzuki_Swift-specificatieprijslijst_1jan2016.pdf",
                 "Specificaties, uitrusting, prijslijst Suzuki Swift per 1 januari 2016", 2016, [
        ("26U", "Superior White", "blanc", "Pas en Bandit, Style ni Sport."), ("ZCF", "Bright Red 5", "rouge", "Pas en Style ni Sport."),
        ("ZCC", "Silky Silver Metallic", "argent", "Pas en Style ni Sport."), ("ZCD", "Galactic Gray Metallic", "gris", "Pas en Style."),
        ("ZCE", "Cosmic Black Pearl Metallic", "noir", "Bicolore (Exclusive) : A1Q."), ("ZNL", "Cool White Pearl Metallic", "blanc_nacre", ""),
        ("ZQP", "Horizon Orange Metallic", "orange", "Bandit seulement."), ("ZUC", "Bison Brown Pearl Metallic", "marron", "Style seulement."),
        ("ZUM", "Boost Blue Pearl Metallic", "bleu", "Bicolore (Exclusive) : A7E ; pas en Style."),
        ("ZUR", "Amethyst Gray Metallic", "gris", "Style seulement."),
    ]),
    "celerio_lf": ([Cible("Celerio", "LF", "1")], "Suzuki_Celerio_specprijslijst_jan2018.pdf",
                   "Specificaties, uitrusting, prijslijst Suzuki Celerio per 1 januari 2018", 2018, [
        ("ZQH", "Superior White 2", "blanc", "Teinte de série."), ("ZTS", "Star Silver Metallic 4", "argent", ""),
        ("ZTT", "Super Black Pearl Metallic 2", "noir", ""), ("ZTU", "Mineral Gray Metallic 2", "gris", ""),
        ("ZTW", "Alblaze Red Pearl Metallic 3", "rouge", ""), ("ZQE", "Cerulean Blue Pearl Metallic 2", "bleu", ""),
    ]),
    "baleno_ew": ([Cible("Baleno", "EW", "1")], "Suzuki_Baleno_specprijslijst_apr2018.pdf",
                  "Specificaties, uitrusting, prijslijst Suzuki Baleno per 16 april 2018", 2018, [
        ("26U", "Superior White", "blanc", ""), ("Z4Q", "Fire Red", "rouge", ""),
        ("Z9Q", "Ray Blue Pearl Metallic", "bleu", ""), ("ZAM", "Midnight Black Pearl Metallic", "noir", ""),
        ("ZHJ", "Arctic White Pearl Metallic", "blanc_nacre", ""), ("ZQS", "Premium Silver Metallic 3", "argent", ""),
        ("ZQT", "Urban Blue Pearl Metallic", "bleu_fonce", ""), ("ZNZ", "Glistening Gray Metallic", "gris", ""),
        ("ZTN", "Granite Gray Metallic", "gris_anthracite", ""),
    ]),
    "jimny_jb": ([Cible("Jimny", "JB", "1")], "Suzuki_Jimny-specificatieprijslijst_nov2016.pdf",
                 "Specificaties, uitrusting, prijslijst Suzuki Jimny per 1 november 2016 ; seules les teintes métallisées sont lisibles", 2016, [
        ("ZVC", "Premium Silver Metallic", "argent", ""), ("ZJ3", "Bluish Black Pearl Metallic", "noir", ""),
        ("ZVD", "Khaki Metallic", "vert_olive", ""),
    ]),
})

_SPL = "Code déduit des combinaisons teinte + sellerie imprimées (ex. « ZNLB » = ZNL + intérieur B), dans l'ordre des noms."
LISTES.update({
    "sx4_gy": ([Cible("SX4", "GY", "1")], "Suzuki_SX4-specsprijslijst_april12016.pdf",
               "Specificaties, uitrusting, prijslijst Suzuki SX4 per 15 april 2012", 2012, [
        ("ZNL", "Cool White Pearl Metallic", "blanc_nacre", "Pas en Executive."), ("ZCE", "Cosmic Black Pearl Metallic", "noir", ""),
        ("ZCC", "Silky Silver Metallic 2", "argent", ""), ("ZCD", "Galactic Gray Metallic", "gris", ""),
        ("ZCF", "Bright Red 5", "rouge", ""), ("ZCG", "Kashmir Blue Pearl Metallic", "bleu", "Pas en Executive."),
        ("ZFS", "Sunlight Copper Pearl Metallic", "bronze", "Pas en Executive."), ("26U", "Superior White", "blanc", ""),
    ]),
    "splash_ex": ([Cible("Splash", "EX", "1")], "Suzuki-Splash-specsprijslijst_jan2014.pdf",
                  "Specificaties, uitrusting, prijslijst Suzuki Splash per januari 2014", 2014, [
        ("ZNL", "Cool White Pearl Metallic", "blanc_nacre", _SPL), ("26U", "Superior White", "blanc", _SPL),
        ("ZCC", "Silky Silver 2 Metallic", "argent", _SPL), ("ZCD", "Galactic Gray Metallic", "gris", _SPL),
        ("ZCE", "Cosmic Black Pearl Metallic", "noir", _SPL), ("ZCF", "Bright Red 5", "rouge", _SPL),
        ("ZDQ", "Sparkling Blue Metallic", "bleu", _SPL), ("ZUC", "Bison Brown Pearl Metallic", "marron", _SPL),
        ("ZRM", "Smokey Green Metallic", "vert", _SPL),
    ]),
})

# Finitions imposées quand le nom imprimé ne les dit pas (liste Swace : « Precious Silver » vendue comme métallisée).
FIN_FORCEE = {("1J6", "Precious Silver"): "metallisee"}

COULEURS = [
    Couleur("Suzuki", code, nom, teinte, FIN_FORCEE.get((code, nom), finition(nom)), cibles, NL.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Suzuki Nederland).", rem) if x))
    for cle, (cibles, fichier, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, rem in lignes
]

# --- Brochure Suzuki Swift Australie (réf. 99999-SWIFT-001, non datée ; classée 2006 par xr793.com qui en publie la copie) ---
_SW_AU = "Brochure Suzuki Swift Australie, réf. 99999-SWIFT-001, non datée (copie publiée par xr793.com) ; finition d'après le nom, pas de code imprimé."
COULEURS += [
    Couleur("Suzuki", "", nom, teinte, fin, [Cible("Swift", "RS", "1")], "https://xr793.com/wp-content/uploads/2023/07/2006-Suzuki-Swift-AUS.pdf",
            annees=(2005, None), remarques=_SW_AU)
    for nom, teinte, fin in [
        ("Bluish Black Metallic", "noir", "metallisee"), ("Pearl White", "blanc_nacre", "nacree"),
        ("Silky Silver Metallic", "argent", "metallisee"), ("Pearl Red Metallic", "rouge", "nacree"),
        ("Kashmir Blue Metallic", "bleu", "metallisee"), ("Garnet Orange Metallic", "orange", "metallisee"),
        ("Lavender Metallic", "violet", "metallisee"), ("Azure Grey Metallic", "gris", "metallisee"),
    ]
]
