# -*- coding: utf-8 -*-
"""
Porsche — documents officiels Porsche Classic « Overview of paint colours » (Porsche AG, « Lackfarben bei
Porsche-Fahrzeugen », 2002), téléchargés depuis files.porsche.com (pages « Classic › Models »).
Sections reprises : 911 (ab 1972) réparti en 911 F (millésimes 1972-1973) et 911 G (1974-1989), 911 (964) Carrera,
911 (993) Carrera, 911 (996) Carrera et Turbo, Boxster 986, 924, 928, 944, 968.
Pour chaque code : désignation allemande officielle (« -met. » → « -Metallic », « -perlcolor » → « -Perlcolor »,
première lettre en capitale), système de laque et millésimes cochés (première et dernière année). Un même code
publié sous deux désignations (ex. 451 Moccabraun / Moccaschwarz) : la seconde figure dans « autres noms ».
Lignes non reprises : codes entre parenthèses, 099 « nach Muster » (peinture à la demande), lignes sans millésime
coché, et, pour le 944 MY 1991, les codes 92M / 83K dont les désignations semblent inversées dans le document.
Système de laque : U = uni, M = métallisé, P = Perlcolor (nacré) ; W = laque hydrodiluable (Wasserbasislack) ;
1 / 2 = procédé une couche / deux couches. Une même teinte a souvent deux codes (hydrodiluable / conventionnelle) ;
à partir du millésime 2002, le même code sert aux deux. Coquilles manifestes corrigées (CORRECTIONS) ; lectures
douteuses signalées « À vérifier » (DOUTES). Teinte : classement CarsCosts d'après la désignation (« autre » si la
désignation ne permet pas de classer). Les nuanciers 997, 987 et Cayenne (scans de brochure) ne publient pas les codes.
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
    "911": URL + "bfe709c226/911-g-overview-paint-colours.pdf",
    "924": URL + "c84e93c4b0/924-overview-paint-colours.pdf",
    "928": URL + "33fa378b40/928-overview-paint-colours.pdf",
    "944": URL + "91e22119aa/944-overview-paint-colours.pdf",
}
CIBLES = {
    "964": [Cible("911", "964")],
    "993": [Cible("911", "993")],
    "996": [Cible("911", "996", exclure=r"Turbo|GT2")],
    "996t": [Cible("911", "996", variantes=r"Turbo|GT2")],
    "986": [Cible("Boxster", "986")],
    "968": [Cible("968", "968")],
    "924": [Cible("924", "924")],
    "928": [Cible("928", "928")],
    "944": [Cible("944", "944")],
}
# Tableau « 911 (ab 1972) » (millésimes 1972 à 1995) : réparti par génération selon les millésimes ;
# 964 et 993 ont leurs propres sections (ci-dessus).
DECOUPE = {
    "911": [([Cible("911", "901")], 1972, 1973, "911 F (millésimes 1972-1973)"),
            ([Cible("911", "G")], 1974, 1989, "911 G")],
}
SECTIONS = {
    "964": "911 (964) Carrera (ab 1989)", "993": "911 (993) Carrera (ab 1993)", "996": "911 (996) Carrera (ab 1998)",
    "996t": "911 (996) Turbo", "986": "986 Boxster (ab 1997)", "968": "968 (ab 1991)",
    "911": "911 (ab 1972)", "924": "924 (ab 1976)", "928": "928 (ab 1978)", "944": "944 (ab 1982)",
}
# Coquilles manifestes des documents (désignation usuelle Porsche)
CORRECTIONS = {"inidischrot": "indischrot", "pasadengelb": "pasadenagelb", "saphier-met.": "saphir-met.",
               "maratimblau": "maritimblau", "zobei-met.": "zobel-met.", "horizontlau": "horizontblau",
               "pazificblau": "pazifikblau"}
# Lecture incertaine du document (lettre O ou chiffre 0, l ou i)
DOUTES = {"LO41": "Code imprimé « LO41 » (lettre O) ; le 924 utilise « L041 ».",
          "LOA9": "Code imprimé « LOA9 » : lettre O ou chiffre 0 à vérifier sur la plaque.",
          "LA6V": "Désignation imprimée « ihasa-met. » (probablement Lhasa)."}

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
"911": """
018|blutorange|U1|1972-1973
022|bahiarot|U1|1972-1973
025|aubergine|U1|1972-1975
114|signalgelb|U1|1972-1973
117|hellgelb|U1|1972-1977
131|hellelfenbein|U1|1972-1973
225|vipergrün|U1|1972-1973
325|albertblau|U1|1972-1973
415|sepiabraun|U1|1972-1973
019|gulforange|U1|1972-1973
024|fraise|U1|1972-1975
116|signalorange|U1|1972-1975
132|elfenbein|U1|1972-1973
213|irischgrün|U1|1972-1977
218|buschgrün|U1|1972-1973
226|lindgrün|U1|1972-1973
227|hellgrün|U1|1972-1975
326|glasurblau|U1|1972-1973
328|gulfblau|U1|1972-1975
329|seeblau|U1|1972-1973
341|flieder|U1|1972-1975
414|olive|U1|1972-1975
622|beigegrau|U1|1972-1973
700|schwarz|U1|1972-1989
133|gold-met.|M2|1972-1973
140|gold-met.|M2|1972-1973
224|grün-met.|M2|1972-1973
324|blau-met.|M2|1972-1973
330|gemini-met.|M2|1972-1973
925|silber-met.|M2|1972-1973
936|silber-met.|M2|1972-1980,1984-1986
027|indischrot|U1|1974-1986
042|perurot|U1|1974-1977
137|gelbgrün|U1|1974-1977
156|orange|U1|1974-1975
336|mexicoblau|U1|1974-1975
408|cockneybraun|U1|1974-1980
516|saharabeige|U1|1974-1977
908|grandprixweiß|U1|1974-1989
009|karminrot|U1|1974-1977
139|blütengelb|U1|1974-1975
253|lichtgrün|U1|1974-1975
351|dunkelblau|U1|1974-1975
354|acidblau|U1|1974-1975
036|lachsdiamant|M2|1974-1975
250|silbergründiamant|M2|1974-1975
335|gemini-met.|M2|1974-1975
406|cometdiamant|M2|1974-1975
432|braunkupferdiamant|M2|1974-1975
249|vipergründiamant|M2|1974-1975
334|blau-met.|M2|1974-1975
106|talbotgelb|U1|1976-1980
107|continentalorange|U1|1976-1978
258|speedwaygrün|U1|1976-1977
305|arrowblau|U1|1976-1982
260|daphnegrün|U1|1976-1977
360|cappaflorio|U1|1976-1977
264|vipergründiamant|M2|1976-1980
265|oakgrün|M2|1976-1980
266|silbergründiamant|M2|1976-1977
304|minervablau|M2|1976-1982
436|diamantsahara|M2|1976-1977
443|braunkupferdiamant|M2|1976-1980
944|platindiamant|M2|1976-1977
273|farngrün|U1|1978
274|olivgrün|U1|1978-1980
451|moccabraun|U1|1978-1980
502|kaschmirbeige|U1|1978-1980
275|lindgrün-met.|M2|1978-1980
376|petrolblau-met.|M2|1978-1980
601|flieder|U1|1979-1980
30T|hellblau-met.|M2|1979-1982
463|opal-met.|M2|1979-1980
464|tabak-met.|M2|1979-1980
708|schwarz-met.|M2|1979-1982
182|chiffonweiß|U1|1981-1984
20A|minzgrün|U1|1981-1982
451|moccaschwarz|U1|1981-1982
523|bambusbeige|U1|1981-1982
524|burnusbraun|U1|1981-1982
20C|moosgrün-met.|M2|1981-1986
31G|pazifikblau-met.|M2|1981-1982
474|palisander-met.|M2|1981-1982
655|platin-met.|M2|1981-1984
895|weinrot-met.|M2|1981-1982
956|zinn-met.|M2|1981-1984
32Z|gletscherblau|U1|1983-1984
661|schieferblau-met.|M2|1983-1984
662|rauchquarz-met.|M2|1983-1984
810|rubinrot-met.|M2|1983-1984
811|ziegelrot-met.|M2|1983-1984
966|hellbronze-met.|M2|1983-1984
347|dunkelblau|U1|1985-1989
536|pastellbeige|U1|1985-1986
673|marmorgrau|U1|1985-1986
492|muskatbraun-met.|M2|1985-1986
822|granatrot-met.|M2|1985-1986
33P|irisblau-met.|M2|1985-1986
33X|preußischblau-met.|M2|1985-1986
33N|kristallgrün-met.|M2|1985-1986
539|weißgold-met.|M2|1985-1986
961|meteor-met.|M2|1985-1986
80F|cherryrot|U1|1987-1988
10W|limonengelb|U1|1987-1988
499|keramikbeige|U1|1987-1988
21M|türkis|U1|1987-1988
80K|indischrot|U1|1987-1989
980|silber-met.|M2|1987-1989
35Y|lagunengrün-met.|M2|1987-1988
699|felsengrün-met.|M2|1987-1988
40B|nougatbraun-met.|M2|1987-1988
697|diamantblau-met.|M2|1987-1989
40D|espressobraun-met.|M2|1987-1988
35V|marineblau-met.|M2|1987-1988
36P|veneziablau-met.|M2|1987-1988
80D|cassisrot-met.|M2|1987-1988
60M|leinen|U1|1989
548|apricotbeige|U1|1989
22C|muranogrün|U1|1989
37B|taubenblau-met.|M2|1989
693|steingrau-met.|M2|1989
81L|samtrot-met.|M2|1989
550|leinen-met.|M2|1989
22E|tannengrün-met.|M2|1989
40L|cognacbraun-met.|M2|1989
81K|lachssilber-met.|M2|1989
""",
"924": """
L31B|marsrot|U1|1976-1978
L041|schwarz|U1|1976-1978,1983-1988
Z16A|rallyegelb|U1|1976-1978,1981
L91Z|atlasweiß|U1|1976
L62Y|signalgrün|U1|1976-1978
L63Z|spanischgrün|U1|1976
L87Z|maroon|U1|1976
L96N|vipergrün-met.|M2|1976
L97A|diamantsilber-met.|M2|1976-1982
L98Y|tizian-met.|M2|1976
L98Y|atlantic-met.|M2|1976
32A|brokatrot|U1|1977
L90A|polarweiß|U1|1977
95F|kupfer-met.|M2|1977-1978
96Y|malachit-met.|M2|1977
95E|resedagrün-met.|M2|1977-1978
99F|bahamablau-met.|M2|1977-1978
L30C|malagarot|U1|1978-1980
L90E|alpinweiß|U1|1978-1988
L86A|cognacbraun|U1|1978
L99Y|colibrigrün-met.|M2|1978-1979
LM9V|moccaschwarz|U1|1979-1982
LM7A|flieder|U1|1979-1980
LE1M|mexicobeige|U1|1979-1980
LM3A|indischrot|U1|1979-1988
LM5V|petrolblau-met.|M2|1979
LM5Y|minervablau-met.|M2|1979,1981
LA3V|indianarot-met.|M2|1979,1981
LY7V|dolomitgrau-met.|M2|1979
LY3B|venusrot|U1|1980-1981
LA5D|monacoblau|U1|1980-1981
LY4A|amethyst|U1|1980
LD6V|onyx-met.|M2|1980-1981
L94A|inarisilber-met.|M2|1980-1981
LA5Y|heliosblau-met.|M2|1980
LA1M|coloradobeige|U1|1981
LB6A|sundagrün|U1|1981
LD6A|havannabraun|U1|1981-1982
LY5A|mauritiusblau|U1|1981-1982
LM8U|platin-met.|M2|1981-1984
LM9Y|schwarz-met.|M2|1981-1982
LY4V|saturn-met.|M2|1981
LY7Z|meteor-met.|M2|1981-1982
LY7A|gabungrau|U1|1982
LA3Y|surinam-met.|M2|1982
LA6V|ihasa-met.|M2|1982
LM5Z|hellblau-met.|M2|1982
LA3B|gambiarot|U1|1982
LY5B|kopenhagenblau|U1|1983-1986
LY1L|pasadenagelb|U1|1983-1984
LM6V|moosgrün-met.|M2|1983
LM1V|hellbronze-met.|M2|1983-1984
LY5V|saphir-met.|M2|1983-1986
LY9V|montegoschwarz-met.|M2|1983-1984
LD3V|sienarot-met.|M2|1983
LZ7Z|geminigrau-met.|M2|1983-1984
LY7Y|zermattsilber-met.|M2|1983-1988
LY8V|zobei-met.|M2|1983-1984
LM3V|rubinrot-met.|M2|1984
LM1N|pastellbeige|U1|1985-1986
LB8Z|mahagonibraun-met.|M2|1985-1986
LM6Y|kristallgrün-met.|M2|1985-1986
LM3Y|granatrot-met.|M2|1985-1986
LA1Y|kalaharibeige-met.|M2|1985-1986
LY7U|steingrau-met.|M2|1985-1988
LB7V|graphit-met.|M2|1985-1986
LOA9|perlglanzweiß-met.|M2|1986
LM1A|limonengelb|U1|1987
LY5D|azuritblau|U1|1987-1988
LY3E|malvenrot|U1|1987
LY9Y|satinschwarz-met.|M2|1987-1988
LY5Z|nautic-met.|M2|1987-1988
LY4Z|flamingo-met.|M2|1987
LY3V|maraschinorot-met.|M2|1987-1988
LY1Y|mandelbeige-met.|M2|1987-1988
LY6Y|nilgrün-met.|M2|1987-1988
LM5U|diamantblau-met.|M2|1987
LM8V|nougatbraun-met.|M2|1987-1988
""",
"928": """
027|indischrot|U1|1978-1986
106|talbotgelb|U1|1978-1980
107|continentalorange|U1|1978
273|farngrün|U1|1978
274|olivgrün|U1|1978-1980
387|albertblau|U1|1978
408|cockneybraun|U1|1978-1980
451|moccaschwarz|U1|1978-1982
502|kaschmirbeige|U1|1978-1980
700|schwarz|U1|1978-1992
908|grandprixweiß|U1|1978-1993
265|oakgrün-met.|M2|1978-1980
266|silbergrün-met.|M2|1978
275|lindgrün-met.|M2|1978-1980
304|minervablau|M2|1978-1982
376|petrolblau-met.|M2|1978-1980
443|braunkupfer-met.|M2|1978-1980
936|silber-met.|M2|1978-1980,1985-1986
305|arrowblau|U1|1979-1982
601|flieder|U1|1979-1980
30T|hellblau-met.|M2|1979-1982
463|opal-met.|M2|1979-1980
464|tabak-met.|M2|1979-1980
708|schwarz-met.|M2|1979-1982
182|chiffonweiß|U1|1981-1982,1984
523|bambusbeige|U1|1981-1982
524|burnusbraun|U1|1981-1982
20A|minzgrün|U1|1981-1982
956|zinn-met.|M2|1981-1984
655|platin-met.|M2|1981-1984
31G|pazificblau-met.|M2|1981-1982
474|palisander-met.|M2|1981-1982
20C|moosgrün-met.|M2|1981-1986
895|weinrot-met.|M2|1981-1982
961|meteor-met.|M2|1982,1985-1986
966|hellbronze-met.|M2|1982-1984
32Z|gletscherblau|U1|1983-1984
661|schieferblau-met.|M2|1983-1984
662|rauchquarz-met.|M2|1983-1984
810|rubinrot-met.|M2|1983-1984
811|ziegelrot-met.|M2|1983-1984
536|pastellbeige|U1|1985-1986
673|marmorgrau|U1|1985-1986
492|muskatbraun-met.|M2|1985-1986
822|granatrot-met.|M2|1985-1986
33P|irisblau-met.|M2|1985-1986
33X|saphirblau-met.|M2|1985
33N|kristallgrün-met.|M2|1985-1986
539|weißgold-met.|M2|1985-1986
347|dunkelblau|U1|1986-1990
33X|preußischblau-met.|M2|1986
80F|cherryrot|U1|1987-1988
10W|limonengelb|U1|1987-1988
499|keramikbeige|U1|1987-1988
21M|türkis|U1|1987-1988
980|silber-met.|M2|1987-1990
35Y|lagunengrün-met.|M2|1987-1988
699|felsengrün-met.|M2|1987-1988
40B|nougatbraun-met.|M2|1987-1988
697|diamantblau-met.|M2|1987-1990
40D|espressobraun-met.|M2|1987-1988
35V|marineblau-met.|M2|1987-1988,1990
36P|veneziablau-met.|M2|1987-1988
80D|cassisrot-met.|M2|1987-1988
80K|indischrot|U1|1987-1993
60M|leinen|U1|1989-1990
548|apricotbeige|U1|1989-1990
22C|muranogrün|U1|1989-1990
37B|taubenblau-met.|M2|1989-1990
693|steingrau-met.|M2|1989-1990
22D|schiefer-met.|M2|1989-1991,1993
23F|schiefer-met.|WM2|1991-1993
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
92E|polarsilber-met.|M2|1991-1993
92M|polarsilber-met.|WM2|1991-1993
738|schwarz-perlcolor|P2|1991-1992
37W|nachtblau-perlcolor|P2|1991-1993
39C|nachtblau-perlcolor|WP2|1991-1993
38A|amethyst-perlcolor|P2|1991-1993
83K|amethyst-perlcolor|WP2|1991-1993
37Z|amazonasgrün-perlcolor|P2|1991
39A|amazonasgrün-perlcolor|P2|1991-1993
741|schwarz|WU2|1993
719|schwarz|U2|1993
12G|speedgelb|U1|1993
744|schwarz-perlcolor|WP2|1993
746|schwarz-perlcolor|P2|1993
38U|cobaltblau-met.|WM2|1993
38T|horizontblau-met.|WM2|1993
23G|oakgrün-met.|WM2|1993
3AF|veilchenblau-met.|WM2|1993
37E|veilchenblau-met.|M2|1993
38W|lavendelblau-met.|M2|1993
24M|wimbledongrün-met.|WM2|1993
23I|wimbledongrün-met.|M2|1993
83Y|himbeerrot-met.|WM2|1993
83E|himbeerrot-met.|M2|1993
""",
"944": """
L90E|alpinweiß|U1|1982-1991
LM9V|moccaschwarz|U1|1982
LM3A|indischrot|U1|1982-1991
LD6A|havannabraun|U1|1982
LY5A|mauritiusblau|U1|1982
LY7A|gabungrau|U1|1982
LA3B|gambiarot|U1|1982
L97A|diamantsilber-met.|M2|1982
LM8U|platin-met.|M2|1982-1984
LM9Y|schwarz-met.|M2|1982
LY7Z|meteor-met.|M2|1982
LA3Y|surinam-met.|M2|1982
LA6V|ihasa-met.|M2|1982
LM5Z|hellblau-met.|M2|1982
LO41|schwarz|U1|1983-1990
LY5B|kopenhagenblau|U1|1983-1986
LY1L|pasadengelb|U1|1983-1984
LM6V|moosgrün-met.|M2|1983
LM1V|hellbronze-met.|M2|1983-1984
LY5V|saphier-met.|M2|1983-1986
LY9V|montegoschwarz-met.|M2|1983-1984
LD3V|sienarot-met.|M2|1983
LZ7Z|geminigrau-met.|M2|1983-1984
LY7Y|zermattsilber-met.|M2|1983-1989
LY8V|zobel-met.|M2|1983-1984
LM3V|rubinrot-met.|M2|1984
LM1N|pastellbeige|U1|1985-1986
LB8Z|mahagonibraun-met.|M2|1985-1986
LM6Y|kristallgrün-met.|M2|1985-1986
LM3Y|granatrot-met.|M2|1985-1986
LA1Y|kalaharibeige-met.|M2|1985-1986
LY7U|steingrau-met.|M2|1985-1989
LB7V|graphit-met.|M2|1985-1986
LOA9|perlglanzweiß-met.|M2|1986
LM1A|limonengelb|U1|1987
LY5D|azuritblau|U1|1987-1991
LY3E|malvenrot|U1|1987
LY9Y|satinschwarz-met.|M2|1987-1989
LY5Z|nautic-met.|M2|1987-1988
LY4Z|flamingo-met.|M2|1987
LY3Y|maraschinorot-met.|M2|1987-1988
LY1Y|mandelbeige-met.|M2|1987-1988
LY6Y|nilgrün-met.|M2|1987-1988
LM5U|diamantblau-met.|M2|1987
LM8V|nougatbraun-met.|M2|1987-1988
LY5U|gletscher-met.|M2|1989-1991
LY1Z|bambus-met.|M2|1989-1990
LM3U|samtrot-met.|M2|1989-1990
LM5P|taubenblau-met.|M2|1989-1990
LM1U|leinen-met.|M2|1989
LY7T|kristallsilber-met.|M2|1990-1991
LY7P|titan-met.|M2|1990-1991
LY9Z|panthero-met.|M2|1990-1991
LZ3T|zyclamrot-perlcolor|P2|1990-1991
LM5M|türkis-met.|M2|1990
LM3B|sternrubin|U1|1990-1991
LM5A|maratimblau|U1|1991
LM5N|cobaltblau-met.|M2|1991
LY9B|brillantschwarz|U2|1991
700|schwarz|U1|1991
908|grandprixweiß|U1|1991
80K|indischrot|U1|1991
82N|sternrubin|U1|1991
38B|maritimblau|U1|1991
38A|amethyst-perlcolor|P2|1991
738|schwarz-perlcolor|P2|1991
92E|polarsilber-met.|M2|1991
22D|schiefer-met.|M2|1991
23F|schiefer-met.|WM2|1991
37W|nachtblau-perlcolor|P2|1991
39C|nachtblau-perlcolor|WP2|1991
37U|cobaltblau-met.|M2|1991
""",
}

# Teinte CarsCosts d'après la désignation (premier motif trouvé)
TEINTES_MOTS = [
    ("smyrnagrün", "vert"), ("auratiumgrün", "vert"), ("fjordgrün", "vert_bouteille"), ("irischgrün", "vert"),
    ("champagnergelb", "beige"), ("aquamarinblau", "turquoise"), ("königsblau", "bleu"), ("emailblau", "bleu"),
    ("chromaflair", "violet"), ("weißgold", "or"), ("orangerot", "orange"), ("lachssilber", "argent"),
    ("lachsdiamant", "rose"), ("fraise", "rose"), ("flamingo", "rose"), ("zyclamrot", "rose"),
    ("silbergrün", "vert"), ("braunkupfer", "bronze"), ("kupfer", "bronze"), ("bronze", "bronze"),
    ("gelbgrün", "vert_clair"), ("blautürkis", "turquoise"), ("türkis", "turquoise"),
    ("moccabraun", "marron"), ("schwarz", "noir"), ("weiß", "blanc"), ("elfenbein", "creme"),
    ("orange", "orange"), ("gelb", "jaune"), ("gold", "or"),
    ("sternrubin", "rouge_fonce"), ("samtrot", "rouge_fonce"), ("cassisrot", "rouge_fonce"), ("weinrot", "rouge_fonce"),
    ("rubinrot", "rouge_fonce"), ("granatrot", "rouge_fonce"), ("maraschinorot", "rouge_fonce"), ("maroon", "rouge_fonce"),
    ("carmonarot", "rouge_fonce"), ("arenarot", "rouge_fonce"), ("himbeerrot", "rouge_fonce"), ("rot", "rouge"),
    ("amarantviolett", "violet"), ("viola", "violet"), ("amethyst", "violet"), ("aubergine", "violet"), ("flieder", "violet"),
    ("silber", "argent"), ("platin", "argent"), ("meridian", "argent"), ("sealgrau", "gris_anthracite"),
    ("vesuvio", "gris_anthracite"), ("graphit", "gris_anthracite"), ("paladio", "gris"), ("schiefer", "gris"),
    ("zinn", "gris"), ("meteor", "gris"), ("grau", "gris"),
    ("dunkelblau", "bleu_fonce"), ("nachtblau", "bleu_fonce"), ("marineblau", "bleu_fonce"), ("lapisblau", "bleu_fonce"),
    ("preußischblau", "bleu_fonce"), ("saphir", "bleu_fonce"),
    ("oceanblau", "bleu_clair"), ("lavendelblau", "bleu_clair"), ("taubenblau", "bleu_clair"), ("diamantblau", "bleu_clair"),
    ("hellblau", "bleu_clair"), ("gletscherblau", "bleu_clair"), ("bahamablau", "bleu_clair"), ("gulfblau", "bleu_clair"),
    ("blau", "bleu"),
    ("mintgrün", "vert_clair"), ("minzgrün", "vert_clair"), ("lindgrün", "vert_clair"), ("hellgrün", "vert_clair"),
    ("lichtgrün", "vert_clair"), ("wimbledongrün", "vert_bouteille"), ("tannengrün", "vert_bouteille"),
    ("oakgrün", "vert_bouteille"), ("dschungelgrün", "vert_bouteille"), ("felsengrün", "vert_olive"),
    ("olive", "vert_olive"), ("olivgrün", "vert_olive"), ("buschgrün", "vert_olive"), ("grün", "vert"), ("malachit", "vert"),
    ("leinen", "beige"), ("sahara", "beige"), ("beige", "beige"), ("braun", "marron"), ("tabak", "marron"), ("zobel", "marron"),
    ("palisander", "marron"),
]


def corrige(brut):
    for faute, juste in CORRECTIONS.items():
        brut = brut.replace(faute, juste)
    return brut


def nom_officiel(brut):
    nom = corrige(brut)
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


def _annees(texte):
    res = set()
    for bloc in texte.split(","):
        a, _, b = bloc.partition("-")
        res.update(range(int(a), int(b or a) + 1))
    return res


def _lire(bloc):
    """{code: {"noms": [...], "systeme", "annees": set}} ; codes entre parenthèses ignorés."""
    par_code = {}
    for ligne in bloc.strip().splitlines():
        code, brut, systeme, annees = ligne.split("|")
        if code.startswith("(") or code == "099":
            continue
        d = par_code.setdefault(code, {"noms": [], "systeme": systeme, "annees": set()})
        if corrige(brut) not in [corrige(n) for n in d["noms"]]:
            d["noms"].append(brut)
        d["annees"] |= _annees(annees)
    return par_code


def _couleur(code, d, cibles, source, section, annees):
    brut = d["noms"][0]
    return Couleur(
        marque="Porsche", code=code, nom=nom_officiel(brut), teinte=teinte(corrige(brut)),
        finition=finition(brut, d["systeme"]), cibles=cibles, source=source, annees=(min(annees), max(annees)),
        autres_noms=", ".join(nom_officiel(n) for n in d["noms"][1:]),
        remarques=f"Porsche Classic, {section} ; système de laque {systeme_texte(d['systeme'])}.",
        a_verifier=[DOUTES[code]] if code in DOUTES else [])


def _construire():
    res = []
    for cle, bloc in TABLEAUX.items():
        for code, d in _lire(bloc).items():
            if cle in DECOUPE:
                for cibles, debut, fin, libelle in DECOUPE[cle]:
                    annees = {a for a in d["annees"] if debut <= a <= fin}
                    if annees:
                        res.append(_couleur(code, d, cibles, SOURCES[cle], f"{SECTIONS[cle]} → {libelle}", annees))
            else:
                res.append(_couleur(code, d, CIBLES[cle], SOURCES[cle], SECTIONS[cle], d["annees"]))
    return res


COULEURS = _construire()

# ---------------------------------------------------------------- 356 (nuanciers d'usine, numéros de teinte)
# Porsche Classic › 356 : nuanciers « Farbmusterkarte » scannés (lecture visuelle des pages), avec numéro de teinte
# et désignations allemande / anglaise. Série 57xx : nuancier Coupé du catalogue d'accessoires 1957, joint aux
# documents 1955-1956, 1957 et 1958-1959 (millésimes exacts à vérifier). 60xx : Coupé, Cabriolet, Hardtop, Roadster
# 356 B (documents 1960-1961). 62xx : Coupé, Hardtop, Cabriolet 356 B (« gültig ab 31.3.62 »). 64xx : Coupé, Cabriolet
# 356 C (« ab Juli 1963 », documents 1963 et 1964-1965). Avant 1957, les documents ne donnent que des échantillons
# de garnissage par teinte, sans numéro : non repris.
U356 = "https://files.porsche.com/f/332100/"
SRC_356 = {
    "57": U356 + "65d01a8c37/356-1958-1959-colour-information-de-int.pdf",
    "60": U356 + "ea5d922a64/356-1960-1961-colour-information-de-int-fr.pdf",
    "62": U356 + "4d0f3c03dc/356-1963-colour-information-de-int-fr.pdf",
    "64": U356 + "4a08dd7f10/356-1964-1965-colour-information-de-int-fr.pdf",
}
C356 = {
    "57": ([Cible("356", "356 A")], (1957, 1959), "nuancier Coupé 1957",
           ["Millésimes d'utilisation de la série 57xx à vérifier (nuancier 1957 joint aux documents 1955 à 1959)."]),
    "60": ([Cible("356", "356 B"), Cible("356 Roadster", "356 B Roadster")], (1960, 1961),
           "nuancier Coupé · Cabriolet · Hardtop · Roadster 356 B", []),
    "62": ([Cible("356", "356 B")], (1962, 1963), "nuancier Coupé · Hardtop · Cabriolet 356 B (valable dès le 31.3.1962)", []),
    "64": ([Cible("356", "356 C")], (1964, 1965), "nuancier Coupé · Cabriolet 356 C (dès juillet 1963)", []),
}
# numéro|désignation allemande|désignation anglaise|catégorie (S = série, X = teinte spéciale)|remarque
NUANCIERS_356 = {
"57": """
5701|schwarz|black|S|
5702|rubinrot|ruby red|S|
5703|meißenblau|meissen blue|S|
5704|elfenbein|ivory|S|
5705|fjordgrün|fjord green|S|
5706|silbermetall|silver metallic|S|
5707|aquamarinblau|aquamarin blue|S|
5710|steingrau|stone grey|X|
5711|orange|orange|X|
5712|auratiumgrün|auratium green|X|
5713|gletscherweiß|glacier white|X|
""",
"60": """
6001|Schiefergrau|slate grey|S|
6002|Rubinrot|ruby red|S|
6003|Ätnablau|Aetna blue|S|
6004|Elfenbein|ivory|S|
6005|Fjordgrün|fjordgreen|S|
6006|Silbermetall|silver metallic|S|
6007|Reihergrau|heron grey|S|
6010|Condorgelb|condor yellow|X|
6011|Signalrot|signal red|X|
6012|Königsblau|royal blue|X|
6013|Schwarz|black|X|
""",
"62": """
6201|Schiefergrau|slate grey|S|
6202|Rubinrot|ruby red|S|
6203|Osloblau|Oslo blue|S|
6204|Elfenbein|ivory|S|
6205|Champagnergelb|Champagne yellow|S|
6206|Silbermetall|silver metallic|S|teinte spéciale dès avril 1962 (annotation manuscrite)
6207|Reihergrau|heron grey|S|
6210|Smyrnagrün|Smyrna green|X|teinte de série dès avril 1962 (annotation manuscrite)
6211|Signalrot|signal red|X|
6212|Baliblau|Bali blue|X|
6213|Schwarz|black|X|
""",
"64": """
6401|Schiefergrau|slate grey|S|
6402|Rubinrot|ruby red|S|
6403|Emailblau|sky blue|X|teinte spéciale dès le 1.9.1964 (annotation manuscrite ; teinte de série auparavant)
6404|Hell-Elfenbein|light-ivory|S|
6405|Champagnergelb|Champagne yellow|X|teinte spéciale dès le 1.9.1964 (annotation manuscrite ; teinte de série auparavant)
6406|Irischgrün|irishgreen|S|
6407|Signalrot|signal red|S|
6410|Delphingrau|dolphingrey|S|teinte de série dès le 1.9.1964 (annotation manuscrite ; teinte spéciale auparavant)
6411|Togobraun|Togo brown|X|
6412|Baliblau|Bali blue|S|teinte de série dès le 1.9.1964 (annotation manuscrite ; teinte spéciale auparavant)
6413|Schwarz|black|X|
""",
}


def _construire_356():
    res = []
    for serie, bloc in NUANCIERS_356.items():
        cibles, annees, libelle, doutes = C356[serie]
        for ligne in bloc.strip().splitlines():
            code, de, en, cat, rem = ligne.split("|")
            categorie = "teinte de série" if cat == "S" else "teinte spéciale (Sonderfarbe)"
            res.append(Couleur(
                marque="Porsche", code=code, nom=de[:1].upper() + de[1:], teinte=teinte(de.lower()),
                finition="metallisee" if "metall" in de.lower() else "unie", cibles=cibles, source=SRC_356[serie],
                annees=annees, autres_noms=en[:1].upper() + en[1:],
                remarques=f"Porsche Classic, {libelle} ; {categorie}" + (f" ; {rem}" if rem else "") + ".",
                a_verifier=list(doutes)))
    return res


COULEURS += _construire_356()


# ---------------------------------------------------------------- 914 et 959 (nuanciers d'usine scannés)
# 914 : feuillets « Einschicht-Lack · gültig für 914 Modelle » 1972 et 1973 (lecture visuelle). Le feuillet donne le
# numéro de pièce de la peinture (« LKL 80 E ») et un nombre à 4 chiffres en marge droite, sans intitulé. Le code est
# déduit du numéro de pièce (LKL 80 E → L80E) : à vérifier sur la plaque. 959 : feuillet « Mod. 88 », Lack.
SRC_914 = {1972: U356 + "37406c575e/914-1972-colour-information-de-int-fr-it.pdf",
           1973: U356 + "4e58b99d5c/914-1973-colour-information-de-int-fr-it.pdf"}
SRC_959 = U356 + "edce23b7a6/959-1988-colour-information-de-int-fr-it.pdf"
# n° de pièce|désignation allemande|désignation anglaise|teinte CarsCosts|nombre en marge|millésimes
FEUILLETS_914 = """
LKL 041|schwarz|black|noir|1010|1972,1973
LKL 50 E|adriablau|adriatic blue|bleu|1610|1972
LKL 60 E|irischgrün|irish green|vert_bouteille|1510|1972
LKL 63 K|weidengrün|willow green|vert_clair|4310|1972
LKL 13 M|saturngelb|chrome yellow|jaune|2610|1972,1973
LKL 20 E|signalorange|signal orange|orange|1410|1972,1973
LKL 21 E|blutorange|tangerine|orange|2310|1972
LKL 30 E|bahiarot|bahia red|rouge|1310|1972,1973
LKL 80 E|hellelfenbein|light ivory|creme|1110|1972,1973
LKL 96 D|silbermetallic|silver metallic|argent|8010|1972,1973
LKL 96 E|geminimetallic|gemini metallic|bleu|8610|1972
LKL 97 H|goldmetallic|gold metallic|or|8810|1972
LKL 13 K|sonnengelb|summer yellow|jaune|3510|1973
LKL 32 K|phönixrot|phoenix red|rouge|5910|1973
LKL 51 P|olympiablau|olympic blue|bleu_clair|5810|1973
LKL 64 K|sambesigrün|forest green|vert_bouteille|3610|1973
LKL 65 K|ravennagrün|ravenna green|vert_clair|3310|1973
LKL 96 B|alaskametallic|metallic ocean blue|bleu_fonce|7810|1973
LKL 96 M|marathonmetallic|met. marathon blue|bleu_clair|8910|1973
LKL 99 A|saturngelb metallic|met. chrome yellow|jaune|7710|1973
"""
# code|désignation allemande|désignation anglaise|teinte
FEUILLET_959 = """
810|rubinrot metallic|ruby red metallic|rouge_fonce
691|graphit-metallic|graphite metallic|gris_anthracite
936|silber-metallic|silver metallic|argent
947|perlglanzweiss-metallic|pearl white metallic|blanc
"""


def _construire_914_959():
    res = []
    for ligne in FEUILLETS_914.strip().splitlines():
        piece, de, en, tnt, marge, ans = ligne.split("|")
        annees = [int(a) for a in ans.split(",")]
        code = "L" + piece.replace("LKL", "").replace(" ", "")
        res.append(Couleur(
            marque="Porsche", code=code, nom=de[:1].upper() + de[1:], teinte=tnt,
            finition="metallisee" if "metallic" in de else "unie", cibles=[Cible("914", "914")],
            source=SRC_914[annees[-1]], annees=(annees[0], annees[-1]), autres_noms=en[:1].upper() + en[1:],
            remarques=(f"Porsche Classic, feuillets peinture 914 « Einschicht-Lack » ; n° de pièce {piece} ; "
                       f"nombre en marge droite {marge} ; millésimes {', '.join(map(str, annees))}."),
            a_verifier=[f"Code déduit du n° de pièce {piece} (le feuillet ne nomme pas le code peinture)."]))
    for ligne in FEUILLET_959.strip().splitlines():
        code, de, en, tnt = ligne.split("|")
        res.append(Couleur(
            marque="Porsche", code=code, nom=de[:1].upper() + de[1:], teinte=tnt, finition="metallisee",
            cibles=[Cible("959", "959")], source=SRC_959, annees=(1988, 1988), autres_noms=en[:1].upper() + en[1:],
            remarques="Porsche Classic, feuillet peinture 959 « Mod. 88 » (modèle spécial)."))
    return res


COULEURS += _construire_914_959()
