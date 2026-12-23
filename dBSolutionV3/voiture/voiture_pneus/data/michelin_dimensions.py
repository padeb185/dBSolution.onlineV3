# -*- coding: utf-8 -*-
"""
Référentiel pneus MICHELIN – complément « dimensions des variantes » (décembre 2026).

But : que chaque dimension de monte d'origine du référentiel véhicules (toutes marques, modèles, générations et
variantes : pneus avant / arrière des jantes d'origine, voiture_jantes/data/origine_*.py) trouve un pneu Michelin
du catalogue courant quand Michelin en propose un. Sur 434 dimensions de monte d'origine, 133 n'avaient aucun
pneu Michelin ; seules celles pour lesquelles la source cite une ligne Michelin sont ajoutées ici.

Source : « Pneumarkt Schweiz – Sommerreifen 2026 » (aperçu des prix indicatifs du marché suisse, mars 2026 :
https://a.storyblok.com/f/332646/x/2aa6f6dc6e/pm_pneupaket_sommer26.pdf), lignes Michelin (indice de charge,
indice de vitesse, gamme, marquages), consultée le 23 décembre 2026. Format identique à michelin.py.
« E Primacy » = e.Primacy ; « (Y) » = indice au-delà de 300 km/h (ZR) ; LR = Land Rover ; MO1 = Mercedes-AMG ;
N4 = Porsche. Type repris de la rubrique de la source (tourisme été ; 4x4 « été et toutes saisons » : CrossClimate
en 4 saisons, les autres en été).
LTX Trail et Primacy A/S passés en 4 saisons le 23/12/2026 : classés « All-Season » par Michelin Canada
(michelin.ca/en/auto/tires/michelin-ltx-trail, …/michelin-primacy-a-s) ; le site Michelin Moyen-Orient classe le LTX Trail en été.
Les autres dimensions manquantes (13 pouces anciens, tailles nord-américaines 70 / 75, etc.) n'ont pas de ligne
Michelin dans cette source : non saisies.

Lot 2 – tailles nord-américaines (pick-up et SUV), pneus tourisme « P-metric » seulement (versions LT non reprises) :
Defender LTX M/S 2 d'après le tableau des dimensions de tiresize.com (tires/Michelin/Defender-LTX-MS2.htm) ;
Defender LTX M/S d'après le catalogue du distributeur tires-easy.com (michelin-tires/s/defender-ltx-m-s), qui les
classe « Highway All Season » (d'où le type 4 saisons). Consultés le 23 décembre 2026. Sources secondaires : À vérifier.
"""
from .michelin import construire

GAMMES = {
    "Primacy 4+": ("ete", """
245/70R16 111H XL
"""),
    "e.Primacy": ("ete", """
175/60R19 86Q
175/55R20 89Q XL
"""),
    "Pilot Sport 4": ("ete", """
255/45R17 (98Y)
"""),
    "Primacy A/S": ("4saisons", """
275/55R20 117W LR (Land Rover) XL
"""),
    "Pilot Sport 3": ("ete", """
285/35R18 (101Y) MO1 (AMG, Mercedes-Benz) XL
"""),
    "Pilot Super Sport": ("ete", """
285/35R18 (101Y) MO1 (AMG, Mercedes-Benz) XL
"""),
    "Pilot Sport PS2": ("ete", """
315/30R18 (98Y) N4 (Porsche)
"""),
    "Latitude Cross": ("ete", """
225/75R15 102T
255/70R15 108H
"""),
    "LTX Trail": ("4saisons", """
265/70R18 116S
"""),
    "Defender LTX M/S 2": ("4saisons", """
255/70R16 115T XL
265/70R16 116T XL
245/70R17 114T XL
245/75R17 116T XL
255/70R17 116T XL
255/75R17 116T XL
265/70R17 116T XL
245/75R18 115T XL
265/65R18 116T XL
275/65R18 116T
285/65R18 116T XL
245/60R20 111H XL
265/60R20 115H XL
275/65R20 116H XL
275/55R21 116H XL
"""),
    "Defender LTX M/S": ("4saisons", """
235/70R16 109T
235/70R17 109T XL
275/70R16 114H
"""),
    "CrossClimate 2 A/W": ("4saisons", """
255/65R18 111H
245/55R18 103V
"""),
}


def pneus_michelin_dimensions():
    return construire("MICHELIN", GAMMES)
