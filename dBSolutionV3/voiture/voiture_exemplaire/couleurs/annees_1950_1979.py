# -*- coding: utf-8 -*-
"""
Générations 1950-1979 restées sans couleurs : sources non officielles autorisées par l'utilisateur (catalogues de
peinture de retouche, nuanciers d'époque recopiés, clubs), toutes marquées « à vérifier ».
"""
from . import Cible, Couleur
from .avant_1980_marques import _teinte

_VERIF = "Source non officielle (catalogue de retouche ou nuancier recopié) : à vérifier."


def _fin(nom):
    n = nom.lower()
    return "metallisee" if ("poly" in n or "metallic" in n) else "non_precisee"


COULEURS = []

# --- Edsel 1958 : catalogue de retouche PaintScratch (codes de la plaque Ford) ---
_ED = "https://paintscratch.com/touch_up_paint/Edsel/1958-Edsel-All-Models.html"
_ED58 = [("A01", "Black"), ("B50", "Silver Gray Poly"), ("C40", "Ember Red"), ("D95", "Turquoise"), ("E", "Snow or Frost White"),
         ("F25", "Powder Blue"), ("G26", "Horizon Blue"), ("H27", "Royal Blue Poly"), ("J10", "Ice Green"), ("K11", "Spring Green"),
         ("L12", "Spruce Green Poly"), ("M60", "Charcoal Brown Poly"), ("N", "Driftwood"), ("Q70", "Jonquil Yellow"),
         ("R", "Sunset Coral"), ("U80", "Copper Poly"), ("X90", "Durez Gold Poly")]
COULEURS += [
    Couleur("Edsel", code, nom, {"Driftwood": "gris", "Sunset Coral": "orange"}.get(nom, _teinte(nom)), _fin(nom),
            [Cible(m, "1958") for m in ("Bermuda", "Citation", "Corsair", "Pacer", "Ranger", "Roundup", "Villager")], _ED,
            annees=(1958, 1958), remarques="Teinte Edsel 1958 (17 des 18 teintes du catalogue PaintScratch) ; code de la plaque d'identification.",
            a_verifier=[_VERIF])
    for code, nom in _ED58
]

# --- BMC / British Leyland et Jaguar : guides « Paint Colour Codes … Complete Guide by Model » de classiccarhub.co.uk ---
#     (codes BMC « XX-n », BLVC, codes à trois lettres Leyland ; « Name only » = code vide)
_CCH = {"austin": "https://classiccarhub.co.uk/austin-classic-paint-colour-codes/",
        "morris": "https://classiccarhub.co.uk/morris-classic-paint-colour-codes/",
        "jaguar": "https://classiccarhub.co.uk/?p=417"}
_BMC_T = {"aconite": "violet", "citron": "jaune", "antelope": "beige", "bracken": "marron", "tundra": "vert_olive", "mirage": "beige",
          "blaze": "orange", "damask red": "rouge_fonce", "harvest gold": "or", "bronze yellow": "jaune", "tobacco leaf": "marron",
          "sand glow": "beige", "brazil met": "marron", "wild moss": "vert_olive", "teal blue": "bleu_fonce", "tara green met": "vert_bouteille",
          "java green": "vert", "tahiti blue": "bleu", "pageant blue": "bleu", "snowberry white": "blanc", "glacier white": "blanc",
          "old english white": "creme", "leyland white": "blanc", "florentine blue": "bleu_clair", "trafalgar blue": "bleu_fonce",
          "almond green": "vert_clair", "connaught green": "vert_bouteille", "glen green": "vert_bouteille", "grampian grey": "gris",
          "farina grey": "gris", "mist grey": "gris_clair", "laguna beige": "beige", "island blue": "bleu_clair", "iris blue": "bleu",
          "clipper blue": "bleu", "capri blue": "bleu", "fern grey": "gris", "gunmetal": "gris_anthracite", "tartan red": "rouge",
          "signal red": "rouge", "coronet cream": "creme", "court grey": "gris", "airway blue": "bleu_clair", "balmoral blue": "bleu",
          "elizabeth grey green": "vert_olive", "buckingham green": "vert", "sandringham fawn": "beige", "cherokee red": "rouge",
          "dove grey": "gris_clair", "rose taupe": "gris", "cumulus grey": "gris_clair", "surf blue": "bleu", "bermuda blue": "bleu_clair",
          "porcelain green": "vert_clair", "turquoise": "turquoise", "smoke grey": "gris", "yukon grey": "gris", "frilford grey": "gris",
          "pearl grey": "gris_clair", "pale ivory": "creme", "cream": "creme", "birch grey": "gris_clair", "clarendon grey": "gris",
          "empire green": "vert_bouteille", "sandy beige": "beige", "smoke blue": "bleu_clair", "sage green": "vert_olive",
          "dark green": "vert_bouteille", "black tulip": "violet", "aqua": "turquoise", "green mallard": "vert_bouteille", "bedouin": "beige",
          "skymist": "bleu_clair", "midnight blue": "bleu_fonce", "racing green": "vert_bouteille", "british racing green": "vert_bouteille",
          "flame red": "rouge", "flamenco red": "rouge", "russet brown": "marron", "black": "noir", "dark grey": "gris_anthracite",
          "battleship grey": "gris", "lavender grey": "gris_clair", "cornish grey": "gris", "silver grey metallic": "argent",
          "opalescent gunmetal": "gris_anthracite", "cotswold blue": "bleu_clair", "indigo blue": "bleu_fonce",
          "opalescent dark blue": "bleu_fonce", "sherwood green": "vert_bouteille", "opalescent dark green": "vert_bouteille",
          "carmen red": "rouge", "imperial maroon": "rouge_fonce", "bronze metallic": "bronze"}

_A30 = """Black||1951-1956;Dark Grey|0057|1953-1956;Court Grey|GR1|1952-1955;Coronet Cream|0109|1953-1955;Signal Red|32|1954-1956;Airway Blue||1952-1955;Balmoral Blue||1953-1955;Elizabeth Grey Green||1952-1954;Buckingham Green||1953-1955;Sandringham Fawn||1953-1955;Tartan Red|RD-9|1956-1962;Signal Red|32|1958-1968;Old English White|WT-3|1960-1968;Capri Blue|BU-9|1957-1960;Clipper Blue|BU-8|1957-1962;Island Blue|BU-9|1960-1968;Almond Green|GN-37|1960-1968;British Racing Green|GN-25|1960-1965;Fern Grey|GR-12|1956-1962;Gunmetal||1956-1959;Sandy Beige|BG-15|1962-1968"""
_A40 = """Black|BK-1|1958-1967;Signal Red|RD-2|1958-1967;Old English White|WT-3|1958-1967;Snowberry White|WT-4|1963-1967;Iris Blue|BU-12|1958-1963;Island Blue|BU-9|1958-1967;Florentine Blue|BU-7|1964-1967;Almond Green|GN-37|1958-1967;British Racing Green|GN-25|1958-1965;Connaught Green|GN-18|1964-1967;Grampian Grey|GR-12|1958-1963;Farina Grey|GR-11|1958-1962;Sandy Beige|BG-15|1958-1963;Laguna Beige|BG-16|1963-1967"""
_A60 = """Black|BK-1|1957-1969;Signal Red|RD-2|1957-1969;Old English White|WT-3|1957-1969;Snowberry White|WT-4|1963-1969;Island Blue|BU-9|1957-1965;Florentine Blue|BU-7|1964-1969;Trafalgar Blue|BU-37|1965-1969;Almond Green|GN-37|1957-1969;Connaught Green|GN-18|1962-1969;Glen Green|GN-40|1964-1969;Grampian Grey|GR-12|1957-1963;Mist Grey|GR-23|1963-1969;Sandy Beige|BG-15|1957-1963;Laguna Beige|BG-16|1963-1969"""
_ADO16 = """Black|BK-1 / BLVC 90|1963-1974;Signal Red|RD-2|1963-1969;Flame Red|BLVC 61|1970-1974;Blaze|BLVC 16|1970-1974;Old English White|WT-3|1963-1969;Glacier White|BLVC 59|1970-1974;Florentine Blue|BU-7|1963-1969;Trafalgar Blue|BU-37|1965-1969;Teal Blue|BLVC 18|1970-1974;Midnight Blue|BLVC 12|1970-1974;British Racing Green|GN-25|1963-1969;Almond Green|GN-37|1963-1969;Wild Moss|BLVC 24|1970-1974;Racing Green|BLVC 25|1970-1974;Mist Grey|GR-23|1963-1969;Bronze Yellow|BLVC 15|1970-1974;Harvest Gold|BLVC 19|1970-1974;Antelope|BLVC 7|1970-1974"""
_MAXI = """Black|BLVC / PAA|1969-1981;Flame Red|BLVC 61|1970-1974;Flamenco Red|BLVC 133|1974-1981;Damask Red|BLVC 99|1974-1978;Glacier White|BLVC 59|1969-1981;Teal Blue|BLVC 18|1969-1973;Tahiti Blue|BLVC 65|1973-1979;Pageant Blue|BLVC 224 / JAG|1978-1981;Racing Green|BLVC 25|1969-1973;Wild Moss|BLVC 24|1969-1973;Tara Green Met|HAD|1974-1979;Java Green|HAB|1975-1981;Citron|BLVC 73|1973-1979;Antelope|BLVC 7|1969-1973;Sand Glow|BLVC 63|1974-1979;Bracken|BLVC 93|1973-1979;Brazil Met|BLVC 109|1973-1978;Mirage|BLVC 11|1973-1979;Tundra|BLVC 94|1973-1979"""
_ALLEGRO = """Black|PAA|1973-1982;Flamenco Red|BLVC 133 / CAA|1974-1982;Damask Red|BLVC 99|1973-1977;Aconite|BLVC 95|1973-1977;Glacier White|BLVC 59|1973-1979;Leyland White|NAF|1978-1982;Tahiti Blue|BLVC 65|1973-1979;Pageant Blue|JAG|1978-1982;Tara Green Met|HAD|1974-1979;Java Green|HAB|1975-1981;Citron|BLVC 73|1973-1977;Tobacco Leaf|ACB|1973-1980;Russet Brown|51 / AAE|1976-1981;Sand Glow|BLVC 63|1974-1978;Bracken|BLVC 93|1973-1979;Brazil Met|BLVC 109|1973-1977;Mirage|BLVC 11|1973-1978;Tundra|BLVC 94|1973-1978"""
_MIN2 = """Black||1952-1956;Clarendon Grey||1952-1956;Birch Grey||1952-1956;Empire Green||1952-1956;Sandy Beige||1955-1956;Smoke Blue||1954-1955;Sage Green||1956-1956;Dark Green||1956-1956"""
_MIN1000 = """Black|BK-1|1956-1971;Cream||1956-1959;Pale Ivory|XL-1|1956-1959;Old English White|WT-3|1960-1971;Pearl Grey||1959-1961;Clarendon Grey||1956-1959;Birch Grey||1956-1959;Frilford Grey||1959-1960;Smoke Grey|BU-15|1959-1971;Yukon Grey|GR-7|1960-1962;Clipper Blue|BU-8|1959-1962;Sage Green||1956-1960;Dark Green||1956-1960;Porcelain Green|GN-17|1960-1962;Turquoise||1956-1960;Snowberry White|WT-4|1964-1971;Glacier White|BLVC 59|1971-1971;Tartan Red|RD-9|1962-1966;Cherokee Red|RD-9|1965-1969;Flame Red|BLVC 61|1969-1971;Dove Grey|GR-26|1962-1966;Rose Taupe|GR-27|1962-1969;Cumulus Grey|GR-29|1968-1971;Trafalgar Blue|BU-37|1962-1969;Bermuda Blue|BU-40|1964-1968;Surf Blue|BU-35|1966-1969;Almond Green|GN-37|1962-1969;Connaught Green|GN-18|1964-1969;Sandy Beige|BG-15|1964-1969"""
_OXF = """Black|BK-1|1948-1971;Old English White|WT-3|1960-1971;Snowberry White|WT-4|1963-1971;Signal Red|RD-2|1958-1969;Tartan Red|RD-9|1960-1966;Island Blue|BU-9|1958-1966;Florentine Blue|BU-7|1964-1971;Trafalgar Blue|BU-37|1965-1971;Almond Green|GN-37|1958-1968;Connaught Green|GN-18|1963-1971;Glen Green|GN-40|1964-1971;Grampian Grey|GR-12|1958-1963;Mist Grey|GR-23|1963-1969;Sandy Beige|BG-15|1958-1964;Laguna Beige|BG-16|1964-1971"""
_M1100 = _ADO16.replace("British Racing Green|GN-25|1963-1969", "British Racing Green|GN-25|1964-1969")
_MARINA = """Black|BLVC 90 / PAA|1971-1980;Flame Red|BLVC 61|1971-1974;Flamenco Red|BLVC 133 / CAA|1974-1980;Damask Red|BLVC 99|1973-1977;Blaze|BLVC 16|1971-1974;Black Tulip|BLVC 23|1971-1973;Glacier White|BLVC 59|1971-1980;Midnight Blue|BLVC 12|1971-1973;Teal Blue|BLVC 18|1971-1974;Tahiti Blue|BLVC 65|1973-1980;Aqua|BLVC 60|1971-1973;Racing Green|BLVC 25|1971-1974;Wild Moss|BLVC 24|1971-1974;Tara Green Met|HAD|1974-1979;Java Green|HAB|1975-1980;Green Mallard|BLVC 22|1971-1973;Citron|BLVC 73|1973-1980;Bronze Yellow|BLVC 15|1971-1974;Harvest Gold|BLVC 19|1971-1974;Bracken|BLVC 93|1973-1979;Brazil Met|BLVC 109|1973-1977;Bedouin|BLVC 4|1971-1974;Mirage|BLVC 11|1973-1979;Tundra|BLVC 94|1973-1979;Skymist|BLVC 9|1971-1974"""
_XK = """Black||1948-1961;Cream||1948-1961;Battleship Grey|JA001|1947-1956;Birch Grey|JA002|1947-1956;Dove Grey|JA004|1953-1956;Lavender Grey|JA008|1947-1956;Cornish Grey|JA003|1957-1961;Cotswold Blue|JA017|1957-1961;Indigo Blue|JA018|1957-1961;British Racing Green|JA023|1949-1961;Sherwood Green|JA028|1957-1961;Carmen Red|JA030|1958-1961;Imperial Maroon|JA032|1958-1961"""

_BMC = [
    ("Austin", [("A30 / A35", "AS3")], _A30, "austin"), ("Austin", [("A40 Farina", "ADO8")], _A40, "austin"),
    ("Austin", [("Cambridge", "A55 Mk II / A60"), ("Cambridge", "A40 / A50 / A55")], _A60, "austin"),
    ("Austin", [("1100 / 1300", "ADO16")], _ADO16, "austin"), ("Austin", [("Maxi", "ADO14")], _MAXI, "austin"),
    ("Austin", [("Allegro", "ADO67")], _ALLEGRO, "austin"),
    ("Morris", [("Minor", "Series II")], _MIN2, "morris"), ("Morris", [("Minor", "1000")], _MIN1000, "morris"),
    ("Morris", [("Oxford", "Series II-IV"), ("Oxford", "Series V-VI")], _OXF, "morris"),
    ("Morris", [("1100 / 1300", "ADO16")], _M1100, "morris"), ("Morris", [("Marina", "ADO28")], _MARINA, "morris"),
    ("Jaguar", [("XK140", "XK140")], _XK, "jaguar"),
]
for marque, cibles, txt, src in _BMC:
    vus = {}
    for ligne in txt.split(";"):
        nom, code, an = ligne.split("|")
        a, b = (int(x) for x in an.split("-"))
        k = (nom, code)
        if k in vus:
            vus[k] = (min(vus[k][0], a), max(vus[k][1], b))
        else:
            vus[k] = (a, b)
    for (nom, code), (a, b) in vus.items():
        COULEURS.append(Couleur(marque, code, nom, _BMC_T.get(nom.lower(), _teinte(nom)),
                                "metallisee" if " met" in nom.lower() else "non_precisee",
                                [Cible(m, g) for m, g in cibles], _CCH[src], annees=(a, b),
                                remarques="Guide classiccarhub.co.uk (codes BMC / British Leyland" + (")" if code else ") ; teinte connue par son nom seulement."),
                                a_verifier=[_VERIF] + ([] if code else ["code"])))

# --- Citroën type A (Ami, Dyane, Acadiane, Méhari) : nuancier des Citroën type A (techno-science.net, d'après les clubs) ---
#     Liste PARTIELLE : seules les teintes rattachées par la source à ces modèles sont reprises.
_TA = "https://www.techno-science.net/fr/definitions/nuancier-des-citroen-type-a"
_AM6, _AM8 = Cible("Ami", "AM6"), Cible("Ami", "AM8")
_DY, _AC, _ME = Cible("Dyane", "AY"), Cible("Acadiane", "Acadiane"), Cible("Méhari", "AY-CA")
_TYPEA = [
    ("AC 331", "Jaune Cédrat", "jaune", "unie", [_AM8], (1975, 1976)),
    ("AC 3302", "Or sombre métallisé", "or", "metallisee", [_AM6, _DY], (1968, 1969)),
    ("AC 419", "Rouge Cornaline", "rouge", "unie", [_AM6], (1967, 1967)),
    ("AC 403", "Rouge Corsaire", "rouge", "unie", [_AM6], (1968, 1969)),
    ("AC 522", "Vert Charmille", "vert", "unie", [_AM6, _AM8], (1967, 1972)),
    ("AC 539", "Vert Jade", "vert", "unie", [_AM6], (1963, 1964)),
    ("AC 329", "Orange Ténéré", "orange", "unie", [_AM8], (1975, 1976)),
    ("AC 088", "Blanc Meije", "blanc", "unie", [_AM8, _DY, _AC], (1970, 1990)),
    ("AC 675", "Bleu Céleste", "bleu_clair", "unie", [_DY, _AC], (None, 1990)),
    ("AC 074", "Beige Nevada", "beige", "unie", [_DY], (1978, 1981)),
    ("AC 200", "Noir", "noir", "unie", [_DY], (1982, 1984)),
    ("AC 069", "Beige Colorado", "beige", "unie", [_AC], (1981, 1984)),
    ("AC 1147", "Jaune Atacama", "jaune", "speciale", [_ME], (1980, 1987)),
    ("", "Vert Hopi", "vert", "speciale", [_ME], (1969, 1975)),
    ("", "Vert Montana", "vert_olive", "speciale", [_ME], (1968, 1990)),
    ("AC 400", "Vert Tibesti", "vert", "speciale", [_ME], (None, None)),
    ("AC 315", "Orange Kirghiz", "orange", "speciale", [_ME], (1968, 1988)),
    ("AC 808", "Beige Kalahari", "beige", "speciale", [_ME], (1968, 1977)),
    ("AC 125", "Beige Hoggar", "beige", "speciale", [_ME], (1978, 1987)),
]
COULEURS += [
    Couleur("Citroën", code, nom, teinte, fin, cibles, _TA, annees=annees,
            remarques="Nuancier des Citroën type A (liste partielle)" + (" ; Méhari : ABS teinté dans la masse." if fin == "speciale" else "."),
            a_verifier=[_VERIF] + ([] if code else ["code"]))
    for code, nom, teinte, fin, cibles, annees in _TYPEA
]

# --- Ford Grande-Bretagne 1966-1969 : nuancier « Ford Europe Color Codes 1966 to 1969 » (uniquecarsandparts.com.au) ---
_FUK = "https://uniquecarsandparts.com.au/colour_swatch_ford_europe_1969"
_FUK_T = {"Imperial Maroon": "rouge_fonce", "Ermine White": "blanc", "Goodwood Green": "vert_bouteille", "Monaco Red": "rouge",
          "Aqua Blue": "turquoise", "Glacier Blue": "bleu_clair", "Spruce Green": "vert_bouteille", "Purbeck Gray": "gris",
          "Lagoon": "turquoise", "Black Cherry": "rouge_fonce", "Alpina Green": "vert", "Velvet Blue": "bleu_fonce",
          "Seafoam Blue": "bleu_clair", "Silver Fox Metallic": "argent", "Saluki Bronze Metallic": "bronze", "Dragoon Red": "rouge",
          "Blue Mink Metallic": "bleu", "Amber Gold Metallic": "or", "Fern Green Metallic": "vert", "Anchor Blue": "bleu_fonce",
          "Red": "rouge", "Beige": "beige", "Light Blue": "bleu_clair"}
_FUK_VP = [Cible("Cortina", "Mk2"), Cible("Escort", "Mk1"), Cible("Anglia", "105E"), Cible("Capri", "Mk1")]
for code, nom in [("AZ", "Imperial Maroon"), ("BA", "Ermine White"), ("BR", "Goodwood Green"), ("BS", "Monaco Red"), ("BT", "Aqua Blue"),
                  ("BY", "Glacier Blue"), ("BZ", "Spruce Green"), ("CH", "Purbeck Gray"), ("CJ", "Lagoon"), ("CL", "Black Cherry"),
                  ("CM", "Alpina Green"), ("CN", "Velvet Blue"), ("CP", "Seafoam Blue"), ("CR", "Silver Fox Metallic"),
                  ("CS", "Saluki Bronze Metallic"), ("CU", "Dragoon Red"), ("CV", "Blue Mink Metallic")]:
    COULEURS.append(Couleur("Ford", code, nom, _FUK_T[nom], "metallisee" if "Metallic" in nom else "non_precisee", _FUK_VP, _FUK,
                            annees=(1966, 1969),
                            remarques="Code peinture Ford Grande-Bretagne (plaque constructeur) ; nuancier 1966-1969 sans répartition par modèle.",
                            a_verifier=[_VERIF, "modèles concernés"]))
for code, nom in [("B4P", "Amber Gold Metallic"), ("B5P", "Fern Green Metallic"), ("BJP", "Anchor Blue"), ("BNP", "Red"),
                  ("BVP", "Beige"), ("CGP", "Light Blue")]:
    COULEURS.append(Couleur("Ford", code, nom, _FUK_T[nom], "metallisee" if "Metallic" in nom else "non_precisee",
                            [Cible("Transit", "Mk1")], _FUK, annees=(1966, 1969),
                            remarques="Code Ford Grande-Bretagne en « …P » (série utilitaires supposée) ; nuancier 1966-1969.",
                            a_verifier=[_VERIF, "modèles concernés"]))

# --- Triumph Herald, TR2 et TR3 : guide Triumph de classiccarhub.co.uk (codes Triumph à 2 chiffres de la plaque) ---
_TRI = "https://classiccarhub.co.uk/triumph-paint-colour-codes/"
_TRI_T = {"Signal Red": "rouge", "Matador Red": "rouge_fonce", "Conifer Green": "vert_bouteille", "Cactus Green": "vert_clair",
          "Wedgwood Blue": "bleu_clair", "Midnight Blue": "bleu_fonce", "Jonquil Yellow": "jaune", "Black": "noir", "New White": "blanc",
          "Gunmetal Grey": "gris_anthracite", "Damson Maroon": "rouge_fonce", "Jasmine Yellow": "jaune", "Saffron Yellow": "jaune",
          "Sienna Brown": "marron", "British Racing Green": "vert_bouteille", "Geranium": "rouge", "Pearl White": "blanc",
          "Spa White": "blanc", "Pale Yellow": "jaune", "Powder Blue": "bleu_clair", "Ice Blue": "bleu_clair", "Apple Green": "vert_clair",
          "Silverstone Grey": "gris", "Pearl Grey": "gris_clair"}
for code, nom in [("32", "Signal Red"), ("12", "Matador Red"), ("25", "Conifer Green"), ("15", "Cactus Green"), ("26", "Wedgwood Blue"),
                  ("16", "Midnight Blue"), ("14", "Jonquil Yellow"), ("11", "Black"), ("19", "New White"), ("18", "Gunmetal Grey"),
                  ("17", "Damson Maroon"), ("34", "Jasmine Yellow"), ("54", "Saffron Yellow"), ("23", "Sienna Brown")]:
    COULEURS.append(Couleur("Triumph", code, nom, _TRI_T[nom], "non_precisee", [Cible("Herald", "Herald")], _TRI, annees=(1959, 1971),
                            remarques="Guide Triumph classiccarhub.co.uk (Herald et Vitesse, sans années par teinte) ; code Triumph de la plaque.",
                            a_verifier=[_VERIF]))
for nom in ["Signal Red", "British Racing Green", "Black", "Geranium", "Pearl White", "Spa White", "Pale Yellow", "Powder Blue",
            "Ice Blue", "Apple Green", "Silverstone Grey", "Pearl Grey"]:
    COULEURS.append(Couleur("Triumph", "", nom, _TRI_T[nom], "non_precisee", [Cible("TR2", "TR2"), Cible("TR3", "TR3")], _TRI,
                            annees=(1953, 1962),
                            remarques="Guide Triumph classiccarhub.co.uk (TR2 / TR3 / TR3A, teintes désignées par leur nom seulement).",
                            a_verifier=[_VERIF, "code"]))

# --- Holden : nuanciers annuels recopiés par uniquecarsandparts.com.au (colour_swatch_holden_<année>) ---
_HU = "https://uniquecarsandparts.com.au/colour_swatch_holden_{}"
_HOLDEN = [
    # (année, page, cibles, [(code, nom, teinte, finition)], remarque)
    (1966, "1966", [("Holden", "HR")], [
        ("", "Alaskan Aqua", "turquoise", "?"), ("", "Clinton Sand", "beige", "?"), ("", "Finisterre Green", "vert", "?"),
        ("", "Grecian White", "blanc", "?"), ("", "Jervois Cream", "creme", "?"), ("", "Kurrewa Blue", "bleu", "?"),
        ("", "Landale Gold", "or", "?"), ("", "Lurline Blue", "bleu_clair", "?"), ("", "Pemberton Grey", "gris", "?"),
        ("", "Pyrenees Blue", "bleu", "?"), ("", "Regal Maroon", "rouge_fonce", "?"), ("", "Sandown Fawn", "beige", "?"),
        ("", "Satin Silver", "argent", "?"), ("", "Sea Mist Jade", "vert_clair", "?"), ("", "Seaton Green", "vert", "?"),
        ("", "Sultan Red", "rouge", "?"), ("", "Tarana Turquoise", "turquoise", "?"), ("", "Warrigal Black", "noir", "?")],
     "Nuancier Holden 1966 (Premier, Special, Standard, Viva) ; aucun code publié."),
    (1969, "1968", [("Monaro", "HK"), ("Monaro", "HT")], [
        ("", "Kashmir White", "blanc", "?"), ("", "Phaeroah Gold", "or", "?"), ("", "Mirage Blue", "bleu", "?"),
        ("", "Pinaroo Beige", "beige", "?"), ("", "Spanish Red", "rouge", "?"), ("", "Oasis Green", "vert", "?"),
        ("", "Tunisian Turquoise", "turquoise", "?"), ("", "Monza Blue", "bleu", "?"), ("", "Sebring Orange", "orange", "?"),
        ("", "Daytona Bronze", "bronze", "?"), ("", "Verdoro Green", "vert", "?"), ("", "Platinum", "argent", "?"),
        ("", "Monaco Maroon", "rouge_fonce", "?")],
     "Teintes Monaro / Monaro GTS 1968-1969 (tableau Monaro et Brougham) ; aucun code publié."),
    (1973, "1973", [("Kingswood", "HQ"), ("Monaro", "HQ"), ("Statesman", "HQ / HJ"), ("Torana", "LJ")], [
        ("15330", "Champagne MkII", "beige", "M"), ("15331", "Covert", "vert_olive", "M"), ("15332", "Cyan", "turquoise", "M"),
        ("15333", "Gunmetal", "gris_anthracite", "M"), ("15334", "Juniper", "vert", "M"), ("15345", "Mustard", "jaune", "U"),
        ("15335", "Orchid", "violet", "M"), ("15347", "Purr-Pull", "violet", "U"), ("15348", "Rose", "rose", "U"),
        ("15349", "Russet", "marron", "U"), ("15336", "Sable", "marron", "M"), ("15337", "Sunburst", "orange", "M"),
        ("12692", "Tangerine", "orange", "U"), ("15350", "Wedgewood", "bleu_clair", "U"), ("15351", "Willow", "vert_clair", "U"),
        ("13134", "Glacier White", "blanc", "?"), ("13138", "Salamanca Red", "rouge", "?"), ("13889", "Balmoral Green", "vert_bouteille", "?")],
     "Nouvelles teintes Holden 1973 (Glacier White, Salamanca Red et Balmoral Green reconduites des nuanciers 1971-1972)."),
    (1974, "1974", [("Kingswood", "HJ"), ("Monaro", "HQ"), ("Statesman", "HQ / HJ"), ("Torana", "LH"), ("Torana", "LJ")], [
        ("15949", "Absinth Yellow", "jaune", "?"), ("15940", "Antelope Metallic", "beige", "M"), ("17297", "Casino Blue", "bleu", "?"),
        ("15950", "Chamois", "beige", "?"), ("15941", "Claret", "rouge_fonce", "?"), ("15942", "Contessa Gold Metallic", "or", "M"),
        ("15951", "Cotillion White", "blanc", "?"), ("15943", "Cyclamen Metallic", "violet", "M"),
        ("15944", "Deauville Blue Metallic", "bleu", "M"), ("15952", "Durham Beige", "beige", "?"),
        ("15945", "Jade Green Metallic", "vert", "M"), ("17342", "Jamaica Lime", "vert_clair", "?"), ("15953", "Mandarin Red", "rouge", "?"),
        ("15956", "Nutria", "marron", "?"), ("15946", "Persian Sand Metallic", "beige", "M"), ("15947", "Satin Mist Metallic", "argent", "M"),
        ("15948", "Sepia Metallic", "marron", "M")],
     "Teintes Holden 1974 (sans répartition par modèle)."),
]
_FH = {"M": "metallisee", "U": "unie", "?": "non_precisee"}
for annee, page, cibles, lignes, rem in _HOLDEN:
    COULEURS += [
        Couleur("Holden", code, nom, teinte, _FH[f], [Cible(m, g) for m, g in cibles], _HU.format(page), annees=(annee, annee),
                remarques=rem + (" Code : numéro de la teinte au nuancier." if code else ""),
                a_verifier=[_VERIF] + ([] if code else ["code"]))
        for code, nom, teinte, f in lignes
    ]

# --- Volvo Amazon (120) : nuancier Volvo 1967-1975 recopié par uniquecarsandparts.com.au (code Volvo + référence Parsons / année) ---
_VO = "https://www.uniquecarsandparts.com.au/colour_swatch_volvo_1970"
for code, nom, teinte, annee in [("96", "Dark Royal Blue", "bleu_fonce", 1967), ("99", "Medium Blue", "bleu", 1968),
                                 ("95-1", "Light Blue", "bleu_clair", 1967), ("94", "Dark Green", "vert_bouteille", 1968),
                                 ("104", "Light Turquoise", "turquoise", 1970), ("46", "Cherry Red", "rouge", 1963),
                                 ("103", "Bordeaux / Wine Red", "rouge_fonce", 1970), ("101", "Light Grey", "gris_clair", 1969),
                                 ("42", "Californian White", "blanc", 1969), ("100", "Safari Yellow", "jaune", 1970)]:
    COULEURS.append(Couleur("Volvo", code, nom, teinte, "unie", [Cible("Amazon", "120")], _VO, annees=(annee, 1970),
                            remarques=f"Nuancier Volvo (référence Parsons datée de {annee}) ; liste des teintes de la fin de production.",
                            a_verifier=[_VERIF]))

# --- Simca (marché américain) : nuanciers Simca 1965-1968 et 1967-1971 recopiés par uniquecarsandparts.com.au ---
_SI68 = "https://www.uniquecarsandparts.com.au/colour_swatch_simca_sunbeam_1968A"
_S1000, _SCOUPE, _S1100 = Cible("1000", "1000"), Cible("1000 Coupé", "1000 Coupé"), Cible("1100", "1100")
_S1300, _S1301 = Cible("1300", "1300 / 1500"), Cible("1301", "1301 / 1501")
for code, nom, teinte, cibles in [
        ("2123", "Velasquez Green", "vert", [_S1000, _SCOUPE, _S1301]), ("2155", "Majorca Blue Metallic", "bleu", [_S1000]),
        ("2424", "Olympic Blue Metallic", "bleu", [_S1000, _SCOUPE, _S1300]),
        ("2459", "Borromean Red Metallic", "rouge_fonce", [_S1000, _SCOUPE, _S1100, _S1301]),
        ("2460", "Rosario Brown Metallic", "marron", [_S1000, _S1300]), ("2461", "Satellite Grey Metallic", "gris", [_S1000, _SCOUPE, _S1300]),
        ("2784", "Light Grey Metallic", "gris_clair", [_S1000]), ("3030", "Murphy Grey Metallic", "gris", [_S1000, _SCOUPE, _S1301, _S1100]),
        ("3031", "Mayfair Grey Metallic", "gris", [_S1000, _S1301, _S1100]),
        ("3114", "Estoril Blue Metallic", "bleu", [_S1000, _SCOUPE, _S1301, _S1100])]:
    COULEURS.append(Couleur("Simca", code, nom, teinte, "metallisee" if "Metallic" in nom else "non_precisee", cibles, _SI68,
                            annees=(1965, 1968), remarques="Nuancier Simca 1965-1968 (marché américain) avec répartition par modèle ; code constructeur.",
                            a_verifier=[_VERIF]))
_SI73 = "https://uniquecarsandparts.com.au/colour_swatch_simca_sunbeam_1973"
for no, nom, teinte, a, b in [("20829", "Louisiana Blue", "bleu", 1967, 1968), ("20828", "Fontenoy White", "blanc", 1967, 1968),
                              ("20833", "Turner Red", "rouge", 1967, 1969), ("20110", "Borrodine Green", "vert", 1967, 1969),
                              ("20111", "Perdido Blue", "bleu", 1968, 1969), ("20114", "Thabor Red", "rouge", 1968, 1969),
                              ("20835", "Victoria Brown", "marron", 1967, 1970), ("20830", "Antheor Beige", "beige", 1967, 1970),
                              ("20218", "Calanquez Blue Poly", "bleu", 1970, 1970), ("20219", "Epsom Green Poly", "vert", 1970, 1970),
                              ("20113", "Tacoma White", "blanc", 1968, 1971), ("20217", "Nogard Red", "rouge", 1970, 1971),
                              ("20220", "Eiffel Yellow", "jaune", 1970, 1971), ("20221", "Loreloi Gold Poly", "or", 1970, 1971),
                              ("20320", "Sarde Orange", "orange", 1971, 1971), ("20321", "Beige Gold Poly", "beige", 1971, 1971),
                              ("20322", "Turquoise Poly", "turquoise", 1971, 1971), ("20323", "Beige Ivory", "creme", 1971, 1971),
                              ("20324", "Light Blue Poly", "bleu_clair", 1971, 1971)]:
    COULEURS.append(Couleur("Simca", "", nom, teinte, "metallisee" if "Poly" in nom else "non_precisee", [_S1000, _S1100, _S1301], _SI73,
                            annees=(a, b), remarques=f"Nuancier Simca 1967-1971 (marché américain, sans répartition par modèle) ; n° de teinte {no} ; "
                                                     "le code usine à 2-3 chiffres de la page n'est pas repris (doublons).",
                            a_verifier=[_VERIF, "code", "modèles concernés"]))

# --- Opel : nuanciers recopiés par uniquecarsandparts.com.au (1957-1962, 1969-1974, 1975, 1976 ; marché d'exportation) ---
_OU = "https://uniquecarsandparts.com.au/colour_swatch_opel_{}"
_OP57 = [("2680", "Bavaria Blue", "bleu"), ("2690", "Cordova Blue", "bleu"), ("2700", "Neptune Blue", "bleu_fonce"),
         ("2710", "Turquoise", "turquoise"), ("2720", "Coral", "orange"), ("2730", "Alabaster Gray", "gris_clair"),
         ("2740", "Birch Gray", "gris_clair"), ("2750", "Cortina Gray", "gris"), ("2760", "Riva Gray", "gris"),
         ("2770", "Gray Green", "vert_olive"), ("2780", "Verona Green", "vert"), ("2790", "Russet", "marron"), ("2800", "Sahara Yellow", "jaune")]
COULEURS += [
    Couleur("Opel", code, nom, teinte, "non_precisee", [Cible("Rekord", "Rekord P"), Cible("Rekord", "Olympia Rekord")], _OU.format("1957-62"),
            annees=(1957, 1962), remarques="Nuancier Opel 1957-1962 (sans répartition par modèle) ; code constructeur.",
            a_verifier=[_VERIF, "modèles concernés"])
    for code, nom, teinte in _OP57
]
_OP70_C = [Cible("Kadett", "Kadett B"), Cible("Kadett", "Kadett C"), Cible("Rekord", "Rekord C"), Cible("Rekord", "Rekord D"),
           Cible("GT", "GT"), Cible("Ascona", "Ascona A"), Cible("Manta", "Manta A"), Cible("Commodore", "Commodore"),
           Cible("Admiral", "Admiral B"), Cible("Diplomat", "Diplomat B"), Cible("Olympia", "Olympia A")]
_OP70 = [("408", "Sierra Beige", "beige", 1969), ("236", "Le Mans Blue", "bleu", 1969), ("205", "Lake Blue", "bleu", 1969),
         ("204", "Cosmos Blue", "bleu_fonce", 1969), ("301", "Tropic Green", "vert", 1971), ("508", "Cardinal Red", "rouge", 1969),
         ("530", "Tarragona Red", "rouge", 1969), ("529", "Flame Red / Signal Red", "rouge", 1970), ("501", "Royal Red", "rouge_fonce", 1973),
         ("416", "Arctic White", "blanc", 1970), ("439", "Cream", "creme", 1969), ("134", "Granite Grey", "gris", 1968),
         ("412", "Bronze Metallic", "bronze", 1970), ("235", "Monza Blue Metallic", "bleu", 1968), ("303", "Lime Green Metallic", "vert_clair", 1971),
         ("135", "Silver Metallic", "argent", 1968), ("111", "Montana Grey Metallic", "gris", 1971), ("105", "Grey Metallic", "gris", 1970),
         ("402", "Sahara Gold Metallic", "or", 1971), ("411", "Ochre", "jaune", 1970), ("407", "Chrome Yellow", "jaune", 1970),
         ("446", "Citrus Yellow", "jaune", 1971)]
COULEURS += [
    Couleur("Opel", code, nom, teinte, "metallisee" if "Metallic" in nom else "non_precisee", _OP70_C, _OU.format("1970"),
            annees=(annee, 1974), remarques=f"Nuancier Opel 1969-1974 (référence Parsons datée de {annee}, sans répartition par modèle) ; code constructeur.",
            a_verifier=[_VERIF, "modèles concernés"])
    for code, nom, teinte, annee in _OP70
]
_OP76_C = [Cible("Kadett", "Kadett C"), Cible("Rekord", "Rekord D"), Cible("Ascona", "Ascona B"), Cible("Manta", "Manta B"),
           Cible("Commodore", "Commodore"), Cible("Admiral", "Admiral B"), Cible("Diplomat", "Diplomat B")]
for code, nom, teinte, annee, page in [("449", "Pastel Beige", "beige", 1975, "1975"), ("212", "Pastel Blue", "bleu_clair", 1975, "1975"),
                                       ("331", "Pastel Turquoise", "turquoise", 1975, "1975"), ("305", "Pastel Green", "vert_clair", 1975, "1975"),
                                       ("052-PL", "Magnolia White", "blanc", 1976, "1976"), ("177-PL", "Crimson Red", "rouge_fonce", 1976, "1976"),
                                       ("361-PL", "New Palm Green", "vert", 1976, "1976"), ("2029-PL", "Jasmine Yellow", "jaune", 1976, "1976"),
                                       ("2043-PL", "New Westway Tan", "beige", 1976, "1976"), ("4030-PL", "Horizon Blue", "bleu_clair", 1976, "1976")]:
    COULEURS.append(Couleur("Opel", code, nom, teinte, "non_precisee", _OP76_C, _OU.format(page), annees=(annee, annee),
                            remarques=f"Nouvelles teintes Opel {annee} (nuancier sans répartition par modèle)"
                                      + (" ; code de la page (« Magnotia White » corrigé en Magnolia)." if page == "1976" else " ; code constructeur."),
                            a_verifier=[_VERIF, "modèles concernés"]))

# --- Renault et Peugeot : nuanciers d'exportation recopiés par uniquecarsandparts.com.au (codes Renault / Peugeot d'usine) ---
_RU = "https://uniquecarsandparts.com.au/colour_swatch_renault_{}"
_RT = {"blue": "bleu", "dark blue": "bleu_fonce", "medium blue": "bleu", "blue poly": "bleu", "bright blue": "bleu", "dark gray": "gris_anthracite",
       "medium gray": "gris", "dark green": "vert_bouteille", "plum poly": "violet", "bordeaux": "rouge_fonce", "red": "rouge",
       "bordeau red": "rouge_fonce", "white": "blanc", "caravelle green": "vert", "medium dark blue": "bleu_fonce", "gold": "or",
       "red (maroon)": "rouge_fonce", "yellow": "jaune", "medium blue poly": "bleu", "light blue": "bleu_clair", "racing blue": "bleu",
       "medium green poly": "vert", "beige poly": "beige", "grey": "gris", "grey poly": "gris", "green poly": "vert", "alaskan white": "blanc",
       "amsterdam blue": "bleu", "st. louis blue": "bleu", "hawaiian green": "vert", "texas sand": "beige", "beige metallic": "beige",
       "green": "vert", "rust": "orange", "gray": "gris", "gray metallic": "gris", "light brown": "marron", "blue metallic": "bleu"}
_R62 = [Cible("4", "R1120", "1"), Cible("8", "R1130"), Cible("Caravelle", "R1131"), Cible("Dauphine", "R1090"), Cible("Floride", "R1092")]
_R66 = [Cible("4", "R1120", "1"), Cible("4", "R1120", "2"), Cible("6", "R1180"), Cible("8", "R1130"), Cible("10", "R1190"),
        Cible("16", "R1150"), Cible("Caravelle", "R1131"), Cible("12", "R1170")]
_R70 = [Cible("4", "R1120", "2"), Cible("5", "R1220"), Cible("6", "R1180"), Cible("12", "R1170"), Cible("15", "R1300"),
        Cible("17", "R1310"), Cible("16", "R1150")]
_RLISTES = [
    ("1962-64", _R62, (1962, 1964), [("R-492", "Dark Blue"), ("R-368", "Yellow"), ("R-114", "Beige Metallic"), ("R-922", "Green"),
                                     ("R-713", "Rust"), ("R-618", "Gray"), ("R-493", "Gray Metallic"), ("R-115", "Light Brown"), ("R-413", "Blue Metallic")]),
    ("1966-73", _R66, (1966, 1973), [("426", "Dark Blue"), ("430", "Medium Blue"), ("420", "Blue Poly"), ("423", "Bright Blue"),
                                     ("611", "Dark Gray"), ("675", "Dark Gray"), ("684", "Medium Gray"), ("939", "Dark Green"), ("723", "Plum Poly"),
                                     ("724", "Bordeaux"), ("717", "Red"), ("721", "Bordeau Red"), ("415", "White"), ("936", "Caravelle Green"),
                                     ("480", "Medium Dark Blue"), ("442", "Blue Poly"), ("391", "Gold"), ("942", "Dark Green"), ("728", "Red (Maroon)"),
                                     ("388", "Yellow"), ("386", "Yellow"), ("435", "Medium Blue Poly"), ("440", "Light Blue"), ("452", "Bright Blue"),
                                     ("418", "Racing Blue"), ("940", "Medium Green Poly"), ("951", "Dark Green"), ("322", "White"), ("431", "Dark Blue")]),
    ("1970-75", _R70, (1970, 1975), [("439", "Blue"), ("442", "Blue Poly"), ("140", "Beige Poly"), ("645", "Grey"), ("686", "Grey Poly"),
                                     ("947", "Green Poly"), ("749", "Red"), ("355", "Alaskan White"), ("446", "Amsterdam Blue"),
                                     ("448", "St. Louis Blue"), ("946", "Hawaiian Green"), ("340", "Texas Sand")]),
]
for page, cibles, annees, lignes in _RLISTES:
    vus = set()
    for code, nom in lignes:
        if code in vus:
            continue
        vus.add(code)
        COULEURS.append(Couleur("Renault", code, nom, _RT[nom.lower()], "metallisee" if ("Poly" in nom or "Metallic" in nom) else "non_precisee",
                                cibles, _RU.format(page), annees=annees,
                                remarques=f"Nuancier Renault {page} (marché d'exportation, noms anglais génériques, sans répartition par modèle) ; code peinture Renault.",
                                a_verifier=[_VERIF, "modèles concernés", "nom commercial français"]))

_PU = "https://uniquecarsandparts.com.au/colour_swatch_peugeot_1955-65"
for code, nom, teinte, a, b in [("463", "Medium Gray", "gris", 1955, 1955), ("501", "Light Silver Gray", "gris_clair", 1955, 1962),
                                ("507", "Green", "vert", 1956, 1962), ("515", "Dark Blue", "bleu_fonce", 1958, 1962),
                                ("1004", "Dark Gray Poly", "gris_anthracite", 1960, 1962), ("1006", "Turquoise Green", "turquoise", 1960, 1962),
                                ("1010", "Sulphur (Ivory)", "creme", 1961, 1962), ("1023", "Navy Blue", "bleu_fonce", 1961, 1965),
                                ("1025", "Light Gray Poly", "gris_clair", 1961, 1965), ("1026", "Light Gray", "gris_clair", 1961, 1962),
                                ("1028", "Emerald Green", "vert_bouteille", 1963, 1964), ("1045", "Beige", "beige", 1963, 1965),
                                ("1075", "Light Gray", "gris_clair", 1965, 1965)]:
    COULEURS.append(Couleur("Peugeot", code, nom, teinte, "metallisee" if "Poly" in nom else "non_precisee",
                            [Cible("203", "203", "2"), Cible("403", "403"), Cible("404", "404")], _PU, annees=(a, b),
                            remarques="Nuancier Peugeot 1955-1965 (marché d'exportation, noms anglais) ; numéro de teinte Peugeot.",
                            a_verifier=[_VERIF, "modèles concernés", "nom commercial français"]))

# --- Chrysler UK (ex-Rootes : Hillman, Sunbeam, Humber, Singer) 1969-1975 : nuancier recopié par uniquecarsandparts.com.au ---
_CUK = "https://uniquecarsandparts.com.au/colour_swatch_chrysler_uk_1970"
_CUK_C = {"Hillman": [Cible("Avenger", "Avenger"), Cible("Hunter", "Arrow"), Cible("Imp", "Imp")],
          "Sunbeam": [Cible("Rapier", "Fastback"), Cible("Stiletto", "Imp")],
          "Humber": [Cible("Sceptre", "Mk III")],
          "Singer": [Cible("Gazelle / Vogue", "Arrow"), Cible("Chamois", "Imp")]}
_CUK_L = [("58", "Midnight Blue", "bleu_fonce", 62), ("136", "Tahiti Blue", "bleu", 69), ("139", "Baltic Blue", "bleu", 69),
          ("86", "Forest Green / B. R. Green", "vert_bouteille", 63), ("135", "Oasis Green", "vert", 69), ("131", "Dark Aqua Metallic", "turquoise", 68),
          ("145", "Electric Blue Metallic", "bleu", 69), ("113", "Glade Green Metallic N 1", "vert", 65), ("140", "Cedar Green Metallic", "vert_bouteille", 69),
          ("127", "Turquoise Blue Metallic", "turquoise", 67), ("150", "Aquarius Metallic", "turquoise", 71), ("", "Estoril Blue Metallic", "bleu", 71),
          ("154", "Carib Blue", "bleu", 71), ("132", "Glade Green Metallic N 2", "vert", 68), ("162", "Grasshopper Metallic", "vert_clair", 72),
          ("158", "Bitter Green", "vert_olive", 72), ("170", "Haze Blue Metallic", "bleu_clair", 73), ("171", "Blue Metallic", "bleu", 73),
          ("174", "Kingfisher Metallic", "turquoise", 74), ("176", "Peppermint Metallic", "vert_clair", 74), ("173", "Pinewood Metallic", "vert_bouteille", 74),
          ("138", "Safari Beige", "beige", 69), ("48", "Ascot Grey", "gris", 60), ("122", "Signal Red", "rouge", 66), ("137", "Fire Brand Red", "rouge", 69),
          ("108", "Polar White", "blanc", 65), ("92", "Arctic White", "blanc", 64), ("143", "Aztec Gold Metallic", "or", 69),
          ("144", "Golden Olive Metallic", "vert_olive", 69), ("129", "Golden Sand Metallic", "or", 68), ("120", "Silver Grey Metallic", "argent", 68),
          ("82", "Silver Grey Metallic", "argent", 63), ("141", "Silver Mist Grey Metallic", "argent", 69), ("", "Dark Red / Fonce Red", "rouge_fonce", 71),
          ("165", "Imperial Red", "rouge", 73), ("", "Tacoma White", "blanc", 71), ("155", "Sunfire Yellow", "jaune", 72),
          ("168", "Sunflower Yellow", "jaune", 73), ("", "Gold Beige Metallic", "beige", 71), ("161", "Golden Glory Metallic", "or", 72),
          ("", "Lorelei Beige Metallic", "beige", 71), ("167", "Honey Gold Metallic", "or", 73), ("177", "Gold Dust Metallic", "or", 74)]
for marque, cibles in _CUK_C.items():
    COULEURS += [
        Couleur(marque, code, nom, teinte, "metallisee" if "Metallic" in nom else "non_precisee", cibles, _CUK,
                annees=(max(1900 + an, 1969), 1975),
                remarques=f"Nuancier Chrysler UK 1969-1975 (sans répartition par modèle ; référence Parsons datée de 19{an}) ; code constructeur Rootes."
                          " Liste partielle (environ 40 des 70 teintes de la page).",
                a_verifier=[_VERIF, "modèles concernés"] + ([] if code else ["code"]))
        for code, nom, teinte, an in _CUK_L
    ]

# --- Citroën 1970 (DS, GS, SM) : premiers codes AC du catalogue PaintScratch 1970 (16 des 55 teintes) ---
_PS70 = "https://www.paintscratch.com/touch_up_paint/Citroen/1970.html"
for code, nom, teinte, fin in [("AC 140", "Gris", "gris", "non_precisee"), ("AC 090", "Beige Érable", "beige", "non_precisee"),
                               ("AC 091", "Beige Agate", "beige", "non_precisee"), ("AC 092", "Gris Brumaire", "gris", "non_precisee"),
                               ("AC 093", "Blanc Cygne", "blanc", "non_precisee"), ("AC 095", "Gris argent métallisé", "argent", "metallisee"),
                               ("AC 098", "Blanc Everest", "blanc", "non_precisee"), ("AC 101", "Anthracite", "gris_anthracite", "non_precisee"),
                               ("AC 110", "Noir Sable métallisé", "noir", "metallisee"), ("AC 111", "Gris Sahara métallisé", "gris", "metallisee"),
                               ("AC 112", "Gris Impérial métallisé", "gris", "metallisee"), ("AC 113", "Gris Perle métallisé", "gris_clair", "metallisee"),
                               ("AC 114", "Gris argent métallisé", "argent", "metallisee"), ("AC 117", "Bleu", "bleu", "non_precisee"),
                               ("AC 118", "Gris Etna", "gris", "non_precisee")]:
    COULEURS.append(Couleur("Citroën", code, nom, teinte, fin, [Cible("DS", "DS", "2"), Cible("GS", "G", "1"), Cible("SM", "S")], _PS70,
                            annees=(1970, 1970),
                            remarques="Catalogue de retouche PaintScratch, Citroën 1970 toutes gammes (16 des 55 teintes lues ; noms traduits de l'anglais).",
                            a_verifier=[_VERIF, "modèles concernés", "nom commercial français"]))

# --- Mini (ADO15) et Rover P5 / P6 : guides classiccarhub.co.uk ---
_MINI = "https://classiccarhub.co.uk/?p=1164"
_MK1 = """Black|BK-1|1959-1967;Old English White|WT-3|1959-1967;Police White|WT-2|1959-1965;Tartan Red|RD-9|1959-1969;Cherry Red|RD-4|1959-1969;Maroon|RD-8|1959-1969;British Racing Green|GN-25|1961-1969;Porcelain Green|GN-17|1959-1968;Island Green|GN-6|1959-1968;Spruce Green|GN-13|1959-1969;Willow Green|GN-33|1960-1967;Almond Green|GN-37|1961-1970;Glen Green|GN-40|1963-1969;Speedwell Blue|BU-1|1959-1965;Island Blue|BU-5|1959-1965;Florentine Blue|BU-7|1959-1969;Clipper Blue|BU-14|1959-1965;Smoke Grey|BU-15|1959-1969;Surf Blue|BU-35|1961-1964;Trafalgar Blue|BU-37|1962-1969;Royale Blue|BU-38|1968-1969;Birch Grey|GR-3|1968-1969;Yukon Grey|GR-7|1968-1969;Sandy Beige|BG-15|1964-1969"""
_MK2 = """Basilica Blue|BU-11|1968-1969;Ice Blue|BU-18|1968-1969;BRG Dark|GN-29|1968-1969;Sherwood Green|GN-24|1968-1969;Cumberland Green|GN-35|1968-1969;Deep Green|GN-41|1968-1969;Everglade Green|GN-42|1968-1969;Tartan Red|RD-9|1967-1969;British Racing Green|GN-25|1967-1969;Trafalgar Blue|BU-37|1967-1969;Old English White|WT-3|1967-1969"""
_MK3 = """Damask Red|CMA / BLVC 99|1969-1980;Flame Red|CMB / BLVC 61|1969-1973;Vermillion Red|CML / BLVC 118|1969-1982;Blaze|EMA / BLVC 16|1969-1980;Flamenco Red|EMC / BLVC 133|1969-1980;Glacier White|NMA / BLVC 59|1969-1980;Limeflower|HMA / BLVC 20|1970-1974;Green Mallard|HMD / BLVC 22|1970-1974;Tundra|HMF / BLVC 94|1973-1977;Brooklands Green|HMM / BLVC 169|1975-1978;Teal Blue|JMC / BLVC 18|1969-1980;Lagoon Met|JMD / BLVC 42|1972-1974;Aqua|JMA / BLVC 60|1969-1980;Tahiti Blue|JMP / BLVC 65|1973-1980;Bronze Yellow|BLVC 15|1970-1974;Harvest Gold|BLVC 19|1970-1974"""
_ROV = "https://classiccarhub.co.uk/?p=1153"
_P5 = """Black|GL24001 / BLVC 90|1958-1973;Smoke Grey|GL24512|1958-1967;Pewter Grey|BLVC 11|1968-1973;Wedgewood Blue|GL24624|1963-1965;Zircon Blue|GL24788|1966-1969;Midnight Blue|BLVC 12|1968-1973;Arden Blue|BLVC 9|1970-1973;Connaught Green|GL24390|1958-1965;Brooklands Green|BLVC 169|1968-1973;Tudor Maroon|GL24210|1958-1966;Sherwood Red|BLVC 99|1969-1973;Tudor White|GL24105|1958-1967;Snowberry White|BLVC 59|1969-1973"""
_P6 = """Black|GL24001 / BLVC 90|1963-1977;Pewter Grey|GL24512|1963-1968;Platinum|BLVC 11|1969-1977;Tobacco Grey|BLVC 94|1971-1977;Wedgewood Blue|GL24624|1963-1968;Zircon Blue|GL24788|1966-1971;Tundra Blue|BLVC 12|1971-1977;Aqua|BLVC 60|1972-1977;Willow Green|GN33|1963-1968;Brooklands Green|BLVC 169|1969-1977;Bracken|BLVC 24|1973-1977;Sherwood Red|BLVC 99|1969-1977;Bayard Bronze|BLVC 4|1973-1977;Tudor White|GL24105|1963-1968;Snowberry White|BLVC 59|1969-1977"""
_BMC_T.update({"police white": "blanc", "cherry red": "rouge", "maroon": "rouge_fonce", "island green": "vert", "spruce green": "vert_bouteille",
               "willow green": "vert_clair", "speedwell blue": "bleu_clair", "royale blue": "bleu", "basilica blue": "bleu_fonce", "ice blue": "bleu_clair",
               "brg dark": "vert_bouteille", "sherwood green": "vert_bouteille", "cumberland green": "vert_bouteille", "deep green": "vert_bouteille",
               "everglade green": "vert_bouteille", "vermillion red": "rouge", "limeflower": "vert_clair", "brooklands green": "vert_bouteille",
               "lagoon met": "turquoise", "pewter grey": "gris", "wedgewood blue": "bleu_clair", "zircon blue": "bleu_clair", "arden blue": "bleu",
               "tudor maroon": "rouge_fonce", "sherwood red": "rouge_fonce", "tudor white": "blanc", "platinum": "argent", "tobacco grey": "gris",
               "tundra blue": "bleu_fonce", "bayard bronze": "bronze"})
for marque, cibles, txt, src, lib in [
        ("Mini", [Cible("Mini", "ADO15", "Mk1")], _MK1, _MINI, "Mini Mk1"), ("Mini", [Cible("Mini", "ADO15", "Mk2")], _MK2, _MINI, "Mini Mk2/Mk3"),
        ("Mini", [Cible("Mini", "ADO15", "Mk3-5")], _MK3, _MINI, "Mini, ère BLVC 1969-1980"),
        ("Rover", [Cible("P5", "P5")], _P5, _ROV, "Rover P5 / P5B"), ("Rover", [Cible("P6", "P6")], _P6, _ROV, "Rover P6")]:
    for ligne in txt.split(";"):
        nom, code, an = ligne.split("|")
        a, b = (int(x) for x in an.split("-"))
        COULEURS.append(Couleur(marque, code, nom, _BMC_T.get(nom.lower(), _teinte(nom)), "metallisee" if " met" in nom.lower() else "non_precisee",
                                cibles, src, annees=(a, b), remarques=f"Guide classiccarhub.co.uk ({lib}) ; codes BMC / BLVC / Rover.",
                                a_verifier=[_VERIF]))

# --- Austin-Healey : codes ICI (liste recopiée sur britishcarforum.com, d'après Pikovnik / Clausager) ---
_AH = "https://britishcarforum.com/community/threads/paint-color.61291/"
_AH_T = {"black": "noir", "old english white": "blanc", "old english white/ivory": "creme", "spruce green": "vert_bouteille", "ice blue": "bleu_clair",
         "coronet cream": "creme", "carmine": "rouge_fonce", "florida green": "vert_clair", "reno red": "rouge", "metallic ice blue": "bleu_clair",
         "colorado red": "rouge", "pacific green": "vert", "primrose": "jaune", "british racing green": "vert_bouteille", "cherry red": "rouge",
         "speedwell blue": "bleu_clair", "ark green": "vert_bouteille", "iris blue": "bleu", "leaf green": "vert", "nevada beige": "beige",
         "riviera blue": "bleu", "fiesta yellow": "jaune", "signal red": "rouge"}
for gen, modele, txt in [
        ("BN1 / BN2", "100", "Black|0122;Old English White|2379;Spruce Green|2587;Ice Blue|2697;Coronet Cream|2583;Carmine|8616;Florida Green|2997;Reno Red|3000;Metallic Ice Blue|2301M"),
        ("BN4 / BN6", "100-6", "Black|0122;Old English White|2379;Florida Green|2997;Reno Red|3000;Colorado Red|3742;Metallic Ice Blue|2301M;Pacific Green|2659;Primrose|3011"),
        ("BN7 / BT7 / BJ7 / BJ8", "3000", "Black|0122;Old English White/Ivory|2379;Florida Green|2997;Colorado Red|3742;Metallic Ice Blue|2301M;Pacific Green|2659;Primrose|3011;British Racing Green|8120 / 9767"),
        ("AN5", "Sprite", "Old English White|2379;Primrose|3011;Cherry Red|3102;Speedwell Blue|3131;Ark Green|5107;Iris Blue|3243;Leaf Green|3242;Nevada Beige|3305"),
        ("Mk II-IV", "Sprite", "Old English White|2379 / 2122;Cherry Red|3102;Iris Blue|3243;Riviera Blue|4022;Fiesta Yellow|3480 / 3484;Signal Red|6200")]:
    for ligne in txt.split(";"):
        nom, code = ligne.split("|")
        COULEURS.append(Couleur("Austin-Healey", code, nom, _AH_T.get(nom.lower(), _teinte(nom)), "metallisee" if "metallic" in nom.lower() else "non_precisee",
                                [Cible(modele, gen)], _AH, remarques="Code ICI (Imperial Chemical Industries) ; liste de club recopiée, millésimes approximatifs.",
                                a_verifier=[_VERIF]))

# --- Land Rover Series II / IIA / III : codes DuPont 385xx (archive Monash Land Rover FAQ, Rovers North) ---
_LR = "https://users.monash.edu/~lloyd/tildeLand-Rover/Body/paint.aluminium.html"
_LR_C = {"Bronze Green": ("38500", "vert_bouteille"), "Mid Grey": ("38501", "gris"), "Sand": ("38502", "beige"), "Marine Blue": ("38503", "bleu"),
         "Pastel Green": ("38504", "vert_clair"), "Limestone": ("38505", "beige"), "Poppy Red": ("38506", "rouge"),
         "Davos White": ("38514", "blanc"), "Mexican Brown": ("38519", "marron"), "Almond Yellow": ("38521", "jaune")}
for gen, noms in [("Series II", ["Bronze Green", "Pastel Green", "Limestone", "Marine Blue", "Poppy Red", "Sand", "Mid Grey"]),
                  ("Series IIA", ["Bronze Green", "Pastel Green", "Limestone", "Marine Blue", "Poppy Red", "Sand", "Mid Grey"]),
                  ("Series III", ["Bronze Green", "Pastel Green", "Limestone", "Marine Blue", "Poppy Red", "Sand", "Mid Grey", "Davos White", "Mexican Brown", "Almond Yellow"])]:
    for nom in noms:
        code, t = _LR_C[nom]
        COULEURS.append(Couleur("Land Rover", code, nom, t, "non_precisee", [Cible(gen, gen)], _LR,
                                remarques="Code DuPont (équivalences Glasurit / PPG citées par Rovers North) ; affectation par série approximative.",
                                a_verifier=[_VERIF]))

# --- Peugeot 1968 : nuancier uniquecarsandparts (numéro Peugeot à 4 chiffres + code DuPont Duco) ---
_PG68 = "https://uniquecarsandparts.com.au/colour_swatch_peugeot_1968"
for code, nom, duco, t, f in [("1023", "Navy Blue", "29061", "bleu_fonce", "unie"), ("1024", "Maroon", "97286H", "rouge_fonce", "unie"),
        ("1025", "Metallic Gray", "96597H", "gris", "metallisee"), ("1066", "Sky Blue", "97676", "bleu_clair", "unie"),
        ("1075", "Light Gray", "97677", "gris_clair", "unie"), ("1079", "Off-White", "98775", "blanc", "unie"), ("1096", "Ivory", "98265", "creme", "unie"),
        ("1107", "Oregon Green", "98047", "vert", "unie"), ("1129", "Beige Metallic", "99285", "beige", "metallisee"),
        ("1137", "Metallic Gray", "98277", "gris", "metallisee"), ("1140", "Periwinkle Blue", "98776", "bleu_clair", "unie"),
        ("1146", "Pale Green", "98777", "vert_clair", "unie"), ("1150", "Burgundy", "98911H", "rouge_fonce", "unie"),
        ("1159", "Aquamarine", "99284", "turquoise", "unie")]:
    COULEURS.append(Couleur("Peugeot", code, nom, t, f, [Cible("204", "204", "1"), Cible("504", "504", "1")], _PG68, annees=(1968, 1969),
                            remarques=f"Nuancier Peugeot 1968 (noms anglais du distributeur) ; code DuPont Duco {duco}. Affectation aux 204/504 par millésime.",
                            a_verifier=[_VERIF]))

# --- Ford Europe (Grande-Bretagne) 1968-1976 : nuancier uniquecarsandparts (code Ford + n° Parsons / année d'apparition) ---
_FE70 = "https://uniquecarsandparts.com.au/colour_swatch_ford_europe_1970"
_FE70_L = """Beige|BV|1157|68|beige;Light Blue|CG|1159|68|bleu_clair;Aubergine|AQ|1155|69|violet;Red|BN|1156|68|rouge;Sunset|CM/J|1169|70|orange;Garnet|CP/P|1163|70|rouge_fonce;Light Grey|BC/D|1165|70|gris_clair;Maize Yellow|DL/T|1166|70|jaune;Diamond Blue|FG/E|1161|70|bleu_clair;Light Orchid Metallic|A 8|1154|68|violet;Amber Gold Metallic|B 4|1152|69|or;Aquatic Jade Metallic|A 5|1151|68|turquoise;Fern Metallic|B 5|1153|68|vert;Tawny Metallic|BX/S|1170|70|marron;Sapphire Metallic|B 3/1|1168|70|bleu;Glacier Metallic|D 5/4|1164|70|bleu_clair;Pacific Blue Metallic|C 3/9|1167|70|bleu;Uranium Blue Metallic|Y|1188|71|bleu;Evergreen Metallic|C 5/6|1162|70|vert_bouteille;Purple Velvet Metallic||1197|72|violet;Copper Brown Metallic|B 6|1192|72|marron;Light Emerald Metallic|Y|1189|72|vert;Onyx Green Metallic|E 5|1190|72|vert_bouteille;Miami Blue Metallic|I|1195|73|bleu;Pearl Grey Metallic|H 2/2|1177|72|gris;Stardust Metallic||1205|73|argent;Marine Blue|G/EJ|1174|71|bleu_fonce;Monza Blue|U/GH|1173|71|bleu;Light Green|CR|1158|68|vert_clair;Le Mans Green|M/DS|1175|71|vert;Burgundy|HP/P|1187|71|rouge_fonce;Daytona Yellow|T|1176|71|jaune;Modena Green|M|1203|73|vert;Olympic Blue|E|1198|73|bleu;Sebring Red|DN|1194|72|rouge;Sahara Beige|C|1201|73|beige;Diamond White|FB|1193|72|blanc;Royal Blue||1211|74|bleu;Carnival Red||1209|75|rouge;Phoenix Orange|Y|1171|70|orange;Arizona Gold Metallic||1213|74|or;Green Jade Metallic||1212|74|vert;Platinum||1218|76|argent;Signal Orange||1214|76|orange;Laurel Green||1215|76|vert;Roman Bronze Metallic|S 6|1217|75|bronze"""
_FE70_CIB = [Cible("Cortina", "Mk3"), Cible("Cortina", "Mk4 / Mk5"), Cible("Capri", "Mk2"), Cible("Capri", "Mk3"), Cible("Escort", "Mk2"),
             Cible("Granada", "Mk1 / Mk2"), Cible("Fiesta", "Mk1"), Cible("Taunus", "TC")]
for ligne in _FE70_L.split(";"):
    nom, code, parsons, an, t = ligne.split("|")
    a = 1900 + int(an)
    COULEURS.append(Couleur("Ford", code.replace(" ", "") or f"Parsons {parsons}", nom, t, "metallisee" if "Metallic" in nom else "unie",
                            _FE70_CIB, _FE70, annees=(a, a + 4),
                            remarques=f"Nuancier Ford of Britain ; n° Parsons {parsons}, apparition {a}. Modèles non précisés par la source : "
                                      "affectation par période aux Ford européennes de l'époque.", a_verifier=[_VERIF]))

# --- Ford Cortina Mk1 (1962-1966) : table des codes peinture de la plaque d'identification (lotus-cortina.com) ---
_CMK1 = "https://lotus-cortina.com/mk1plate.htm"
for code, nom, t in [("A", "Savoy Black", "noir"), ("M", "Ambassador Blue", "bleu_fonce"), ("AH", "Sunburst Yellow", "jaune"), ("AN", "Monza Red", "rouge"),
        ("AP", "Cirrus White", "blanc"), ("AQ", "Morocco Beige", "beige"), ("AR", "Pompadour Blue", "bleu"), ("AS", "Lichen Green", "vert_clair"),
        ("AU", "Smoke Grey", "gris"), ("AV", "Shark Blue", "bleu"), ("AX", "Vulcan Grey", "gris"), ("AZ", "Imperial Maroon", "rouge_fonce"),
        ("BA", "Ermine White", "blanc"), ("BC", "Lime Green", "vert_clair"), ("BH", "Caribbean Turquoise", "turquoise"), ("BL", "Ascot Grey", "gris"),
        ("BM", "Windsor Grey", "gris"), ("BP", "Panama Yellow", "jaune"), ("BR", "Goodwood Green", "vert_bouteille"), ("BS", "Monaco Red", "rouge"),
        ("BT", "Aqua Blue", "bleu_clair"), ("BU", "Platinum Grey", "gris_clair"), ("BY", "Light Blue", "bleu_clair"), ("BZ", "Spruce Green", "vert_bouteille"),
        ("CA", "Sable", "beige"), ("CB", "Midnight Blue", "bleu_fonce"), ("CD", "Lombard Grey", "gris"), ("CF", "Alcuda Blue", "bleu"), ("CG", "Malibu Gold", "or")]:
    COULEURS.append(Couleur("Ford", code, nom, t, "non_precisee", [Cible("Cortina", "Mk1")], _CMK1,
                            remarques="Code couleur Ford (plaque d'identification Cortina MkI) ; liste sans dates, certaines teintes partagées avec d'autres Ford UK.",
                            a_verifier=[_VERIF]))

# --- Lancia Fulvia : codes Lechler (viva-lancia.com, FAQ Fulvia) ---
_FUL = "https://viva-lancia.com/fulvia/qanda/body/colors.php"
for code, nom, t, f in [("Lechler 113", "Crema", "creme", "unie"), ("Lechler 112", "Giallo", "jaune", "unie"),
        ("Lechler 121", "Blu Lancia", "bleu_fonce", "unie"), ("Lechler 116", "Marrone", "marron", "unie"), ("Lechler 122", "Nero", "noir", "unie"),
        ("Lechler 123-851F", "Rosso corsa", "rouge", "unie"), ("Lechler 126-178F", "Rosso York", "rouge", "unie"), ("Lechler 118", "Verde", "vert", "unie"),
        ("Lechler 132", "Blu metallizzato", "bleu", "metallisee"), ("Lechler 134", "Bronzo metallizzato", "bronze", "metallisee"),
        ("Lechler 120", "Blu metallizzato (120)", "bleu", "metallisee")]:
    COULEURS.append(Couleur("Lancia", code, nom, t, f, [Cible("Fulvia", "Fulvia")], _FUL,
                            remarques="Teinte Fulvia Coupé (série 3 surtout) ; code Lechler ; noms italiens restitués d'après la description anglaise.",
                            a_verifier=[_VERIF]))
COULEURS += [
    Couleur("Lancia", "Lechler 1359", "Rosso amaranto", "rouge_fonce", "unie", [Cible("Fulvia HF rallye", "Fulvia")], _FUL,
            remarques="Caisse des premières Fulvia 1.3 HF de course, avec bandes jaune (Lechler 8077) et bleue (Lechler 8076).", a_verifier=[_VERIF]),
    Couleur("Lancia", "6980034", "Giallo Corsa Olanda", "jaune", "unie", [Cible("Fulvia HF rallye", "Fulvia")], _FUL,
            remarques="Équivalences Max Meyer 1.306.4204, Lechler 36 ; teinte de course citée par l'ouvrage « Fulvia HF ».", a_verifier=[_VERIF]),
]

# --- Voitures de course italiennes des années 1950 : couleur nationale de course ---
_RC = "https://en.wikipedia.org/wiki/List_of_international_auto_racing_colours"
for marque, cibles in [("Lancia", [("D24", "D24"), ("D50", "D50")]),
                       ("Maserati", [("250F", "250F"), ("250F T2", "V12"), ("300S", "300S"), ("450S", "450S"), ("A6GCM", "A6GCM")])]:
    COULEURS.append(Couleur(marque, "", "Rosso corsa", "rouge", "unie", [Cible(m, g) for m, g in cibles], _RC,
                            remarques="Couleur nationale de course de l'Italie ; livrée d'usine, les voitures privées ou d'écuries étrangères ont pu varier.",
                            a_verifier=[_VERIF, "code"]))

# --- Renault Rodeo / Renault 4 GTL : liste de codes renault4.co.uk ---
_R4UK = "https://renault4.co.uk/paint-codes.htm"
for code, nom, t, f, cib, rem in [
        ("130", "Craie", "blanc", "unie", Cible("Rodeo", "Rodeo"), "Teinte Rodeo"), ("135", "Naturel", "beige", "unie", Cible("Rodeo", "Rodeo"), "Teinte Rodeo"),
        ("138", "Marron Écorce", "marron", "unie", Cible("Rodeo", "Rodeo"), "Teinte Rodeo"), ("383", "Orange", "orange", "unie", Cible("Rodeo", "Rodeo"), "Teinte Rodeo"),
        ("963", "Vert Rodeo", "vert", "unie", Cible("Rodeo", "Rodeo"), "Teinte Rodeo"),
        ("355", "Blanc Arctique", "blanc", "unie", Cible("4", "R1120", "3"), "Teinte R4 GTL"), ("453", "Bleu Danube", "bleu", "unie", Cible("4", "R1120", "3"), "Teinte R4 / R4 GTL"),
        ("919", "Vert Mousse métallisé", "vert", "metallisee", Cible("4", "R1120", "3"), "Teinte de la brochure R4 GTL 1982")]:
    COULEURS.append(Couleur("Renault", code, nom, t, f, [cib], _R4UK, remarques=f"{rem} ; code Renault à 3 chiffres (liste de club, sans dates précises).",
                            a_verifier=[_VERIF]))

# --- Renault Sport F1 : livrée d'usine jaune / blanc / noir (Renault-Elf) ---
COULEURS.append(Couleur("Renault", "", "Jaune Renault Sport (livrée Elf)", "jaune", "speciale",
                        [Cible("RS01 / RS10", "Turbo 1977-1979"), Cible("RE30", "RE20 / RE60")], "https://en.wikipedia.org/wiki/Renault_RS01",
                        remarques="Livrée d'usine jaune, blanc et noir des Renault turbo de Formule 1 ; code non publié.", a_verifier=[_VERIF, "code"]))

# --- Renault 18 (marché nord-américain AMC-Renault 1981-1982) : nuanciers uniquecarsandparts ---
_R18 = "https://uniquecarsandparts.com.au/colour_swatch_amc_1981A"
for code, nom, dup, t, f, an in [("170", "Beige", "K7832", "beige", "unie", (1980, 1981)), ("319", "Blanc Monte-Carlo", "44067", "blanc", "unie", (1980, 1982)),
        ("475", "Bleu métallisé", "45488", "bleu", "metallisee", (1980, 1981)), ("620", "Gris argent métallisé", "K7833", "argent", "metallisee", (1980, 1982)),
        ("694", "Noir", "99", "noir", "unie", (1980, 1982)), ("705", "Rouge (Rally Red)", "43827", "rouge", "unie", (1980, 1982)),
        ("918", "Vert métallisé", "H7920", "vert_bouteille", "metallisee", (1980, 1982)), ("161", "Beige métallisé", "N8152", "beige", "metallisee", (1982, 1982)),
        ("484", "Bleu foncé métallisé", "N-8156", "bleu_fonce", "metallisee", (1982, 1982)), ("679", "Gris", "L7824", "gris", "unie", (1982, 1982))]:
    COULEURS.append(Couleur("Renault", code, nom, t, f, [Cible("18", "R1340")], _R18 if an[0] < 1982 else "https://www.uniquecarsandparts.com.au/colour_swatch_renault_1982",
                            annees=an, remarques=f"Teinte R18i commercialisée par AMC-Renault (USA) ; code DuPont {dup} ; noms français restitués.",
                            a_verifier=[_VERIF]))

# --- Matra 530 et Bagheera : FAQ du Matra Enthusiasts Club UK (codes Glasurit / Verilac / Nitrolac) ---
_MAT = "https://mail.matraclub.org.uk/faq5.html"
for code, nom, t, f, an in [("Glasurit 504", "Blanc", "blanc", "unie", (1967, 1973)), ("Glasurit 3319", "Jaune Soleil", "jaune", "unie", (1967, 1973)),
        ("Glasurit 511", "Rouge Java", "rouge", "unie", (1967, 1973)), ("", "Vert Derby", "vert", "unie", (1967, 1973)),
        ("Glasurit 508", "Bleu Caraïbes", "bleu", "unie", (1968, 1969)), ("Glasurit 509", "Bleu Ciel", "bleu_clair", "unie", (1968, 1969)),
        ("Glasurit 506", "Jaune Tilleul", "jaune", "unie", (1968, 1969)), ("", "Bleu Ciel d'Été", "bleu_clair", "unie", (1969, 1973)),
        ("", "Bleu Impérial", "bleu_fonce", "unie", (1969, 1973)), ("", "Gris Fumé", "noir", "unie", (1969, 1970)),
        ("", "Rouge Amarante", "rouge_fonce", "unie", (1969, 1970)), ("", "Gris Argent métallisé", "argent", "metallisee", (1970, 1973)),
        ("", "Vert Corinne", "vert", "unie", (1972, 1973)), ("", "Bleu Président", "turquoise", "unie", (1972, 1973)),
        ("", "Gris Sidéral", "gris", "metallisee", (1972, 1973)), ("", "Rouge Sarde", "rouge", "unie", (1972, 1973))]:
    COULEURS.append(Couleur("Matra", code, nom, t, f, [Cible("Matra 530", "530")], _MAT, annees=an,
                            remarques="Teinte M530 d'après la FAQ du club Matra britannique ; codes Glasurit quand ils sont donnés.",
                            a_verifier=[_VERIF] if code else [_VERIF, "code"]))
for code, nom, t, f in [("Verilac 8360", "Terre de Feu", "rose", "metallisee"), ("Nitrolac 3362", "Orange Vulcain", "orange", "unie"),
                        ("Nitrolac 3321", "Blanc Neige", "blanc", "unie"), ("Verilac 8361", "Gris Électrique", "gris", "metallisee")]:
    COULEURS.append(Couleur("Matra", code, nom, t, f, [Cible("Matra Bagheera", "Bagheera")], _MAT, annees=(1977, 1977),
                            remarques="Teinte Bagheera S de la brochure Chrysler UK de mai 1977 ; d'autres teintes ont existé de 1974 à 1980.",
                            a_verifier=[_VERIF]))

# --- Aston Martin : teintes d'époque reprises par les « Heritage Editions » (Q by Aston Martin, 2026) ---
_AMH = "https://www.autoexpress.co.uk/aston-martin/370134/new-aston-martin-heritage-editions-are-delightfully-old-fashioned"
for nom, t, f, cibles in [("Pale Primrose", "jaune", "unie", [Cible("DB4", "DB4")]), ("Pacific Blue", "bleu", "non_precisee", [Cible("DB4", "DB4")]),
                          ("Winchester Blue", "bleu", "non_precisee", [Cible("V8", "AM V8")])]:
    COULEURS.append(Couleur("Aston Martin", "", nom, t, f, cibles, _AMH,
                            remarques="Teinte d'origine citée lors de la réédition « Heritage Edition » ; liste d'époque non exhaustive, code non publié.",
                            a_verifier=[_VERIF, "code"]))

# --- Livrées d'usine de voitures de course 1950-1979 (couleurs nationales / livrées emblématiques) ---
_RC2 = "https://en.wikipedia.org/wiki/List_of_international_auto_racing_colours"
for marque, cibles, nom, t, rem in [
        ("Matra", [("MS80", "MS10 / MS80"), ("MS11 / MS84", "1968-1969"), ("MS120", "MS120"), ("MS650", "MS630 / MS650"), ("MS670", "MS670")],
         "Bleu de France", "bleu", "Couleur nationale de course de la France (bleu Matra)."),
        ("Alpine", [("A110 Groupe 4", "A110")], "Bleu Alpine", "bleu", "Livrée bleue des berlinettes d'usine en rallye."),
        ("Aston Martin", [("DBR1", "DBR1"), ("DB3S", "DB3S"), ("DBR4", "DBR4")], "Vert course Aston Martin", "vert",
         "Couleur nationale de course britannique (vert clair propre à l'écurie Aston Martin)."),
        ("Lotus", [("12 / 16", "Climax FPF"), ("18", "18"), ("21 / 24", "Climax 1,5 litre")], "British Racing Green (bande jaune)", "vert_bouteille",
         "Livrée Team Lotus avant le parrainage Gold Leaf (1968)."),
        ("Brabham", [("BT19 / BT20", "Repco 1966"), ("BT24", "BT24")], "Vert foncé et or", "vert_bouteille", "Livrée de l'écurie Brabham-Repco championne 1966-1967."),
        ("McLaren", [("M7", "M7"), ("M8", "M8")], "Orange papaye", "orange", "Livrée orange d'usine McLaren de la fin des années 1960.")]:
    COULEURS.append(Couleur(marque, "", nom, t, "speciale", [Cible(m, g) for m, g in cibles], _RC2,
                            remarques=rem + " Livrée de l'équipe d'usine ; les voitures clientes ou parrainées ont pu varier.", a_verifier=[_VERIF, "code"]))

# --- Holden EJ / EH : codes Dulux « Dulon » (gregwapling.com, guide EH Holden) ---
_EH = "https://www.hotrod.gregwapling.com/car-spotters-guide/holden/eh-holden/eh_paint-codes.html"
_EJ_L = "0055 Carlsbad Black;0247 Tartan Turquoise;4643 Wimmera Green Met;4645 Euroa Gold Met;4676 Bunyip Bronze;4678 Hayman Coral;4680 Loddon Green;4682 Nepean Grey;4684 Riverina Blue;4686 Ti Tree Green;4939 Claremont Green;4941 Penola Rose;4944 Artesian Turquoise;4946 Jindivik Grey;4948 Sepik Green;4951 Tully Blue;0115 Wedgwood Blue;4581 Theatre Grey Met;4644 Hotham Blue Met;4675 Atherton Ivory;4677 Cottesloe Cream;4679 Katherine Beige;4681 Namatjira Red;4683 Pittwater Green;4685 Silverton Grey;4687 Walhalla Gold;4940 Coolibah Grey;4942 Tamar Turquoise;4945 Benalla Turquoise;4947 Platypus Grey;4950 Swan River Blue"
_EH_L = "5080 Amberley Blue;5082 Budgeree Green;5085 Gibson Beige;5087 Morwell Grey;5090 Saltbush Green;5093 Winton Red;5096 Portsea Blue Met;5098 Valley Mist Green Met;5101 Jindabyne Mauve;5378 Barwon Blue;5383 Mallacoota Grey;5418 Latrobe Cream;6585 Balhannah Green;6589 Eden Blue;6664 Corinth Blue;6833 Narrogin Green;9857 Woodsman Green;5081 Aqua Turquoise;5084 Fowlers Ivory;5086 Mitta Green;5088 Quandong;5091 Windorah Beige;5095 Buller Grey Met;5097 Roebuck Pearl Met;5099 Kalgoorlie Gold;5102 Gundagai Grey;5382 Gippsland Green;5384 Royal Umber;6459 Warrigal Black;6588 Boonah Beige;6596 Wandana Turquoise;6826 Lismore Grey;9713 Marlin Turquoise"
_HOL_T = {"Mauve": "violet", "Quandong": "orange", "Coral": "rose", "Rose": "rose", "Umber": "marron", "Ivory": "creme", "Cream": "creme",
          "Turquoise": "turquoise", "Jade": "turquoise", "Aqua": "turquoise", "Gold": "or", "Bronze": "bronze", "Beige": "beige", "Fawn": "beige",
          "Sand": "beige", "Black": "noir", "White": "blanc", "Silver": "argent", "Grey": "gris", "Maroon": "rouge_fonce", "Red": "rouge",
          "Green": "vert", "Blue": "bleu", "Pearl": "gris_clair"}
def _hol_t(nom):
    for k, v in _HOL_T.items():
        if k in nom:
            return v
    return _teinte(nom)
for gen, txt in [("EJ", _EJ_L), ("EH", _EH_L)]:
    for item in txt.split(";"):
        code, nom = item.split(" ", 1)
        met = nom.endswith(" Met")
        nom = nom[:-4] + " Metallic" if met else nom
        COULEURS.append(Couleur("Holden", code, nom, _hol_t(nom), "metallisee" if met else "unie", [Cible("Holden", gen)], _EH,
                                remarques="Code de teinte Dulux « Dulon » (préfixe 585/568 uni, 587 métallisé sur la plaque) ; guide de passionné.",
                                a_verifier=[_VERIF]))

# --- Holden HD (1965-66) : nuancier Duracryl 1966 (uniquecarsandparts) ---
_H66 = "https://uniquecarsandparts.com.au/colour_swatch_holden_1966"
for nom in ["Alaskan Aqua", "Clinton Sand", "Finisterre Green", "Grecian White", "Jervois Cream", "Kurrewa Blue", "Landale Gold", "Lurline Blue",
            "Pemberton Grey", "Pyrenees Blue", "Regal Maroon", "Sandown Fawn", "Satin Silver", "Sea Mist Jade", "Seaton Green", "Sultan Red",
            "Tarana Turquoise", "Warrigal Black"]:
    COULEURS.append(Couleur("Holden", "", nom, _hol_t(nom), "non_precisee", [Cible("Holden", "HD")], _H66, annees=(1966, 1966),
                            remarques="Teinte Holden 1966 (Premier / Special / Standard selon la teinte) ; code non donné par la source.",
                            a_verifier=[_VERIF, "code"]))

# --- Holden 1967 (Torana HB) : nuancier uniquecarsandparts, code = n° d'identification véhicule ---
_H67 = "https://uniquecarsandparts.com.au/colour_swatch_holden_1967"
_H67_L = "Alaskan Aqua|6903;Clinton Sand|8702;Coast Ivory|9858;Gascoyne Green|8699;Finisterre Green|8566;Glen Helen Green|8689;Grecian White|9562;Jervois Cream|8688;Kurrewa Blue|8592;Lurline Blue|8591;Sea Mist Jade Metallic|8692;Landale Gold Metallic|8754;Oasis Green Metallic|8695;Regal Maroon Metallic|8954;Pyrenees Blue Metallic|8696;Sandown Fawn|8703;Satin Silver Metallic|3675;Sultan Red|8569;Seaton Green|6847;Pemberton Grey|8568;Tarana Turquoise|8698;Warrigal Black|6459;Welland Red|9856;Woodsman Green|9857"
for item in _H67_L.split(";"):
    nom, code = item.split("|")
    COULEURS.append(Couleur("Holden", code, nom, _hol_t(nom), "metallisee" if "Metallic" in nom else "unie", [Cible("Torana", "HB")], _H67,
                            annees=(1967, 1968), remarques="Nuancier Holden 1967 (code d'identification véhicule) ; affectation à la Torana HB par millésime.",
                            a_verifier=[_VERIF]))

# --- Holden HG (1970-71) : codes Monaro / Monaro GTS (fiche technique HG, uniquecarsandparts) ---
_HG = "https://uniquecarsandparts.com.au/holden_HG_technical_specifications"
_HG_L = "1195-12200|Aegean Aqua;1196-12201|Caribe Aqua;1197-12202|Cascade Green;1198-12203|Cinnamon Brown;1192-12401|Kashmir White;1802-12207|Marina Blue;1800-12205|Rally Red;1801-12206|Sudan Beige;1803-12185|Burnished Bronze Metallic;1804-12186|Cameo Gold Metallic;1809-12191|Electra Blue Metallic;1805-12187|Florentine Gold Metallic;1199-12204|Indy Orange;1806-12188|Lakeside Green Metallic;1807-12189|Mediterranean Blue Metallic;1808-12190|Silver Mist Metallic;1813-13131|Brooklands Blue;1836-13140|Dark Olive;1813-12571|Lima Mint;1837-13141|Verdoro Green Metallic;599-06459|Warrigal Black;1814-12572|Yellow Dolly"
_HOL_T.update({"Olive": "vert_olive", "Mint": "vert_clair", "Orange": "orange", "Yellow": "jaune", "Dolly": "jaune", "Papaya": "orange",
               "Plum": "violet", "Tan": "marron", "Antelope": "marron", "Charmois": "beige", "Absinth": "jaune", "Jasmine": "jaune", "Aquarius": "turquoise"})
for item in _HG_L.split(";"):
    code, nom = item.split("|")
    COULEURS.append(Couleur("Holden", code, nom, _hol_t(nom), "metallisee" if "Metallic" in nom else "unie",
                            [Cible("Monaro", "HG"), Cible("Kingswood", "HG")], _HG, annees=(1970, 1971),
                            remarques="Code GMH-Dulon des Monaro / Monaro GTS HG 1970-71 ; étendu aux Kingswood HG (même gamme de base, à vérifier).",
                            a_verifier=[_VERIF]))

# --- Holden Torana LX / HX (1976-78) : codes GMH / Dulon / Berger (fiche technique Torana LX) ---
_LX = "https://uniquecarsandparts.com.au/holden_torana_LX_technical_specifications"
_LX_L = "Absinth Yellow|1886|15949|S;Aquarius|1914|17778|S;Charmois|1887|15950|S;Cotillion White||15951|S;Durham Beige||15952|S;Flamenco Red|1926|30517|S;Jasmine Yellow|1927|30518|S;Madeira Red|1928|30519|S;Mandarin Red|1890|15953|S;Mint Julep|1915|17779|S;Opaline Blue|1929|30520|S;Palais White|1930|30521|S;Panama Green|1931|30522|S;Papaya|1916|17777|S;Tuxedo Black|2214|15991|S;Ultra Blue|1932|30523|S;Valencia Orange|1933|30524|S;Antelope|1894|15940|M;Atlantis Blue|1934|30525|M;Bordeaux||17773|M;Caribbean Turquoise|1935|30526|M;Contessa Gold|1896||M;Deauville Blue||15944|M;Dynasty Gold|1936|30527|M;Jade Green||15945|M;Persian Sand|1925||M;Royal Plum||17774|M;Saddle Tan||30528|M;Sierra Tan||17776|M;Super Mint|1938|30529|M;Windsor Blue|1939|30530|M"
for item in _LX_L.split(";"):
    nom, gmh, dulon, typ = item.split("|")
    COULEURS.append(Couleur("Holden", gmh or f"Dulon {dulon}", nom, "rouge_fonce" if nom == "Bordeaux" else _hol_t(nom), "metallisee" if typ == "M" else "unie",
                            [Cible("Torana", "LX"), Cible("Kingswood", "HX"), Cible("Statesman", "HX / HZ")], _LX, annees=(1976, 1978),
                            remarques=f"Teinte Torana LX (code GMH ; Dulon {dulon or '—'}) ; nuanciers A626-A628 communs aux LX et HX d'après les passionnés.",
                            a_verifier=[_VERIF]))

# --- Holden Torana LC (fin 1972) : nuancier Holden 1972 (noms seuls, uniquecarsandparts) ---
_H72 = "https://www.uniquecarsandparts.com.au/colour_swatch_holden_1972"
for nom in ["Phantom Grey", "Estoril Bronze", "Sparticus Blue", "Saroda Silver", "Duchess Gold", "Etruscan Gold", "Amethyst", "Blackwatch Green",
            "Glacier White", "Covert Beige", "Brooklands Blue", "Olive Green", "Cinnamon Brown", "Salamanca Red", "San Remo Gold", "Lima Mint",
            "The Lone O'Ranger"]:
    t = {"Amethyst": "violet", "The Lone O'Ranger": "orange", "Saroda Silver": "argent", "Olive Green": "vert_olive"}.get(nom, _hol_t(nom))
    COULEURS.append(Couleur("Holden", "", nom, t, "non_precisee", [Cible("Torana", "LC")], _H72, annees=(1972, 1972),
                            remarques="Teinte Holden 1972 proposée sur les Torana (GTR, SL, S, 1200 selon la teinte) ; code non donné par la source.",
                            a_verifier=[_VERIF, "code"]))

# --- BMC 1966-1969 (Austin, Riley, Wolseley, Vanden Plas) : nuancier commun uniquecarsandparts ---
_BMC69 = "https://www.uniquecarsandparts.com.au/colour_swatch_BMC_1969"
_BMC69_L = "BG-4|Whitehall Beige|68;BG-19|Golden Beige Metallic|68;BG-20|Albatross Beige|68;BG-21|Armadillo Beige|68;BU-11|Basilica Blue|68;BU-17|Horizon Blue|68;BU-18|Ice Blue Metallic|68;BU-38|Royale Blue|68;BU-41|Chalk Blue|68;BU-48|Danube Blue|68;BU-49|Cosmo Blue|68;BU-50|Dominican Blue|68;GN-24|Sherwood Green|68;GN-25|British Racing Green|68;GN-29|British Racing Green Dark|68;GN-35|Cumberland Green|68;GN-41|Deep Green|68;GN-42|Everglade Green|68;GR-3|Birch Grey|68;GR-7|Yukon Grey|68;GR-17|Steel Grey|68;GR-18|Carlton Grey|68;GR-30|Peat|68;GR-35|Saxon Grey|68;RD-23|Maroon B|68;RD-25|Fuscous Brown|68;RD-26|Faun Brown|68;RD-27|Paladin Red|68;RD-29|Damask Red|68;RD-30|Sable|68;WT-2|Police White|68;WT-3|Old English White|66;WT-3|Maltese White|68;YL-1|Pale Ivory|68;YL-2|Chartreuse Yellow|68;BG-14|Stone|66;BG-15|Sandy Beige|66;BU-2|Healey Blue|66;BU-8|Island Blue|66;BU-9|Mineral Blue|66;BU-12|Iris Blue|66;BU-15|Smoke Grey|66;BU-35|Surf Blue|66;BU-44|Riviera Blue|66;BU-45|Midnight Blue|66;GN-1|Florida Green|66;GN-18|Connaught Green|66;GN-37|Almond Green|66;GR-4|Tweed Grey|66;GR-15|Chelsea Grey|66;GR-26|Dove Grey|66;GR-27|Rose Taupe|66;RD-2|Colorado Red|66;RD-9|Tartan Red|66;WT-4|Snowberry White|66;YL-11|Fiesta Yellow|66"
_BMC69_T = {"Peat": "marron", "Fuscous Brown": "marron", "Faun Brown": "marron", "Sable": "marron", "Rose Taupe": "beige", "Paladin Red": "rouge_fonce",
            "Maroon B": "rouge_fonce", "Damask Red": "rouge_fonce", "Pale Ivory": "creme", "Chartreuse Yellow": "jaune", "Stone": "beige"}
_BMC69_C = [Cible("1800 / 2200", "ADO17"), Cible("Westminster", "A99 / A110"), Cible("4/68 / 4/72", "Farina"), Cible("Elf", "ADO15"),
            Cible("Kestrel", "ADO16"), Cible("1100 / 1300", "ADO16"), Cible("15/60 / 16/60", "Farina"), Cible("18/85 / Six", "ADO17"),
            Cible("6/99 / 6/110", "Farina"), Cible("Hornet", "ADO15"), Cible("Princess 1100", "ADO16"), Cible("Princess 4 Litre R", "Princess 4 Litre R")]
_MARQ = {"1800 / 2200": "Austin", "Westminster": "Austin", "4/68 / 4/72": "Riley", "Elf": "Riley", "Kestrel": "Riley", "1100 / 1300": "Wolseley",
         "15/60 / 16/60": "Wolseley", "18/85 / Six": "Wolseley", "6/99 / 6/110": "Wolseley", "Hornet": "Wolseley", "Princess 1100": "Vanden Plas",
         "Princess 4 Litre R": "Vanden Plas"}
for item in _BMC69_L.split(";"):
    code, nom, an = item.split("|")
    t = _BMC69_T.get(nom) or _BMC_T.get(nom.lower()) or _hol_t(nom)
    for marque in sorted(set(_MARQ.values())):
        cib = [c for c in _BMC69_C if _MARQ[c.modele] == marque]
        COULEURS.append(Couleur(marque, code, nom, t, "metallisee" if "Metallic" in nom else "unie", cib, _BMC69, annees=(1900 + int(an), 1969),
                                remarques="Nuancier commun BMC (Austin, Austin-Healey, MG, Morris, Riley, Wolseley) ; pas d'affectation par modèle "
                                          "dans la source.", a_verifier=[_VERIF]))

# --- British Leyland 1973-1976 : nuanciers uniquecarsandparts (BMC_1975 / BMC_1976) ---
_BL75 = "https://www.uniquecarsandparts.com.au/colour_swatch_BMC_1975"
_BL76 = "https://uniquecarsandparts.com.au/colour_swatch_BMC_1976"
_BL7x = [("BLVC 11", "Mirage", "beige", "unie", 1973, 1976), ("BLVC 29", "Rhine Gold Metallic", "or", "metallisee", 1973, 1975),
         ("BLVC 42", "Lagoon Metallic", "turquoise", "metallisee", 1973, 1975), ("BLVC 65", "Tahiti Blue", "bleu", "unie", 1973, 1976),
         ("BLVC 73", "Citron", "jaune", "unie", 1973, 1976), ("BLVC 93", "Bracken", "marron", "unie", 1973, 1976),
         ("BLVC 94", "Tundra", "vert_olive", "unie", 1973, 1976), ("BLVC 95", "Aconite", "violet", "unie", 1973, 1976),
         ("BLVC 99", "Damask Red", "rouge_fonce", "unie", 1973, 1976), ("BLVC 109", "Brazil Metallic", "marron", "metallisee", 1973, 1976),
         ("BLVC 111", "Cosmic Blue Metallic", "bleu", "metallisee", 1973, 1975), ("BLVC 133", "Flamenco Red", "rouge", "unie", 1973, 1976),
         ("BLVC 59", "Glacier White", "blanc", "unie", 1976, 1976), ("BLVC 53", "Sand Glow", "beige", "unie", 1976, 1976),
         ("BLVC 112", "Reynard Metallic", "orange", "metallisee", 1976, 1976), ("BLVC 138", "Antique Gold", "or", "unie", 1976, 1976),
         ("BLVC 140", "Astral Blue Metallic", "bleu", "metallisee", 1976, 1976), ("BLVC 144", "Jade Green Metallic", "vert", "metallisee", 1976, 1976),
         ("BLVC 167", "Chartreuse Green", "vert_clair", "unie", 1976, 1976), ("BLVC 169", "Brooklands Green", "vert_bouteille", "unie", 1976, 1976)]
for code, nom, t, f, a, b in _BL7x:
    for marque, cib in [("Austin", Cible("Princess", "ADO71")), ("Vanden Plas", Cible("1500", "Allegro"))]:
        COULEURS.append(Couleur(marque, code, nom, t, f, [cib], _BL76 if a == 1976 else _BL75, annees=(a, b),
                                remarques="Nuancier British Leyland (Austin-Morris) ; pas d'affectation par modèle dans la source.", a_verifier=[_VERIF]))
