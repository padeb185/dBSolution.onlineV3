# -*- coding: utf-8 -*-
"""
Porsche — documents officiels Porsche Classic « Overview of paint colours » (Porsche AG, « Lackfarben bei
Porsche-Fahrzeugen », 2002), téléchargés depuis files.porsche.com (pages « Classic › Models »).
Sections reprises : 911 (964) Carrera, 911 (993) Carrera, 911 (996) Carrera et Turbo, Boxster 986, 968.
Pour chaque code : désignation allemande officielle (« -met. » → « -Metallic », « -perlcolor » → « -Perlcolor »,
première lettre en capitale), système de laque et millésimes cochés (première et dernière année).
Système de laque : U = uni, M = métallisé, P = Perlcolor (nacré) ; W = laque hydrodiluable (Wasserbasislack) ;
1 / 2 = procédé une couche / deux couches. Une même teinte a souvent deux codes (hydrodiluable / conventionnelle) ;
à partir du millésime 2002, le même code sert aux deux. Coquille du document corrigée : « inidischrot » (993).
Teinte : classement CarsCosts d'après la désignation. Les tableaux 911 G, 924, 928, 944 (mise en page à plusieurs
tableaux par page) ne sont pas repris dans ce lot.
"""
from . import Cible, Couleur

URL = "https://files.porsche.com/f/332100/"
SOURCES = {
    "964": URL + "ff16936995/964-overview-paint-colours.pdf",
    "993": URL + "47a6c9fe39/993-overview-paint-colours.pdf",
    "996": URL + "bc758edc62/996-overview-paint-colours.pdf",
    "996t": URL + "bc758edc62/996-overview-paint-colours.pdf",
    "986": URL + "f10f7c40d6/986-overview-paint-colours.pdf",
    "968": URL + "9cbef2dcf5/968-overview-paint-colours.pdf",
}
CIBLES = {
    "964": [Cible("911", "964")],
    "993": [Cible("911", "993")],
    "996": [Cible("911", "996", exclure=r"Turbo|GT2")],
    "996t": [Cible("911", "996", variantes=r"Turbo|GT2")],
    "986": [Cible("Boxster", "986")],
    "968": [Cible("968", "968")],
}
SECTIONS = {
    "964": "911 (964) Carrera (ab 1989)", "993": "911 (993) Carrera (ab 1993)", "996": "911 (996) Carrera (ab 1998)",
    "996t": "911 (996) Turbo", "986": "986 Boxster (ab 1997)", "968": "968 (ab 1991)",
}

# code|désignation|système|millésimes (tels que publiés)
TABLEAUX = {
"964": """
700|schwarz|U1|1988-1992
908|grandprixweiß|U1|1988-1994
347|dunkelblau|U1|1988-1990
80F|cherryrot|U1|1988
10W|limonengelb|U1|1988
499|keramikbeige|U1|1988
21M|türkis|U1|1988
80K|indischrot|U1|1988-1994
980|silber-met.|M2|1988-1990
35Y|lagunengrün-met.|M2|1988
699|felsengrün-met.|M2|1988
40B|nougatbraun-met.|M2|1988
697|diamantblau-met.|M2|1988-1990
40D|espressobraun-met.|M2|1988
35V|marineblau-met.|M2|1988-1990
36P|veneziablau-met.|M2|1988
80D|cassisrot-met.|M2|1988
60M|leinen|U1|1989-1990
548|apricotbeige|U1|1989-1990
22C|muranogrün|U1|1989-1990
37B|taubenblau-met.|M2|1989-1990
693|steingrau-met.|M2|1989-1990
22D|schiefer-met.|M2|1989-1994
23F|schiefer-met.|WM2|1991-1994
81L|samtrot-met.|M2|1989-1990
550|leinen-met.|M2|1989-1990
22E|tannengrün-met.|M2|1989-1990
40L|cognacbraun-met.|M2|1989-1990
81K|lachssilber-met.|M2|1989
38B|maritimblau|U1|1991-1993
22S|signalgrün|U1|1991-1993
22R|mintgrün|U1|1991-1993
82N|sternrubin|U1|1991-1992
22L|oakgrün-met.|M2|1991-1993
37X|horizontblau-met.|M2|1991-1993
37U|cobaltblau-met.|M2|1991-1993
82H|korallenrot-met.|M2|1991-1992
92E|polarsilber-met.|M2|1991-1994
92M|polarsilber-met.|WM2|1991-1994
738|schwarz-perlcolor|P2|1991-1992
37W|nachtblau-perlcolor|P2|1991-1994
39C|nachtblau-perlcolor|WP2|1991-1994
38A|amethyst-perlcolor|P2|1991-1993
83K|amethyst-perlcolor|WP2|1991-1993
37Z|amazonasgrün-perlcolor|P2|1991
39A|amazonasgrün-perlcolor|P2|1991-1993
83E|himbeerrot-met.|M2|1992-1993
23I|wimbledongrün-met.|M2|1992-1993
38W|lavendelblau-met.|M2|1992-1993
11V|cadmiumgelb|U1|1991-1992
92R|grandprixweiß|WU2|1994
741|schwarz|WU2|1993-1994
719|schwarz|U2|1993
747|schwarz|U2|1994
84A|indischrot|WU2|1994
12H|speedgelb|WU2|1994
12G|speedgelb|U1|1993-1994
3AG|rivierablau|WU2|1994
39E|rivierablau|U1|1994
3AH|amarantviolett|WU2|1994
39D|amarantviolett|U1|1994
3AE|viola-perlcolor|WP2|1993
39G|viola-perlcolor|P1|1993
744|schwarz-perlcolor|WP2|1993-1994
746|schwarz-perlcolor|P2|1993-1994
38U|cobaltblau-met.|WM2|1993
38T|horizontblau-met.|WM2|1993
23G|oakgrün-met.|WM2|1993
3AF|veilchenblau-met.|WM2|1993
37E|veilchenblau-met.|M2|1993
24M|wimbledongrün-met.|WM2|1993
83Y|himbeerrot-met.|WM2|1993
39V|irisblau-perlcolor|WP2|1994
39N|irisblau-perlcolor|P2|1994
39S|aventuragrün-perlcolor|WP2|1994
39R|aventuragrün-perlcolor|P2|1994
""",
"993": """
92R|grandprixweiß|WU2|1994-1996
908|grandprixweiß|U1|1994-1996
741|schwarz|WU2|1994-1997
747|schwarz|U2|1994-1997
84A|indischrot|WU2|1994-1997
80K|indischrot|U1|1994-1997
12H|speedgelb|WU2|1994-1996
12G|speedgelb|U1|1994-1996
3AG|rivierablau|WU2|1994-1995
39E|rivierablau|U1|1994-1995
3AH|amarantviolett|WU2|1994-1995
39D|amarantviolett|U1|1994-1995
744|schwarz-perlcolor|WP2|1994-1997
746|schwarz-perlcolor|P2|1994-1997
39C|nachtblau-perlcolor|WP2|1994-1996
37W|nachtblau-perlcolor|P2|1994-1996
92M|polarsilber-met.|WM2|1994-1996
92E|polarsilber-met.|M2|1994-1996
23F|schiefer-met.|WM2|1994-1995
22D|schiefer-met.|M2|1994-1995
39V|irisblau-perlcolor|WP2|1994-1996
39N|irisblau-perlcolor|P2|1994-1996
39S|aventuragrün-perlcolor|WP2|1994-1996
39R|aventuragrün-perlcolor|P2|1994-1996
84S|arenarot-perlcolor|WP2|1995-1997
84R|arenarot-perlcolor|P2|1995-1997
25D|türkis-perlcolor|WP2|1996
25C|türkis-perlcolor|P2|1996
3AS|blautürkis|WU2|1996-1997
3AR|blautürkis|U2|1996-1997
3AU|firnweiß|WU2|1997
3AT|firnweiß|U2|1997
12M|pastellgelb|WU2|1997
12L|pastellgelb|U2|1997
3AZ|oceanblau-met.|WM2|1997
3AY|oceanblau-met.|M2|1997
92U|arktissilber-met.|WM2|1997
92T|arktissilber-met.|M2|1997
3AX|zenitblau-met.|WM2|1997
3AW|zenitblau-met.|M2|1997
25K|libelltürkis-met.|WM2|1997
25H|libelltürkis-met.|M2|1997
40X|vesuvio-perlcolor|WP2|1997
40W|vesuvio-perlcolor|P2|1997
555|paladio-perlcolor|WP2|1997
554|paladio-perlcolor|P2|1997
""",
"996": """
741|schwarz|WU2|1998-2001
747|schwarz|U2|1998-2001
041|schwarz|U2/WU2|2002-2004
84A|indischrot|WU2|1998-2004
80K|indischrot|U1|1998-2004
9A2|biarritzweiß|WU2|2000-2001
9A3|biarritzweiß|U2|2000-2001
B9A|carraraweiß|U2/WU2|2002-2004
3AU|firnweiß|WU2|1998-1999
3AT|firnweiß|U2|1998-1999
3C7|dunkelblau|WU2|1999-2001
347|dunkelblau|U2|1999-2001
12M|pastellgelb|WU2|1998-1999
12L|pastellgelb|U2|1998-1999
12H|speedgelb|WU2|1999-2004
12G|speedgelb|U2|1999-2004
1C1|fayencegelb|U2/WU2|2004
744|schwarz-met.|WM2|1998-2001
746|schwarz-met.|M2|1998-2001
C9Z|basaltschwarz met.|M2/WM2|2002-2004
84S|arenarot-met.|WP2|1998-2000
84R|arenarot-met.|P2|1998-2000
3AZ|oceanblau-met.|WM2|1998-2000
3AY|oceanblau-met.|M2|1998-2000
92U|arktissilber-met.|WM2|1998-2004
92T|arktissilber-met.|M2|1998-2004
3AX|zenitblau-met.|WM2|1998-2000
3AW|zenitblau-met.|M2|1998-2000
25K|libelltürkis-met.|WM2|1998-1999
25H|libelltürkis-met.|M2|1998-1999
2B6|wimbledongrün-met.|WM2|1999-2001
23I|wimbledongrün-met.|M2|1999-2001
2B4|tannengrün-met.|WM2|1999-2004
22E|tannengrün-met.|M2|1999-2004
2A1|dschungelgrün-met.|WM2|2000-2002
2A2|dschungelgrün-met.|M2|2000-2002
M6W|lagogrün metallic|M2/WM2|2003-2004
3AE|viola-met.|WP2|1999-2001
39G|viola-met.|P2|1999-2001
3C8|cobaltblau-met.|WM2|1999-2004
37U|cobaltblau-met.|M2|1999-2004
39V|irisblau-met.|WP2|1999-2000
39N|irisblau-met.|P2|1999-2000
92M|polarsilber-met.|WM2|1999-2004
92E|polarsilber-met.|M2|1999-2004
M7Z|GT-silber met.|M2/WM2|2004
23F|schiefer-met.|WM2|1999-2004
22D|schiefer-met.|M2|1999-2004
39C|nachtblau-met.|WP2|1999-2004
37W|nachtblau-met.|P2|1999-2004
40X|vesuvio-met.|WP2|1998-2000
40W|vesuvio-met.|P2|1998-2000
555|paladio-met.|WP2|1998-2000
554|paladio-met.|P2|1998-2000
1A8|orangerot-perlcolor|WP2|1999-2003
1A9|orangerot-perlcolor|P2|1999-2003
3C5|violettchromaflair|WP2|2000
3C4|violettchromaflair|P2|2000
3A8|lapisblau-met.|WP2|2001-2004
3A9|lapisblau-met.|M2|2001-2004
8A3|orientrot-met.|WM2|2001-2003
8A4|orientrot-met.|M2|2001-2003
M3W|carmonarot met.|M2/WM2|2004
6A6|meridian-met.|WM2|2001-2004
6A7|meridian-met.|M2|2001-2004
6B4|sealgrau-met.|WM2|2001-2004
6B5|sealgrau-met.|M2|2001-2004
M7X|atlasgrau met.|M2/WM2|2004
""",
"996t": """
741|schwarz|WU2|2001
747|schwarz|U2|2001
041|schwarz|U2/WU2|2002-2004
84A|indischrot|WU2|2001-2004
80K|indischrot|U1|2001-2004
9A2|biarritzweiß|WU2|2001
9A3|biarritzweiß|U2|2001
B9A|carraraweiß|U2/WU2|2002-2004
3C7|dunkelblau|WU2|2001
347|dunkelblau|U2|2001
12H|speedgelb|WU2|2001-2004
12G|speedgelb|U2|2001-2004
1C1|fayencegelb|U2/WU2|2004
744|schwarz-met.|WM2|2001
746|schwarz-met.|M2|2001
C9Z|basaltschwarz met.|M2/WM2|2002-2004
92U|arktissilber-met.|WM2|2001-2004
92T|arktissilber-met.|M2|2001-2004
2B6|wimbledongrün-met.|WM2|2001
23I|wimbledongrün-met.|M2|2001
2B4|tannengrün-met.|WM2|2001-2004
22E|tannengrün-met.|M2|2001-2004
2A1|dschungelgrün-met.|WM2|2001-2002
2A2|dschungelgrün-met.|M2|2001-2002
M6W|lagogrün metallic|M2/WM2|2003-2004
3AE|viola-met.|WP2|2001
39G|viola-met.|P2|2001
3C8|cobaltblau-met.|WM2|2001-2004
37U|cobaltblau-met.|M2|2001-2004
92M|polarsilber-met.|WM2|2001-2004
92E|polarsilber-met.|M2|2001-2004
M7Z|GT-silber met.|M2/WM2|2004
23F|schiefer-met.|WM2|2001-2004
22D|schiefer-met.|M2|2001-2004
39C|nachtblau-met.|WP2|2001-2004
37W|nachtblau-met.|P2|2001-2004
1A8|orangerot-perlcolor|WP2|2001-2003
1A9|orangerot-perlcolor|P2|2001-2003
M3W|carmonarot met.|M2/WM2|2004
3A8|lapisblau-met.|WM2|2001-2004
3A9|lapisblau-met.|M2|2001-2004
8A3|orientrot-met.|WM2|2001-2003
8A4|orientrot-met.|M2|2001-2003
6A6|meridian-met.|WM2|2001-2004
6A7|meridian-met.|M2|2001-2004
6B4|sealgrau-met.|WM2|2001-2004
6B5|sealgrau-met.|M2|2001-2004
M7X|atlasgrau met.|M2/WM2|2004
""",
"986": """
741|schwarz|WU2|1997-2001
747|schwarz|U2|1997-2001
041|schwarz|U2/WU2|2002-2004
84A|indischrot|WU2|1997-2004
80K|indischrot|U2|1997-2004
9A2|biarritzweiß|WU2|2000-2001
9A3|biarritzweiß|U2|2000-2001
B9A|carraraweiß|U2/WU2|2002-2004
3AU|firnweiß|WU2|1997-1999
3AT|firnweiß|U2|1997-1999
3AS|blautürkis|WU2|1997-1998
3AR|blautürkis|U2|1997-1998
3C7|dunkelblau|WU2|1999-2001
347|dunkelblau|U2|1999-2001
12H|speedgelb|WU2|1999-2004
12G|speedgelb|U2|1999-2004
1C1|fayencegelb|U2/WU2|2004
12M|pastellgelb|WU2|1997-1999
12L|pastellgelb|U2|1997-1999
744|schwarz-met.|WM2|1997-2001
746|schwarz-met.|M2|1997-2001
C9Z|basaltschwarz met.|M2/WM2|2002-2004
84S|arenarot-met.|WP2|1997-2000
84R|arenarot-met.|P2|1997-2000
3AZ|oceanblau-met.|WM2|1997-2000
3AY|oceanblau-met.|M2|1997-2000
92U|arktissilber-met.|WM2|1997-2004
92T|arktissilber-met.|M2|1997-2004
3AX|zenitblau-met.|WM2|1997-2000
3AW|zenitblau-met.|M2|1997-2000
25K|libelltürkis-met.|WM2|1997-1999
25H|libelltürkis-met.|M2|1997-1999
2B6|wimbledongrün-met.|WM2|1999-2001
23I|wimbledongrün-met.|M2|1999-2001
2B4|tannengrün-met.|WM2|1999-2004
22E|tannengrün-met.|M2|1999-2004
2A1|dschungelgrün-met.|WM2|2000-2002
2A2|dschungelgrün-met.|M2|2000-2002
M6W|lagogrün metallic|M2/WM2|2003-2004
3AE|viola-met.|WM2|1999-2001
39G|viola-met.|M2|1999-2001
3C8|cobaltblau-met.|WM2|1999-2004
37U|cobaltblau-met.|M2|1999-2004
39V|irisblau-met.|WP2|1999-2000
39N|irisblau-met.|P2|1999-2000
92M|polarsilber-met.|WM2|1999-2004
92E|polarsilber-met.|M2|1999-2004
M7Z|GT-silber met.|M2/WM2|2004
23F|schiefer-met.|WM2|1999-2004
22D|schiefer-met.|M2|1999-2004
39C|nachtblau-met.|WP2|1999-2004
37W|nachtblau-met.|P2|1999-2004
40X|vesuvio-met.|WP2|1998-2000
40W|vesuvio-met.|P2|1998-2000
555|paladio-met.|WP2|1998-2000
554|paladio-met.|P2|1998-2000
3A8|lapisblau-met.|WP2|2001-2004
3A9|lapisblau-met.|M2|2001-2004
8A3|orientrot-met.|WM2|2001-2003
8A4|orientrot-met.|M2|2001-2003
1A8|orangerot-perlcolor|WM2|2000-2003
1A9|orangerot-perlcolor|M2|2000-2003
M3W|carmonarot met.|M2/WM2|2004
6A6|meridian-met.|WM2|2001-2004
6A7|meridian-met.|M2|2001-2004
6B4|sealgrau-met.|WM2|2001-2004
6B5|sealgrau-met.|M2|2001-2004
M7X|atlasgrau met.|M2/WM2|2004
""",
"968": """
700|schwarz|U1|1992
908|grandprixweiß|U1|1992-1995
80K|indischrot|U1|1992-1995
38B|maritimblau|U1|1992-1993
22S|signalgrün|U1|1992-1993
22R|mintgrün|U1|1992-1993
82N|sternrubin|U1|1992
22L|oakgrün-met.|M2|1992-1993
37X|horizontblau-met.|M2|1992-1993
37U|cobaltblau-met.|M2|1992-1993
82H|korallenrot-met.|M2|1992
92E|polarsilber-met.|M2|1992-1995
92M|polarsilber-met.|WM2|1992-1995
23F|schiefer-met.|WM2|1992-1995
738|schwarz-perlcolor|P2|1992
39A|amazonasgrün-perlcolor|P2|1992-1993
37W|nachtblau-perlcolor|P2|1992-1995
39C|nachtblau-perlcolor|WP2|1992-1995
38A|amethyst-perlcolor|P2|1992-1993
83K|amethyst-perlcolor|WP2|1992-1993
23I|wimbledongrün-met.|M2|1992-1993
38W|lavendelblau-met.|M2|1992-1993
83E|himbeerrot-met.|M2|1992-1993
92R|grandprixweiß|WU2|1994-1995
741|schwarz|WU2|1993-1995
719|schwarz|U2|1993
747|schwarz|U2|1994-1995
84K|indischrot|WU2|1994-1995
12H|speedgelb|WU2|1994-1995
12G|speedgelb|U1|1993-1995
3AG|rivierablau|WU2|1994-1995
39E|rivierablau|U1|1994-1995
3AH|amarantviolett|WU2|1994-1995
39D|amarantviolett|U1|1994-1995
744|schwarz-perlcolor|WP2|1993-1995
746|schwarz-perlcolor|P2|1993-1995
38U|cobaltblau-met.|WM2|1993
38T|horizontblau-met.|WM2|1993
23G|oakgrün-met.|WM2|1993
3AF|veilchenblau-met.|WM2|1993
37E|veilchenblau-met.|M2|1993
22D|schiefer-met.|M2|1993-1995
24M|wimbledongrün-met.|WM2|1993
83Y|himbeerrot-met.|WM2|1993
39V|irisblau-perlcolor|WP2|1994-1995
39N|irisblau-perlcolor|P2|1994-1995
39S|aventuragrün-perlcolor|WP2|1994-1995
39R|aventuragrün-perlcolor|P2|1994-1995
""",
}

# Teinte CarsCosts d'après la désignation (premier motif trouvé)
TEINTES_MOTS = [
    ("chromaflair", "violet"), ("orangerot", "orange"), ("lachssilber", "argent"), ("blautürkis", "turquoise"),
    ("türkis", "turquoise"), ("schwarz", "noir"), ("weiß", "blanc"),
    ("gelb", "jaune"), ("sternrubin", "rouge_fonce"), ("samtrot", "rouge_fonce"), ("cassisrot", "rouge_fonce"),
    ("carmonarot", "rouge_fonce"), ("arenarot", "rouge_fonce"), ("himbeerrot", "rouge_fonce"), ("rot", "rouge"),
    ("amarantviolett", "violet"), ("viola", "violet"), ("amethyst", "violet"),
    ("silber", "argent"), ("meridian", "argent"), ("sealgrau", "gris_anthracite"), ("vesuvio", "gris_anthracite"),
    ("paladio", "gris"), ("schiefer", "gris"), ("grau", "gris"),
    ("dunkelblau", "bleu_fonce"), ("nachtblau", "bleu_fonce"), ("marineblau", "bleu_fonce"), ("lapisblau", "bleu_fonce"),
    ("oceanblau", "bleu_clair"), ("lavendelblau", "bleu_clair"), ("taubenblau", "bleu_clair"), ("diamantblau", "bleu_clair"),
    ("blau", "bleu"),
    ("mintgrün", "vert_clair"), ("wimbledongrün", "vert_bouteille"), ("tannengrün", "vert_bouteille"),
    ("oakgrün", "vert_bouteille"), ("dschungelgrün", "vert_bouteille"), ("felsengrün", "vert_olive"), ("grün", "vert"),
    ("leinen", "beige"), ("beige", "beige"), ("braun", "marron"),
]


def nom_officiel(brut):
    nom = brut.replace("inidischrot", "indischrot")
    nom = nom.replace("-met.", "-Metallic").replace(" met.", "-Metallic").replace(" metallic", "-Metallic")
    nom = nom.replace("-perlcolor", "-Perlcolor").replace("chromaflair", " Chromaflair")
    return nom[:1].upper() + nom[1:]


def teinte(brut):
    b = brut.lower()
    return next((t for mot, t in TEINTES_MOTS if mot in b), "autre")


def finition(brut, systeme):
    b = brut.lower()
    if "chromaflair" in b:
        return "speciale"
    if "perlcolor" in b or "P" in systeme:
        return "nacree"
    if "met" in b or "M" in systeme:
        return "metallisee"
    return "unie"


def systeme_texte(systeme):
    parts = []
    for s in systeme.split("/"):
        eau = s.startswith("W")
        base = s.lstrip("W")
        nature = {"U": "uni", "M": "métallisé", "P": "Perlcolor"}.get(base[:1], base[:1])
        couches = {"1": "une couche", "2": "deux couches"}.get(base[1:], base[1:])
        parts.append(f"{s} ({nature}, {couches}{', laque hydrodiluable' if eau else ''})")
    return " / ".join(parts)


def _construire():
    res = []
    for cle, bloc in TABLEAUX.items():
        par_code = {}
        for ligne in bloc.strip().splitlines():
            code, brut, systeme, annees = ligne.split("|")
            a = [int(x) for x in annees.split("-")]
            d = par_code.setdefault(code, {"brut": brut, "systeme": systeme, "annees": []})
            d["annees"] += a
        for code, d in par_code.items():
            res.append(Couleur(
                marque="Porsche", code=code, nom=nom_officiel(d["brut"]), teinte=teinte(d["brut"]),
                finition=finition(d["brut"], d["systeme"]), cibles=CIBLES[cle], source=SOURCES[cle],
                annees=(min(d["annees"]), max(d["annees"])),
                remarques=f"Porsche Classic, {SECTIONS[cle]} ; système de laque {systeme_texte(d['systeme'])}."))
    return res


COULEURS = _construire()
