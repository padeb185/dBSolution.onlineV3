# -*- coding: utf-8 -*-
"""
Référentiel pneus des AUTRES manufacturiers (Asie, Turquie, marques de distributeurs) vendus en Europe :
Bridgestone, Yokohama, Toyo, Falken (Japon) ; Hankook, Laufenn, Kumho, Nexen (Corée du Sud) ;
Maxxis, Nankang (Taïwan) ; Sailun (Chine) ; Petlas (Turquie) ; Minerva, Imperial (marques belges).

Format identique à michelin.py. Marquages : XL, FR (protège-jante), R-F (runflat : RFT, HRS…),
EV, M+S, 3PMSF, C (utilitaire), CP (camping-car), WSW (liseré blanc), homologations « CODE (Constructeur) ».

Source : catalogue Allopneus (pages marque), consulté en novembre 2026. Listes PARTIELLES (environ
30 pneus affichés par marque) — à compléter ici ou par import CSV (create_pneus --csv). Marques non
trouvées dans ce catalogue (Linglong, Apollo, Davanti, Giti, GT Radial, Westlake, Triangle, Lassa…) :
non renseignées pour l'instant.
"""
from .michelin import construire

MARQUES = {
    "BRIDGESTONE": {
        "Turanza 6": ("ete", """
215/50R18 92W
215/60R17 96H
225/40R18 92Y XL
225/40R19 93Y XL
225/45R17 94Y XL
225/55R18 102Y XL
225/65R17 102H
235/55R19 105W XL
235/60R18 107W XL
"""),
        "Turanza T005": ("ete", """
185/65R15 88T
225/40R18 92Y XL R-F * (BMW, Mini)
255/45R19 104Y XL MO (Mercedes-Benz)
"""),
        "Potenza S001": ("ete", """
245/35R18 92Y XL R-F * (BMW, Mini)
"""),
        "Potenza Sport Evo": ("ete", """
225/45R17 94Y XL FR
"""),
        "Turanza All Season 6": ("4saisons", """
205/55R16 91H M+S 3PMSF
215/55R18 99V XL M+S 3PMSF
225/40R18 92Y XL M+S 3PMSF
225/60R18 104W XL FR M+S 3PMSF
"""),
        "Turanza All Season 6 DriveGuard": ("4saisons", """
225/45R17 94W XL R-F FR M+S 3PMSF
"""),
        "Weather Control A005": ("4saisons", """
185/65R15 92V XL M+S 3PMSF
195/50R15 82V M+S 3PMSF
195/65R15 91H M+S 3PMSF
195/65R15 95V XL M+S 3PMSF
"""),
        "Dueler H/P Sport All Season": ("4saisons", """
215/60R17 96H M+S
"""),
        "Duravis All Season": ("4saisons", """
215/65R16 109T C M+S 3PMSF
215/70R15 109S C M+S 3PMSF
"""),
        "Duravis Camper All Season": ("4saisons", """
215/70R15 109R CP M+S 3PMSF
"""),
        "Blizzak LM005": ("hiver", """
175/65R15 88T XL M+S 3PMSF
"""),
    },
    "HANKOOK": {
        "Ventus S1 evo3 K127": ("ete", """
205/45R17 88W * (BMW, Mini) XL FR
"""),
        "Ventus Prime 4 K135": ("ete", """
195/55R16 91W XL
"""),
        "Kinergy Eco 2 K435": ("ete", """
145/65R15 72T R-F
"""),
        "Kinergy 4S 2": ("4saisons", """
175/65R14 82T M+S 3PMSF
185/60R15 88H XL M+S 3PMSF
185/65R15 88H M+S 3PMSF
195/55R16 91H XL FR M+S 3PMSF
205/55R16 94V XL FR M+S 3PMSF
"""),
        "iON FlexClimate SUV": ("4saisons", """
255/45R19 104Y EV XL FR M+S 3PMSF
"""),
        "Winter i*cept RS3 W462": ("hiver", """
175/65R14 82T M+S 3PMSF
175/65R15 84T M+S 3PMSF
185/60R15 88T XL M+S 3PMSF
185/65R15 88T M+S 3PMSF
185/65R15 92T XL M+S 3PMSF
195/55R16 87H FR M+S 3PMSF
195/55R16 91H XL FR M+S 3PMSF
195/65R15 91T M+S 3PMSF
205/45R17 88V XL FR M+S 3PMSF
205/50R17 93V XL FR M+S 3PMSF
205/55R16 91H M+S 3PMSF
205/55R16 91T M+S 3PMSF
205/55R17 95V XL FR M+S 3PMSF
205/60R16 92H M+S 3PMSF
215/55R17 98V XL FR M+S 3PMSF
215/65R16 98H M+S 3PMSF
225/45R17 94V XL FR M+S 3PMSF
"""),
        "Winter i*cept evo4": ("hiver", """
225/40R18 92V XL RG FR M+S 3PMSF
255/45R19 104W XL RG FR M+S 3PMSF
"""),
    },
    "LAUFENN": {
        "S Fit EQ+ LK01+": ("ete", """
215/50R17 95W XL FR
"""),
        "S-Fit 2 LK12": ("ete", """
195/55R16 87V FR
205/55R16 91H FR
215/40R18 89W XL EV
"""),
        "G Fit EQ+ LK41+": ("ete", """
165/60R14 75T
185/60R15 84H
"""),
        "G Fit 4S LH71": ("4saisons", """
165/70R14 81T M+S 3PMSF
175/65R14 86H XL M+S 3PMSF
175/65R15 84H M+S 3PMSF
185/55R15 86H XL M+S 3PMSF
185/60R15 88H XL M+S 3PMSF
185/65R15 88H M+S 3PMSF
185/65R15 92T XL M+S 3PMSF
195/60R16 89H M+S 3PMSF
205/45R17 88V XL FR M+S 3PMSF
205/55R16 94V XL FR M+S 3PMSF
215/50R18 92W FR M+S 3PMSF
225/45R19 96W XL FR M+S 3PMSF
225/55R19 103W XL FR M+S 3PMSF
225/60R18 104W XL M+S 3PMSF
235/40R18 95Y XL FR M+S 3PMSF
235/40R19 96Y XL FR M+S 3PMSF
235/45R19 99W XL FR M+S 3PMSF
235/50R18 101V XL FR M+S 3PMSF
235/65R17 108V XL M+S 3PMSF
245/45R18 100Y XL FR M+S 3PMSF
245/45R20 103W XL FR M+S 3PMSF
265/60R18 114V XL M+S 3PMSF
"""),
    },
    "KUMHO": {
        "Ecsta HS52": ("ete", """
205/55R16 91V XL
"""),
        "Ecsta PS71": ("ete", """
215/60R17 96H
"""),
        "Solus 4S HA32": ("4saisons", """
175/65R14 82T M+S 3PMSF
195/55R20 95H XL M+S
195/65R15 91H M+S
205/45R17 88V XL M+S
205/50R17 93W XL M+S
205/55R16 91H M+S 3PMSF
205/55R16 94V XL M+S
205/60R16 96V XL M+S
215/55R18 99V XL M+S
215/65R17 103V XL M+S
225/45R17 94W XL M+S
225/50R18 99W XL M+S
225/55R18 102V XL M+S
235/55R19 105W XL M+S
"""),
        "Solus 4S HA32+": ("4saisons", """
215/55R17 98W EV XL M+S
"""),
        "WinterCraft WP52": ("hiver", """
155/80R13 79T M+S 3PMSF
"""),
        "WinterCraft WP52+": ("hiver", """
165/65R15 81T M+S
185/60R15 88T XL M+S
185/65R15 88T M+S 3PMSF
195/55R16 87H M+S
195/65R15 91T M+S
205/55R16 91H M+S
205/55R16 91T M+S
205/60R16 92H M+S
215/55R16 97H XL M+S
215/65R16 98H M+S
"""),
    },
    "NEXEN": {
        "N'blue S": ("ete", """
205/55R16 91V
205/60R16 92H
"""),
        "N'blue HD Plus": ("ete", """
145/65R15 72T
"""),
        "N'Fera Primus": ("ete", """
195/55R16 91V XL FR
205/60R16 96H XL
215/55R16 97W XL FR
"""),
        "N'Fera Sport": ("ete", """
225/45R17 91W
225/55R18 102Y XL FR
235/60R20 108H XL
"""),
        "N'blue 4Season 2": ("4saisons", """
175/65R14 82T M+S 3PMSF
185/60R15 88H XL M+S 3PMSF
185/65R15 88H M+S 3PMSF
185/65R15 92T XL M+S 3PMSF
195/55R16 91V XL M+S 3PMSF
195/65R15 95H XL M+S 3PMSF
205/45R17 88V XL FR M+S 3PMSF
205/55R16 94H XL M+S 3PMSF
205/55R16 94V XL M+S 3PMSF
205/55R17 95V XL FR M+S 3PMSF
205/60R16 96H XL M+S 3PMSF
215/55R16 97V XL M+S 3PMSF
215/55R17 98W XL FR M+S 3PMSF
215/65R16 98H M+S 3PMSF
225/40R18 92Y XL FR M+S 3PMSF
225/45R17 94V XL FR M+S 3PMSF
225/55R18 102V XL M+S 3PMSF
"""),
        "Winguard Snow'G3": ("hiver", """
185/65R15 88T M+S 3PMSF
"""),
        "Winguard WT1": ("hiver", """
215/65R16 109R C M+S 3PMSF
"""),
    },
    "YOKOHAMA": {
        "Advan Sport V107": ("ete", """
245/50R19 105W * (BMW, Mini) XL
285/40R22 110Y MO1 (AMG, Mercedes-Benz) XL
"""),
        "Advan Sport V105": ("ete", """
275/40R19 105Y * (BMW, Mini) XL
"""),
        "Advan Sport V105S": ("ete", """
215/45R17 91Y XL
"""),
        "Advan Sport BluEarth V105": ("ete", """
245/40R20 99Y XL
"""),
        "Advan Sport EV V108": ("ete", """
255/45R19 104Y EV XL FR
275/35R21 105Y XL
"""),
        "Advan Fleva V701": ("ete", """
205/40R17 84W XL
"""),
        "Advan dB V552": ("ete", """
275/40R20 106Y
"""),
        "Advan A048": ("semi_slick", """
315/30R18 98Y
"""),
        "BluEarth-GT AE51": ("ete", """
195/65R15 91V
"""),
        "BluEarth-Es ES32": ("ete", """
175/65R14 82T
175/70R13 82T
"""),
        "Geolandar G055": ("ete", """
245/60R18 105H M+S
"""),
        "Geolandar A/T G015": ("4saisons", """
195/80R15 96H M+S 3PMSF
235/75R15 109H XL M+S 3PMSF
255/70R16 111H M+S 3PMSF
265/60R18 110H FR M+S 3PMSF
265/65R17 112H M+S 3PMSF
"""),
        "Geolandar A/T4 G018": ("4saisons", """
205/70R15 96H M+S 3PMSF
215/65R16 98H M+S 3PMSF
265/65R17 112T M+S 3PMSF
265/70R15 112T M+S 3PMSF
"""),
        "BluEarth-4S AW21": ("4saisons", """
205/55R16 91V M+S 3PMSF
215/50R19 93T M+S 3PMSF
215/65R16 98H M+S 3PMSF
"""),
        "BluEarth-Winter V906": ("hiver", """
205/55R16 91H WSW M+S 3PMSF
"""),
    },
    "TOYO": {
        "Proxes Sport": ("ete", """
225/45R18 95Y XL FR
"""),
        "Proxes Comfort": ("ete", """
175/65R14 82H
175/65R15 88H XL
185/55R16 87V XL
195/50R16 88V XL FR
195/55R16 91V XL
205/45R16 87W XL FR
"""),
        "Proxes TR1": ("ete", """
205/45R16 87W XL FR
205/55R16 91W FR
"""),
        "Proxes 4E": ("ete", """
195/45R17 85W XL FR
"""),
        "NanoEnergy Van": ("ete", """
225/60R16 111T C
"""),
        "Open Country A/T3": ("ete", """
215/70R16 100T M+S 3PMSF
225/70R16 103H M+S 3PMSF
225/75R15 102T M+S 3PMSF
245/70R16 111T XL M+S 3PMSF
"""),
        "Celsius AS2": ("4saisons", """
195/45R16 84V XL FR M+S 3PMSF
195/55R16 87H M+S 3PMSF
195/65R15 91H M+S 3PMSF
205/55R16 94V XL M+S 3PMSF
215/50R17 95W XL FR M+S 3PMSF
215/55R16 93V M+S 3PMSF
215/55R18 99V XL M+S 3PMSF
215/60R17 100V XL M+S 3PMSF
225/45R17 94W XL FR M+S 3PMSF
225/55R17 101W XL M+S 3PMSF
235/45R18 98Y XL M+S 3PMSF
235/55R18 104V XL M+S 3PMSF
"""),
        "Snowprox S954": ("hiver", """
245/35R18 92V XL FR M+S 3PMSF
"""),
    },
    "FALKEN": {
        "e.Ziex": ("ete", """
235/55R19 105V EV XL
"""),
        "Wildpeak A/T3WA": ("4saisons", """
215/65R16 98H M+S
"""),
        "EuroAll Season AS210": ("4saisons", """
155/70R13 75T M+S
205/55R16 91H M+S
"""),
        "EuroAll Season AS220": ("4saisons", """
185/65R15 92V XL M+S
195/45R16 84V XL FR M+S
195/50R15 82V FR M+S
195/50R16 88V XL FR M+S
195/55R16 91V XL M+S
195/65R15 91H M+S
205/45R17 88V XL FR M+S
205/55R16 91V M+S
205/55R17 95V XL M+S
205/60R16 96V XL M+S
215/45R16 90V XL FR M+S
215/55R16 97V XL M+S
215/55R17 98V XL M+S
215/60R17 100V XL M+S
215/65R16 102V XL M+S
225/40R18 92V XL M+S
"""),
        "HS02 Pro": ("hiver", """
235/55R18 104H + (Seat, Skoda, Volkswagen) XL M+S
"""),
        "EuroAll Season Van11": ("4saisons", """
195/75R16 110T C M+S
205/65R16 107T C M+S
215/60R16 103T C M+S
215/70R15 109S C M+S
225/65R16 112R C M+S
"""),
        "EuroWinter Van01": ("hiver", """
205/65R16 107T C M+S
215/65R16 109T C M+S
"""),
    },
    "MAXXIS": {
        "Premitra All Season AP2": ("4saisons", """
175/70R13 82T M+S 3PMSF
185/60R14 82H M+S 3PMSF
"""),
        "Premitra All Season AP3 SUV": ("4saisons", """
235/50R18 101W XL M+S 3PMSF
"""),
    },
    "NANKANG": {
        "Econex NA-1": ("ete", """
165/70R13 83T XL
185/55R15 82V
185/60R15 88H XL
185/65R15 92H XL
195/65R15 91V
205/55R16 94V XL
"""),
        "Sportnex AS-3EV": ("ete", """
235/45R18 98Y EV XL
"""),
        "Cross Season AW-6": ("4saisons", """
165/70R14 85T XL M+S 3PMSF
175/65R14 82H M+S 3PMSF
175/70R14 88T XL M+S 3PMSF
185/55R15 86H XL M+S 3PMSF
185/60R15 88H XL M+S
185/65R15 92H XL M+S
195/50R15 82V M+S 3PMSF
195/55R15 89V XL M+S
195/55R16 91V XL M+S 3PMSF
205/45R17 88V M+S 3PMSF
205/50R17 93V XL M+S 3PMSF
205/60R16 96V XL M+S
215/45R16 90V XL M+S
215/55R16 97V XL M+S
215/55R17 98W XL M+S 3PMSF
215/65R16 102V XL M+S 3PMSF
225/50R17 98V XL M+S 3PMSF
225/55R17 101V XL M+S 3PMSF
"""),
        "All Season N-607+": ("4saisons", """
165/60R15 81H XL M+S 3PMSF
"""),
        "All Season AW-8": ("4saisons", """
215/60R16 108T C M+S 3PMSF
"""),
        "Winter Activa SL-6": ("hiver", """
215/60R16 108T C M+S 3PMSF
"""),
    },
    "SAILUN": {
        "Atrezzo 4Seasons": ("4saisons", """
155/65R14 75T M+S 3PMSF
155/70R13 75T M+S 3PMSF
155/80R13 79T M+S 3PMSF
165/65R14 79T M+S 3PMSF
165/65R15 81T M+S 3PMSF
175/55R15 77T M+S 3PMSF
175/65R14 82T M+S 3PMSF
175/65R15 88H XL M+S 3PMSF
185/55R15 82H M+S 3PMSF
185/60R15 88H XL M+S 3PMSF
185/65R14 86T M+S 3PMSF
185/65R15 88T M+S 3PMSF
185/65R15 92H XL M+S
195/50R16 88V XL M+S 3PMSF
195/55R15 85H M+S 3PMSF
195/55R16 87V M+S 3PMSF
195/55R16 91V XL M+S 3PMSF
195/65R15 95T XL M+S
205/55R16 91H M+S 3PMSF
205/55R16 94V XL M+S 3PMSF
205/60R16 96V XL M+S 3PMSF
205/65R15 99V XL M+S 3PMSF
215/55R16 97V XL M+S 3PMSF
215/65R16 102V XL M+S 3PMSF
225/45R17 94W XL M+S 3PMSF
225/45R17 94Y XL M+S 3PMSF
225/55R16 99W XL M+S 3PMSF
"""),
        "Atrezzo 4Seasons Pro": ("4saisons", """
235/55R19 105V EV XL M+S 3PMSF
"""),
    },
    "PETLAS": {
        "Explero PT411 All Season": ("4saisons", """
265/65R17 112H M+S 3PMSF
"""),
    },
    "MINERVA": {
        "All Season Master": ("4saisons", """
175/60R16 86H XL M+S 3PMSF
215/40R18 89Y XL M+S 3PMSF
215/65R16 102V XL M+S 3PMSF
235/45R19 99Y XL M+S 3PMSF
235/45R20 100W XL M+S 3PMSF
245/35R19 93Y XL M+S 3PMSF
245/45R20 103V XL M+S 3PMSF
275/35R19 100Y XL M+S 3PMSF
275/40R20 106Y XL M+S 3PMSF
"""),
        "All Season Van Master": ("4saisons", """
175/65R14 90T C M+S 3PMSF
"""),
        "Frostrack HP": ("hiver", """
155/80R13 79T M+S 3PMSF
185/60R15 88T XL M+S 3PMSF
185/65R15 92T XL M+S 3PMSF
195/55R16 91V XL M+S 3PMSF
205/55R16 94H XL M+S
205/65R16 99H XL M+S 3PMSF
"""),
        "Frostrack UHP": ("hiver", """
205/55R16 91H M+S 3PMSF
215/45R16 90V XL M+S 3PMSF
215/65R17 99V M+S 3PMSF
225/40R18 92V XL M+S 3PMSF
225/55R19 99V M+S 3PMSF
235/50R20 104V XL M+S 3PMSF
235/55R20 105V XL M+S 3PMSF
275/45R20 110V XL M+S 3PMSF
"""),
        "Frostrack Van": ("hiver", """
175/65R14 90T C M+S 3PMSF
"""),
        "S220": ("hiver", """
255/50R19 107V XL M+S 3PMSF
255/60R17 106H M+S 3PMSF
"""),
    },
    "IMPERIAL": {
        "EcoSport 2": ("ete", """
235/35R20 92Y
"""),
        "AllSeason Driver": ("4saisons", """
195/55R16 87V M+S 3PMSF
195/55R18 93H XL M+S 3PMSF
195/60R18 96H XL M+S 3PMSF
215/60R17 96V M+S 3PMSF
245/50R18 104Y XL M+S 3PMSF
255/40R21 102W XL M+S 3PMSF
"""),
        "AS Driver 2": ("4saisons", """
195/55R16 87V M+S 3PMSF
"""),
        "SnowDragon HP": ("hiver", """
155/80R13 79T M+S 3PMSF
195/55R16 87H M+S 3PMSF
195/55R16 91V XL M+S 3PMSF
195/65R15 91H M+S 3PMSF
195/65R15 91T M+S 3PMSF
205/55R16 91V M+S 3PMSF
215/60R16 99H XL M+S 3PMSF
"""),
        "SnowDragon UHP": ("hiver", """
205/50R17 93V XL M+S 3PMSF
215/55R18 99V XL M+S 3PMSF
225/40R18 92V M+S 3PMSF
225/45R17 94V XL M+S 3PMSF
225/45R19 96V XL M+S 3PMSF
225/50R17 98V XL M+S 3PMSF
235/55R18 104V XL M+S 3PMSF
295/35R21 107V XL M+S 3PMSF
"""),
        "SnowDragon 3": ("hiver", """
235/50R18 101V XL M+S 3PMSF
"""),
        "SnowDragon 2": ("hiver", """
215/60R17 109T C M+S 3PMSF
"""),
        "SnowDragon Van": ("hiver", """
205/65R16 107R C M+S 3PMSF
215/65R16 109R C M+S 3PMSF
"""),
    },
}


def pneus_autres():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
