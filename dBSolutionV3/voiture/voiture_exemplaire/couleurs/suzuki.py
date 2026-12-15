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
    if "metallic" in n:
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

COULEURS = [
    Couleur("Suzuki", code, nom, teinte, finition(nom), cibles, NL.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Suzuki Nederland).", rem) if x))
    for cle, (cibles, fichier, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, rem in lignes
]
