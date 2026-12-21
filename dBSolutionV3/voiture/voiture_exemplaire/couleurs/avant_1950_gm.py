# -*- coding: utf-8 -*-
"""
General Motors 1941-1948 (Chevrolet, Buick, Oldsmobile, Pontiac) : nuanciers DuPont d'époque (« DUCO » laque,
« DULUX » émail) recopiés par uniquecarsandparts.com.au, une page par année (colour_swatch_chevrolet_<année> et
colour_swatch_gm_<année>). Le code repris est le numéro DUCO (retouche DuPont) ; GM n'imprimait qu'un numéro de
combinaison sur la plaque de caisse. Source non officielle : tout est marqué « à vérifier ».
Rattachement : une teinte publiée pour une année va aux phases de la marque dont les années couvrent cette année.
Teinte CarsCosts déduite du nom anglais (même classement que avant_1980_marques).
"""
from . import Cible, Couleur
from .avant_1980_marques import _teinte

_URL = "https://uniquecarsandparts.com.au/colour_swatch_{}"
_VERIF = "Source non officielle (nuancier DuPont recopié par uniquecarsandparts.com.au) : à vérifier."

# marque : (cibles avec années), {année : (page, [(nom, DUCO)])}
DONNEES = {
    "Chevrolet": ([("Special Deluxe", "1941", 1941, 1948)], {
        1941: ("chevrolet_1941", [("Nassak Gray", "246-6518"), ("Indian Suntan Metallic", "202-32188"),
               ("Admiral Green Metallic", "202-32515-G"), ("Marine Blue Metallic", "202-32527"),
               ("Cruiser Gray Metallic", "202-32552"), ("Ruby Maroon Metallic", "202-33042-M"),
               ("Banner Beige Metallic", "202-36043"), ("Cimarron Green Metallic", "202-36112-G"),
               ("Squadron Gray Metallic", "202-36329"), ("Constitution Blue Metallic", "202-36487"),
               ("Cameo Cream", "246-37871"), ("Maple Brown Metallic", "202-53255"), ("Santone Metallic", "202-53261"),
               ("Kingston Gray", "246-53332"), ("Ridge Green Metallic", "202-53334")]),
        1942: ("chevrolet_1942", [("Martial Maroon Metallic", "202-33039-M"), ("Fortress Gray", "246-34411"),
               ("Fleet Blue Metallic", "202-36566"), ("Ensign Blue Metallic", "202-36863"), ("Scout Brown", "246-50964"),
               ("Sport Beige", "246-51737"), ("Volunteer Green Metallic", "202-52195"), ("Maple Brown Metallic", "202-53255"),
               ("Santone Beige Metallic", "202-53261"), ("Torpedo Gray", "246-53332"), ("Chevron Gray Metallic", "202-53476"),
               ("Sea Foam Green", "246-54118-G"), ("Wing Blue", "246-54123")]),
        1946: ("chevrolet_1946", [("Martial Maroon Metallic", "202-33039-M"), ("Fleet Blue Metallic", "202-36566"),
               ("Ensign Blue Metallic", "202-36863"), ("Scout Brown", "246-50964"), ("Sport Beige", "246-51737"),
               ("Volunteer Green Metallic", "202-52195"), ("Sea Foam Green", "246-54118-G"), ("Wing Blue", "246-54123")]),
        1948: ("gm_1948", [("Liveoak Green Metallic", "202-36777"), ("Dove Gray Metallic", "202-39112"),
               ("Oxford Maroon Metallic", "202-39638-M"), ("Satin Green", "246-39814"), ("Lake Como Blue Metallic", "202-54041"),
               ("Battleship Gray Metallic", "202-54791"), ("Silver Gray Green Metallic", "202-55015"),
               ("Marsh Brown Metallic", "202-55021"), ("Mayland Black", "246-2048")]),
    }),
    "Buick": ([("Century", "1936", 1936, 1942), ("Roadmaster", "1936", 1936, 1942), ("Special", "1936", 1936, 1942),
               ("Roadmaster", "1946", 1946, 1948), ("Special", "1946", 1946, 1948)], {
        1941: ("gm_1941", [("Rainier Blue", "246-5218"), ("Titian Maroon", "246-33031-M"), ("Royal Maroon Metallic", "202-33039-M"),
               ("Lancaster Gray Metallic", "202-36259"), ("Yakima Gray Metallic", "202-36343"), ("Chenanga Gray Metallic", "202-36381"),
               ("Cedar Green", "246-50667"), ("Mermaid Green", "246-50902"), ("Touquet Beige", "246-51125"), ("Verde Green", "246-51252"),
               ("Nightshade Blue Metallic", "202-51568"), ("Permanent Red", "246-51823-M"), ("Sienna Rust", "246-53293"),
               ("Ridge Green Metallic", "202-53334"), ("English Green", "246-53406"), ("Ludington Green", "246-53407"),
               ("Silver French Gray Metallic", "202-53413"), ("Monterey Blue Metallic", "202-53419"), ("Pearl Gray Metallic", "202-53776")]),
        1942: ("gm_1942", [("Rainier Blue", "246-5218"), ("Royal Maroon Metallic", "202-33039-M"), ("River Mist Gray", "246-34411"),
               ("Lancaster Gray Metallic", "202-36259"), ("Yakima Gray Metallic", "202-36343"), ("Chenanga Gray Metallic", "202-36381"),
               ("Honolulu Blue Metallic", "202-36876"), ("Folkstone Beige", "246-51075"), ("Sequoia Gray", "246-51123"),
               ("Verde Green", "246-51252"), ("Nightshade Blue Metallic", "202-51568"), ("Permanent Red", "246-51823-M"),
               ("English Green", "246-53406"), ("Ludington Green", "246-53407"), ("Silver French Gray Metallic", "202-53413"),
               ("Dusty Gray", "246-53904"), ("Salt Lake Green", "246-54144-G"), ("Ridge Green", "246-54152"),
               ("Pearl Gray Metallic", "202-54184")]),
        1946: ("gm_1946", [("Royal Maroon Metallic", "202-33039-M"), ("River Mist Gray", "246-34411"),
               ("Canterbury Blue Metallic", "202-39275"), ("Sherwood Green Metallic", "202-39393-G"),
               ("Brunswick Green Metallic", "202-39412"), ("Verde Green", "246-51252"), ("Nightshade Blue Metallic", "202-51568"),
               ("Sequoia Cream", "246-52881"), ("Dusty Gray", "246-53904"), ("Lehigh Gray Metallic", "202-54613")]),
        1948: ("gm_1948", [("Royal Maroon Metallic", "202-33039"), ("Aztec Green Metallic", "202-36169"),
               ("Calvert Blue Metallic", "202-36313"), ("Allandale Green Metallic", "202-36721"), ("Honolulu Blue Metallic", "202-36876"),
               ("Nickel Gray Metallic", "202-39111"), ("Regency Blue Metallic", "202-39286"), ("Verde Green", "246-51252"),
               ("Sequoia Cream", "246-52881"), ("Cumulus Gray", "246-55066")]),
    }),
    "Oldsmobile": ([("98", "1941", 1941, 1948), ("Special 66", "1941", 1941, 1948)], {
        1942: ("gm_1942", [("Garnet Red Metallic", "202-33039-M"), ("Condor Gray", "246-34411"), ("Hurricane Blue", "246-34841"),
               ("Darien Blue Metallic", "202-34846"), ("New Ivory", "246-50963"), ("Granada Brown", "246-50964"),
               ("Warwick Tan", "202-53033"), ("Ambassador Red Metallic", "202-53903-M"), ("Eagle Gray", "246-53904"),
               ("Slate Green Metallic", "202-53906-G"), ("Forest Green Metallic", "202-53908-G"), ("Sea Foam Green", "202-53915"),
               ("Swift Blue Metallic", "202-53919"), ("Marine Blue Metallic", "202-53921")]),
        1946: ("gm_1946", [("Garnet Red Metallic", "202-33039-M"), ("Pawnee Beige Metallic", "202-34852"),
               ("Tunis Blue Metallic", "202-36627"), ("New Ivory", "246-50963"), ("Nightshade Blue Metallic", "202-51568"),
               ("Eagle Gray", "246-53904"), ("Slate Green Metallic", "202-53906-G"), ("Forest Green Metallic", "202-53908-G"),
               ("Sea Foam Green Metallic", "202-53915"), ("Pacific Blue Metallic", "202-53919"), ("Channel Gray", "246-54557"),
               ("Ambassador Red Metallic", "202-53903-M")]),
        1948: ("gm_1948", [("Tawnee Buff", "246-39865"), ("Nightshade Blue Metallic", "202-51568"), ("Praline Brown Metallic", "202-51572"),
               ("Ambassador Red Metallic", "202-53903-M"), ("Saxon Gray Metallic", "202-54868"), ("Chariot Red", "246-54869-M"),
               ("Denmark Blue Metallic", "202-55009"), ("Garnet Red Metallic", "202-55104-M"), ("Nankeen Cream", "246-5265"),
               ("Ivy Green Metallic", "202-34851-G"), ("Cayuga Blue Metallic", "202-36323"), ("Dawn Gray Metallic", "202-39011"),
               ("Alpine Green Metalli-Chrome", "260-39335-K"), ("Norway Green", "246-39814")]),
    }),
    "Pontiac": ([("Torpedo", "Torpedo", 1940, 1948)], {
        1942: ("gm_1942", [("Rosewood Beige", "246-1145"), ("Milori Green", "246-3121"), ("Cinnebar Red", "246-4332"),
               ("Caliente Green", "246-9993"), ("Parma Wine Metallic", "202-33039-M"), ("Harbor Gray", "246-34446"),
               ("Lucian Gray", "246-34512"), ("Beaver Head Brown Metallic", "202-36012"), ("Skipper Blue Metallic", "202-36508"),
               ("Mermaid Green", "246-50902"), ("Regency Blue Metallic", "202-52787"), ("Beverly Gray Metallic", "202-54037"),
               ("Radnor Beige", "246-54154"), ("Rochelle Blue", "246-54156"), ("Casino Gray", "246-54159"),
               ("Pearl Gray Metallic", "202-54184")]),
        1946: ("gm_1946", [("Catalina Cream", "246-7935"), ("Asbury Green Metallic", "202-30940-G"), ("Burbank Green Metallic", "202-30950-G"),
               ("Parma Wine Metallic", "202-33039-M"), ("Smoked Pearl Metallic", "202-39023"), ("Mariner Blue Metallic", "202-52787"),
               ("Cairo Cream", "246-52881"), ("Silver Wing Gray Metallic", "202-54037")]),
        1948: ("gm_1948", [("Parma Wine Metallic", "202-33042-M"), ("Genesee Green Metallic", "202-36169-G"),
               ("Blue Lake Blue Metallic", "202-36628"), ("Frances Ivory", "246-39837"), ("Rio Red", "246-39896-M"),
               ("Oyster Gray", "246-51114"), ("Volunteer Green Metallic", "202-52195"), ("Mariner Blue Metallic", "202-52787"),
               ("Belgian Gray Metallic", "202-55032")]),
    }),
}


def _construire():
    out = []
    for marque, (cibles, annees) in DONNEES.items():
        fus = {}
        for annee, (page, lignes) in sorted(annees.items()):
            for nom, duco in lignes:
                f = fus.setdefault((nom, duco), [annee, annee, []])
                f[0], f[1] = min(f[0], annee), max(f[1], annee)
                if page not in f[2]:
                    f[2].append(page)
        for (nom, duco), (a, b, pages) in fus.items():
            cs = [Cible(mo, ge) for mo, ge, d, f in cibles if d <= b and (f is None or f >= a)]
            if not cs:
                continue
            out.append(Couleur(marque, duco, nom, _teinte(nom), "metallisee" if "metall" in nom.lower() else "non_precisee",
                               cs, _URL.format(pages[0]), annees=(a, b),
                               remarques="Nuancier DuPont " + ", ".join(str(x) for x in sorted({y for y, (p, l) in annees.items() if (nom, duco) in l})) +
                                         " ; code DUCO (retouche DuPont), pas de code usine GM.",
                               a_verifier=[_VERIF]))
    return out


COULEURS = _construire()
