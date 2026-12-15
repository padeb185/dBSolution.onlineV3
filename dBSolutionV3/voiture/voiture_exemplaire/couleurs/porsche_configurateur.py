# -*- coding: utf-8 -*-
"""
Porsche — palettes extérieures du configurateur officiel (configurator.porsche.com, marché en-PH où la gamme 718 reste
configurable ; millésime 2025), relevées le 14/12/2026. Le configurateur donne pour chaque teinte son CODE D'OPTION
Porsche (ex. « 0Q » pour White), qui figure aussi sur l'étiquette des options du véhicule ; le code peinture du
fabricant (ex. C9A) peut être différent. Catégories : Standard Colour (unie), Metallic Colour, Special Colour.
718 Boxster / Cayman (dont S, T, GTS 4.0, Style Edition) : même palette de 16 teintes. GT4 RS et Spyder RS : palette
réduite (9 et 10 teintes). GT4 et Spyder (non RS) ne sont plus configurables : non couverts.
Années : palette du millésime 2025 ; disponibilité les années précédentes non vérifiée (pas de filtre par années).
911 (992) phase 2 : configurateur en-GB (relevé le 14/12/2026), palette en quatre « mondes de couleurs » : Contrasts,
Shades, Dreams, Legends. Relevé sur Carrera GTS / 4 GTS / Targa 4 GTS / Turbo S (17 teintes), Carrera T (16, sans
Carmine Red), GT3 et GT3 Touring (12), GT3 S/C (9), Spirit 70 (3, dont Olive Neo exclusive). Carrera, Carrera 4, Targa 4, Carrera S et 4S n'étaient pas configurables au
relevé : la palette des GTS leur est appliquée, marquée « à vérifier ». 911 GT3 RS (992, phase 1) : configurateur en-PH.
"""
from . import Cible, Couleur

CONFIG = "https://configurator.porsche.com/en-PH/mode/model/"
S, M, X = "Standard Colour", "Metallic Colour", "Special Colour"

TEINTES = {
    "White": "blanc", "Black": "noir", "Guards Red": "rouge", "Racing Yellow": "jaune",
    "Jet Black Metallic": "noir", "Vanadium Grey Metallic": "gris_anthracite", "GT Silver Metallic": "argent",
    "Agate Grey Metallic": "gris", "Gentian Blue Metallic": "bleu_fonce", "Aventurine Green Metallic": "vert_bouteille",
    "Ice Grey Metallic": "gris_clair", "Carmine Red": "rouge", "Arctic Grey": "gris_clair", "Ruby Star Neo": "rose",
    "Shark Blue": "bleu", "Crayon": "gris_clair", "Cartagena Yellow Metallic": "jaune", "Provence": "violet",
    "Lugano Blue": "bleu_clair", "Oak Green Metallic Neo": "vert_bouteille", "Shade Green Metallic": "vert_bouteille",
    "Slate Grey Neo": "gris", "Olive Neo": "vert_olive",
}

_718 = {S: [("0Q", "White"), ("A1", "Black"), ("G1", "Guards Red"), ("P3", "Racing Yellow")],
        M: [("2T", "Jet Black Metallic"), ("1H", "Vanadium Grey Metallic"), ("U2", "GT Silver Metallic"),
            ("N0", "Agate Grey Metallic"), ("1A", "Gentian Blue Metallic"), ("U4", "Aventurine Green Metallic")],
        X: [("G7", "Ice Grey Metallic"), ("0L", "Carmine Red"), ("U0", "Arctic Grey"), ("N2", "Ruby Star Neo"),
            ("D7", "Shark Blue"), ("3H", "Crayon")]}
_RS = {S: _718[S], X: [("U2", "GT Silver Metallic"), ("U0", "Arctic Grey"), ("N2", "Ruby Star Neo"),
                       ("D7", "Shark Blue"), ("1A", "Gentian Blue Metallic")]}

CONFIG_GB = "https://configurator.porsche.com/en-GB/mode/model/"
C, SH, D, L = "Contrasts", "Shades", "Dreams", "Legends"
_992 = {C: [("0Q", "White"), ("A1", "Black")],
        SH: [("2T", "Jet Black Metallic"), ("1H", "Vanadium Grey Metallic"), ("U2", "GT Silver Metallic"),
             ("G7", "Ice Grey Metallic")],
        D: [("G1", "Guards Red"), ("1A", "Gentian Blue Metallic"), ("0L", "Carmine Red"),
            ("D9", "Cartagena Yellow Metallic"), ("6M", "Provence"), ("O1", "Lugano Blue")],
        L: [("N4", "Oak Green Metallic Neo"), ("U4", "Aventurine Green Metallic"), ("G9", "Shade Green Metallic"),
            ("2M", "Slate Grey Neo"), ("3H", "Crayon")]}
_992_T = {**_992, D: [x for x in _992[D] if x[0] != "0L"]}
_992_GT3 = {C: _992[C], SH: _992[SH], D: [("G1", "Guards Red"), ("1A", "Gentian Blue Metallic"),
                                          ("D9", "Cartagena Yellow Metallic"), ("O1", "Lugano Blue")],
            L: [("N4", "Oak Green Metallic Neo"), ("2M", "Slate Grey Neo")]}
DOUTE_992 = ["Palette relevée sur les Carrera GTS / Turbo S : Carrera, Carrera 4, Targa 4, Carrera S et 4S "
             "n'étaient pas configurables au relevé."]

PALETTES = [
    ([Cible("718 Cayman", "982c", exclure=r"GT4|Spyder"), Cible("718 Boxster", "982", exclure=r"GT4|Spyder")],
     CONFIG + "982120", "718 Cayman / Boxster (S, T, GTS 4.0, Style Edition)", _718),
    ([Cible("718 Cayman", "982c", variantes=r"GT4 RS")], CONFIG + "982850", "718 Cayman GT4 RS", _RS),
    ([Cible("718 Boxster", "982", variantes=r"Spyder RS")], CONFIG + "982890", "718 Spyder RS",
     {S: _718[S], M: [("1H", "Vanadium Grey Metallic")], X: _RS[X]}),
    ([Cible("911", "992", phase="2", variantes=r"GTS|Turbo")], CONFIG_GB + "992142",
     "911 (992.2) Carrera GTS, Carrera 4 GTS, Targa 4 GTS, Turbo S", _992),
    ([Cible("911", "992", phase="2", variantes=r"Carrera T")], CONFIG_GB + "992182", "911 (992.2) Carrera T", _992_T),
    ([Cible("911", "992", phase="2", variantes=r"GT3(?! S/C)")], CONFIG_GB + "992812", "911 (992.2) GT3 / GT3 Touring", _992_GT3),
    ([Cible("911", "992", phase="2", variantes=r"GT3 S/C")], CONFIG_GB + "992892", "911 (992.2) GT3 S/C",
     {C: _992[C], SH: [("U2", "GT Silver Metallic"), ("G7", "Ice Grey Metallic")],
      D: [("G1", "Guards Red"), ("1A", "Gentian Blue Metallic"), ("O1", "Lugano Blue")],
      L: [("N4", "Oak Green Metallic Neo"), ("2M", "Slate Grey Neo")]}),
    ([Cible("911", "992", phase="2", variantes=r"Spirit 70")], CONFIG_GB + "992352", "911 Spirit 70 (série limitée)",
     {C: [("T0", "Olive Neo"), ("A1", "Black")], SH: [("U2", "GT Silver Metallic")]}),
    ([Cible("911", "992", phase="2", exclure=r"GTS|Turbo|Carrera T|GT3|Spirit")], CONFIG_GB + "992142",
     "911 (992.2) Carrera, Carrera 4, Targa 4, Carrera S, Carrera 4S (palette des GTS)", _992, DOUTE_992),
    ([Cible("911", "992", phase="1", variantes=r"GT3 RS")], CONFIG + "992850", "911 (992) GT3 RS",
     {S: [("0Q", "White"), ("A1", "Black"), ("G1", "Guards Red")],
      X: [("U2", "GT Silver Metallic"), ("G7", "Ice Grey Metallic"), ("U0", "Arctic Grey")]}),
]


def _construire():
    res = []
    for cibles, source, libelle, groupes, *doutes in PALETTES:
        for categorie, teintes in groupes.items():
            for code, nom in teintes:
                res.append(Couleur(
                    marque="Porsche", code=code, nom=nom, teinte=TEINTES[nom],
                    finition="metallisee" if "Metallic" in nom else ("speciale" if nom.endswith("Neo") else "unie"), cibles=cibles, source=source,
                    remarques=(f"Configurateur Porsche, {libelle} ; {categorie}. Code d'option Porsche "
                               "(étiquette des options) ; le code peinture du fabricant peut différer."),
                    a_verifier=list(doutes[0]) if doutes else [],
                ))
    return res


COULEURS = _construire()
