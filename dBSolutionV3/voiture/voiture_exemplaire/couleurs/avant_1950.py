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


# --- Phases 1870-1914 : pas de code peinture ni de palette fixe à cette époque ---
_CARR_SRC = "Pratique de l'époque : caisse peinte et vernie à la demande par le constructeur ou le carrossier (pas de palette fixe publiée)"
def _carrossier(marque, modele, generation, phase, debut, fin):
    COULEURS.append(Couleur(marque, "", "Peinture de carrossier à la demande", "autre", "speciale", [Cible(modele, generation, phase)],
                            _CARR_SRC, annees=(debut, fin),
                            remarques="Entrée générique : avant 1914, la teinte était choisie par le client et appliquée au pinceau par le carrossier ; "
                                      "les teintes d'usine documentées, quand elles existent, sont ajoutées séparément.",
                            a_verifier=["entrée générique, pas une teinte réelle"]))
_carrossier("Adler", "Vis-à-vis", "Vis-à-vis", "1", 1900, 1903)
_carrossier("Alfa Romeo", "12 HP", "12 HP", "1", 1910, 1911)
_carrossier("Alfa Romeo", "15 HP", "15 HP", "1", 1911, 1914)
_carrossier("Alfa Romeo", "20-30 HP", "20-30 HP", "1", 1914, 1921)
_carrossier("Alfa Romeo", "24 HP", "24 HP", "1", 1910, 1913)
_carrossier("Alfa Romeo", "40-60 HP", "40-60 HP", "1", 1913, 1915)
_carrossier("Apperson", "Jack Rabbit", "Jack Rabbit", "1", 1907, 1916)
_carrossier("Audi", "Type A", "Type A", "1", 1910, 1912)
_carrossier("Audi", "Type B", "Type B", "1", 1911, 1917)
_carrossier("Audi", "Type C", "Type C", "1", 1912, 1921)
_carrossier("Audi", "Type D", "Type D", "1", 1912, 1920)
_carrossier("Audi", "Type E", "Type E", "1", 1913, 1924)
_carrossier("Audi", "Type G", "Type G", "1", 1914, 1926)
_carrossier("Auto-Mixte", "Camion Mixte", "Mixte", "1", 1907, 1912)
_carrossier("Auto-Mixte", "Pieper", "Pieper", "1", 1906, 1912)
_carrossier("Baker Electric", "Model V", "Model V", "1", 1910, 1915)
_carrossier("Baker Electric", "Victoria", "Victoria", "1", 1906, 1910)
_carrossier("Belgica", "Type 16/20 HP", "16/20 HP", "1", 1900, 1909)
_carrossier("Benz", "8/20 PS", "8/20", "1", 1912, 1921)
_carrossier("Benz", "Ideal", "Ideal", "1", 1898, 1902)
_carrossier("Benz", "Parsifal", "Parsifal", "1", 1903, 1905)
_carrossier("Benz", "Patent-Motorwagen", "Typ 1-3", "1", 1886, 1893)
_carrossier("Benz", "Velo", "Velo", "1", 1894, 1902)
_carrossier("Benz", "Victoria", "Victoria", "1", 1893, 1900)
_carrossier("Berliet", "Type B", "Type B", "1", 1900, 1902)
_carrossier("Bollée", "L'Obéissante", "L'Obéissante", "1", 1873, 1873)
_carrossier("Bollée", "La Mancelle", "La Mancelle", "1", 1878, 1880)
_carrossier("Bollée", "Voiturette", "Voiturette", "1", 1895, 1898)
_carrossier("Brasier", "Type TB", "TB", "1", 1908, 1910)
_carrossier("Brush", "Runabout", "Runabout", "1", 1907, 1911)
_carrossier("Bugatti", "Type 13", "Brescia", "1", 1910, 1926)
_carrossier("Bugatti", "Type 22", "Type 22", "1", 1913, 1926)
_carrossier("Bugatti", "Type 23", "Type 23", "1", 1913, 1926)
_carrossier("Buick", "Model 10", "Model 10", "1", 1908, 1910)
_carrossier("Buick", "Model B", "Model B", "1", 1904, 1906)
_carrossier("Cadillac", "Model 30", "Model 30", "1", 1909, 1914)
_carrossier("Cadillac", "Runabout", "Single", "1", 1903, 1908)
_carrossier("Cadillac", "Type 51", "Type 51", "1", 1914, 1919)
_carrossier("Cartercar", "Model 5", "5", "1", 1912, 1915)
_carrossier("Cartercar", "Model R", "R", "1", 1909, 1910)
_carrossier("Case", "Model 40", "40", "1", 1911, 1916)
_carrossier("Chalmers", "Model 30", "30", "1", 1910, 1913)
_carrossier("Chandler", "Six", "Six", "1", 1913, 1925)
_carrossier("Charron", "CGV 30 HP", "CGV", "1", 1901, 1906)
_carrossier("Chevrolet", "Classic Six", "Series C", "1", 1911, 1914)
_carrossier("Chevrolet", "Royal Mail", "Series H", "1", 1914, 1916)
_carrossier("Clément-Bayard", "4M", "4M", "1", 1908, 1912)
_carrossier("Clément-Bayard", "8 HP", "8 HP", "1", 1910, 1914)
_carrossier("Clément-Bayard", "AC4", "AC4", "1", 1904, 1906)
_carrossier("Cole", "Model 30", "30", "1", 1909, 1914)
_carrossier("Columbia", "Electric Runabout", "Electric", "1", 1897, 1907)
_carrossier("Columbia", "Mark XLVI", "Mark XLVI", "1", 1905, 1907)
_carrossier("Cottin & Desgouttes", "Type M", "M", "1", 1912, 1922)
_carrossier("Daimler", "Mercedes 28/95 PS", "28/95", "1", 1914, 1924)
_carrossier("Daimler", "Mercedes 35 PS", "35 PS", "1", 1901, 1902)
_carrossier("Daimler", "Mercedes Simplex", "Simplex", "1", 1902, 1909)
_carrossier("Daimler", "Riemenwagen", "Riemenwagen", "1", 1895, 1899)
_carrossier("Daimler", "Stahlradwagen", "Stahlradwagen", "1", 1889, 1890)
_carrossier("Darracq", "Flying Fifteen", "Flying Fifteen", "1", 1904, 1906)
_carrossier("Darracq", "Type L", "L", "1", 1905, 1907)
_carrossier("Darracq", "Type V", "V", "1", 1912, 1914)
_carrossier("Dasse", "Type B", "B", "1", 1905, 1914)
_carrossier("De Dion-Bouton", "Populaire", "Populaire", "1", 1903, 1904)
_carrossier("De Dion-Bouton", "Type AL", "AL", "1", 1906, 1907)
_carrossier("De Dion-Bouton", "Type BS", "BS", "1", 1910, 1912)
_carrossier("De Dion-Bouton", "Type Q", "Q", "1", 1903, 1904)
_carrossier("De Dion-Bouton", "Vis-à-vis", "Vis-à-vis", "1", 1900, 1902)
_carrossier("Decauville", "Type 10 HP", "10 HP", "1", 1902, 1905)
_carrossier("Decauville", "Voiturelle", "Voiturelle", "1", 1898, 1902)
_carrossier("Delage", "Type A", "A", "1", 1906, 1908)
_carrossier("Delahaye", "Type 0", "0", "1", 1894, 1898)
_carrossier("Delaunay-Belleville", "HB4", "HB4", "1", 1908, 1912)
_carrossier("Delaunay-Belleville", "SMT", "SMT", "1", 1909, 1914)
_carrossier("Delin", "Voiturette", "Voiturette", "1", 1899, 1901)
_carrossier("Detroit Electric", "Model 27", "27", "1", 1911, 1912)
_carrossier("Detroit Electric", "Model 47", "47", "1", 1914, 1916)
_carrossier("Dixi", "S6", "S6", "1", 1910, 1914)
_carrossier("Dodge", "Model 30", "Model 30", "1", 1914, 1922)
_carrossier("Duryea", "Motor Wagon", "Motor Wagon", "1", 1893, 1896)
_carrossier("Duryea", "Phaeton", "Phaeton", "1", 1900, 1913)
_carrossier("Dürkopp", "P 8", "P 8", "1", 1910, 1914)
_carrossier("Elmore", "Model 30", "30", "1", 1908, 1912)
_carrossier("Elmore", "Model 46", "46", "1", 1910, 1912)
_carrossier("Excelsior", "Type D", "D", "1", 1910, 1914)
_carrossier("FN", "Type 1900", "1900", "1", 1900, 1902)
_carrossier("FWD", "Model B", "B", "1", 1912, 1919)
_carrossier("Fiat", "Zero", "Zero", "1", 1912, 1915)
_carrossier("Fondu", "Type 1", "1", "1", 1906, 1912)
_carrossier("Ford USA", "Model A (1903)", "Model A", "1", 1903, 1904)
_carrossier("Ford USA", "Model N", "Model N", "1", 1906, 1908)
_carrossier("Franklin", "Model A", "A", "1", 1902, 1904)
_carrossier("Georges Richard", "Poney", "Poney", "1", 1901, 1903)
_carrossier("Georges Richard", "Type C", "C", "1", 1899, 1902)
_carrossier("Germain", "Chainless", "Chainless", "1", 1906, 1914)
_carrossier("Germain", "Daimler-Belge", "Daimler-Belge", "1", 1898, 1901)
_carrossier("Germain", "Standard 18 HP", "18 HP", "1", 1904, 1909)
_carrossier("Gobron-Brillié", "Gobron-Nagant", "Gobron-Nagant", "1", 1900, 1903)
_carrossier("Haynes-Apperson", "Runabout", "Runabout", "1", 1898, 1904)
_carrossier("Haynes-Apperson", "Surrey", "Surrey", "1", 1901, 1904)
_carrossier("Hermes", "Type HP", "Type HP", "1", 1906, 1909)
_carrossier("Hispano-Suiza", "Alfonso XIII", "T45", "1", 1911, 1914)
_carrossier("Holsman", "High Wheeler", "High Wheeler", "1", 1902, 1910)
_carrossier("Horch", "10-16 PS", "10-16 PS", "1", 1902, 1904)
_carrossier("Hudson", "Model 20", "Model 20", "1", 1909, 1910)
_carrossier("Hupmobile", "Model 20", "Model 20", "1", 1909, 1913)
_carrossier("Imperia", "Type 4/5 CV", "4/5 CV", "1", 1906, 1910)
_carrossier("International Harvester", "Auto Buggy", "Auto Buggy", "1", 1907, 1911)
_carrossier("Jeffery", "Model 93", "Model 93", "1", 1914, 1916)
_carrossier("Jeffery", "Quad", "Quad", "1", 1913, 1917)
_carrossier("Jeffery", "Six", "Six", "1", 1914, 1917)
_carrossier("Jenatzy", "Pétroléo-électrique", "Pétroléo-électrique", "1", 1902, 1905)
_carrossier("Kissel", "Kissel Kar 6-60", "6-60", "1", 1913, 1917)
_carrossier("Knox", "Model 40", "Model 40", "1", 1910, 1914)
_carrossier("Knox", "Waterless", "Waterless", "1", 1900, 1904)
_carrossier("Komnick", "Typ G 6/18 PS", "Typ G", "1", 1913, 1918)
_carrossier("Lancia", "Alpha", "Alpha", "1", 1908, 1909)
_carrossier("Lancia", "Beta 15/20 HP", "Beta 1909", "1", 1909, 1910)
_carrossier("Lancia", "Gamma 20 HP", "Gamma 1910", "1", 1910, 1911)
_carrossier("Lancia", "Theta", "Theta", "1", 1913, 1918)
_carrossier("Le Zèbre", "Type A", "Type A", "1", 1909, 1912)
_carrossier("Le Zèbre", "Type D", "Type D", "1", 1914, 1920)
_carrossier("Linon", "Voiturette", "Voiturette", "1", 1900, 1914)
_carrossier("Locomobile", "Model 48", "Model 48", "1", 1911, 1929)
_carrossier("Locomobile", "Steam Runabout", "Steam", "1", 1899, 1903)
_carrossier("Lozier", "Model 77", "", "", 1913, 1915)
_carrossier("Lozier", "Model H", "", "", 1907, 1912)
_carrossier("Matheson", "Model 50", "50", "1", 1906, 1909)
_carrossier("Matheson", "Silent Six", "Silent Six", "1", 1910, 1912)
_carrossier("Mathis", "Babylette", "Babylette", "1", 1913, 1914)
_carrossier("Maxwell", "Model 25", "25", "1", 1914, 1922)
_carrossier("Maxwell", "Model LC", "LC", "1", 1904, 1906)
_carrossier("Mercedes-Benz", "Simplex 40 PS", "Simplex", "1", 1902, 1909)
_carrossier("Mercer", "Raceabout Type 35", "35", "1", 1911, 1914)
_carrossier("Miesse", "Type 10/12 HP", "10/12 HP", "1", 1904, 1914)
_carrossier("Miesse", "Vapeur", "Vapeur", "1", 1896, 1904)
_carrossier("Minerva", "Minervette", "Minervette", "1", 1904, 1906)
_carrossier("Minerva", "Type CC", "CC", "1", 1911, 1914)
_carrossier("Moon", "Model 30", "30", "1", 1906, 1910)
_carrossier("Mors", "14/19 HP", "14/19", "1", 1908, 1912)
_carrossier("Mors", "Dauphin", "Dauphin", "1", 1902, 1902)
_carrossier("Mors", "Sans-soupapes", "Knight", "1", 1912, 1925)
_carrossier("Mors", "Type C", "Type C", "1", 1899, 1901)
_carrossier("Métallurgique", "12 HP", "12 HP", "1", 1903, 1906)
_carrossier("Métallurgique", "26/60 HP", "26/60", "1", 1907, 1914)
_carrossier("Nagant", "Gobron-Nagant", "Gobron-Nagant", "1", 1900, 1903)
_carrossier("Nagant", "Type C", "Type C", "1", 1910, 1914)
_carrossier("National", "Model 40", "40", "1", 1911, 1913)
_carrossier("Oakland", "Model K", "K", "1", 1909, 1910)
_carrossier("Oldsmobile", "Curved Dash", "Curved Dash", "1", 1901, 1907)
_carrossier("Oldsmobile", "Model 20", "Model 20", "1", 1909, 1910)
_carrossier("Overland", "Model 69", "", "", 1910, 1913)
_carrossier("Packard", "Model 30", "Model 30", "1", 1907, 1912)
_carrossier("Packard", "Model A", "Model A", "1", 1899, 1900)
_carrossier("Paige", "Model 25", "25", "1", 1910, 1915)
_carrossier("Panhard", "Phénix", "Phénix", "1", 1895, 1902)
_carrossier("Panhard", "Type A", "Type A", "1", 1891, 1895)
_carrossier("Panhard", "Types 7 à 15 CV", "Soupapes", "1", 1902, 1910)
_carrossier("Panhard", "X17", "X17", "1", 1911, 1914)
_carrossier("Panhard", "X19", "X19", "1", 1912, 1920)
_carrossier("Peerless", "Model 38-Six", "38-Six", "1", 1911, 1915)
_carrossier("Peugeot", "Bébé", "BP1", "1", 1913, 1916)
_carrossier("Peugeot", "Type 153", "153", "1", 1913, 1926)
_carrossier("Peugeot", "Type 3", "Type 3", "1", 1891, 1894)
_carrossier("Pieper", "Auto-Mixte", "Pieper", "1", 1906, 1912)
_carrossier("Pieper", "Voiturette", "Voiturette", "1", 1899, 1903)
_carrossier("Pierce-Arrow", "Great Arrow", "Great Arrow", "1", 1904, 1909)
_carrossier("Pierce-Arrow", "Model 66", "66", "1", 1910, 1918)
_carrossier("Pipe", "Type 15/20 HP", "15/20", "1", 1904, 1907)
_carrossier("Pipe", "Type 60 HP", "60 HP", "1", 1907, 1912)
_carrossier("Pope", "Pope-Hartford Model 27", "Hartford", "1", 1903, 1914)
_carrossier("Pope", "Pope-Toledo", "Toledo", "1", 1903, 1909)
_carrossier("Pope", "Pope-Waverley", "Waverley", "1", 1903, 1908)
_carrossier("Porsche", "Lohner-Porsche", "Lohner-Porsche", "1", 1900, 1905)
_carrossier("Premier", "Model 6-60", "6-60", "1", 1910, 1915)
_carrossier("Protos", "Typ E1", "E1", "1", 1908, 1912)
_carrossier("Rambler", "Cross Country", "", "", 1910, 1913)
_carrossier("Rambler", "Model 63", "", "", 1902, 1903)
_carrossier("Regal", "Model T", "Model T", "1", 1912, 1918)
_carrossier("Regal", "Underslung", "Underslung", "1", 1910, 1914)
_carrossier("Renault", "Type AG", "AG", "1", 1905, 1910)
_carrossier("Renault", "Type AX", "AX", "1", 1908, 1914)
_carrossier("Renault", "Voiturette Type A", "Type A", "1", 1898, 1899)
_carrossier("Renault", "Voiturette Types B à E", "Type B", "1", 1900, 1903)
_carrossier("Reo", "Fifth", "Fifth", "1", 1912, 1915)
_carrossier("Reo", "Runabout", "Model A", "1", 1905, 1907)
_carrossier("Riker", "Electric Victoria", "Victoria", "1", 1897, 1900)
_carrossier("Rochet-Schneider", "15 HP", "15 HP", "1", 1910, 1914)
_carrossier("Rolls-Royce", "Silver Ghost", "40/50 HP", "1", 1906, 1926)
_carrossier("Saxon", "Model A", "Model A", "1", 1914, 1915)
_carrossier("Scripps-Booth", "Rocket", "Rocket", "1", 1913, 1914)
_carrossier("Simplex", "50 HP", "50 HP", "1", 1907, 1914)
_carrossier("Sizaire-Naudin", "Type C", "C", "1", 1910, 1913)
_carrossier("Sizaire-Naudin", "Type F1", "F1", "1", 1906, 1910)
_carrossier("Springuel", "Type 10/12 HP", "10/12 HP", "1", 1907, 1912)
_carrossier("Stanley", "Model EX", "Model EX", "1", 1906, 1908)
_carrossier("Stevens-Duryea", "Big Six", "Big Six", "1", 1907, 1915)
_carrossier("Stevens-Duryea", "Model L", "Model L", "1", 1902, 1905)
_carrossier("Stoewer", "Typ P5", "P5", "1", 1908, 1910)
_carrossier("Studebaker", "Electric", "Electric", "1", 1902, 1912)
_carrossier("Stutz", "Bearcat", "Bearcat", "1", 1912, 1925)
_carrossier("Thomas", "Flyer", "Flyer", "1", 1903, 1919)
_carrossier("Thomas", "Model 35", "Model 35", "1", 1907, 1909)
_carrossier("Turcat-Méry", "Type MJ", "MJ", "1", 1910, 1914)
_carrossier("Unic", "Taxi Type A", "Type A", "1", 1908, 1914)
_carrossier("Vauxhall", "30-98", "30-98", "1", 1913, 1927)
_carrossier("Vauxhall", "5 HP", "5 HP", "1", 1903, 1904)
_carrossier("Vauxhall", "D-Type", "D-Type", "1", 1912, 1922)
_carrossier("Vauxhall", "Prince Henry", "C-Type", "1", 1911, 1914)
_carrossier("Vinot-Deguingand", "Type BL", "BL", "1", 1912, 1916)
_carrossier("Vivinus", "Type 18/22 HP", "18/22 HP", "1", 1905, 1912)
_carrossier("Vivinus", "Voiturette", "Voiturette", "1", 1899, 1904)
_carrossier("Wanderer", "W1 Puppchen", "W1", "1", 1913, 1914)
_carrossier("White", "Model 40", "Model 40", "1", 1911, 1918)
_carrossier("White", "Steam Car", "Steam Car", "1", 1900, 1910)
_carrossier("Winton", "Model K", "Model K", "1", 1904, 1905)
_carrossier("Winton", "Motor Carriage", "Motor Carriage", "1", 1897, 1899)
_carrossier("Winton", "Six", "Six", "1", 1908, 1924)

# --- Voitures de course et de record 1870-1914 : couleur historique documentée de la voiture ---
def _record(marque, modele, generation, phase, annees, nom, teinte, url, rem):
    COULEURS.append(Couleur(marque, "", nom, teinte, "unie", [Cible(modele, generation, phase)], url, annees=annees,
                            remarques="Couleur historique de la voiture de course ou de record, pas une teinte de catalogue. " + rem,
                            a_verifier=[_VERIF, "code"]))

_record("Marmon", "Wasp", "Wasp", "1", (1911, 1911), "Jaune et noir (Wasp)", "jaune",
        "https://www.indianapolismotorspeedway.com/news-multimedia/news/2020/02/06/1911-secrets-of-the-marmon-wasp",
        "Caisse jaune à pointe arrière et détails noirs, couleurs de course Marmon qui ont valu à la voiture son surnom (Indianapolis Motor Speedway, The Henry Ford).")
_record("Benz", "Blitzen-Benz", "Blitzen", "1", (1909, 1913), "Blanc (couleur nationale allemande)", "blanc",
        "https://starmagazine.mbca.org/node/7148085",
        "Benz 200 PS peinte en blanc pour les records d'Hémery à Brooklands en novembre 1909 (The Star, MBCA) ; les exemplaires vendus aux États-Unis ont porté d'autres livrées.")
_record("Locomobile", "Old 16", "Old 16", "1", (1906, 1906), "Gris (peinture d'origine)", "gris",
        "https://www.thehenryford.org/collections/explore/artifact/20463",
        "Voiture conservée au Henry Ford Museum, jamais restaurée et portant encore sa peinture d'origine ; la fiche du musée indique gris, noir et rouge.")
_record("Jenatzy", "La Jamais Contente", "La Jamais Contente", "1", (1899, 1899), "Gris bleuté", "gris",
        "https://www.autrique.be/images/PDF/DossierPresseJenatzy/dossier_presse_Jenatzy.pdf",
        "Caisse en partinium peinte en gris bleuté (dossier de presse de la Maison Autrique) ; surnommée aussi « le Diable rouge » pour ses éléments rouges.")
_record("Peerless", "Green Dragon", "Green Dragon", "1", (1904, 1904), "Vert (Green Dragon)", "vert",
        "https://www.thehenryford.org/collections/explore/artifact/362944",
        "Couleur déduite du nom de la voiture, pilotée par Barney Oldfield de 1904 à 1908 (The Henry Ford) ; nuance exacte non documentée, plusieurs voitures successives ont porté ce nom.")
_record("Peugeot Sport", "L76", "L76 / L45", "1", (1912, 1914), "Bleu de France", "bleu", _RC,
        "Couleur nationale de course de la France, portée par les Peugeot de Grand Prix (vainqueur du GP de l'ACF 1912 avec Boillot) ; nuance exacte non documentée.")

# --- Teintes d'usine documentées 1870-1914 (en plus de l'entrée générique) ---
def _usine(marque, modele, generation, phase, annees, nom, teinte, url, rem):
    COULEURS.append(Couleur(marque, "", nom, teinte, "unie", [Cible(modele, generation, phase)], url, annees=annees,
                            remarques=rem + " Pas de code peinture à cette époque.", a_verifier=[_VERIF, "code"]))

_usine("Ford USA", "Model A (1903)", "Model A", "1", (1903, 1904), "Red", "rouge", "https://en.wikipedia.org/wiki/Ford_Model_A_(1903%E2%80%9304)",
       "Seule teinte livrée par l'usine pour le Model A de 1903-1904 selon Wikipedia ; certains exemplaires ont été repeints ensuite.")
_usine("Ford USA", "Model N", "Model N", "1", (1906, 1908), "Maroon", "rouge_fonce", "https://en.wikipedia.org/wiki/Ford_Model_N",
       "Seule teinte d'usine du Model N selon Wikipedia ; conceptcarz cite aussi Brewster Green et des journaux de 1907 mentionnent des voitures rouges et vertes (forum MTFCA).")
_usine("Ford USA", "Model N", "Model N", "1", (1906, 1908), "Brewster Green", "vert_bouteille", "https://www.conceptcarz.com/w7400/ford-model-n.aspx",
       "Seconde teinte citée par conceptcarz (Maroon ou Brewster Green) ; contredit par Wikipedia, qui ne retient que Maroon.")
_usine("Buick", "Model 10", "Model 10", "1", (1908, 1910), "Buick Gray (blanc cassé)", "creme", "https://rmsothebys.com/auctions/gc19/lots/r0003-1908-buick-model-10-runabout/",
       "Teinte blanc cassé de série du Model 10, à l'origine du surnom « White Streak » (RM Sotheby's, conceptcarz, Ingenium) ; aussi appelée « Buick White ».")
_usine("Mercer", "Raceabout Type 35", "35", "1", (1911, 1914), "Canary Yellow", "jaune", "https://www.motorsportmagazine.com/archive/article/march-1995/60/the-mercer/",
       "Jaune canari caractéristique du Raceabout, souvent avec filets noirs (Motor Sport 1995, catalogue Christie's) ; d'autres teintes ont existé.")
_usine("Rolls-Royce", "Silver Ghost", "40/50 HP", "1", (1907, 1907), "Silver (peinture aluminium, AX 201)", "argent", "https://www.motorsportmagazine.com/archive/article/march-1977/64/another-ghost-story/",
       "Teinte du seul exemplaire AX 201 (châssis 60551, carrosserie Barker), peint à la peinture aluminium avec accessoires argentés, qui a donné son nom au modèle ; les autres 40/50 HP étaient peintes à la demande par le carrossier.")
_usine("Dodge", "Model 30", "Model 30", "1", (1914, 1916), "Black (roues Dodge Blue)", "noir", "https://autotour.blogspot.com/2018/02/1915-dodge-brothers-model-30-35-touring.html",
       "Toutes les Dodge Brothers de 1915 étaient noires avec les rayons de roues bleus (« Dodge Blue », cité aussi par Barn Finds) ; source secondaire, années suivantes à vérifier.")
_usine("Cadillac", "Runabout", "Single", "1", (1903, 1904), "Maroon (moulures noires)", "rouge_fonce", "https://www.conceptcarz.com/w7396/cadillac-model-b.aspx",
       "Teinte d'usine d'origine citée pour les Cadillac Runabout / Tonneau de 1903 (conceptcarz) ; l'exemplaire du Henry Ford Museum est lui aussi bordeaux et noir.")
for _n, _t in [("Vermilion", "rouge"), ("Monitor Gray", "gris"), ("Mercedes Red", "rouge_fonce"), ("Yellow", "jaune")]:
    _usine("Stutz", "Bearcat", "Bearcat", "1", (1914, 1916), _n, _t, "https://en.wikipedia.org/wiki/Stutz_Bearcat",
           "Teintes du catalogue Stutz pour la Bearcat Series E (Vermilion, Monitor Gray, Mercedes Red selon Wikipedia ; Yellow ajouté par les catalogues de ventes aux enchères) ; la Series H de 1919 a reçu Yellow, Royal Red et Elephant Gray.")
_usine("Thomas", "Model 35", "Model 35", "1", (1907, 1908), "Grey (voiture du New York-Paris 1908)", "gris", "https://driversfoundation.org/register/14",
       "Teinte de l'exemplaire vainqueur du New York-Paris 1908 (National Historic Vehicle Register : extérieur gris, intérieur bordeaux), conservé au National Automobile Museum de Reno ; les autres Thomas étaient peintes à la demande.")
_usine("Packard", "Model 30", "Model 30", "1", (1911, 1912), "Packard Blue (filets gris)", "bleu", "https://www.conceptcarz.com/vehicle/z10139/Packard-Model-30.aspx",
       "Schéma de peinture standard des Packard 1911 selon conceptcarz : caisse Packard Blue à filets gris ; châssis, capot, radiateur, ailes et moulures noirs ; trains roulants gris à filets noirs sur les carrosseries ouvertes. Nuance exacte du bleu non précisée par la source ; teintes des millésimes 1907-1910 non documentées.")
_record("Renault", "Type AK 90 CV", "AK", "1", (1906, 1906), "Rouge (Grand Prix de l'ACF 1906)", "rouge",
        "https://www.motorsportmagazine.com/archive/article/july-1982/57/clip-past",
        "Les trois Renault du Grand Prix de l'ACF 1906 (3A Szisz, 3B Edmond, 3C Richez) étaient peintes en rouge selon Motor Sport et supercars.net : les couleurs nationales n'étaient pas imposées, d'où une voiture française rouge et non bleue.")
_record("Riker", "Electric Torpedo", "Torpedo", "1", (1901, 1901), "Noir", "noir",
        "https://www.thehenryford.org/collections/explore/artifact/225977",
        "Exemplaire unique (record de vitesse électrique, Coney Island 1901) conservé par The Henry Ford, dont la fiche indique la couleur noire ; rien ne prouve que la peinture actuelle soit celle de 1901.")
for _n, _t in [("Black (panneaux bleus)", "bleu"), ("Black (panneaux verts)", "vert"), ("Black (panneaux bordeaux)", "rouge_fonce")]:
    _usine("Baker Electric", "Model V", "Model V", "1", (1910, 1911), _n, _t, "https://en.wikipedia.org/wiki/Baker_Motor_Vehicle",
           "Selon Wikipedia (d'après une publicité de fin 1910), la Baker Electric quatre places était peinte en noir avec des panneaux bleus, verts ou bordeaux au choix ; la teinte classée ici est celle des panneaux, les nuances exactes ne sont pas précisées.")
_usine("Chevrolet", "Classic Six", "Series C", "1", (1912, 1914), "Chevrolet Blue (filets gris clair)", "bleu", "https://en.wikipedia.org/wiki/Chevrolet_Series_C_Classic_Six",
       "Seule teinte de série selon Wikipedia : caisse, châssis et roues en Chevrolet Blue, capot, ailes et bavolets noirs, filets gris clair sur la caisse et les roues ; Old Cars Weekly évoque aussi des teintes d'origine bleue, grise et noire. Nuance exacte du bleu non précisée.")
_usine("Cadillac", "Model 30", "Model 30", "1", (1911, 1913), "Blue (filets clairs)", "bleu", "https://newcadillacdatabase.org/static/CDB/Dbas_txt/Pho_13.htm",
       "Teinte standard 1913 de toutes les carrosseries ouvertes selon la Cadillac Database (bleu à fins filets clairs, ailes noires) ; une fiche de fabrication Cadillac de 1911 citée par RM Sotheby's indique déjà une caisse bleue à roues crème. Nuance exacte non précisée.")
_usine("Cadillac", "Model 30", "Model 30", "1", (1913, 1913), "Steel Gray (Torpedo)", "gris", "https://newcadillacdatabase.org/static/CDB/Dbas_txt/Pho_13.htm",
       "Teinte standard 1913 de la carrosserie Torpedo selon la Cadillac Database : gris acier avec moulures, capot et ailes noirs.")
_usine("Overland", "Model 69", "", "", (1912, 1913), "Overland Blue (roues Battleship Gray)", "bleu_fonce", "https://gahistoricnewspapers.galileo.usg.edu/lccn/sn89053729/1912-10-12/ed-3/seq-27/",
       "Publicités Willys-Overland d'août et octobre 1912 pour la Model 69 du millésime 1913 : caisse « dark Overland blue », roues gris « battleship ». La Model 79 qui lui succède en 1914 est annoncée en Brewster green à filets vert clair.")
_usine("Reo", "Fifth", "Fifth", "1", (1915, 1915), "Cobalt Blue (trains roulants noirs)", "bleu", "https://historicnewspapers.sc.edu/lccn/sn86063789/1915-04-08/ed-1/seq-8/",
       "Publicité d'un concessionnaire Reo d'avril 1915 donnant les caractéristiques de la Reo the Fifth 1915 : « Finish: Body, Cobalt blue; running gear, black ». Une publicité du millésime 1916 annonce la teinte Golden Olive ; teintes 1912-1914 non documentées.")
_usine("Jeffery", "Model 93", "Model 93", "1", (1914, 1914), "Brewster Green", "vert_bouteille", "https://panewsarchive.psu.edu/lccn/sn85038411/1914-05-23/ed-1/seq-7/ocr/",
       "Publicité Jeffery du Harrisburg Telegraph du 23 mai 1914 (caractéristiques de la Jeffery Four) : « Color: Brewster green » (texte OCR dégradé, à relire sur le fac-similé). Une publicité de janvier 1916 annonce une finition « light Brewster green ».")

# --- 1914-1935 : châssis de luxe carrossés à la demande (entrée générique) ---
_carrossier("Alfa Romeo", "6C 1500", "6C 1500", "1", 1927, 1929)
_carrossier("Alfa Romeo", "6C 1750", "6C 1750", "1", 1929, 1933)
_carrossier("Alfa Romeo", "6C 2300", "6C 2300", "1", 1934, 1939)
_carrossier("Alfa Romeo", "8C 2300", "8C 2300", "1", 1931, 1934)
_carrossier("Alfa Romeo", "RL", "RL", "1", 1922, 1927)
_carrossier("Alfa Romeo", "RM", "RM", "1", 1923, 1925)
_carrossier("Alvis", "3½ Litre", "SA 25.63", "1", 1935, 1936)
_carrossier("Alvis", "Speed 20", "SA/SB", "1", 1932, 1934)
_carrossier("Ballot", "2 LS", "2 LS", "1", 1922, 1925)
_carrossier("Ballot", "2 LT", "2 LT", "1", 1923, 1928)
_carrossier("Ballot", "RH", "RH", "1", 1928, 1932)
_carrossier("Bentley", "3 Litre", "3 Litre", "1", 1921, 1929)
_carrossier("Bentley", "3½ Litre", "Derby", "1", 1933, 1937)
_carrossier("Bentley", "4½ Litre", "4½ Litre", "1", 1927, 1931)
_carrossier("Bentley", "4½ Litre Blower", "4½ Litre", "C", 1929, 1931)
_carrossier("Bentley", "6½ Litre", "6½ Litre", "1", 1926, 1930)
_carrossier("Bentley", "8 Litre", "8 Litre", "1", 1930, 1932)
_carrossier("Bentley", "Speed Six", "6½ Litre", "C", 1929, 1930)
_carrossier("Bugatti", "Type 30", "Type 30", "1", 1922, 1926)
_carrossier("Bugatti", "Type 38", "Type 38", "1", 1926, 1927)
_carrossier("Bugatti", "Type 40", "Type 40", "1", 1926, 1930)
_carrossier("Bugatti", "Type 41 Royale", "Type 41", "1", 1929, 1933)
_carrossier("Bugatti", "Type 43", "Type 43", "1", 1927, 1931)
_carrossier("Bugatti", "Type 44", "Type 44", "1", 1927, 1930)
_carrossier("Bugatti", "Type 46", "Type 46", "1", 1929, 1936)
_carrossier("Bugatti", "Type 49", "Type 49", "1", 1930, 1934)
_carrossier("Bugatti", "Type 50", "Type 50", "1", 1930, 1934)
_carrossier("Bugatti", "Type 55", "Type 55", "1", 1932, 1935)
_carrossier("Bugatti", "Type 57", "Type 57", "1", 1934, 1940)
_carrossier("Cunningham", "V8 Model 1", "V8", "1", 1916, 1931)
_carrossier("Delage", "CO", "CO", "1", 1918, 1922)
_carrossier("Delage", "D6", "D6", "1", 1930, 1933)
_carrossier("Delage", "D6", "D6-11", "1", 1932, 1934)
_carrossier("Delage", "D6", "D6-60", "1", 1935, 1937)
_carrossier("Delage", "D6", "D6-65", "1", 1934, 1935)
_carrossier("Delage", "D6", "D6-80", "1", 1935, 1937)
_carrossier("Delage", "D8", "D8", "1", 1929, 1934)
_carrossier("Delage", "D8", "D8-85", "1", 1934, 1935)
_carrossier("Delage", "DE", "DE", "1", 1923, 1928)
_carrossier("Delage", "DI", "DI", "1", 1923, 1928)
_carrossier("Delage", "DM", "DM", "1", 1926, 1930)
_carrossier("Delage", "DR", "DR", "1", 1927, 1932)
_carrossier("Delahaye", "Type 134", "134", "1", 1933, 1946)
_carrossier("Delahaye", "Type 135", "135", "1", 1935, 1954)
_carrossier("Delahaye", "Type 138", "138", "1", 1933, 1935)
_carrossier("Delaunay-Belleville", "VL8", "VL8", "1", 1931, 1936)
_carrossier("Doble", "Model D", "", "", 1922, 1923)
_carrossier("Doble", "Model E", "", "", 1923, 1931)
_carrossier("Duesenberg", "Model A", "A", "1", 1921, 1926)
_carrossier("Duesenberg", "Model J", "J", "1", 1928, 1937)
_carrossier("Duesenberg", "Model SJ", "SJ", "1", 1932, 1937)
_carrossier("Duesenberg", "Model SSJ", "SSJ", "1", 1935, 1935)
_carrossier("Duesenberg", "Model X", "X", "1", 1927, 1927)
_carrossier("Excelsior", "Adex", "Adex", "1", 1920, 1926)
_carrossier("Excelsior", "Albert I", "Albert I", "1", 1923, 1929)
_carrossier("Hispano-Suiza", "H6B", "H6 / H6B", "1", 1919, 1933)
_carrossier("Hispano-Suiza", "H6C", "H6C Boulogne", "1", 1924, 1934)
_carrossier("Hispano-Suiza", "J12", "J12", "1", 1931, 1938)
_carrossier("Hispano-Suiza", "K6", "K6", "1", 1934, 1937)
_carrossier("Hispano-Suiza", "T49", "T49", "1", 1924, 1930)
_carrossier("Horch", "670 V12", "670", "1", 1931, 1934)
_carrossier("Invicta", "4½ Litre S-Type", "S-Type", "1", 1930, 1933)
_carrossier("Isotta Fraschini", "Tipo 8A", "8A", "1", 1924, 1931)
_carrossier("Lagonda", "M45", "M45", "1", 1933, 1935)
_carrossier("Lancia", "Astura", "Astura", "1", 1931, 1939)
_carrossier("Lancia", "Dilambda", "Dilambda", "1", 1929, 1935)
_carrossier("Maybach", "Maybach DS7 Zeppelin", "DS7", "1", 1929, 1933)
_carrossier("Maybach", "Maybach DS8 Zeppelin", "DS8", "1", 1930, 1939)
_carrossier("Mercedes-Benz", "380", "W22", "1", 1933, 1934)
_carrossier("Mercedes-Benz", "500 K", "W29", "500", 1934, 1936)
_carrossier("Mercedes-Benz", "770 Grand Mercedes", "W07 / W150", "1", 1930, 1943)
_carrossier("Mercedes-Benz", "SSK", "W06", "1", 1928, 1932)
_carrossier("Minerva", "20 CV", "20 CV", "1", 1920, 1923)
_carrossier("Minerva", "AC", "AC", "1", 1925, 1927)
_carrossier("Minerva", "AK", "AK", "1", 1927, 1937)
_carrossier("Minerva", "AL", "AL", "1", 1930, 1937)
_carrossier("Rolls-Royce", "20 HP", "20 HP", "1", 1922, 1929)
_carrossier("Rolls-Royce", "20/25", "20/25", "1", 1929, 1936)
_carrossier("Rolls-Royce", "Phantom", "Phantom I", "1", 1925, 1929)
_carrossier("Rolls-Royce", "Phantom", "Phantom II", "1", 1929, 1935)
_carrossier("Simplex", "Crane-Simplex Model 5", "Model 5", "1", 1915, 1917)

# --- 1914-1935 : teintes d'usine documentées ---
COULEURS += [
    Couleur("Pontiac", "", nom, teinte, "non_precisee", [Cible("Deluxe", "1935")], _UC.format("pontiac_1936"), annees=(1936, 1936),
            remarques="Teinte Pontiac 1936 d'après le nuancier recopié par uniquecarsandparts.com.au (six teintes, sans numéro de combinaison ni de retouche ; liste sans doute partielle).",
            a_verifier=[_VERIF, "code", "liste partielle"])
    for nom, teinte in [("Martini Brown", "marron"), ("Sand Dune Cream", "creme"), ("Santa Fe Beige", "beige"),
                        ("Harbor Mist Gray", "gris"), ("Pontiac Blue", "bleu"), ("Dusty Gray", "gris")]
]

# --- 1914-1935 : voitures de Grand Prix, couleurs nationales de course (même règle que _RACE ci-dessus) ---
_RACE2 = [
    ("Auto Union", [("Type A", "Typ A"), ("Type B", "Typ B")], "Argent (aluminium)", "argent", "speciale",
     "« Flèches d'argent » : argent à la place du blanc national allemand."),
    ("Maserati", [("Tipo 26", "Tipo 26"), ("8CM", "8CM"), ("V8RI", "V8RI")], "Rosso corsa", "rouge", "unie",
     "Couleur nationale de course de l'Italie."),
    ("Bugatti", [("Type 37", "Type 37")], "Bleu de France", "bleu", "unie", "Couleur nationale de course de la France."),
    ("Delage", [("15 S8", "15 S8"), ("2 LCV", "2 LCV")], "Bleu de France", "bleu", "unie", "Couleur nationale de course de la France."),
    ("Ballot", [("3 Litre Grand Prix", "3/8 LC"), ("Indianapolis", "5/8 LC")], "Bleu de France", "bleu", "unie",
     "Couleur nationale de course de la France."),
    ("Salmson", [("GP", "Grand Prix")], "Bleu de France", "bleu", "unie", "Couleur nationale de course de la France."),
    ("Amilcar", [("C6", "C6")], "Bleu de France", "bleu", "unie", "Couleur nationale de course de la France."),
    ("Duesenberg", [("Grand Prix", "183")], "Blanc (couleur nationale des États-Unis)", "blanc", "unie",
     "Couleur nationale de course des États-Unis (blanc, châssis ou bandes bleus) ; voitures du Grand Prix de l'ACF 1921."),
]
for marque, cibles, nom, teinte, fin, rem in _RACE2:
    COULEURS.append(Couleur(marque, "", nom, teinte, fin, [Cible(m, g) for m, g in cibles], _RC,
                            remarques=rem + " Couleur déduite de la règle des couleurs nationales, pas d'une source propre à ce modèle ; les exemplaires privés ou de record ont pu varier.",
                            a_verifier=[_VERIF, "code", "couleur déduite de la règle nationale"]))
_DS34 = [("246-30295", "New State Blue", "bleu"), ("246-30405", "Asbury Blue", "bleu"), ("246-30407", "Skylark Gray", "gris"),
         ("246-30434", "Cascade Gray", "gris"), ("246-30527", "Cheruit Blue", "bleu"), ("246-30698", "Carotte", "orange"),
         ("246-30715", "Explorer Blue", "bleu"), ("246-30716", "Palm Beach Gray", "gris"), ("246-30717", "Baden Green", "vert"),
         ("246-30718", "Star Blue", "bleu"), ("246-30721", "Fisherman Blue", "bleu"), ("246-30723", "Blue Green", "turquoise"),
         ("246-30724", "Purple Blue", "bleu"), ("", "Cedarbird Polychromatic", "autre"), ("", "Dorset Gray Polychromatic", "gris"),
         ("", "Dusty Gray Polychromatic", "gris"), ("", "Eel Gray Polychromatic", "gris"),
         ("", "Gunmetal Medium Polychromatic", "gris_anthracite"), ("", "Lochinvar Gray Polychromatic", "gris")]
COULEURS += [
    Couleur("DeSoto", code, nom, teinte, "metallisee" if "Polychromatic" in nom else "non_precisee", [Cible("Airflow", "SE")],
            _UC.format("desoto_1934"), annees=(1934, 1934),
            remarques="Teinte De Soto 1934 d'après le nuancier DuPont recopié par uniquecarsandparts.com.au ; "
                      + ("code = numéro de retouche DuPont DUCO, pas un code usine." if code else "teinte « Polychromatic » sans numéro de retouche.")
                      + " Famille de teinte déduite du nom.",
            a_verifier=[_VERIF] + ([] if code else ["code"]))
    for code, nom, teinte in _DS34
]
_AU35_SRC = "https://www.acdclub.org/forum/auburn-acd-forums/2896-red-paint-for-auburn-speedster"
_AU35 = [("LE-30VV", "Black", "noir"), ("IM-1383", "Desdemona Blue", "bleu"), ("IM-510", "Storm King Green", "vert"),
         ("IM-608", "Swiss Green", "vert"), ("IM-798", "Empress Beige", "beige"), ("IM-1152", "Burnt Rust", "marron"),
         ("IM-1053", "Palm Beach Tan", "beige"), ("IM-61", "Neptune Blue", "bleu"), ("IM-1454", "Delray Grey", "gris"),
         ("IM-488", "Caramel Beige", "beige"), ("IM-876", "Sandeen", "autre"), ("IM-749", "Britannica Beige", "beige")]
COULEURS += [
    Couleur("Auburn", code, nom, teinte, "non_precisee", [Cible("851", "851")], _AU35_SRC, annees=(1935, 1935),
            remarques="Teinte Auburn 1935 d'après le « Auburn-Cord Color schedule, Ditz-Lac Intermix System » recopié sur le forum de l'ACD Club ; "
                      "code = numéro de retouche Ditzler, pas un code usine. Le Cigarette Cream souvent cité pour les Speedster 851 figure "
                      "dans la liste 1936 de ce barème, pas dans celle de 1935. Famille de teinte déduite du nom.",
            a_verifier=[_VERIF, "copie de forum"])
    for code, nom, teinte in _AU35
]
_VCCA32 = "https://vccachat.org/ubbthreads.php/topics/180912/re-1932-coupe-blue-color-code.html"
COULEURS += [
    Couleur("Chevrolet", "", nom, "bleu", "nacree" if "opalescent" in nom else "non_precisee", [Cible("Confederate", "BA")], _VCCA32,
            annees=(1932, 1932),
            remarques="Selon un conseiller technique du forum du Vintage Chevrolet Club of America, seuls ces quatre bleus ont été utilisés sur "
                      "les Chevrolet 1932 construites aux États-Unis ; les autres teintes 1932 (verts, gris, beiges, noir…) ne sont pas listées ici.",
            a_verifier=[_VERIF, "code", "liste partielle", "copie de forum"])
    for nom in ("Serge Blue", "Blue Bell Blue", "Manganese Blue", "Dagestan Blue (opalescent)")
]
_VCCA28 = "https://vccachat.org/ubbthreads.php/topics/90048/paint-colors-1928-sedan.html"
COULEURS += [
    Couleur("Chevrolet", "", nom, teinte, "non_precisee", [Cible("Capitol / National", "AA-AB")], _VCCA28, annees=(1928, 1928),
            remarques="Teinte Chevrolet 1928 citée sur le forum du Vintage Chevrolet Club of America d'après les « Chevrolet Duco Specifications » : "
                      + rem + " Liste partielle.",
            a_verifier=[_VERIF, "code", "liste partielle", "copie de forum"])
    for nom, teinte, rem in [("Faunce Green", "vert", "caisse des conduites intérieures du début 1928."),
                             ("Dunsmuir Gray", "gris", "teinte associée au Faunce Green (deux tons)."),
                             ("Genesee Blue", "bleu", "seul bleu de la liste, réservé à l'Imperial."),
                             ("Romany Red", "rouge", "réservé au Convertible Sport Cabriolet.")]
]
_VCCA = "https://vccachat.org/ubbthreads.php/topics/{}"
def _chevy_forum(modele, generation, annees, url, liste, rem):
    for nom, teinte in liste:
        COULEURS.append(Couleur("Chevrolet", "", nom, teinte, "non_precisee", [Cible(modele, generation)], url, annees=annees,
                                remarques=rem + " Teinte citée sur le forum du Vintage Chevrolet Club of America d'après les « Chevrolet Duco "
                                          "Specifications » ; teinte principale de caisse d'une combinaison souvent bicolore (ailes noires) ; liste partielle.",
                                a_verifier=[_VERIF, "code", "liste partielle", "copie de forum"]))

_chevy_forum("Superior", "Superior", (1925, 1925), _VCCA.format("311694/v91.html"),
             [("Cobalt Blue", "bleu"), ("Buckingham Gray", "gris")],
             "Les deux combinaisons des Superior Touring et Roadster 1925 (la grise avec filet bleu).")
_chevy_forum("International", "AC-AE", (1929, 1929), _VCCA.format("405197/paint-color-questions-1929-coupe.html"),
             [("Coolie Blue", "bleu"), ("Driftwood Smoke", "gris"), ("Bennington Blue", "bleu"), ("Paris Gray", "gris"),
              ("Aiken Green", "vert"), ("Russian Brown", "marron"), ("English Gray", "gris"), ("Black", "noir")],
             "Teintes des Coupe et Sport Coupe 1929 construits aux États-Unis (associées selon le cas à Lindbergh Blue, Kremlin Maroon, Pioneer Green ou Green Gray).")
_chevy_forum("International", "AC-AE", (1929, 1929), _VCCA.format("499/original-motor.html"),
             [("Crockett Brown", "marron"), ("Sagamore Green", "vert"), ("Boulevard Maroon", "rouge_fonce")],
             "Combinaisons de l'Imperial Sedan de janvier 1929 (Crockett Brown avec Mistino Gray ; n° 12 noir et Sagamore Green ; n° 24 Boulevard Maroon et noir).")
_chevy_forum("International", "AC-AE", (1930, 1930), _VCCA.format("ubb/printthread/Board/1/main/358/type/thread.html"),
             [("Classic Blue", "bleu")], "Coach 1930 : bas de caisse et roues Classic Blue, haut noir, filets Tusk Ivory.")
_chevy_forum("International", "AC-AE", (1931, 1931), _VCCA.format("180730/harrys31coach.html"),
             [("Serge Blue", "bleu")], "Combinaison n° 72 des modèles 1931 (retouche Ditzler IM-934).")
_chevy_forum("Master", "1933", (1933, 1934), _VCCA.format("358370/35pete.html"),
             [("Regent Maroon", "rouge_fonce"), ("Admiral Blue", "bleu_fonce"), ("Arcadian Green", "vert"), ("Pueblo Brown", "marron"),
              ("Black", "noir"), ("Penguin Gray", "gris"), ("Oxblood Red", "rouge_fonce"), ("Scarab Green", "vert"),
              ("Malay Brown Light", "marron"), ("Kingswood Gray", "gris")],
             "Liste tirée des bulletins Duco n° 8 et 9 ; millésime exact (1933 ou 1934) à vérifier ; une plaque de Master 1933 citée ailleurs porte « Paint No 139 Regent Maroon ».")
_chevy_forum("Master", "1933", (1935, 1935), _VCCA.format("426017/tonyw.html"),
             [("Pinehurst Green", "vert_bouteille")], "Seul vert (foncé) du millésime 1935 selon le conseiller technique du club.")
_PLY_SRC = "https://www.uniquecarsandparts.com.au/manufacturer_color_plymouth"
def _plymouth(modele, generation, an, familles):
    for teinte, noms in familles:
        for nom in noms:
            COULEURS.append(Couleur("Plymouth", "", nom, teinte, "non_precisee", [Cible(modele, generation)], _PLY_SRC, annees=(an, an),
                                    remarques=f"Teinte Plymouth {an} d'après la table de référence par année et par famille de couleur de "
                                              "uniquecarsandparts.com.au (aucun code usine indiqué pour ces années) ; famille de teinte = rubrique de la source.",
                                    a_verifier=[_VERIF, "code"]))

_plymouth("Model U", "Model U", 1929, [
    ("noir", ["Black"]), ("bleu", ["Marine Blue", "Marquette Blue", "Mexican Turquoise Blue", "Top Gallant Blue"]),
    ("marron", ["Thorne Brown"]), ("gris", ["Buckingham Gray", "Dundee Gray", "Norman Gray"])])
_plymouth("PA", "PA", 1931, [
    ("bleu", ["Templar Blue", "Salamanca Blue", "Packard Blue", "Marquette Blue", "Gettysburg Blue Dark", "Ching Blue", "Byram Blue"]),
    ("marron", ["Trooper Tan", "Thorne Brown", "Sahara Tan", "Imperial Champagne Tan", "Haverhill Brown", "Desert Sand (Nassau Tan)",
                "Copra Drab", "Chicle Drab", "Boone Brown"]),
    ("gris", ["Lockhaven Gray", "Hanover Gray", "Granada Jade Gray", "Dustproof Gray Light", "Cloud Gray", "Cigarette", "Auto Gray Deep"]),
    ("vert", ["Valencia Green", "Spruce Green", "Pine Ridge Green", "Gulfweed Green", "Fennimore Green", "Crescendo Green", "Bamboo Green"]),
    ("rouge_fonce", ["Crown Maroon", "De Luxe Maroon Dark", "De Luxe Maroon Light", "March Bloodstone Red", "State Maroon"])])
_plymouth("PA", "PA", 1932, [
    ("noir", ["Black"]), ("bleu", ["Hathor Blue", "Limousine Blue", "Pilot Blue"]),
    ("beige", ["Tuscan Tan", "Merrimac Beige", "Biscay Sand", "Aurora Sand"]), ("gris", ["Uhlan Gray", "Phantom Gray"]),
    ("vert", ["Myll Green", "Gascony Green"]), ("rouge_fonce", ["State Maroon", "De Luxe Maroon Light", "De Luxe Maroon Deep"])])

for _n, _t, _r in [("Sage Green (filets Faerie Red)", "vert_clair", "teinte de lancement du Coach (ailes noires) ; conceptcarz l'attribue au Coupe."),
                   ("Arizona Grey", "gris", "teinte de lancement du Coupe selon Wikipedia (ailes noires)."),
                   ("Blue", "bleu", "ajouté en août 1926 : Coupe bleu à filet rouge, Coach bleu ou gris à filet orange ; nom exact non donné.")]:
    _usine("Pontiac", "Series 6-27", "1926", "1", (1926, 1926), _n, _t, "https://en.wikipedia.org/wiki/Pontiac_6",
           "Pontiac Six 1926 : " + _r)
for _n, _t, _r in [("Cadillac Green", "vert", "toutes les carrosseries ouvertes, pièces standard en émail noir."),
                   ("Brewster Green (haut de caisse noir)", "vert_bouteille", "carrosseries fermées : panneaux inférieurs Brewster green, panneaux supérieurs noirs.")]:
    _usine("Cadillac", "Type 59", "Type 59", "1", (1922, 1923), _n, _t, "https://www.newcadillacdatabase.org/static/CDB/Dbas_txt/Cad22-31.htm",
           "Finition standard décrite par la Cadillac Database pour le début des années 1920 (page 1922-1931 ; le type exact, 59 ou 61, est à vérifier) : " + _r)

# --- 1914-1935, Europe : teintes d'usine documentées ---
_A7_SRC = "https://austinsevenfriends.co.uk/Bruce/Austin_colours.htm"
_A7 = [("Black", "noir", (1923, 1936), "Chummy 1923-1930, sports Nippy et Speed 1933-1936."),
       ("Pale Blue", "bleu_clair", (1923, 1930), "Chummy 1923-1930."),
       ("Royal Blue", "bleu", (1923, 1929), "Chummy 1923-1925 ; teinte standard de tous les modèles en 1929 selon le forum du club."),
       ("Maroon", "rouge_fonce", (1923, 1930), "Chummy 1923-1930 ; teinte standard de tous les modèles en 1929 selon le forum du club."),
       ("Kingfisher Blue", "bleu", (1924, 1924), "Sports d'usine 1924."),
       ("Primrose", "jaune", (1926, 1936), "Saloon tôlée d'octobre 1926 (Primrose et noir) ; sports Nippy et Speed 1933-1936."),
       ("Oxford Blue", "bleu_fonce", (1926, 1930), "Chummy 1926-1930."),
       ("Red", "rouge", (1926, 1930), "Chummy 1926-1930."),
       ("Dove Grey", "gris_clair", (1926, 1930), "Chummy 1926-1930."),
       ("Dark Green", "vert_bouteille", (1926, 1930), "Chummy 1926-1930."),
       ("Battleship Grey", "gris", (1929, 1929), "Tourers 1929, selon le forum du club (austinsevenfriends, fil « Paint question »)."),
       ("Dual Brown Grey", "gris", (1929, 1929), "Saloons 1929, selon le forum du club ; teinte classée grise d'après le nom."),
       ("Turquoise Blue", "turquoise", (1933, 1936), "Sports Nippy et Speed 1933-1936."),
       ("Cherry Red", "rouge", (1933, 1936), "Sports Nippy et Speed 1933-1936.")]
COULEURS += [
    Couleur("Austin", "", nom, teinte, "unie", [Cible("Seven", "Seven")], _A7_SRC, annees=annees,
            remarques="Teinte d'usine de l'Austin Seven selon la page « What colour is that Seven? » du site Austin Seven Friends : " + rem
                      + " Sauf mention contraire, ailes, marchepieds et capote noirs ; les carrossiers (Gordon England, Swallow…) avaient leurs propres teintes, non reprises ici. Pas de code peinture.",
            a_verifier=[_VERIF, "code"])
    for nom, teinte, annees, rem in _A7
]
for _n, _t in [("Grau (Kotflügel schwarz)", "gris"), ("Dunkelblau (Kotflügel schwarz)", "bleu_fonce")]:
    _usine("Opel", "P4", "P4", "1", (1935, 1937), _n, _t, "https://de.motor1.com/news/487736/opel-p4-1935-oldtimer-historie/",
           "Selon motor1.com (rétrospective Opel P4) et classic-trader, la P4 n'était livrable au lancement qu'en deux teintes, gris et bleu foncé, toujours avec ailes noires ; nuances exactes et évolutions ultérieures non précisées.")

# --- 1935-1950 : nuanciers DuPont recopiés par uniquecarsandparts.com.au (code = numéro de retouche DUCO) ---
def _duco(marque, cibles, an, slug, liste, note=""):
    for code, nom, comb in liste:
        COULEURS.append(Couleur(marque, code, nom, _t_us(nom.replace("Carlsbad ", "")),
                                "metallisee" if ("Metallic" in nom or "Metalli-Chrome" in nom) else "non_precisee",
                                [Cible(m, g) for m, g in cibles], _UC.format(slug), annees=(an, an),
                                remarques=f"Teinte {marque} {an} ; combinaison(s) usine n° {comb} ((U) = haut de caisse, (L) = bas de caisse des deux tons) ; "
                                          "le code est le numéro de retouche DuPont DUCO, pas un code usine." + note,
                                a_verifier=[_VERIF]))

_CAD = [("Series 62", "1940"), ("Sixty Special", "1938"), ("Series 75", "1936")]
_duco("Cadillac", _CAD, 1941, "cadillac_1941", [
    ("202-33069-MM", "Valcour Maroon Metallic", "59"), ("202-34407", "Oceano Blue Metallic", "63 (L)"),
    ("202-34408", "Gunmetal Gray Metallic", "54, 62 (L)"), ("202-34409-G", "El Centro Green Metallic", "55, 61 (L)"),
    ("246-34411", "Rivermist Gray", "60 (U)"), ("202-34412", "Berkshire Green Metallic", "64 (U)"),
    ("202-34413", "Fairoaks Green Metallic", "61 (U)"), ("202-34414", "Crystal Blue Metallic", "63 (U)"),
    ("202-34415-G", "Cimarron Green Metallic", "64 (L)"), ("202-34416", "Berkley Gray Metallic", "62 (U)"),
    ("202-34418", "Managua Beige Metallic", "56"), ("202-34419", "Monica Blue Metallic", "57"),
    ("202-34421", "McKinley Gray Metallic", "58"), ("246-52906", "Antoinette Blue", "52"),
    ("246-53364", "Cavern Green", "53"), ("246-53904", "Dusty Gray", "60 (L)")])
_duco("Cadillac", _CAD, 1946, "cadillac_1946", [
    ("202-33094-M", "Madeira Maroon Metallic", "9"), ("202-34408", "Gunmetal Gray Metallic", "4, 13 (L)"),
    ("202-34851-G", "Ivy Green Dark Metallic", "5, 12 (L)"), ("202-34854", "Sussex Gray Metallic", "8"),
    ("202-34861-G", "Asbury Green Metallic", "12 (U)"), ("246-52906", "Antoinette Blue", "2"), ("246-53364", "Cavern Green", "3"),
    ("246-54619", "London Gray", "120, 15 (L), 19 (L), 20 (L), 21 (U)"), ("246-54621", "Richmond Gray", "15 (U)"),
    ("202-54622", "Berkley Gray Metallic", "13 (U)"), ("202-54623", "Seine Blue Metallic", "121, 19 (U), 21 (L)"),
    ("202-54624-G", "Burbank Green Metallic", "20 (U)"), ("202-54625", "Honey Beige Metallic", "16"),
    ("202-54626", "Beldon Blue Metallic", "17")])
_duco("Cadillac", _CAD, 1948, "cadillac_1948", [
    ("246-2048", "Black", "1"), ("202-33094-M", "Madeira Maroon Metallic", "9"), ("202-34780-G", "Lucerne Green Metallic", "16, 19 (L)"),
    ("202-51568", "Amherst Blue Metallic", "2"), ("246-53364", "Cavern Green", "3"), ("202-54626", "Beldon Blue Metallic", "17, 20 (L)"),
    ("202-54885", "El Paso Beige Metallic", "6"), ("202-54888", "Vista Gray Metallic", "15 (U)"),
    ("246-70397", "French Gray", "10, 15 (L), 19 (U)"), ("202-81200-G", "Cypress Green Metallic", "5, 12 (L)"),
    ("202-81201", "Kingswood Gray Metallic", "8, 13 (U)"), ("202-81202", "Tyrolian Gray Metallic", "4, 13 (L)"),
    ("202-81203", "Ardsley Green Metallic", "12 (U)"), ("246-81204", "Horizon Blue", "7, 20 (U)")],
    note=" La source imprime aussi 202-34626 pour Beldon Blue.")
_duco("Buick", [("Roadmaster", "1949"), ("Special", "1949")], 1949, "gm_1949", [
    ("246-2048", "Carlsbad Black", "49-01, 49-23 (L)"), ("260-55254", "Bahama Blue Metalli-Chrome", "49-02"),
    ("260-55245", "Sunmist Gray Metalli-Chrome", "49-03, 49-25 (L)"), ("246-51252", "Verde Green", "49-04, 49-26 (L)"),
    ("202-55317", "Elan Blue Metallic", "49-05"), ("246-52881", "Sequoia Cream", "49-07"), ("246-55066", "Cumulus Gray", "49-08"),
    ("202-39286", "Regency Blue Metallic", "49-09, 49-24 (L)"), ("202-36721", "Allendale Green Metallic", "49-10, 49-27 (L), 49-28 (L)"),
    ("260-55261", "Gala Green Metalli-Chrome", "49-11"), ("202-55104-M", "Royal Maroon Metallic", "49-12, 49-28 (L)"),
    ("202-55346", "Cirrus Green Metallic", "49-13, 49-20 (L)"), ("246-50145", "Old Ivory", "49-14"),
    ("202-36313", "Calvert Blue Metallic", "49-15, 49-22 (L)"), ("202-55457", "Mariner Blue Metallic", "49-16, 49-21 (L)"),
    ("202-39111", "Nickel Gray Metallic", "49-17, 49-29 (L)"), ("202-55454", "Sand Gray Metallic", "49-20 à 49-29 (U)")])
_duco("Oldsmobile", [("76", "1949"), ("88", "1949"), ("98", "1949")], 1949, "gm_1949", [
    ("246-39805", "Almond Green", "41C"), ("202-55104-M", "Garnet Maroon Metallic", "42"), ("246-54869-M", "Chariot Red", "42C"),
    ("246-39865", "Tawnee Buff", "43, 43A (L)"), ("246-5265", "Nankeen Cream", "43C"), ("246-39843", "Crest Blue", "44, 44A (L)"),
    ("202-39258", "Serge Blue Metallic", "45, 44A (U)"), ("202-51572", "Praline Brown Metallic", "46, 43A (U)"),
    ("246-55277", "Silver Gray", "47, 47A (L)"), ("202-55324", "Metal Gray Metallic", "48, 47A (U)"),
    ("202-34851-G", "Ivy Green Metallic", "49, 49B (U)"), ("202-31680-G", "Sea Foam Green Metallic", "49C, 49B (L)")])

# Cadillac 1951 et 1952 (phases 1949-1953 / 1950-1958) : palettes 1949-1950 non trouvées en texte
_CAD49 = [("Series 62", "1949"), ("Sixty Special", "1949"), ("Series 75", "1950")]
_duco("Cadillac", _CAD49, 1951, "cadillac_1951", [
    ("759", "Fiesta Ivory", "22, 23 (L)"), ("760", "Corinth Blue", "7, 20 (L)"), ("932", "Savoy Gray Metallic", "8, 15 (U)"),
    ("1133-H", "Exeter Green Metalli-Chrome", "3, 16 (L), 18 (U)"), ("1134", "Mist Gray", "10, 15 (L)"), ("1135", "Capri Green", "4"),
    ("1136", "Cadet Blue", "5, 17 (L)"), ("1137", "Argent Metallic", "17 (U)"), ("1138", "Tucson Beige Metallic", "6"),
    ("1139", "Chester Green Metallic", "12, 16 (U), 18 (L)"), ("1140", "Empress Blue Metallic", "2, 20 (U)"),
    ("1228-M", "Bolero Maroon Metallic", "9")],
    note=" Liste sans le noir ; palettes 1949 et 1950 non trouvées.")
_duco("Cadillac", _CAD49, 1952, "cadillac_1952", [
    ("1332", "Aleutian Green Metallic", "4, 17 (U)"), ("1333", "Hillcrest Green Metallic", "12, 16 (U), 18 (L)"),
    ("1334", "Phoenix Beige Metallic", "6"), ("1335", "Olympic Blue", "7, 20 (L)"), ("1336", "Polar Green", "13, 17 (L)"),
    ("1337", "Sarasota Green", "22, 23 (L)"), ("1338-M", "Burgundy Maroon Metallic", "9"), ("1339-H", "Nassau Blue Metallic", "5, 20 (U)"),
    ("1331-H", "Inverness Green Metalli-Chrome", "3, 16 (L), 18 (U), 23 (U)"), ("932", "Savoy Gray Metallic", "8, 15 (U)"),
    ("1134", "Mist Gray", "10, 15 (L)"), ("1140", "Empress Blue Metallic", "2")],
    note=" Liste sans le noir.")

# --- 1935-1950 : châssis de luxe carrossés (générique) et voitures de course (couleur nationale) ---
def _carr35(marque, modele, generation, phase, debut, fin):
    COULEURS.append(Couleur(marque, "", "Peinture de carrossier à la demande", "autre", "speciale", [Cible(modele, generation, phase)],
                            _CARR_SRC, annees=(debut, fin),
                            remarques="Entrée générique : châssis de luxe habillé par un carrossier, teinte choisie par le client ; "
                                      "les teintes d'usine documentées, quand elles existent, sont ajoutées séparément.",
                            a_verifier=["entrée générique, pas une teinte réelle"]))
for _l in [
    ("Alfa Romeo", "6C 2500", "6C 2500", "1", 1939, 1953), ("Alfa Romeo", "8C 2900", "8C 2900", "1", 1936, 1939),
    ("Alvis", "4.3 Litre", "4.3 Litre", "1", 1936, 1940), ("Alvis", "Speed 25", "SB/SC", "1", 1936, 1940),
    ("Bentley", "4¼ Litre", "Derby", "2", 1936, 1939),
    ("Rolls-Royce", "25/30", "25/30", "1", 1936, 1938), ("Rolls-Royce", "Phantom", "Phantom III", "1", 1936, 1939),
    ("Rolls-Royce", "Phantom", "Phantom IV", "1", 1950, 1956), ("Rolls-Royce", "Silver Wraith", "Silver Wraith", "1", 1946, 1959),
    ("Delage", "D6", "D6-3L", "1", 1946, 1954), ("Delage", "D6", "D6-70", "1", 1937, 1938), ("Delage", "D6", "D6-75", "1", 1939, 1940),
    ("Delage", "D8", "D8-100", "1", 1936, 1940), ("Delage", "D8-120", "D8-120", "1", 1937, 1940),
    ("Delahaye", "Type 148", "148", "1", 1936, 1953), ("Delahaye", "Type 165", "165", "1", 1938, 1939),
    ("Delahaye", "Type 175", "175", "1", 1948, 1951),
    ("Lagonda", "LG45", "LG45", "1", 1936, 1937), ("Lagonda", "V12", "V12", "1", 1938, 1940),
    ("Mercedes-Benz", "540 K", "W29", "1", 1936, 1940),
    ("Talbot-Lago", "T150 C-SS", "T150 C-SS", "1", 1937, 1939), ("Talbot-Lago", "T26 Grand Sport", "T26", "GS", 1947, 1953),
    ("Maserati", "A6 1500", "A6", "1", 1947, 1950), ("Maserati", "A6G 2000", "A6G", "1", 1950, 1957),
    ("Ferrari", "166 Inter", "166", "1", 1948, 1951), ("Ferrari", "340 America", "340", "1", 1950, 1952),
    ("Cisitalia", "202", "202", "1", 1947, 1952),
]:
    _carr35(*_l)
_IT, _FR, _GB = "Couleur nationale de course de l'Italie.", "Couleur nationale de course de la France.", "Couleur nationale de course du Royaume-Uni."
# (Auto Union Type C 1936-1937 et Delahaye Type 145 1937-1938 retirées : l'utilisateur garde les couleurs nationales pour 1939-1959)
_RACE3 = [
    ("Alfa Romeo", [("158 / 159", "1950-1951")], "Rosso corsa", "rouge", "unie", _IT),
    ("Ferrari", [("125 F1", "125 F1"), ("125 S", "125 S"), ("375 F1", "375 F1"), ("815", "AAC 815")], "Rosso corsa", "rouge", "unie", _IT),
    ("Maserati", [("4CL / 4CLT", "4CL"), ("8CTF", "8CTF"), ("A6GCS", "A6GCS")], "Rosso corsa", "rouge", "unie", _IT),
    ("Cisitalia", [("360 Grand Prix", "Type 360"), ("D46", "D46")], "Rosso corsa", "rouge", "unie", _IT),
    ("OSCA", [("MT4", "MT4")], "Rosso corsa", "rouge", "unie", _IT),
    ("Auto Union", [("Type D", "Typ D")], "Argent (aluminium)", "argent", "speciale",
     "« Flèches d'argent » : argent à la place du blanc national allemand."),
    ("Delahaye", [("135 CS", "Type 135")], "Bleu de France", "bleu", "unie", _FR),
    ("Talbot-Lago", [("T26C", "Grand Prix")], "Bleu de France", "bleu", "unie", _FR),
    ("Gordini", [("T11 / T15", "Simca-Gordini")], "Bleu de France", "bleu", "unie", _FR),
    ("Simca", [("Simca-Gordini T15", "T15")], "Bleu de France", "bleu", "unie", _FR),
    ("BRM", [("Type 15", "V16")], "British Racing Green", "vert_bouteille", "unie", _GB),
    ("Connaught", [("A-Type", "A-Type")], "British Racing Green", "vert_bouteille", "unie", _GB),
    ("Cadillac", [("Series 61 Le Mans", "Le Monstre")], "Blanc (couleur nationale des États-Unis)", "blanc", "unie",
     "Couleur nationale de course des États-Unis (blanc, bandes bleues) ; voitures engagées au Mans 1950."),
]
for marque, cibles, nom, teinte, fin, rem in _RACE3:
    COULEURS.append(Couleur(marque, "", nom, teinte, fin, [Cible(m, g) for m, g in cibles], _RC,
                            remarques=rem + " Couleur déduite de la règle des couleurs nationales, pas d'une source propre à ce modèle ; les exemplaires privés ont pu varier.",
                            a_verifier=[_VERIF, "code", "couleur déduite de la règle nationale"]))

# Alfa Romeo 6C 2500 Freccia d'Oro (carrosserie d'usine) : teintes attestées par des certificats / archives Alfa Romeo
_usine("Alfa Romeo", "6C 2500", "6C 2500", "1", (1947, 1951), "Blu Scuro AM03", "bleu_fonce",
       "https://www.gruppopromotor.com/portfolio/alfa-romeo-6c-2500-sport-freccia-doro/",
       "Teinte d'origine d'une Freccia d'Oro de 1948 (annonce citant le certificat d'origine Alfa Romeo) ; liste très partielle, "
       "AM03 est la référence donnée par l'annonce.")
_usine("Alfa Romeo", "6C 2500", "6C 2500", "1", (1947, 1951), "Grigio chiaro perla", "gris_clair",
       "https://www.alfabb.com/threads/help-for-the-history-of-my-6c-2500-freccia-doro.171663/",
       "Teinte d'origine d'une Freccia d'Oro selon une lettre de l'Archivio Storico Alfa Romeo citée par son propriétaire (forum) ; "
       "correspondance avec un nuancier inconnue ; liste très partielle.")

# Cord 810 / 812 : listes d'usine recopiées sur le forum de l'ACD Club
_CORD = "https://www.acdclub.org/forum/cord-810-812-acd-forums/3575-cord-colors"
for _n, _t in [("Cadet Grey", "gris"), ("Palm Beach Tan", "beige"), ("Ganges Green", "vert"), ("Black", "noir"), ("Rich Maroon", "rouge_fonce")]:
    _usine("Cord", "810", "810", "1", (1936, 1936), _n, _t, _CORD,
           "Teinte 810 berlines et phaétons selon la liste d'usine du 19/12/1935 recopiée sur le forum ACD Club ; cabriolet non listé à cette date.")
    _usine("Cord", "812", "812", "1", (1937, 1937), _n, _t, _CORD,
           "Teinte 812 Beverly selon la liste d'usine du 16/10/1936 recopiée sur le forum ACD Club ; listes ultérieures de 1937 non reprises.")
for _n, _t, _r in [("Geneva Blue", "bleu", "berlines / Berline"), ("Thrush Brown Light / Thrush Brown Dark", "marron", "Beverly, deux tons"),
                   ("Ivory", "creme", "cabriolets et phaétons à compresseur"), ("Cigarette Cream", "creme", "cabriolets et phaétons à compresseur")]:
    _usine("Cord", "812", "812", "1", (1937, 1937), _n, _t, _CORD,
           f"Teinte 812 ({_r}) selon la liste d'usine du 16/10/1936 recopiée sur le forum ACD Club ; listes ultérieures de 1937 non reprises.")
# Saab 92 : Wikipedia
_SAAB = "https://en.wikipedia.org/wiki/Saab_92"
for _n, _t, _a in [("Vert bouteille (bottle green)", "vert_bouteille", (1949, 1953)), ("Gris", "gris", (1953, 1955)), ("Gris-bleu", "gris", (1953, 1953)),
                   ("Noir", "noir", (1953, 1953)), ("Bordeaux (maroon)", "rouge_fonce", (1954, 1955)), ("Vert mousse (moss green)", "vert", (1955, 1955)),
                   ("Gris-vert", "gris", (1956, 1956)), ("Beige", "beige", (1956, 1956))]:
    _usine("Saab", "92", "92", "1", _a, _n, _t, _SAAB,
           "Teinte Saab 92 par année-modèle selon Wikipedia (noms génériques, pas les noms commerciaux Saab) ; années approximatives.")

# MG TD : gamme d'usine selon MG Owners' Club Spares ; Holden 48-215 : uniquecarsandparts
_MGTD = "https://www.mgocspares.co.uk/parts/mg/mg-td-tf/engine/lubrication-paint"
for _n, _t, _a, _r in [("Black", "noir", (1950, 1953), "gamme de lancement"), ("MG Red", "rouge", (1950, 1953), "gamme de lancement"),
                       ("Almond Green", "vert_clair", (1950, 1953), "gamme de lancement"), ("Ivory", "creme", (1950, 1953), "gamme de lancement"),
                       ("Clipper Blue", "bleu", (1950, 1953), "gamme de lancement"),
                       ("Autumn Red", "rouge_fonce", (1951, 1952), "ajoutée en cours de production, années exactes non données par la source"),
                       ("Sun Bronze", "bronze", (1951, 1952), "métallisée, ajoutée en cours de production, années exactes non données par la source")]:
    _usine("MG", "MG TD", "TD", "1", _a, _n, _t, _MGTD,
           f"Teinte MG TD ({_r}) selon MG Owners' Club Spares : 5 teintes au lancement, 7 ensuite, puis de nouveau 5 pour 1952-1953 "
           "(la source ne dit pas lesquelles) ; d'autres listes citent aussi Woodland Green et Silver Streak Grey.")
_HOLD = "https://uniquecarsandparts.com.au/holden_production_fx_fj"
for _n, _t, _a, _r in [("Black", "noir", (1948, 1953), "une des quatre teintes de lancement"), ("Seine Blue", "bleu", (1948, 1953), "une des quatre teintes de lancement"),
                       ("Convoy Grey", "gris", (1948, 1953), "une des quatre teintes de lancement ; écrit « Convey Grey » dans le tableau source"),
                       ("Gawler Cream", "creme", (1948, 1953), "une des quatre teintes de lancement"),
                       ("Narkeen", "autre", (1949, 1949), "ajout daté 1949 dans le tableau source ; orthographe de la source, famille de teinte inconnue"),
                       ("Calvert Blue", "bleu", (1949, 1949), "ajout daté 1949 dans le tableau source"),
                       ("Cumulus Grey", "gris", (1949, 1949), "ajout daté 1949 dans le tableau source"),
                       ("Serge Blue", "bleu", (1951, 1951), "ajout daté juin 1951 dans le tableau source"),
                       ("Barton Grey", "gris", (1951, 1951), "ajout daté juin 1951 dans le tableau source")]:
    _usine("Holden", "Holden", "48-215 (FX)", "1", _a, _n, _t, _HOLD,
           f"Teinte Holden 48-215 ({_r}) ; tableau lu partiellement, liste incomplète et années de fin inconnues.")

# Chevrolet 1937-1940 : tableau « Passenger Car Paint Combinations » recopié par chevsofthe40s.com
_CH40 = "https://www.chevsofthe40s.com/pages/carvehicleinfo.lasso"
_CHEV3740 = {
    1937: [("210", "Black", "noir"), ("211", "Regent Maroon", "rouge_fonce"), ("212", "Regatta Red", "rouge"), ("213", "Danube Dusk", "autre"),
           ("214", "Gunmetal", "gris_anthracite"), ("215", "Gazelle Brown", "marron"), ("216", "Beryl Green", "vert"), ("217", "Toronto Blue", "bleu"),
           ("218", "Swan Grey", "gris_clair"), ("219", "Brookhaven Blue", "bleu")],
    1938: [("223 / 235", "Regency Blue", "bleu"), ("224", "Yorkshire Maroon", "rouge_fonce"), ("225", "Terrace Green", "vert"), ("226", "Spruce Green", "vert"),
           ("227", "Storm Gray", "gris"), ("228", "Brookwood Beige", "beige"), ("229", "Woodleaf Brown", "marron"), ("230", "Gunmetal", "gris_anthracite"),
           ("231 / 240", "Mayland Black", "noir"), ("232 / 233", "Indian Suntan", "beige"), ("234", "Silver Grey Green", "gris"),
           ("236", "Venetian Maroon", "rouge_fonce"), ("237", "Kashan Green", "vert"), ("238", "Alpine Green", "vert"), ("239", "Interlaken Blue", "bleu"),
           ("241", "Pennant Blue", "bleu")],
    1939: [("245", "Mars Grey", "gris"), ("246", "Ridge Green", "vert"), ("247 / 254", "Wood Ash Brown", "marron"), ("248", "Cloisonne Maroon", "rouge_fonce"),
           ("249", "Sun Beige", "beige"), ("250", "Regency Blue", "bleu"), ("251 / 252", "Mayland Black", "noir"), ("253 / 255", "Four Leaf Green", "vert"),
           ("256", "Tusk Ivory", "creme"), ("257", "Yosemite Green", "vert"), ("258 / 260", "Granville Grey", "gris"), ("259", "Shoreham Beige", "beige"),
           ("261", "Italian Cream", "creme")],
    1940: [("265", "Ridge Green Metallic", "vert"), ("266", "Harbor Blue", "bleu"), ("267", "Streamline Grey", "gris"), ("270", "Arden Beige", "beige"),
           ("271", "Battleship Grey", "gris"), ("272", "Gulf Blue", "bleu"), ("273 / 274", "Mayland Black", "noir"), ("275 / 279", "Kingston Grey", "gris"),
           ("276", "Maple Brown", "marron"), ("277", "Traverse Green", "vert"), ("278", "Ruby Maroon", "rouge_fonce"), ("280", "California Beige", "beige"),
           ("281", "Alameda Green", "vert"), ("282", "Beach Ivory", "creme")],
}
for _an, _liste in _CHEV3740.items():
    for _code, _nom, _t in _liste:
        COULEURS.append(Couleur("Chevrolet", _code, _nom, _t, "metallisee" if "Metallic" in _nom else "non_precisee",
                                [Cible("Master Deluxe", "1937")], _CH40, annees=(_an, _an),
                                remarques=f"Combinaison de peinture n° {_code} du tableau Chevrolet voitures de tourisme {_an} recopié par chevsofthe40s.com "
                                          "(valable pour toute la gamme tourisme, pas seulement la Master Deluxe) ; les trois teintes Dulux en tête de chaque année "
                                          "(Swift's Red, Export Blue, Brewster Green) n'ont pas été reprises ; deux-tons 1940 non repris ; famille de teinte déduite du nom.",
                                a_verifier=[_VERIF]))

# Austin A40 Devon / Dorset : dépliant d'usine « Austin car colours » (réf. 389/B, 1947-1948) transcrit par oldclassiccar.co.uk
for _n, _t in [("Burgundy", "rouge_fonce"), ("Portland Grey", "gris"), ("Royal Blue", "bleu_fonce"), ("Mist Green", "vert_clair"), ("Black", "noir")]:
    _usine("Austin", "A40 Devon / Dorset", "A40", "1", (1947, 1948), _n, _t, "https://www.oldclassiccar.co.uk/austin-a40-colours.htm",
           "Une des cinq teintes du dépliant d'usine A40 Devon / Dorset de 1947-1948 transcrit par oldclassiccar.co.uk ; "
           "la gamme des années suivantes (1949-1952) n'est pas connue.")

# Rover P4 : liste classiccarhub.co.uk (d'après les archives du Rover P4 Drivers Guild), années approximatives
_RP4 = "https://classiccarhub.co.uk/?p=1153"
for _n, _t, _a in [("Black", "noir", (1949, 1964)), ("Midnight Blue", "bleu_fonce", (1953, 1959)), ("Connaught Green", "vert_bouteille", (1949, 1959)),
                   ("Stratford Green", "vert", (1956, 1962)), ("Conifer Green", "vert", (1960, 1964)), ("Smoke Grey", "gris", (1953, 1964)),
                   ("Embassy Grey", "gris", (1956, 1962)), ("Maroon", "rouge_fonce", (1949, 1959)), ("Sequoia Red", "rouge", (1960, 1964)),
                   ("Beige", "beige", (1949, 1959)), ("Cotswold Cream", "creme", (1958, 1964))]:
    _usine("Rover", "P4", "P4", "1", _a, _n, _t, _RP4,
           "Teinte Rover P4 selon classiccarhub.co.uk, qui cite les archives du Rover P4 Drivers Guild ; nom seul, années de catalogue approximatives ; "
           "liste incomplète (une P4 75 de 1953 est certifiée sortie d'usine en Ivory).")
_usine("Rover", "P4", "P4", "1", (1953, 1953), "Ivory (n° 5)", "creme", "https://electronixandmore.com/resources/automobiles/roverp4/201909b.html",
       "Teinte d'origine d'une P4 75 de 1953 selon le certificat d'usine du British Motor Museum cité par son propriétaire ; absente de la liste classiccarhub.")

# --- 1935-1950 : entrée générique « flotte » pour camions, bus, utilitaires et véhicules militaires ---
#     Décision utilisateur (« oui » à la question « appliquer le générique flotte aux camions 1935-1950, comme pour 1950-1970 »).
_FLOTTE35 = "Véhicule utilitaire, industriel ou militaire livré dans la teinte demandée par le client ou l'administration (pas de palette fixe publiée)"
for _f in [
    ("American Bantam", "BRC-40", "BRC", "1", 1941), ("Berliet", "GLR", "GLR", "1", 1949), ("Brossel", "BL 55", "BL 55", "1", 1949),
    ("Citroën", "Type H", "H", "1", 1947), ("Citroën", "U23", "U23", "1", 1935), ("Diamond T", "Model 201", "201", "1", 1937),
    ("Diamond T", "Model 968", "968", "1", 1941), ("Diamond T", "Model 980", "980", "1", 1940), ("FWD", "HAR-1", "HAR-1", "1", 1941),
    ("Faun", "L 900", "L 900", "1", 1936), ("Federal", "Model 604", "604", "1", 1942), ("Federal", "Model 94", "94", "1", 1942),
    ("GAZ", "GAZ-51", "GAZ-51", "1", 1946), ("Gillet Herstal", "720 RL", "720", "1", 1938), ("Horch", "901", "901", "1", 1937),
    ("Jowett", "Bradford", "Bradford", "1", 1946), ("NSU", "Kettenkrad", "HK 101", "1", 1940), ("Studebaker", "M-series", "M", "1", 1941),
    ("Studebaker", "US6", "US6", "1", 1941), ("Tempo", "G1200", "G1200", "1", 1936), ("Tempo", "Hanseat", "Hanseat", "1", 1949),
    ("Unimog", "70200", "70200", "1", 1948), ("White", "M3 Scout Car", "M3", "1", 1938), ("White", "WC", "WC", "1", 1949)]:
    COULEURS.append(Couleur(_f[0], "", "Couleur de flotte à la demande", "autre", "speciale", [Cible(_f[1], _f[2], _f[3])], _FLOTTE35, annees=(_f[4], _f[4]),
                            remarques="Entrée générique : pas de teinte d'usine sourcée ; les véhicules militaires sortaient dans la teinte réglementaire de leur armée.",
                            a_verifier=["entrée générique, aucune teinte d'usine vérifiée"]))
