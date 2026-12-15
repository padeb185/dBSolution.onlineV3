# -*- coding: utf-8 -*-
"""
Ford — « Order Guides » officiels de Ford Motor Company (marché nord-américain), section des peintures extérieures
(nom et code à deux caractères), publiés sur media.ford.com et fromtheroad.ford.com ; relus en décembre 2026.
Ford indique que ces guides donnent le nom et le code couleur des peintures.
Millésimes repris : Mustang 2019 et 2024-2026, Ranger 2024-2026, Bronco 2024-2026, Maverick 2025-2026,
Explorer 2025-2026, Bronco Sport, Escape, Expedition et F-150 2025. Les autres guides ne sont pas accessibles.
Rapprochement avec le référentiel : Mustang 2019 → S550 phase 2, 2024+ → S650 ; Ranger → P703 ; Bronco → U725 ;
Maverick → P758 ; Explorer → U625 ; Bronco Sport → CX430 ; Escape → C482 ; Expedition → U553 (le millésime 2025
renouvelé est rattaché à la seule génération du référentiel, à vérifier) ; F-150 → P702 (teintes « fleet » comprises).
Le code A3 est publié « Space White Metallic » (Maverick, Explorer, F-150) et « Space Silver Metallic » (Escape,
Expedition) : nom à vérifier. Finition : Tri-coat → tricouche ; Metallic → métallisée ; sinon non précisée
(Magnetic, Kona Blue, Ingot Silver et Dark Highland Green sont indiqués « metallic » par le guide 2019).
"""
from . import Cible, Couleur

URL = "https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/{a}/order-guides/{a}_Ford_{m}_Order_Guide.pdf"
MUSTANG_2019 = "https://media.ford.com/content/dam/fordmedia/North%20America/US/product/2019/mustang/2019-Mustang-Order-Guide.pdf"

# groupe : (nom de fichier du guide, {millésime: cible}, {millésime: codes})
GUIDES = {
    "Mustang": ({2019: Cible("Mustang", "S550", "2"), **{a: Cible("Mustang", "S650") for a in (2024, 2025, 2026)}}, {
        2019: "AJ B5 E7 G1 J7 L6 NL PQ RR UX YZ",
        2024: "AE B3 D4 G1 HY JS M7 K1 RH PQ YZ E1",
        2025: "AE B7 G1 JS M7 K1 DT PQ YZ E1 N4",
        2026: "B2 DR DT NL PQ K1 E1 M7 YZ G1",
    }),
    "Ranger": ({a: Cible("Ranger", "P703") for a in (2024, 2025, 2026)}, {
        2024: "G4 NE M7 EA JS YZ G1 DB E7",
        2025: "G4 M7 T9 YZ RR G1 VA E7 DB",
        2026: "DR M7 VA T9 YZ RR G1 E7 DB",
    }),
    "Bronco": ({a: Cible("Bronco", "U725") for a in (2024, 2025, 2026)}, {
        2024: "EA E7 FA G1 G4 JS M7 NE PQ YZ DB CW S6 KY",
        2025: "E7 FA G4 RR T9 VA G1 M7 YZ DB CW",
        2026: "DR E7 G1 NL RR T9 VA YZ DB N4",
    }),
    "Maverick": ({a: Cible("Maverick", "P758") for a in (2025, 2026)}, {
        2025: "G4 M7 FA YZ G1 A3 RR VA E7",
        2026: "G4 M7 CW NL YZ RR G1 A3 E7",
    }),
    "Explorer": ({a: Cible("Explorer", "U625") for a in (2025, 2026)}, {
        2025: "A3 AZ D4 K1 M7 UM YZ",
        2026: "UM M7 T9 YZ D4 A3 AZ K1",
    }),
    "Bronco_Sport": ({2025: Cible("Bronco Sport", "CX430")}, {2025: "E7 FA G1 G4 M7 RR VA YZ CW"}),
    "Escape": ({2025: Cible("Escape", "C482")}, {2025: "UM M7 YZ D4 A3 AZ K1"}),
    "Expedition": ({2025: Cible("Expedition", "U553")}, {2025: "UM HY R7 YZ A3 AZ C8 FC"}),
    "F-150": ({2025: Cible("F-150", "P702")}, {2025: "UM HX B3 M7 JS YZ T9 D4 A3 AZ GR MB B1 E4 AT"}),
}

# code : (nom, autres noms publiés, teinte CarsCosts)
NOMS = {
    "YZ": ("Oxford White", "", "blanc"), "N4": ("Wimbledon White", "", "blanc"),
    "AZ": ("Star White Metallic Tri-Coat", "", "blanc_nacre"),
    "A3": ("Space White Metallic", "Space Silver Metallic", "autre"),
    "UX": ("Ingot Silver", "", "argent"), "JS": ("Iconic Silver Metallic", "", "argent"),
    "J7": ("Magnetic", "", "gris_anthracite"), "M7": ("Carbonized Gray Metallic", "", "gris_anthracite"),
    "HY": ("Dark Matter Gray Metallic", "", "gris_anthracite"), "DR": ("Avalanche Gray", "Avalanche", "gris_clair"),
    "G4": ("Azure Gray Metallic Tri-Coat", "", "gris"), "NE": ("Cactus Gray", "", "gris"),
    "T9": ("Marsh Gray", "", "gris"), "R7": ("Glacier Gray Metallic Tri-Coat", "", "gris_clair"),
    "G1": ("Shadow Black", "", "noir"), "UM": ("Agate Black Metallic", "", "noir"),
    "E7": ("Velocity Blue Metallic", "Velocity Blue", "bleu"), "AE": ("Grabber Blue Metallic", "", "bleu"),
    "B3": ("Atlas Blue Metallic", "", "bleu"), "K1": ("Vapor Blue Metallic", "", "bleu_clair"),
    "E1": ("Blue Ember Metallic", "", "bleu"), "B2": ("Adriatic Blue Metallic", "", "bleu"),
    "L6": ("Kona Blue", "", "bleu_fonce"), "HX": ("Antimatter Blue Metallic", "", "bleu_fonce"),
    "C8": ("Stone Blue Metallic", "", "bleu"), "KY": ("Peak Blue", "", "bleu"),
    "CW": ("Robin's Egg Blue", "Light Blue", "bleu_clair"),
    "AJ": ("Need for Green", "", "vert"), "B5": ("Dark Highland Green", "", "vert_bouteille"),
    "FA": ("Eruption Green Metallic", "Eruption Green", "vert"), "DB": ("Shelter Green Metallic", "", "vert_olive"),
    "FC": ("Wild Green", "", "vert"), "GR": ("Green", "", "vert"),
    "PQ": ("Race Red", "", "rouge"), "RR": ("Ruby Red Metallic Tinted Clearcoat", "", "rouge_fonce"),
    "D4": ("Rapid Red Metallic Tinted Clearcoat", "", "rouge"),
    "EA": ("Hot Pepper Red Metallic Tinted Clearcoat", "", "rouge"), "E4": ("Vermillion Red", "", "rouge"),
    "DT": ("Molten Magenta Metallic Tri-Coat", "Molten Magenta Metallic Tinted Clearcoat", "rose"),
    "NL": ("Orange Fury Metallic Tri-Coat", "", "orange"), "MB": ("Orange", "", "orange"),
    "RH": ("Yellow Splash Metallic Tri-Coat", "", "jaune"), "B7": ("Intense Lime Yellow Metallic", "", "jaune"),
    "B1": ("School Bus Yellow", "", "jaune"), "AT": ("Yellow", "", "jaune"),
    "VA": ("Desert Sand", "", "beige"), "S6": ("Yellowstone", "", "autre"),
}
METALLISEES_2019 = {"J7", "L6", "UX", "B5"}


def finition(code, nom):
    n = nom.lower()
    if "tri-coat" in n:
        return "tricouche"
    if "metallic" in n or code in METALLISEES_2019:
        return "metallisee"
    return "non_precisee"


def _source(groupe, annee):
    return MUSTANG_2019 if (groupe, annee) == ("Mustang", 2019) else URL.format(a=annee, m=groupe)


def _construire():
    vus = {}
    for groupe, (cibles, millesimes) in GUIDES.items():
        for annee, codes in sorted(millesimes.items()):
            cible = cibles[annee]
            for code in codes.split():
                e = vus.setdefault((groupe, cible.generation, code), {"annees": [], "cible": cible})
                e["annees"].append(annee)
    res = []
    for (groupe, _g, code), e in sorted(vus.items()):
        nom, autres, teinte = NOMS[code]
        annees = sorted(e["annees"])
        verif = []
        if code == "A3":
            verif.append("Code A3 publié sous deux noms (Space White Metallic / Space Silver Metallic).")
        if groupe == "Expedition":
            verif.append("Expedition 2025 renouvelé, rattaché à la génération U553 du référentiel.")
        res.append(Couleur("Ford", code, nom, teinte, finition(code, nom), [e["cible"]], _source(groupe, annees[-1]),
                           annees=(annees[0], annees[-1]), autres_noms=autres,
                           remarques="Millésimes US cités : " + ", ".join(str(a) for a in annees) + ".",
                           a_verifier=verif))
    return res


COULEURS = _construire()

# --- Ford Royaume-Uni : « Customer Ordering Guide and Price List » (media.ford.com, copies tierces) et brochure 2005 ---
_FF = {"U": "unie", "M": "metallisee", "N": "nacree", "S": "speciale"}
_CMAX15 = [("Blazer Blue", "bleu", "U", ""), ("Frozen White", "blanc", "U", "En supplément."), ("Deep Impact Blue", "bleu_fonce", "M", ""),
           ("Magnetic", "gris_anthracite", "M", ""), ("Guard", "vert_olive", "M", ""), ("Metalicious", "gris", "M", ""),
           ("Moondust Silver", "argent", "M", ""), ("Panther Black", "noir", "M", ""), ("Ruby Red", "rouge_fonce", "S", "« Special » (métallisée spéciale).")]
LISTES_UK = {
    "smax_cd539": ([Cible("S-Max", "CD539", "1")], "https://media.ford.com/content/dam/fordmedia/Europe/gb/2015/03/All%20New%20S-MAX%20Effective%201st%20April%202015%20-%20Customer.pdf",
                   "Customer Ordering Guide and Price List S-MAX UK, 1er avril 2015 (media.ford.com)", 2015, _CMAX15),
    "galaxy_cd539": ([Cible("Galaxy", "CD539", "1")], "https://media.ford.com/content/dam/fordmedia/Europe/gb/2015/05/Galaxy2015Pricelist.pdf",
                     "Customer Ordering Guide and Price List Galaxy UK, 1er mai 2015 (media.ford.com)", 2015, _CMAX15),
    "mondeo_cd391": ([Cible("Mondeo", "CD391", "1")], "https://www.autoevolution.com/pdf/news_attachements/2015-ford-mondeo-available-in-britain-from-20795-full-brochure-87170.pdf",
                     "Customer Ordering Guide and Price List Mondeo UK, 29 septembre 2014 (copie publiée par autoevolution.com)", 2014, [
        ("Blazer Blue", "bleu", "U", ""), ("Frozen White", "blanc", "U", "En supplément."), ("Deep Impact Blue", "bleu_fonce", "M", ""),
        ("Lunar Sky", "beige", "M", ""), ("Magnetic", "gris_anthracite", "M", ""), ("Tectonic Silver", "gris", "M", ""),
        ("Moondust Silver", "argent", "M", ""), ("Panther Black", "noir", "M", ""),
        ("Ruby Red", "rouge_fonce", "S", "« Special »."), ("White Platinum", "blanc_nacre", "S", "« Special »."),
    ]),
    "fiesta_mk6_2": ([Cible("Fiesta", "Mk6", "2")], "https://www.newtonnet.co.uk/fiesta/Fiesta%20Price%20List%20%28Sep%202013%29.pdf",
                     "Customer Ordering Guide and Price List Fiesta UK, septembre 2013 (copie publiée par un concessionnaire, newtonnet.co.uk) ;"
                     " disponibilité par série lue sur une grille mal alignée", 2013, [
        ("Blazer Blue", "bleu", "U", "Studio et Style."), ("Race Red", "rouge", "U", ""), ("Frozen White", "blanc", "U", ""),
        ("Copper Pulse", "marron", "M", "Zetec, Zetec S, Titanium et Titanium X."), ("Fashionista", "violet", "M", "Style, Zetec, Titanium et Titanium X."),
        ("Hot Mustard", "jaune", "M", "Zetec, Zetec S, Titanium et Titanium X."), ("Midnight Sky", "bleu_fonce", "M", ""), ("Moondust Silver", "argent", "M", ""),
        ("Deep Impact Blue", "bleu_fonce", "M", ""), ("Panther Black", "noir", "M", ""), ("Spirit Blue", "bleu", "M", "Fiesta ST seulement."),
        ("Candy Blue", "bleu", "N", "Zetec, Zetec S, Titanium et Titanium X."), ("Hot Magenta", "rose", "N", ""),
        ("Molten Orange", "orange", "N", "Fiesta ST seulement."),
    ]),
    "mondeo_cd132": ([Cible("Mondeo", "CD132", "1")], "https://issuu.com/mustaphamondeo/docs/ford_mondeo_2006",
                     "Brochure Ford Mondeo UK MY2005.5, mai 2005 (copie publiée sur issuu.com)", 2005, [
        ("Colorado Red", "rouge", "U", ""), ("Diamond White", "blanc", "U", ""), ("Deep Rosso Red", "rouge_fonce", "M", ""),
        ("Honour Green", "vert_bouteille", "M", ""), ("Ink Blue", "bleu_fonce", "M", ""), ("Machine Silver", "argent", "M", ""),
        ("Magnum Grey", "gris_anthracite", "M", ""), ("Octane Blue", "bleu", "M", ""), ("Panther Black", "noir", "M", ""),
    ]),
}
COULEURS += [
    Couleur("Ford", "", nom, teinte, _FF[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} ; noms anglais, sans code.", rem) if x))
    for cle, (cibles, src, libelle, annee, lignes) in LISTES_UK.items() for nom, teinte, f, rem in lignes
]
