# -*- coding: utf-8 -*-
"""
Porsche — palettes extérieures du configurateur officiel (configurator.porsche.com, marché en-PH où la gamme 718 reste
configurable ; millésime 2025), relevées le 14/12/2026. Le configurateur donne pour chaque teinte son CODE D'OPTION
Porsche (ex. « 0Q » pour White), qui figure aussi sur l'étiquette des options du véhicule ; le code peinture du
fabricant (ex. C9A) peut être différent. Catégories : Standard Colour (unie), Metallic Colour, Special Colour.
718 Boxster / Cayman (dont S, T, GTS 4.0, Style Edition) : même palette de 16 teintes. GT4 RS et Spyder RS : palette
réduite (9 et 10 teintes). GT4 et Spyder (non RS) ne sont plus configurables : non couverts.
Années : palette du millésime 2025 ; disponibilité les années précédentes non vérifiée (pas de filtre par années).
"""
from . import Cible, Couleur

CONFIG = "https://configurator.porsche.com/en-PH/mode/model/"
S, M, X = "Standard Colour", "Metallic Colour", "Special Colour"

TEINTES = {
    "White": "blanc", "Black": "noir", "Guards Red": "rouge", "Racing Yellow": "jaune",
    "Jet Black Metallic": "noir", "Vanadium Grey Metallic": "gris_anthracite", "GT Silver Metallic": "argent",
    "Agate Grey Metallic": "gris", "Gentian Blue Metallic": "bleu_fonce", "Aventurine Green Metallic": "vert_bouteille",
    "Ice Grey Metallic": "gris_clair", "Carmine Red": "rouge", "Arctic Grey": "gris_clair", "Ruby Star Neo": "rose",
    "Shark Blue": "bleu", "Crayon": "gris_clair",
}

_718 = {S: [("0Q", "White"), ("A1", "Black"), ("G1", "Guards Red"), ("P3", "Racing Yellow")],
        M: [("2T", "Jet Black Metallic"), ("1H", "Vanadium Grey Metallic"), ("U2", "GT Silver Metallic"),
            ("N0", "Agate Grey Metallic"), ("1A", "Gentian Blue Metallic"), ("U4", "Aventurine Green Metallic")],
        X: [("G7", "Ice Grey Metallic"), ("0L", "Carmine Red"), ("U0", "Arctic Grey"), ("N2", "Ruby Star Neo"),
            ("D7", "Shark Blue"), ("3H", "Crayon")]}
_RS = {S: _718[S], X: [("U2", "GT Silver Metallic"), ("U0", "Arctic Grey"), ("N2", "Ruby Star Neo"),
                       ("D7", "Shark Blue"), ("1A", "Gentian Blue Metallic")]}

PALETTES = [
    ([Cible("718 Cayman", "982c", exclure=r"GT4|Spyder"), Cible("718 Boxster", "982", exclure=r"GT4|Spyder")],
     CONFIG + "982120", "718 Cayman / Boxster (S, T, GTS 4.0, Style Edition)", _718),
    ([Cible("718 Cayman", "982c", variantes=r"GT4 RS")], CONFIG + "982850", "718 Cayman GT4 RS", _RS),
    ([Cible("718 Boxster", "982", variantes=r"Spyder RS")], CONFIG + "982890", "718 Spyder RS",
     {S: _718[S], M: [("1H", "Vanadium Grey Metallic")], X: _RS[X]}),
]


def _construire():
    res = []
    for cibles, source, libelle, groupes in PALETTES:
        for categorie, teintes in groupes.items():
            for code, nom in teintes:
                res.append(Couleur(
                    marque="Porsche", code=code, nom=nom, teinte=TEINTES[nom],
                    finition="metallisee" if "Metallic" in nom else "unie", cibles=cibles, source=source,
                    remarques=(f"Configurateur Porsche (millésime 2025), {libelle} ; {categorie}. Code d'option Porsche "
                               "(étiquette des options) ; le code peinture du fabricant peut différer."),
                ))
    return res


COULEURS = _construire()
