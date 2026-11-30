# -*- coding: utf-8 -*-
"""
Référentiel pneus des manufacturiers EUROPÉENS (hors Michelin et Pirelli, qui ont leur propre fichier) :
Continental, Uniroyal, Semperit, Barum, Matador (groupe Continental) ; Dunlop (Sumitomo Rubber
depuis 2025 en Europe) ; Fulda, Dębica, Sava (Goodyear Europe) ; Kleber, Tigar (Michelin) ;
Vredestein (Pays-Bas) ; Nokian, Nordman (Finlande) ; Avon (Royaume-Uni).

Format identique à michelin.py : "<largeur>/<série>R<jante> <charge><vitesse> [marquages…]".
Marquages : XL, FR (protège-jante), EV / EVc (véhicule électrique), M+S, 3PMSF, C (utilitaire),
CP (camping-car), WSW (liseré blanc), homologations « CODE (Constructeur) ».

Source : catalogues Allopneus (pages marque / fiches produit), reifen.com et fiches EPREL de la
base européenne des pneus, consultés en novembre 2026. Listes PARTIELLES : seules les dimensions
affichées par ces pages ont été reprises — à compléter ici ou par import CSV (create_pneus --csv).
Les marques européennes absentes des catalogues consultés (Gislaved, Viking, Kormoran, Taurus…)
ne sont pas encore renseignées.
"""
from .michelin import construire

MARQUES = {
    "CONTINENTAL": {
        "PremiumContact 7": ("ete", """
215/50R17 95Y FR XL
225/40R18 92Y FR XL
225/45R17 91W FR
225/45R17 91Y FR
225/50R18 99W FR XL
235/60R18 107V FR XL
245/45R18 100Y FR XL
245/45R19 98W FR
255/45R18 103Y FR EVc XL
"""),
        "SportContact 7": ("ete", """
225/40R18 92Y XL FR
"""),
        "UltraContact NXT": ("ete", """
235/45R18 98Y EVc XL FR
"""),
        "PremiumContact C": ("ete", """
245/45R20 103V EVc XL FR
"""),
        "AllSeasonContact 2": ("4saisons", """
185/65R15 88T EVc M+S 3PMSF
185/65R15 92T EVc XL M+S 3PMSF
195/55R16 87H EVc M+S 3PMSF
195/55R16 91H EVc XL M+S 3PMSF
195/65R15 95V EVc XL M+S 3PMSF
205/55R16 94V EVc XL M+S 3PMSF
215/50R17 95W EVc XL FR M+S 3PMSF
215/55R17 98W EVc XL M+S 3PMSF
215/55R18 99V EVc XL M+S 3PMSF
215/60R17 96H EVc M+S 3PMSF
225/40R18 92Y EVc XL FR M+S 3PMSF
225/45R18 95Y EVc XL FR M+S 3PMSF
225/50R17 98V EVc XL FR M+S 3PMSF
225/50R18 99W EVc XL FR M+S 3PMSF
225/55R18 102V EVc XL M+S 3PMSF
235/45R18 98Y EVc XL FR M+S 3PMSF
235/45R20 100W EVc XL FR M+S 3PMSF
235/55R19 105W EVc XL M+S 3PMSF
255/45R19 104Y EVc XL FR M+S 3PMSF
"""),
        "AllSeasonContact": ("4saisons", """
155/65R14 75T M+S 3PMSF
"""),
        "WinterContact TS 870": ("hiver", """
185/65R15 92T XL M+S 3PMSF
195/55R15 85H M+S 3PMSF
195/60R15 88T M+S 3PMSF
195/65R15 91H M+S 3PMSF
195/65R15 91T M+S 3PMSF
205/50R17 93H XL M+S 3PMSF
205/55R16 91H M+S 3PMSF
215/60R17 100V XL M+S 3PMSF
225/40R18 92V XL M+S 3PMSF
225/55R17 101V XL M+S 3PMSF
235/45R18 98V XL M+S 3PMSF
"""),
        "WinterContact TS 800": ("hiver", """
125/80R13 65Q M+S 3PMSF
"""),
        "VanContact 4Season": ("4saisons", """
215/65R16 109T C M+S 3PMSF
"""),
        "VanContact Camper": ("ete", """
225/75R16 118R EV XL CP M+S
"""),
    },
    "UNIROYAL": {
        "RainSport 5": ("ete", """
185/55R15 82H EV
195/55R16 87H EV
205/45R17 88V EV XL
235/45R18 98Y EV XL
255/45R19 104Y EV XL FR
"""),
        "RainExpert 5": ("ete", """
175/65R14 82T EV
185/60R15 84H EV
185/65R15 88T EV
"""),
        "RainExpert 6": ("ete", """
225/40R18 92Y EVc XL
"""),
        "AllSeasonExpert 3": ("4saisons", """
185/60R15 88H EV XL M+S 3PMSF
195/55R16 91V EVc XL M+S 3PMSF
195/60R18 96H EVc XL M+S 3PMSF
205/55R16 91H EVc M+S 3PMSF
205/55R16 94V EVc XL M+S 3PMSF
205/60R16 96H EVc XL M+S 3PMSF
225/45R17 94V EVc XL FR M+S 3PMSF
"""),
        "AllSeasonExpert 2": ("4saisons", """
155/65R14 75T EV M+S 3PMSF
155/70R13 75T EV M+S 3PMSF
155/80R13 79T EV M+S 3PMSF
165/70R14 81T EV M+S 3PMSF
205/55R17 95V EV XL M+S 3PMSF
215/55R17 98W EV XL FR M+S 3PMSF
"""),
        "AllSeasonMax": ("4saisons", """
195/65R16 104T C M+S 3PMSF
205/65R16 107T C M+S 3PMSF
215/65R15 104T C M+S 3PMSF
215/65R16 109T C M+S 3PMSF
225/65R16 112R C M+S 3PMSF
"""),
        "WinterExpert": ("hiver", """
175/65R14 82T EV M+S 3PMSF
"""),
    },
    "SEMPERIT": {
        "Speed-Life 3": ("ete", """
195/55R16 91V XL EVc
205/55R16 91H EVc
205/55R16 91V EVc
205/55R16 91W
"""),
    },
    "BARUM": {
        "Bravuris 5HM": ("ete", """
155/60R15 74T
185/65R14 86T
195/45R16 84V XL FR
195/60R15 88H
195/60R15 88V
205/45R18 90Y XL FR
205/65R15 94H
205/65R15 94V
215/40R18 89Y XL FR
215/45R16 90V XL FR
215/45R17 91Y XL FR
215/55R16 97Y XL
215/65R16 102V XL FR
215/70R16 100H FR
255/40R18 99Y XL FR
255/55R18 109Y XL FR
295/35R21 107Y XL FR
"""),
        "Brillantis 2": ("ete", """
155/80R13 79T
175/65R13 80T
195/60R14 86H
"""),
        "Quartaris 5": ("4saisons", """
155/65R14 75T M+S 3PMSF
185/60R16 86H M+S 3PMSF
"""),
        "Vanis 3": ("ete", """
205/65R16 107T C
215/70R15 109S C
"""),
        "Vanis 2": ("ete", """
205/70R15 106R C
"""),
        "Vanis": ("ete", """
195/60R16 99H C
"""),
        "Vanis AllSeason": ("4saisons", """
195/70R15 104R C M+S 3PMSF
225/65R16 112R C M+S 3PMSF
"""),
    },
    "MATADOR": {
        "MP62 All Weather Evo": ("4saisons", """
155/65R14 75T M+S 3PMSF
155/70R13 75T M+S 3PMSF
165/65R14 79T M+S 3PMSF
165/70R13 79T M+S 3PMSF
165/70R14 81T M+S 3PMSF
175/65R14 82T M+S 3PMSF
175/70R14 84T M+S 3PMSF
185/55R15 82H M+S 3PMSF
185/60R14 82T M+S 3PMSF
185/60R15 88H XL M+S 3PMSF
185/65R14 86T M+S 3PMSF
195/50R15 82H M+S 3PMSF
205/55R16 94V XL M+S 3PMSF
"""),
        "MPS400 Variant AW2": ("4saisons", """
195/60R16 99H C M+S 3PMSF
195/70R15 104R C M+S 3PMSF
195/75R16 107R C M+S 3PMSF
205/65R16 107T C M+S 3PMSF
205/70R15 106R C M+S 3PMSF
205/75R16 110R C M+S 3PMSF
215/65R15 104T C M+S 3PMSF
215/65R16 109T C M+S 3PMSF
215/70R15 109R C M+S 3PMSF
215/75R16 113R C M+S 3PMSF
225/65R16 112R C M+S 3PMSF
225/70R15 112R C M+S 3PMSF
225/75R16 121R C M+S 3PMSF
235/65R16 115R C M+S 3PMSF
"""),
    },
    "DUNLOP": {
        "Sport Maxx RT2": ("ete", """
225/40R18 92Y XL FR
225/45R17 94Y XL FR
"""),
        "Sport Maxx RT": ("ete", """
225/40R18 92Y XL FR
"""),
        "Sport BluResponse": ("ete", """
185/60R15 88H XL
185/65R15 88H
195/55R16 91V XL
195/65R15 91H
205/55R16 91V
205/55R16 91W
"""),
        "BluResponse TG": ("ete", """
225/50R16 96W XL FR
265/60R18 110V
"""),
        "All Season 2": ("4saisons", """
165/65R14 83T XL M+S 3PMSF
175/65R14 86H XL M+S 3PMSF
175/65R15 88H XL M+S 3PMSF
185/60R15 88V XL M+S 3PMSF
185/65R15 92V XL M+S 3PMSF
195/50R15 86V XL M+S 3PMSF
195/55R16 91V XL M+S 3PMSF
195/65R15 95V XL M+S 3PMSF
205/50R17 93W XL M+S 3PMSF
205/55R16 91V M+S 3PMSF
205/55R16 94V XL M+S 3PMSF
205/55R17 95V XL M+S 3PMSF
215/50R17 95W XL FR M+S 3PMSF
215/55R16 97V XL M+S 3PMSF
225/45R19 96W XL FR M+S 3PMSF
225/60R17 103V XL M+S 3PMSF
"""),
        "Econodrive Winter": ("hiver", """
215/65R16 109T C M+S 3PMSF
"""),
    },
    "FULDA": {
        "SportControl 2": ("ete", """
275/40R20 106Y XL FR
"""),
        "EcoControl SUV": ("ete", """
275/45R19 108Y XL
"""),
    },
    "DEBICA": {
        "Presto HP": ("ete", """
185/60R15 84H
"""),
        "Passio": ("ete", """
135/80R12 73T XL
"""),
        "Passio 2": ("ete", """
145/70R13 71T
165/70R14 89R C
"""),
        "Navigator 3": ("4saisons", """
165/70R14 81T M+S 3PMSF
"""),
        "Frigo 2": ("hiver", """
155/65R14 75T M+S 3PMSF
155/70R13 75T M+S 3PMSF
155/80R13 79T WSW M+S 3PMSF
165/65R14 79T WSW M+S 3PMSF
165/65R15 81T M+S 3PMSF
165/70R13 79T WSW M+S 3PMSF
165/70R14 81T M+S 3PMSF
175/65R14 82T M+S 3PMSF
175/65R15 84T M+S 3PMSF
175/70R13 82T M+S 3PMSF
175/80R14 88T M+S 3PMSF
185/60R14 82T WSW M+S 3PMSF
185/65R14 86T WSW M+S 3PMSF
185/70R14 88T WSW M+S 3PMSF
195/60R15 88T WSW M+S 3PMSF
205/55R16 91T M+S 3PMSF
"""),
        "Frigo HP2": ("hiver", """
195/55R15 85H M+S 3PMSF
195/55R16 87H M+S 3PMSF
205/60R16 96H XL M+S 3PMSF
215/55R17 98V XL FR M+S 3PMSF
225/45R17 91H FR M+S 3PMSF
225/45R17 94V XL FR M+S 3PMSF
225/50R17 98V XL FR M+S 3PMSF
"""),
    },
    "SAVA": {
        "Intensa HP 2": ("ete", """
205/55R16 91H
205/55R16 91V
205/55R16 91W
"""),
    },
    "KLEBER": {
        "Dynaxer HP5": ("ete", """
205/55R17 95V XL FR
"""),
        "Dynaxer HP4": ("ete", """
195/50R15 82H
195/60R15 88H
"""),
        "Quadraxer 3": ("4saisons", """
175/65R14 82T M+S
175/65R14 86H XL M+S 3PMSF
185/60R15 88H XL M+S 3PMSF
185/65R15 88H M+S 3PMSF
185/65R15 88T M+S
185/65R15 92T XL M+S 3PMSF
195/55R16 91H XL M+S 3PMSF
195/60R16 89H M+S 3PMSF
195/65R15 91H M+S 3PMSF
195/65R15 95H XL M+S 3PMSF
205/45R17 88V XL M+S 3PMSF
205/50R17 93V
205/55R16 91H M+S 3PMSF
205/55R16 91V M+S
205/55R16 94V XL M+S 3PMSF
205/55R17 95V XL M+S 3PMSF
205/60R16 92H M+S
205/60R16 96H XL M+S 3PMSF
215/50R17 95W XL M+S 3PMSF
215/55R17 98V XL M+S 3PMSF
215/60R16 99H XL M+S 3PMSF
225/45R17 94W XL M+S 3PMSF
225/50R17 98V XL M+S 3PMSF
"""),
        "Quadraxer SUV": ("4saisons", """
215/55R18 99V XL FR M+S 3PMSF
215/60R17 100V XL M+S 3PMSF
225/55R18 102V XL FR M+S 3PMSF
225/60R18 102W
"""),
        "Krisalp HP3": ("hiver", """
185/65R15 88T M+S 3PMSF
205/55R16 91V
"""),
    },
    "TIGAR": {
        "High Performance": ("ete", """
205/55R16 91H
205/55R16 91V
"""),
        "All Season": ("4saisons", """
195/55R16 91V XL M+S
205/55R16 91H
205/55R16 91V
"""),
        "Winter": ("hiver", """
205/55R16 91H
"""),
    },
    "VREDESTEIN": {
        "Ultrac": ("ete", """
175/65R14 82T
"""),
        "Ultrac+": ("ete", """
215/45R17 91Y XL
"""),
        "Quatrac": ("4saisons", """
185/55R16 87V XL M+S 3PMSF
185/60R15 88V XL M+S 3PMSF
195/50R15 82H M+S 3PMSF FP (Ford)
195/50R15 82V M+S 3PMSF
195/55R16 87H M+S 3PMSF
195/55R16 91V XL M+S 3PMSF
195/60R16 89H M+S 3PMSF
205/55R16 91H M+S 3PMSF
205/55R16 91V M+S 3PMSF
205/65R15 99H XL M+S 3PMSF
215/65R16 102V XL M+S 3PMSF
225/50R17 98V XL M+S 3PMSF
"""),
        "Quatrac Pro 2": ("4saisons", """
215/55R17 98W XL M+S 3PMSF
215/55R18 99V XL M+S 3PMSF
225/40R18 92Y XL M+S 3PMSF
225/45R18 95Y XL M+S 3PMSF
"""),
        "Quatrac Pro+": ("4saisons", """
205/45R17 88V XL M+S 3PMSF
205/55R19 97V XL M+S 3PMSF
225/55R19 103W XL M+S 3PMSF
225/60R18 104W XL M+S 3PMSF
235/55R17 103Y XL M+S 3PMSF
265/65R17 116H XL M+S 3PMSF
"""),
        "Quatrac Pro EV": ("4saisons", """
235/45R18 98W EV XL M+S 3PMSF
255/45R19 104W EV XL M+S 3PMSF
"""),
        "Comtrac 2 All Season+": ("4saisons", """
215/60R17 109H C M+S 3PMSF
"""),
        "Wintrac": ("hiver", """
185/65R15 88H M+S 3PMSF
185/65R15 88T M+S 3PMSF
195/65R15 91T M+S 3PMSF
205/55R16 91H M+S 3PMSF
205/55R16 94H XL M+S 3PMSF
215/65R16 102H XL M+S 3PMSF
"""),
        "Wintrac Pro+": ("hiver", """
215/60R17 96H M+S 3PMSF
"""),
        "Snowtrac 5": ("hiver", """
175/65R14 82T M+S 3PMSF
"""),
    },
    "NOKIAN": {
        "Wetproof 1": ("ete", """
185/65R15 88H EV
195/65R15 91H EV
215/60R16 99V
225/60R17 99V
"""),
        "Seasonproof 2": ("4saisons", """
185/60R15 88H XL M+S 3PMSF EV
185/65R15 88H M+S 3PMSF EV
185/65R15 92V XL M+S 3PMSF EV
195/55R16 91V XL M+S 3PMSF EV
195/65R15 91H M+S 3PMSF EV
195/65R15 95V XL M+S 3PMSF EV
205/45R17 88V XL M+S 3PMSF EV
205/50R17 93W XL M+S 3PMSF EV
205/55R16 91V M+S 3PMSF EV
205/55R16 94V XL M+S 3PMSF EV
205/55R17 95V XL M+S 3PMSF EV
205/60R16 96H XL M+S 3PMSF EV
215/50R17 95W XL M+S 3PMSF EV
215/55R17 98W XL M+S 3PMSF EV
215/60R17 100V XL M+S 3PMSF EV
215/65R16 102V XL M+S 3PMSF EV
225/45R18 95Y XL M+S 3PMSF EV
225/55R18 102V XL M+S 3PMSF EV
225/60R17 103V
235/45R18 98Y XL M+S 3PMSF EV
235/50R19 103W XL M+S 3PMSF EV
235/55R18 104V XL M+S 3PMSF EV
235/55R19 105W XL M+S 3PMSF EV
255/45R19 104Y XL M+S 3PMSF EV
"""),
        "Seasonproof 1": ("4saisons", """
215/55R16 97V XL M+S 3PMSF EV
"""),
        "Seasonproof": ("4saisons", """
185/60R15 88H XL M+S 3PMSF
195/55R16 87H M+S 3PMSF EV
"""),
        "Snowproof 1": ("hiver", """
195/55R16 91H XL M+S 3PMSF EV
215/60R16 99H
"""),
        "Snowproof 2": ("hiver", """
185/65R15 88T M+S 3PMSF EV
205/55R16 91T M+S 3PMSF EV
215/60R16 99H
"""),
        "Snowproof 2 SUV": ("hiver", """
225/60R17 99H
225/60R17 103V
235/45R20 100V XL M+S 3PMSF EV
"""),
        "Snowproof 3P": ("hiver", """
225/45R17 94V XL M+S 3PMSF
"""),
    },
    "NORDMAN": {
        "Nordman SX3": ("ete", """
205/55R16 91H
"""),
        "Nordman South": ("ete", """
205/55R16 94V XL
"""),
        "Nordman 8": ("hiver", """
205/55R17 95T XL 3PMSF
"""),
    },
    "AVON": {
        "ZX7": ("ete", """
235/50R18 97V FR
"""),
        "AS7 All Season": ("4saisons", """
215/55R18 99V XL M+S 3PMSF
225/55R17 101W XL M+S 3PMSF
225/55R18 102V XL M+S 3PMSF
"""),
    },
}


def pneus_europeens():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
