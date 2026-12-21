# -*- coding: utf-8 -*-
"""
Modèles d'avant 1950 : couleurs d'origine relevées dans des références de clubs et d'historiens (sources non
officielles, autorisées par l'utilisateur), toutes marquées « à vérifier ».
  • Ford Model A (1927-1931) : tableau « Model A Paint Codes » du Model A Ford Club of America (MAFCA), tiré des
    « Model A Restoration Guidelines and Judging Standards » (MAFCA / MARC). Ford n'avait pas de code peinture
    usine : le code repris est le numéro de retouche DuPont, le numéro PPG est en remarque. Seules les teintes de
    caisse sont reprises (pas les filets, roues, moulures ni teintes de châssis).
  • Willys MB / Ford GPW (1941-1945) : peinture réglementaire de l'US Army « Lusterless Olive Drab » (No. 22
    puis No. 9 en 1942, plus tard No. 319 ; équivalent ultérieur FS 33070), d'après les fiches de couleurs militaires
    américaines (AK / armorama) et les restaurateurs (HMVF, Kaiser Willys). Les jeeps de l'US Navy ont reçu un gris-bleu.
  • Volkswagen Typ 82 Kübelwagen et Typ 166 Schwimmwagen : couleurs réglementaires de la Wehrmacht, Dunkelgrau
    RAL 7021 jusqu'en février 1943 puis Dunkelgelb (« nach Muster », enregistré RAL 7028), d'après les historiens
    du Kübelwagen (olgiati-in-paraguay.org) et des modélistes (armorama, miniatures.de).
  • Citroën 2CV (1949-1960) : teinte unique grise successive, codes Citroën AC, d'après le Méhari Club Cassis
    (historique des pièces de 2CV) et retro-design.fr.
"""
from . import Cible, Couleur

_VERIF = "Source non officielle (club ou historien de la marque) : à vérifier."

# --- Ford Model A ---
_MAFCA = "https://mafca.org/tqa_paint_codes.html"
_MA = [Cible("Model A (1927)", "Model A")]
# (nom, teinte, années (début, fin) ou None, DuPont, PPG)
_MODEL_A = [
    ("Andalusite Blue", "bleu", (1928, 1930), "G8592", "121"),
    ("Gunmetal Blue", "bleu_fonce", (1928, 1928), "DS151", "436"),
    ("Niagara Blue Light", "bleu", (1928, 1929), "BS047", ""),
    ("Niagara Blue Dark", "bleu", (1928, 1929), "BS048", ""),
    ("Duchess Blue", "bleu_fonce", (1928, 1929), "GS733", "123"),
    ("Chelsea Blue", "bleu", (1929, 1929), "GS724", "120"),
    ("Riviera Blue", "bleu", (1931, 1931), "BS215", "1013"),
    ("Lombard Blue", "bleu", (1931, 1931), "DS192", "1009"),
    ("Washington Blue", "bleu_fonce", (1931, 1931), "G8381", "1246"),
    ("Rose Beige", "beige", (1928, 1929), "DS086", "119"),
    ("Arabian Sand Light", "beige", (1928, 1928), "G8883", "432"),
    ("Arabian Sand Dark", "beige", (1928, 1929), "DS092", ""),
    ("Copra Drab", "beige", (1928, 1931), "DS094", "440"),
    ("Chicle Drab", "beige", (1930, 1931), "B8854", "91"),
    ("Thorne Brown", "marron", (1929, 1931), "L8815", "283"),
    ("Moleskin Brown", "marron", (1929, 1930), "DS079", "544"),
    ("Seal Brown", "marron", (1928, 1930), "DS080", "118"),
    ("Stone Brown", "marron", (1928, 1929), "TS239", "1016"),
    ("Stone Gray Deep", "gris", (1931, 1931), "DS024", "1015"),
    ("Dawn Gray Dark", "gris", None, "55134", ""),
    ("Dawn Gray Light", "gris_clair", None, "DS130", ""),
    ("Bonnie Gray", "gris", (1929, 1929), "DS149", "116"),
    ("Elkpoint Green", "vert_bouteille", (1929, 1931), "DS127", "543"),
    ("Vagabond Green", "vert", (1929, 1929), "GS575", "122"),
    ("Valley Green", "vert", (1928, 1929), "GS380", "161"),
    ("Balsam Green", "vert", (1929, 1929), "GS286", "124"),
    ("Rock Moss Green", "vert_olive", (1929, 1929), "L8621", "117"),
    ("Kewanee Green", "vert", None, "DS118", "546"),
    ("Blue Rock Green", "vert", (1931, 1931), "GS656", ""),
    ("Brewster Green", "vert_bouteille", None, "DS128", "1247"),
    ("Ford Maroon", "rouge_fonce", (1930, 1931), "DS056", "1011"),
    ("Ford Maroon Medium", "rouge_fonce", (1931, 1931), "DS064", ""),
    ("Bronson Yellow", "jaune", (1929, 1931), "C8067", "545"),
    ("Old Ivory", "creme", (1928, 1928), "43353", "295"),
    ("Medium Cream", "creme", (1929, 1929), "B8521", "125"),
    ("Black", "noir", None, "", ""),
]
COULEURS = [
    Couleur("Ford USA", dupont, nom, teinte, "non_precisee", _MA, _MAFCA, annees=annees or (None, None),
            remarques=("Tableau MAFCA (d'après les Model A Restoration Guidelines and Judging Standards) ; pas de code usine "
                       "Ford : code de retouche DuPont" + (f", PPG {ppg}" if ppg else "") + ". La teinte dépendait de la "
                       "carrosserie (voir les Judging Standards).") if dupont else
                      "Noir proposé sur certaines carrosseries (Judging Standards MAFCA) ; aucun code.",
            a_verifier=[_VERIF])
    for nom, teinte, annees, dupont, ppg in _MODEL_A
]

# --- Jeep Willys MB / Ford GPW ---
_OD = "https://archive.armorama.com/www.ak-masters.com/app/tut/US-WWII.pdf"
for marque, cible in (("Willys", Cible("MB", "MB")), ("Jeep", Cible("Willys MB / GPW", "MB"))):
    COULEURS += [
        Couleur(marque, "No. 9", "Lusterless Olive Drab", "vert_olive", "mate", [cible], _OD, annees=(1941, 1945),
                autres_noms="Olive Drab No. 22 (avant 1942), Lusterless Olive Drab No. 319",
                remarques="Peinture réglementaire de l'US Army (Olive Drab No. 22 renommé No. 9 en 1942 par le Corps of "
                          "Engineers ; équivalent Federal Standard ultérieur FS 33070). Une seule teinte de production "
                          "selon les restaurateurs (HMVF).",
                a_verifier=[_VERIF]),
        Couleur(marque, "", "Navy Blue Gray", "gris", "mate", [cible],
                "https://www.kaiserwillys.com/products/blue-gray-paint-1-gallon-fits-41-71-jeep-willys-paint-code-331",
                annees=(1941, 1945),
                remarques="Gris-bleu des jeeps livrées à l'US Navy, selon le fournisseur de pièces Kaiser Willys ; code non publié.",
                a_verifier=[_VERIF]),
    ]

# --- Volkswagen Kübelwagen / Schwimmwagen ---
_KUB = "https://olgiati-in-paraguay.org/kubel/whpainte.html"
for cible in (Cible("Kübelwagen", "Type 82"), Cible("Schwimmwagen", "Type 166")):
    COULEURS += [
        Couleur("Volkswagen", "RAL 7021", "Dunkelgrau", "gris_anthracite", "mate", [cible], _KUB, annees=(1940, 1943),
                autres_noms="Schwarzgrau, « Panzergrau » (Dunkelgrau Nr. 46 avant la renumérotation RAL de février 1941)",
                remarques="Teinte de base réglementaire de la Wehrmacht jusqu'en février 1943 ; caisses de Typ 82 peintes au "
                          "trempé chez Ambi-Budd. Les véhicules d'Afrique ont été repeints sur place (RAL 8000, 7008).",
                a_verifier=[_VERIF]),
        Couleur("Volkswagen", "RAL 7028", "Dunkelgelb", "beige", "mate", [cible], _KUB, annees=(1943, 1945),
                autres_noms="Dunkelgelb nach Muster (février-mars 1943, avant l'enregistrement RAL)",
                remarques="Teinte de base réglementaire à partir de février 1943 (ordre HM 181) ; nuance modifiée en 1944 "
                          "(Ausgabe 1944). Camouflage éventuel en RAL 6003 Olivgrün et RAL 8017 Rotbraun appliqué par les unités.",
                a_verifier=[_VERIF]),
    ]

# --- Citroën 2CV 1949-1960 ---
_2CV = "https://infos-club.mehariclub.com/?p=4547"
_2CV_L = [
    ("AC 109", "Gris métallisé", "gris", "metallisee", (1949, 1952), "Teinte unique au lancement (juillet 1949), jusqu'en septembre 1952."),
    ("AC 118", "Gris uni foncé", "gris_anthracite", "unie", (1952, 1954), "D'octobre 1952 à août 1954 ; aussi appelé Gris foncé."),
    ("AC 132", "Gris clair", "gris_clair", "unie", (1954, 1960), "À partir d'août 1954 ; gardé sur la 2CV AZU après 1956."),
    ("AC 121", "Gris acier", "gris_clair", "unie", (1956, 1960), "Berlines à partir de la 2CV AZL (novembre 1956)."),
    ("AC 136", "Gris rosé", "gris_clair", "unie", (1960, 1960), "À partir de septembre 1960 (camionnettes : juillet 1961)."),
]
COULEURS += [
    Couleur("Citroën", code, nom, teinte, fin, [Cible("2CV", "2CV", "1")], _2CV, annees=annees,
            remarques=rem + " D'après le Méhari Club Cassis (historique des pièces de 2CV) et retro-design.fr.",
            a_verifier=[_VERIF])
    for code, nom, teinte, fin, annees, rem in _2CV_L
]

# --- Ford Model T (1908-1927) : couleurs par période d'après le site fordmodelt.net (codes de retouche DuPont / DAR)
#     et le Model T Ford Club of America (livre de Bruce McCalley, « Model T Ford ») ---
_MT = "https://fordmodelt.net/p-r.htm"
_MODEL_T = [
    ("71969", "Carmine Red", "rouge", (1909, 1909), "Avant juin 1909 (Touring)."),
    ("72092A", "Gray", "gris", (1909, 1909), "Avant juin 1909 (Runabout) ; numéro DuPont."),
    ("1017", "Brewster Green Medium", "vert_bouteille", (1909, 1910), "Vert très foncé, de 1909 (avant juin) à 1910."),
    ("10428", "Midnight Blue", "bleu_fonce", (1911, 1913), "Bleu très foncé, de 1911 au début de 1913."),
    ("9381", "Black", "noir", (1913, 1927), "Teinte standard de 1913 aux modèles 1926 ; sur commande spéciale en 1927."),
    ("42850", "Highland Green", "vert_bouteille", (1926, 1927), "Laque pyroxyline (1926-1927)."),
    ("20064", "Phoenix Brown", "marron", (1926, 1927), "Laque pyroxyline ; voitures ouvertes 1927."),
    ("436", "Gunmetal Blue", "bleu_fonce", (1926, 1927), "Laque pyroxyline ; voitures ouvertes 1927."),
    ("544", "Moleskin", "gris", (1926, 1927), "Laque pyroxyline."),
    ("1011", "Royal Maroon", "rouge_fonce", (1926, 1927), "Laque pyroxyline ; voitures fermées. Aussi Windsor Maroon (Fordor 1926)."),
    ("30575", "Fawn Gray", "gris", (1926, 1927), "Laque pyroxyline ; voitures fermées."),
    ("", "Commercial Green", "vert_bouteille", (1926, 1927), "Tudor et coupé 1926, roadster pick-up 1927 ; aucun numéro publié."),
    ("", "Channel Green", "vert_bouteille", (1926, 1927), "Tudor et coupé 1926 ; aucun numéro publié."),
    ("", "Drake Green", "vert", (1926, 1927), "Proposé fin 1926 ; aucun numéro publié."),
]
COULEURS += [
    Couleur("Ford USA", code, nom, teinte, "non_precisee", [Cible("Model T", "Model T")], _MT, annees=annees,
            remarques=rem + " Pas de code usine Ford : numéro de retouche indiqué par fordmodelt.net ; périodes d'après le MTFCA.",
            a_verifier=[_VERIF])
    for code, nom, teinte, annees, rem in _MODEL_T
]

# --- Land Rover Series I (1948-1958) : Dunsfold Collection (guide des Series I), liste des teintes Rover (codes 385xx)
#     relevée par les membres de la liste Land Rover de l'université Monash, Land Rover Monthly ---
_LR = "https://www.dunsfoldcollection.co.uk/collection/series1/guide"
_LR_L = [
    ("38504", "Light Green", "vert_clair", (1948, 1949), "Autres noms : Pastel Green. Véhicules construits avant juin 1949."),
    ("38500", "Bronze Green", "vert_bouteille", (1949, 1958), "Seule teinte standard à partir de mi-1949."),
    ("37262", "RAF Blue", "bleu", (1954, 1958), "Avec les 86 et 107 pouces (1954) ; code Herberts."),
    ("37263", "Dove Grey", "gris_clair", (1954, 1958), "Avec les 86 et 107 pouces (1954) ; code Herberts."),
    ("38502", "Sand", "beige", (1954, 1958), "Export Sand (1954)."),
]
COULEURS += [
    Couleur("Land Rover", code, nom, teinte, "unie", [Cible("Series I", "Series I")], _LR, annees=annees,
            remarques=rem + " Codes de retouche Rover (série 385xx) ou Herberts d'après des passionnés.",
            a_verifier=[_VERIF])
    for code, nom, teinte, annees, rem in _LR_L
]

# --- Renault 4CV : teinte unique au lancement ---
COULEURS.append(Couleur("Renault", "", "Jaune sable", "beige", "unie", [Cible("4CV", "R1060")],
    "https://www.planeterenault.com/1-gamme/4-collection/5083-4-cv-1947-1961/", annees=(1947, 1949),
    remarques="Seule teinte disponible au lancement (stock de peinture d'après-guerre, d'où le surnom « motte de beurre »), "
              "jantes rouges ; code non publié. Les teintes suivantes ne sont pas reprises faute de source.",
    a_verifier=[_VERIF, "code"]))

# --- Citroën Traction Avant (après-guerre) : site du club CATS (Citroën Autoclub Traction) ---
_TA = "https://cats-citroen.com/citroen_tractionavant/ta_colors.html"
_TA_L = [
    ("AC 500", "Vert armée (réséda)", "vert_olive", "unie", (1945, 1947)),
    ("AC 105", "Gris clair irisé", "gris_clair", "metallisee", (1945, 1947)),
    ("AC 106", "Gris foncé irisé", "gris_anthracite", "metallisee", (1945, 1947)),
    ("AC 201", "Noir", "noir", "unie", (1948, 1957)),
    ("AC 126", "Gris perle", "gris_clair", "unie", (1952, 1957)),
    ("AC 122", "Bleu d'Islande", "bleu_clair", "unie", (1953, 1954)),
    ("AC 130", "Bleu RAF", "bleu", "unie", (1953, 1954)),
    ("AC 601", "Bleu nuit", "bleu_fonce", "unie", (1954, 1957)),
    ("AC 131", "Gris bruyère", "gris", "unie", (1954, 1957)),
]
COULEURS += [
    Couleur("Citroën", code, nom, teinte, fin, [Cible("Traction Avant", "11")], _TA, annees=annees,
            remarques="Tableau des teintes du club CATS (lecture difficile : rôle caisse / roues pas toujours clair). "
                      "Avant-guerre : teintes connues par leur nom seulement (bleu marine, beige rosé, rouge bordeaux…), non reprises.",
            a_verifier=[_VERIF])
    for code, nom, teinte, fin, annees in _TA_L
]

# --- Willys CJ-2A (1945-1949) : combinaisons d'usine (Jeep Wiki) et numéros de retouche DuPont « DQE » publiés par
#     le fournisseur Kaiser Willys ---
_CJ = "https://kaiserwillys.com/about-willys-jeep-cj-2a-cj2a-jeep-specs-and-history/"
_CJ_L = [
    ("", "Pasture Green", "vert", (1945, 1946), "Avec roues Autumn Yellow ; abandonné fin 1946."),
    ("", "Harvest Tan", "beige", (1945, 1946), "Avec roues Sunset Red ; abandonné fin 1946. Kaiser Willys donne DQE-20422 (même numéro que le Mahogany Brown) : non repris."),
    ("DQE-9000", "Princeton Black", "noir", (1946, 1949), "Avec roues Harvard Red ou Sunset Red."),
    ("DQE-80232", "Michigan Yellow", "jaune", (1946, 1948), "Roues Pasture Green, Sunset Red ou Americar Black ; abandonné en 1949."),
    ("DQE-10277", "Normandy Blue", "bleu", (1946, 1948), "Roues Autumn Yellow ou Sunset Red ; seul bleu des CJ 1946-1949 ; abandonné en 1949."),
    ("DQE-70163", "Harvard Red", "rouge", (1946, 1947), "Roues Autumn Yellow ou Americar Black ; abandonné en 1947."),
    ("", "Picket Gray", "gris_clair", (1947, 1948), "Roues Harvard Red ; abandonné en 1949."),
    ("DQE-70028", "Luzon Red", "rouge", (1947, 1949), "Roues Universal Beige."),
    ("DQE-40530", "Emerald Green", "vert", (1948, 1949), "Roues Universal Beige (ajouté en 1948)."),
    ("DQE-30604", "Potomac Gray", "gris", (1948, 1949), "Roues Harvard Red ou American Black (ajouté en 1948)."),
]
COULEURS += [
    Couleur("Willys", code, nom, teinte, "non_precisee", [Cible("CJ-2A", "CJ-2A")], _CJ, annees=annees,
            remarques=rem + " Combinaisons d'après le Jeep Wiki ; code de retouche DuPont publié par Kaiser Willys (pas de code usine).",
            a_verifier=[_VERIF])
    for code, nom, teinte, annees, rem in _CJ_L
]

# --- Jaguar XK120 (1948-1954) : teintes relevées par les passionnés jag-lovers (registre XK, livre d'Urs Schmid) ---
_XK = "https://forums.jag-lovers.com/t/best-colour-on-a-120-fhc/398512"
_XK_L = [
    ("Black", "noir", "unie", None), ("Cream", "creme", "unie", "Appelé Old English White par la suite."),
    ("Birch Grey", "gris_clair", "unie", None), ("Pastel Blue", "bleu_clair", "unie", "Aussi en version métallisée."),
    ("Pastel Blue Metallic", "bleu_clair", "metallisee", "Métallisé cellulosique (1949-1952)."),
    ("Pastel Green", "vert_clair", "unie", None), ("Pastel Green Metallic", "vert_clair", "metallisee", "Métallisé cellulosique (1949-1952)."),
    ("Silver", "argent", "metallisee", None), ("Bronze", "bronze", "metallisee", "Teinte du prototype du Salon de Londres 1948."),
    ("Twilight Blue", "bleu_fonce", "metallisee", "Très peu de voitures."), ("British Racing Green", "vert_bouteille", "unie", "Pas avant 1952."),
    ("Suede Green", "vert_olive", "unie", None), ("Battleship Grey", "gris", "unie", None), ("Red", "rouge", "unie", None),
    ("Dove Grey", "gris_clair", "unie", None), ("Lavender Grey", "gris_clair", "unie", None),
]
COULEURS += [
    Couleur("Jaguar", "", nom, teinte, fin, [Cible("XK120", "XK120")], _XK, annees=(1948, 1954),
            remarques=" ".join(x for x in ("Teintes enregistrées par nom sur la plaque de châssis (pas de code) ; relevé de "
                                            "passionnés (jag-lovers, registre des XK120).", rem) if x),
            a_verifier=[_VERIF, "code"])
    for nom, teinte, fin, rem in _XK_L
]

# --- Morris Minor Series MM (1948-1953) : table des codes du Morris Minor Owners Club (registre Series MM) ---
_MM = "https://seriesmm.mmoc.org.uk/tech.htm"
_MM_L = [
    ("BLK 1", "Black", "noir", (1948, 1953), ""),
    ("ICI 0123", "Platinum Grey", "gris_clair", (1948, 1950), "Pas de code BMC."),
    ("ICI 0095", "Romain Green", "vert", (1948, 1950), "Pas de code BMC."),
    ("RD8", "Maroon A", "rouge_fonce", (1948, 1952), "Référence ICI 2473 ; s'est beaucoup décolorée avec le temps."),
    ("ICI 2383", "Mist Green", "vert_clair", (1950, 1952), "Pas de code BMC."),
    ("ICI 2783", "Gascoyne Grey", "gris", (1950, 1952), "Pas de code BMC."),
    ("ICI 2382", "Thames Blue", "bleu", (1950, 1952), "Pas de code BMC."),
    ("GR6", "Clarendon Grey", "gris", (1952, 1953), "Référence ICI 2508."),
    ("RD23", "Maroon B", "rouge_fonce", (1952, 1953), "D'après classiccarhub.co.uk."),
]
COULEURS += [
    Couleur("Morris", code, nom, teinte, "unie", [Cible("Minor", "MM")], _MM, annees=annees,
            remarques=" ".join(x for x in ("Table des codes peinture du Morris Minor Owners Club (registre Series MM).", rem) if x),
            a_verifier=[_VERIF])
    for code, nom, teinte, annees, rem in _MM_L
]

# --- Ford et Mercury : codes peinture Ford « M-… » (code usine) ---
#   1940 : liste publiée par It Still Runs (codes Ford, Ditzler, DuPont) → phase V8 1932-1940 ;
#   1947-1948 : nuancier DuPont recopié par uniquecarsandparts.com.au → Super Deluxe 1941-1948 et Mercury Eight.
from .avant_1980_marques import _teinte as _t_us
_F40 = "https://itstillruns.com/paint-codes-1940-ford-cars-8792398.html"
_F40_L = [("M1724", "Black", "Ditzler 9000"), ("M3903", "Acadia Green", "Ditzler 40206, DuPont 93-6807"),
          ("M1785", "Claret Maroon", "Ditzler 50047"), ("M1787", "Cloud Mist Gray", "Ditzler 30027, DuPont 93-3001"),
          ("M1798", "Como Blue", "Ditzler 10189, DuPont 181-6632"), ("M3906", "Cotswold Gray", "Ditzler 30059, DuPont 226-34293"),
          ("M1776", "Folkstone Gray", "Ditzler 30183, DuPont 93-20703"), ("M3905", "Garnet Maroon", "Ditzler 50063, DuPont 93-3844M"),
          ("M1799", "Lyon Blue", "Ditzler 10190, DuPont 93-6630"), ("M1796", "Mandarin Maroon", "Ditzler 50035, DuPont 93-6629M"),
          ("M1797", "Sahara Sand", "Ditzler 20157, DuPont 93-6628"), ("M1800", "Yosemite Green", "Ditzler 40205, DuPont 93-6631")]
COULEURS += [
    Couleur("Ford USA", code, nom, _t_us(nom), "non_precisee", [Cible("V8", "Model 18")], _F40, annees=(1940, 1940),
            remarques=f"Teinte Ford 1940 (douze teintes, pas de blanc) ; correspondances {rem}.", a_verifier=[_VERIF])
    for code, nom, rem in _F40_L
]
_F48 = "https://www.uniquecarsandparts.com.au/colour_swatch_ford_usa_1948"
_F48_L = [("M-14225", "Blue Gray Metallic", "202-32710", (1947, 1948), ""), ("M-14222", "Monsoon Maroon", "246-32250", (1947, 1948), ""),
          ("M-14201", "Strata Blue", "246-34840", (1947, 1948), ""), ("M-14228", "Shoal Green Gray", "246-51045", (1948, 1948), "1948 seulement."),
          ("M-14224", "Feather Gray", "246-54909", (1947, 1948), ""), ("M-14242", "Taffy Tan", "246-54911", (1947, 1948), ""),
          ("M-14227", "Tuscon Tan", "246-54912", (1947, 1948), ""), ("M-14229", "Maize Yellow", "246-54922", (1947, 1948), ""),
          ("M-14220", "Rotunda Gray", "246-54946", (1947, 1948), ""), ("M-14221", "Barcelona Blue", "246-54947", (1947, 1948), ""),
          ("M-14223", "Glade Green", "246-54948", (1947, 1948), ""), ("M-14230", "Pheasant Red", "246-54949-M", (1947, 1948), "Cabriolet seulement.")]
for marque, cible in (("Ford USA", Cible("Super Deluxe", "1941")), ("Mercury", Cible("Mercury Eight", "Eight"))):
    COULEURS += [
        Couleur(marque, code, nom, _t_us(nom), "metallisee" if "Metallic" in nom else "non_precisee", [cible], _F48, annees=annees,
                remarques=" ".join(x for x in (f"Teinte Ford et Mercury 1947-1948 ; DuPont DUCO {duco}.", rem) if x),
                a_verifier=[_VERIF])
        for code, nom, duco, annees, rem in _F48_L
    ]

# --- De Soto, Packard, Lincoln 1946-1948 : nuanciers DuPont recopiés par uniquecarsandparts.com.au ---
_UC = "https://uniquecarsandparts.com.au/colour_swatch_{}"
_DESOTO = [("246-33107-M", "Royal Maroon", "612"), ("246-34107", "Pearl Gray", "512-514"), ("246-34902", "Gunmetal", "516-517"),
           ("246-34913", "Hawaiian Tan", "409-410"), ("246-34915", "Monterey Blue", "216-217"), ("246-34916", "Carmel Blue", "213-214"),
           ("246-34917", "Gem Green", "314-315"), ("246-34918", "Zircon Green", "317-318"), ("246-35922", "Bermuda Beige", "406-407"),
           ("246-81273-G", "Surf Green", "326"), ("202-81336", "Regal Blue Metallic", "227"), ("202-81337-G", "Emperor Gold Metallic", "416"),
           ("202-81338", "Noel Green Metallic", "320"), ("93-24127", "Trinidad Brown", "418"),
           ("181-24145", "Rhythm Brown Metallic", "940 (haut)"), ("181-24146", "Andante Green Metallic", "322")]
COULEURS += [
    Couleur("DeSoto", code, nom, _t_us(nom), "metallisee" if "Metallic" in nom else "non_precisee",
            [Cible("Custom", "S-series"), Cible("Diplomat", "Export")], _UC.format("chrysler_1946"), annees=(1946, 1948),
            remarques=f"Teinte De Soto 1946-1948, combinaison {comb} ; numéro de retouche DuPont (DUCO, ou DULUX s'il commence par 93/181).",
            a_verifier=[_VERIF])
    for code, nom, comb in _DESOTO
]
_PACK = [("A", "Lowell Gray", "6257"), ("B", "Coral Blue", "6259"), ("C", "Vanderbilt Gray", "6258"),
         ("E", "Cavalier Maroon", "5738-A"), ("N", "Vermont Green", "6260")]
COULEURS += [
    Couleur("Packard", code, nom, _t_us(nom), "non_precisee", [Cible("Clipper", "Clipper")], _UC.format("packard_1946"),
            annees=(1946, 1946), remarques=f"Teinte Packard 1946 (lettre de combinaison {code}) ; laque de retouche n° {laque}. "
                                           "Teintes taxi (Cab Yellow, Cab Beige) non reprises.",
            a_verifier=[_VERIF])
    for code, nom, laque in _PACK
]
_LINC = [("M-14135", "Lincoln Maroon", "246-33097-M"), ("M-14137", "Sheldon Gray Metallic", "202-34885"),
         ("M-14138", "Skyline Blue Metallic", "202-35949"), ("M-14139", "Surf Green Metallic", "202-35951"),
         ("M-14140", "Willow Green", "246-35952"), ("M-14141", "Marine Blue", "246-35953"), ("M-14142", "Wing Gray", "246-35954")]
COULEURS += [
    Couleur("Lincoln", code, nom, _t_us(nom.replace("Lincoln ", "")), "metallisee" if "Metallic" in nom else "non_precisee",
            [Cible("Continental", "Continental")], _UC.format("lincoln_1946"), annees=(1946, 1946),
            remarques=f"Teinte Lincoln 1946 ; code Ford « M- » ; retouche DuPont {duco} (colonnes inversées sur la page source).",
            a_verifier=[_VERIF])
    for code, nom, duco in _LINC
]

# --- Années 1930 et 1950 (uniquecarsandparts.com.au, nuanciers d'époque recopiés) ---
_PK39 = [("A", "Blackhawk Gray", "5335"), ("B", "Packard Blue", "5302"), ("C", "Arctic Blue", "5322"), ("D", "Wilshire Green", "5320"),
         ("G", "Packard Maroon", "5305"), ("J", "Balfour Green Light", "5331"), ("K", "Mountain Bronze Light", "5332"),
         ("L", "Centennial Blue", "5309"), ("", "Balfour Green", "5325"), ("", "Mountain Bronze", "5321"), ("", "Frosted Green", "5324"),
         ("", "Iridium Gray", "5336"), ("", "Havana Beige", "5323")]
COULEURS += [
    Couleur("Packard", code, nom, _t_us(nom.replace("Packard ", "")), "non_precisee",
            [Cible("One-Twenty", "One-Twenty"), Cible("Twelve", "Twelve")], _UC.format("packard_1939"), annees=(1939, 1939),
            remarques=f"Teinte Packard 1939" + (f" (lettre de combinaison {code})" if code else " (sans lettre de combinaison)")
                      + f" ; laque de retouche n° {laque}.",
            a_verifier=[_VERIF] + ([] if code else ["code"]))
    for code, nom, laque in _PK39
]
_LZ38 = [("M-14085", "Dove Gray", "93-3837"), ("M-14088", "Beetle Green", "93-3838"), ("M-14097", "Wren Tan", "93-3839"),
         ("M-14100", "Avon Blue", "93-3840"), ("M-14099", "Zephyr Blue", "93-3843"), ("M-14073", "Garnet Maroon", "93-3844-M"),
         ("M-14101", "Coach Maroon", "93-3845-M"), ("M-14098", "Royal Maroon", "93-3846-M"), ("M-14102", "Cannon Smoke", "93-7036")]
COULEURS += [
    Couleur("Lincoln", code, nom, _t_us(nom), "non_precisee", [Cible("Zephyr", "Zephyr"), Cible("Model K Series", "Model K")],
            _UC.format("lincoln_1938"), annees=(1938, 1938),
            remarques=f"Teinte Lincoln / Lincoln-Zephyr 1938 ; code Ford « M- » ; retouche DuPont DULUX {dulux}.", a_verifier=[_VERIF])
    for code, nom, dulux in _LZ38
]
_WY38 = [("IM-1807", "Tyral Green"), ("IM-1805", "Rust"), ("IM-1834", "Runnymead Green"), ("IM-1804", "Gunmetal Gray"),
         ("IM-1832", "Rolls Royce Blue"), ("IM-1909", "Willys Brown"), ("IM-1910", "Willys Gunmetal"), ("IM-1911", "Willys Blue")]
COULEURS += [
    Couleur("Willys", code, nom, {"Rust": "marron"}.get(nom, _t_us(nom.replace("Willys ", ""))), "non_precisee",
            [Cible("Americar", "Americar")], _UC.format("willys_1938"), annees=(1938, 1938),
            remarques="Teinte Willys 1938 ; code de retouche Ditzler « IM ».", a_verifier=[_VERIF])
    for code, nom in _WY38
]
_BK39 = [("61-506", "Moores Green Metallic", (1940, 1940)), ("61-525", "Nottingham Gray Metallic", (1940, 1940)),
         ("61-257", "Van Gogh Green", (1939, 1942)), ("61-508", "Monterey Blue Metallic", (1940, 1941)),
         ("61-707", "Permanent Red", (1940, 1942)), ("61-390", "Rainier Blue", (1939, 1942))]
COULEURS += [
    Couleur("Buick", code, nom, _t_us(nom), "metallisee" if "Metallic" in nom else "non_precisee",
            [Cible(m, "1936") for m in ("Century", "Roadmaster", "Special")], _UC.format("buick_1939-42"), annees=annees,
            remarques="Couleurs Buick « factory duplicate » 1939-1942 ; code de laque de retouche (61-…).", a_verifier=[_VERIF])
    for code, nom, annees in _BK39
]
_PL50 = [("605", "Salvador Blue", "55336"), ("635", "Peru Gray", "55341"), ("661", "Mexico Red", "81372-M"), ("665", "Plymouth Cream", "81373"),
         ("647", "Malibu Brown", "81412"), ("621", "Shore Green", "81562-G"), ("645", "Palm Beige", "81561"), ("620", "Channel Green", "81563"),
         ("636", "Gaynor Gray", "81564"), ("646", "Trinidad Brown", "24127"), ("606", "New Brunswick Blue", "81370"), ("660", "Rio Maroon", "81371-M")]
COULEURS += [
    Couleur("Plymouth", code, nom, _t_us(nom.replace("Plymouth ", "")), "non_precisee", [Cible("Deluxe", "Deluxe")],
            _UC.format("chrysler_1950"), annees=(1950, 1950),
            remarques=f"Teinte Plymouth 1950 ; code = numéro de combinaison Chrysler (plaque de caisse) ; retouche DuPont 93-/246-{duco}.",
            a_verifier=[_VERIF])
    for code, nom, duco in _PL50
]
_ST46 = [("W-PX 7947", "Berkshire Gray Light", "246-35978"), ("W-PY 7948", "Berkshire Gray Dark", "246-35979"),
         ("W-OJ 7796", "Desert Tan Light", "246-35981"), ("W-OK 7801", "Desert Tan Dark", "246-35982"),
         ("W-OI 7791", "Sagamore Green Dark", "246-35983"), ("W-RD 7963", "Sagamore Green Light", "246-35984"),
         ("W-RF 7969", "Smoky Mountain Gray Dark", "246-35985"), ("W-RG 7973", "Smoky Mountain Gray Light", "246-35986"),
         ("W-NB 7694", "Winetone Maroon", "246-35987-M"), ("W-RH 7978", "Sierra Red", "246-35988-R"), ("W-OL 7806", "Nassau Blue", "246-35989")]
COULEURS += [
    Couleur("Studebaker", code, nom, _t_us(nom), "non_precisee",
            [Cible("Champion", "Champion"), Cible("Commander", "Commander"), Cible("Land Cruiser", "Land Cruiser")],
            _UC.format("studebaker_1946"), annees=(1946, 1946),
            remarques=f"Teinte Studebaker 1946 ; code = symbole et numéro de peinture Studebaker ; retouche DuPont DUCO {duco}.",
            a_verifier=[_VERIF])
    for code, nom, duco in _ST46
]

# --- Voitures de course d'avant-guerre : couleurs nationales de course (AIACR, entre-deux-guerres) ---
_RC = "https://en.wikipedia.org/wiki/List_of_international_auto_racing_colours"
_RACE = [
    ("Mercedes-Benz", [("W25", "W25"), ("W125", "W125"), ("W154", "W154"), ("W165", "W165")],
     "Argent (aluminium nu)", "argent", "speciale", "« Flèches d'argent » : carrosserie aluminium laissée nue au lieu du blanc national allemand."),
    ("Alfa Romeo", [("P2", "P2"), ("P3", "Tipo B"), ("8C-35 / 12C-36", "Grand Prix 750 kg"), ("308 / 316", "Formule 3 litres"),
                    ("158 / 159 Alfetta", "Alfetta"), ("Bimotore", "Bimotore"), ("8C 2300 Monza", "8C 2300")],
     "Rosso corsa", "rouge", "unie", "Couleur nationale de course de l'Italie."),
    ("Fiat", [("806 Corsa", "806")], "Rosso corsa", "rouge", "unie", "Couleur nationale de course de l'Italie (adoptée après la victoire Fiat de 1907)."),
    ("Bugatti", [("Type 35", "Type 35"), ("Type 51", "Type 51"), ("Type 59", "Type 59"), ("Type 57 G Tank", "Type 57 G")],
     "Bleu de France", "bleu", "unie", "Couleur nationale de course de la France (bleu de course français)."),
]
for marque, cibles, nom, teinte, fin, rem in _RACE:
    COULEURS.append(Couleur(marque, "", nom, teinte, fin, [Cible(m, g) for m, g in cibles], _RC,
                            remarques=rem + " Livrée d'usine des voitures de course ; les exemplaires privés ou de record ont pu varier.",
                            a_verifier=[_VERIF, "code"]))

# --- Teintes uniques documentées ---
COULEURS += [
    Couleur("Opel", "", "Grün (Laubfrosch)", "vert", "unie", [Cible("4/12 PS Laubfrosch", "4/12 PS")],
            "https://www.dhm.de/lemo/kapitel/weimarer-republik/alltagsleben/automobile-in-der-weimarer-republik.html", annees=(1924, 1931),
            remarques="Tous les Opel 4 PS de série étaient peints en vert (d'où le surnom « Laubfrosch » et l'expression « dasselbe in Grün ») ; "
                      "code non publié.", a_verifier=[_VERIF, "code"]),
    Couleur("Citroën", "", "Jaune citron", "jaune", "unie", [Cible("5 CV", "Type C")],
            "https://www.zwischengas.com/assets/a2f90b9f-26b8-4471-89e1-f99f45a3e223", annees=(1922, 1926),
            remarques="Teinte emblématique de la 5 CV « Petit Citron » ; d'autres teintes ont existé ; code non publié.",
            a_verifier=[_VERIF, "code"]),
    Couleur("Volkswagen", "", "KdF-Blaugrau", "gris", "unie", [Cible("KdF-Wagen", "Type 60")],
            "https://vintagevolkswagenmodels.com/magazine/ultra-vw/hoerndlein-kdf-wagen-1938-42", annees=(1938, 1944),
            remarques="Teinte gris-bleu « officielle » du KdF-Wagen d'après les jouets et documents d'époque ; les rares voitures "
                      "produites pendant la guerre ont aussi reçu des teintes militaires ; code non publié.",
            a_verifier=[_VERIF, "code"]),
]

# --- Fiat 500 « Topolino » : codes Fiat d'époque, listes du Club Amici della Topolino Trieste et de zeroa.it ---
_TOPO = "https://www.club-topolino-trieste.com/Topolino/Colori/Colori.php"
_TOPO_T = {"rosso": "rouge", "amaranto": "rouge_fonce", "verde": "vert", "verde scuro": "vert_bouteille", "verde chiaro": "vert_clair",
           "verde pastello": "vert_clair", "blu": "bleu", "bleu": "bleu", "bleu pastello": "bleu_clair", "beige": "beige", "nero": "noir",
           "grigio": "gris", "grigio scuro": "gris_anthracite", "grigio chiaro": "gris_clair", "grigio oliva": "vert_olive",
           "grigio medio": "gris", "avana": "marron", "marrone amaranto": "marron"}
_TOPO_L = {
    "A": ("Club Amici della Topolino Trieste (500 A)", _TOPO, [
        ("102", "rosso"), ("127", "amaranto"), ("315", "verde"), ("318", "verde scuro"), ("320", "verde chiaro"), ("335", "verde"),
        ("425", "blu"), ("427", "blu"), ("501", "beige"), ("504", "beige"), ("508", "beige"), ("601", "nero"), ("608", "grigio scuro"),
        ("609", "grigio")]),
    "B": ("liste « I colori della Topolino » de zeroa.it (2e tableau, attribué au 500 B : à vérifier)", "http://www.zeroa.it/index_file/Page2815.htm", [
        ("314", "verde pastello"), ("335", "verde"), ("414", "bleu pastello"), ("425", "bleu"), ("508", "beige"), ("602", "grigio chiaro"),
        ("608", "grigio scuro"), ("614", "grigio chiaro"), ("634", "grigio scuro"), ("744", "marrone amaranto")]),
    "C": ("Club Amici della Topolino Trieste (500 C)", _TOPO, [
        ("128", "amaranto"), ("167", "amaranto"), ("314", "verde pastello"), ("320", "verde chiaro"), ("330", "verde"), ("338", "verde"),
        ("418", "blu"), ("467", "blu"), ("518", "beige"), ("538", "beige"), ("601", "nero"), ("614", "grigio chiaro"), ("618", "grigio oliva"),
        ("634", "grigio scuro"), ("636", "grigio chiaro"), ("658", "grigio medio"), ("666", "grigio"), ("667", "grigio"), ("718", "avana")]),
}
for phase, (lib, url, lignes) in _TOPO_L.items():
    COULEURS += [
        Couleur("Fiat", code, nom.capitalize() + f" {code}", _TOPO_T[nom], "unie", [Cible("500 Topolino", "500", phase)], url,
                remarques=f"Code peinture Fiat d'époque ; {lib}.", a_verifier=[_VERIF])
        for code, nom in lignes
    ]
