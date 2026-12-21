# -*- coding: utf-8 -*-
"""
Toyota — « SourceBook » officiels de Toyota Motor North America (formation des vendeurs, engage.toyota.com), tableaux
« Exterior Color (paint code) / Interior Color » de chaque millésime US, relus en décembre 2026 :
RAV4 2020-2025, Corolla (berline) 2021-2025, Camry 2020-2022, 2024 et 2025, Prius 2023-2025, Highlander 2021-2025,
bZ4X 2023. Les SourceBooks des autres modèles ou millésimes ne sont pas publiés à ces adresses.
Correspondance avec le référentiel (modèles européens) : RAV4 → XA50 ; Corolla → E210 ; Camry 2020-2024 → XV70, 2025 →
XV80 ; Prius → XW60 ; Highlander → XU70 ; bZ4X 2023 → XEAM10 phase 1. La disponibilité d'une teinte suit l'offre
nord-américaine (le code peinture Toyota est le même dans le monde, l'offre par marché diffère).
Un même code publié sous plusieurs noms selon les années (ex. 040 Super White / White / Ice Cap) : nom le plus récent,
les autres en « autres noms ». Codes bicolores (toit d'une autre teinte) : teinte « autre / bicolore ».
Finition : déduite du nom (Pearl, Mica → nacrée ; Metallic → métallisée) ; nom sans indication → « non précisée ».
Teinte : classement CarsCosts d'après le nom officiel ; « autre » quand le nom ne permet pas de classer.
"""
from . import Cible, Couleur

URL = "https://engage.toyota.com/static/sourcebooks/{annee}_{slug}_en_SourceBook.pdf"

# groupe : (slug du SourceBook, {millésime: cible})
GROUPES = {
    "rav4": ("rav4", {a: Cible("RAV4", "XA50") for a in range(2019, 2026)}),
    "corolla": ("corolla", {a: Cible("Corolla", "E210") for a in range(2020, 2026)}),
    "camry": ("camry", {**{a: Cible("Camry", "XV70") for a in range(2018, 2025)}, 2025: Cible("Camry", "XV80")}),
    "prius": ("prius", {a: Cible("Prius", "XW60") for a in range(2023, 2026)}),
    "highlander": ("highlander", {a: Cible("Highlander", "XU70") for a in range(2020, 2026)}),
    "bz4x": ("bz4x", {2023: Cible("bZ4X", "XEAM10", "1")}),
}

SOURCEBOOKS = {
    "rav4": {
        2020: "040 1D6 1G3 218 3T3 8W9 8X8 6X3 070 2QJ 2QY 2QZ 2RA 2QU 2QV 2QW 2QX",
        2021: "040 1D6 1G3 218 3T3 8W9 6X3 8X8 070 2QU 2QV 2QW 2QX 2QJ 2QY 2QZ 2RA",
        2022: "040 1D6 1G3 218 3T3 6X3 2QU 8X8 070 8W2 2QX 2TU 2QJ 2QY 2QZ 2VV",
        2023: "040 1D6 1G3 218 3T3 6X3 2QU 8X8 089 8W2 2PS 2QY 2QZ 2QX 2VV 2TU",
        2024: "040 1D6 1G3 218 3T3 8X8 089 6V7 M30 2UE 8W2 2QX 2TU 2PS 2QZ 2QY 2VV",
        2025: "040 1D6 1G3 218 3T3 8X8 2UE M30 089 8W2 2PS 2QZ 2QY 2VV",
    },
    "corolla": {
        2021: "040 1F7 1K3 209 070 3R3 8X8 8W7 2KR 2KS 2NR 2NU 2TT 2UP 2UQ 2QS",
        2022: "040 1F7 1K3 209 089 3T3 8X8 2NR 2QS 8W7 2PU 2KS 2PN 2TT 2UP 2UQ",
        2023: "040 089 1F7 1K3 1L7 218 3T3 8X8 2PS 2RA 2UE 2UF 2YC 2YD 2YE",
        2024: "040 089 1F7 1K3 1L7 218 3T3 8X8 2PS 2RA 2UE 2UF 2YC 2YD 2YE",
        2025: "040 089 1F7 1K3 1L7 218 3T3 8X8 2PS 2RA 2UE 2UF 2YC 2YD 2YE",
    },
    "camry": {
        2020: "040 1H1 1J9 218 221 3T3 4X7 8T7 3U5 089 2PS 2PT 2QQ 2SC",
        2021: "040 1H1 1J9 218 221 3T3 8X8 3U5 089 2PS 2PT 2SC 2UZ",
        2022: "040 1H1 1J9 1K6 218 3T3 8X8 3U5 089 2PS 2PT 2SC 2VV",
        2024: "040 1H1 1J9 218 8Q4 3U5 1K6 8W2 089 1L7 2PS 2PT 2SC 2YE",
        2025: "040 1L7 1J9 218 8Q4 3U5 795 1L5 089 2SC 2PS 2YJ M04",
    },
    "prius": {
        2023: "089 1L0 1M2 218 3U5 8Q4",
        2024: "089 1L0 1M2 218 3U5 8Q4",
        2025: "089 1L0 1M2 218 3U5 8Q4 5C5",
    },
    "highlander": {
        2021: "070 1G3 1J9 218 4X9 8X8 1K5 3T3",
        2022: "089 1G3 1J9 218 4X9 8X8 1K5 3T3 1H5",
        2023: "089 1G3 1J9 218 6X5 8X8 1K5 3T3 1H5",
        2024: "089 1G3 1J9 1K5 218 3T3 6X5 8X8 1H5",
        2025: "089 1G3 1J9 218 3T3 6X5 8X8 1L5 1H5",
    },
    "bz4x": {
        2023: "089 3U5 202 1J6 1L5 2MR 2TB 2VP 2WC",
    },
}

# code : (nom officiel le plus récent, autres noms publiés, teinte CarsCosts)
NOMS = {
    "040": ("Ice Cap", "Super White, White", "blanc"),
    "070": ("Blizzard Pearl", "", "blanc_nacre"),
    "089": ("Wind Chill Pearl", "Windchill Pearl", "blanc_nacre"),
    "1D6": ("Silver Sky Metallic", "", "argent"),
    "1F7": ("Classic Silver Metallic", "", "argent"),
    "1J9": ("Celestial Silver Metallic", "", "argent"),
    "1J6": ("Elemental Silver", "", "argent"),
    "1G3": ("Magnetic Gray Metallic", "", "gris_anthracite"),
    "1H1": ("Predawn Gray Mica", "", "gris"),
    "1M2": ("Guardian Gray", "", "gris"),
    "1K3": ("Celestite", "Celestite Gray", "gris"),
    "1L7": ("Underground", "Underground Gray", "gris"),
    "1H5": ("Cement", "", "gris"),
    "218": ("Midnight Black Metallic", "", "noir"),
    "209": ("Black Sand Pearl", "", "noir"),
    "202": ("Black", "", "noir"),
    "8W9": ("Blue Flame", "", "bleu"),
    "8W2": ("Cavalry Blue", "", "bleu"),
    "8W7": ("Blue Crush Metallic", "", "bleu"),
    "8T7": ("Blue Streak Metallic", "", "bleu"),
    "8Q4": ("Reservoir Blue", "", "bleu"),
    "8X8": ("Blueprint", "", "bleu_fonce"),
    "221": ("Galactic Aqua Mica", "", "turquoise"),
    "6V7": ("Army Green", "", "vert_olive"),
    "3T3": ("Ruby Flare Pearl", "", "rouge_fonce"),
    "3R3": ("Barcelona Red Metallic", "", "rouge"),
    "3U5": ("Supersonic Red", "", "rouge"),
    "4X7": ("Brownstone", "", "marron"),
    "6X3": ("Lunar Rock", "", "autre"),
    "1K6": ("Ice Edge", "", "autre"),
    "1L0": ("Cutting Edge", "", "autre"),
    "1L5": ("Heavy Metal", "", "autre"),
    "1K5": ("Moon Dust", "", "autre"),
    "6X5": ("Cypress", "", "autre"),
    "4X9": ("Opulent Amber", "", "autre"),
    "5C5": ("Karashi", "", "autre"),
    "795": ("Ocean Gem", "", "autre"),
    # bicolores : toit Midnight Black Metallic
    "2PS": ("Wind Chill Pearl w/ Midnight Black Metallic Roof", "", "autre"),
    "2PT": ("Celestial Silver Metallic w/ Midnight Black Roof", "", "autre"),
    "2QJ": ("Blizzard Pearl w/ Midnight Black Metallic Roof", "", "autre"),
    "2QQ": ("Blue Streak Metallic / Midnight Black Metallic", "", "autre"),
    "2QY": ("Silver Sky Metallic w/ Midnight Black Metallic Roof", "", "autre"),
    "2QZ": ("Magnetic Gray Metallic w/ Midnight Black Metallic Roof", "", "autre"),
    "2RA": ("Blueprint w/ Midnight Black Metallic Roof", "", "autre"),
    "2SC": ("Supersonic Red w/ Midnight Black Roof", "", "autre"),
    "2UE": ("Ice Cap w/ Midnight Black Metallic Roof", "", "autre"),
    "2UF": ("Classic Silver Metallic w/ Midnight Black Metallic Roof", "", "autre"),
    "2UZ": ("Ice Edge w/ Midnight Black Roof", "", "autre"),
    "2VV": ("Cavalry Blue / Midnight Black Metallic Roof", "", "autre"),
    "2YC": ("Celestite w/ Midnight Black Metallic Roof", "Celestite Gray w/ Midnight Black Metallic Roof", "autre"),
    "2YD": ("Ruby Flare Pearl w/ Midnight Black Metallic Roof", "", "autre"),
    "2YE": ("Underground w/ Midnight Black Metallic Roof", "Underground Gray w/ Midnight Black Roof", "autre"),
    "2YJ": ("Heavy Metal w/ Midnight Black Metallic Roof", "", "autre"),
    "M04": ("Ocean Gem with Midnight Black Metallic Roof", "", "autre"),
    "M30": ("Army Green / Midnight Black Metallic Roof", "", "autre"),
    # bicolores : toit Ice Edge
    "2QU": ("Lunar Rock w/ Ice Edge Roof", "", "autre"),
    "2QV": ("Blue Flame w/ Ice Edge Roof", "", "autre"),
    "2QW": ("Midnight Black Metallic w/ Ice Edge Roof", "", "autre"),
    "2QX": ("Magnetic Gray Metallic w/ Ice Edge Roof", "", "autre"),
    "2TU": ("Cavalry Blue / Ice Edge Roof", "", "autre"),
    # bicolores : toit Black Sand Pearl (Corolla 2021-2022)
    "2KR": ("Blizzard Pearl w/ Black Sand Pearl Roof", "", "autre"),
    "2KS": ("Classic Silver Metallic w/ Black Sand Pearl Roof", "", "autre"),
    "2NR": ("White w/ Black Sand Pearl Roof", "Super White w/ Black Sand Pearl Roof", "autre"),
    "2NU": ("Barcelona Red Metallic w/ Black Sand Pearl Roof", "", "autre"),
    "2PN": ("Ruby Flare Pearl w/ Black Sand Pearl Roof", "", "autre"),
    "2PU": ("Wind Chill Pearl w/ Black Sand Pearl Roof", "", "autre"),
    "2QS": ("Cement w/ Black Sand Pearl Roof", "", "autre"),
    "2TT": ("Blue Crush Metallic w/ Black Sand Pearl Roof", "", "autre"),
    "2UP": ("Celestite Gray w/ Black Sand Pearl Roof", "", "autre"),
    "2UQ": ("Blueprint w/ Black Sand Pearl Roof", "", "autre"),
    # bicolores : toit noir (bZ4X)
    "2MR": ("Elemental Silver w/ Black Roof", "", "autre"),
    "2TB": ("Supersonic Red w/ Black Roof", "", "autre"),
    "2VP": ("Wind Chill Pearl w/ Black Roof", "Windchill Pearl w/ Black Roof", "autre"),
    "2WC": ("Heavy Metal w/ Black Roof", "", "autre"),
}

BICOLORES_COROLLA = {"2KR", "2KS", "2NR", "2NU", "2PN", "2PU", "2QS", "2TT", "2UP", "2UQ",
                     "2PS", "2RA", "2UE", "2UF", "2YC", "2YD", "2YE"}


def finition(nom):
    n = nom.lower().split(" w/ ")[0].split(" with ")[0].split(" / ")[0]
    if "pearl" in n or "mica" in n:
        return "nacree"
    if "metallic" in n:
        return "metallisee"
    return "non_precisee"


def _construire():
    """Une fiche par (groupe, cible, code) : années = premier et dernier millésime US où le code figure."""
    vus = {}
    for groupe, millesimes in SOURCEBOOKS.items():
        slug, cibles = GROUPES[groupe]
        for annee, codes in sorted(millesimes.items()):
            cible = cibles[annee]
            for code in codes.split():
                e = vus.setdefault((groupe, cible.modele, cible.generation, code), {"annees": [], "cible": cible})
                if annee not in e["annees"]:
                    e["annees"].append(annee)
    res = []
    for (groupe, _m, _g, code), e in sorted(vus.items()):
        nom, autres, teinte = NOMS[code]
        annees = sorted(e["annees"])
        a_verifier = []
        if groupe == "corolla" and code in BICOLORES_COROLLA:
            a_verifier.append("Teinte bicolore listée dans le SourceBook de la Corolla berline : disponibilité selon "
                              "la carrosserie (berline, Corolla Hatchback) à vérifier.")
        res.append(Couleur("Toyota", code, nom, teinte, finition(nom), [e["cible"]],
                           URL.format(annee=annees[-1], slug=GROUPES[groupe][0]),
                           annees=(annees[0], annees[-1]), autres_noms=autres,
                           remarques="Millésimes US cités : " + ", ".join(str(a) for a in annees) + ".",
                           a_verifier=a_verifier))
    return res


COULEURS = _construire()

# --- Brochures Toyota (GB), copies publiées par xr793.com : code couleur Toyota à 3 caractères ---
_FT = {"U": "unie", "M": "metallisee", "N": "nacree", "?": "non_precisee"}
_TXR = "https://xr793.com/wp-content/uploads/2022/12/{}"
_PAIR = "Code apparié d'après la même teinte dans la brochure Auris 2011 (appariement peu lisible ici)."
LISTES_TO_UK = {
    "avensis_t270": ([Cible("Avensis", "T270", "1")], "2010-Toyota-Avensis-UK.pdf", "Brochure Toyota Avensis UK, 2010", 2010, [
        ("1G3", "Decuma Grey", "gris_anthracite", "M", ""), ("1G6", "Aspen Grey", "gris", "M", ""), ("1F7", "Tyrol Silver", "argent", "M", ""),
        ("040", "Pure White", "blanc", "U", "Non marquée métallisée."), ("209", "Eclipse Black", "noir", "M", ""), ("8U5", "Tungsten Blue", "bleu", "M", ""),
        ("8S6", "Dark Blue", "bleu_fonce", "M", ""),
    ]),
    "auris_e150_2": ([Cible("Auris", "E150", "2")], "2011-Toyota-Auris-UK.pdf", "Brochure Toyota Auris UK, 2011", 2011, [
        ("040", "Pure White", "blanc", "U", "Non marquée métallisée. Edition, Colour Collection, TR, SR."),
        ("8S6", "Dark Blue", "bleu_fonce", "M", "Edition, Colour Collection, TR."), ("1H2", "Deep Titanium", "gris_anthracite", "M", "Colour Collection, TR, SR."),
        ("8T7", "Island Blue", "bleu", "M", ""), ("1F7", "Tyrol Silver", "argent", "M", ""), ("209", "Eclipse Black", "noir", "M", "Colour Collection, TR, SR."),
        ("3R3", "Vermillion Red", "rouge", "M", "Colour Collection, TR."), ("1G3", "Decuma Grey", "gris_anthracite", "M", "Colour Collection, TR, SR."),
        ("8S1", "Ixion Blue", "bleu_fonce", "M", "Colour Collection, TR."),
    ]),
    "auris_e180_1": ([Cible("Auris", "E180", "1")], "2013-Toyota-New-Auris-UK.pdf", "E-brochure nouvelle Toyota Auris UK, fin 2012", 2012, [
        ("8T7", "Island Blue", "bleu", "M", _PAIR), ("", "Avant Garde Bronze", "bronze", "M", "Code non lisible."), ("3R3", "Vermillion Red", "rouge", "M", _PAIR),
        ("1H2", "Deep Titanium", "gris_anthracite", "M", _PAIR), ("1F7", "Tyrol Silver", "argent", "M", _PAIR), ("209", "Eclipse Black", "noir", "M", _PAIR),
        ("1G6", "Aspen Grey", "gris", "M", "Code apparié d'après la brochure Avensis 2010."), ("", "Zenith Blue", "bleu_fonce", "M", "Code non imprimé."),
        ("040", "Pure White", "blanc", "U", "Non marquée métallisée."), ("070", "White Pearl", "blanc_nacre", "N", "Auris Hybrid seulement."),
    ]),
    "aygo_ab10_1": ([Cible("Aygo", "AB10", "1")], "2008-Toyota-Range-UK.pdf", "Brochure gamme Toyota UK, 2008 (aussi gamme 2005) ; sans code", 2008, [
        ("", "Chilli Red", "rouge", "U", "Teinte de l'Aygo de base."), ("", "Ice Blue", "bleu_clair", "M", "Aygo+."),
        ("", "Carbon Quartz", "gris_anthracite", "M", "Aygo+."), ("", "Crystal Silver", "argent", "M", "Aygo+ ; citée en 2008, pas en 2005."),
    ]),
}
COULEURS += [
    Couleur("Toyota", code, nom, teinte, _FT[f], cibles, _TXR.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Toyota GB ; copie publiée par xr793.com) ; noms anglais.", rem) if x))
    for cle, (cibles, fichier, libelle, annee, lignes) in LISTES_TO_UK.items() for code, nom, teinte, f, rem in lignes
]

# --- Verso-S P120 : e-brochure Toyota UK, janvier 2011 (édition GBNGV-0111B-VS ; copie publiée par xr793.com) ---
_VS = "https://xr793.com/wp-content/uploads/2022/12/2011-Toyota-Verso-UK.pdf"
COULEURS += [
    Couleur("Toyota", code, nom, teinte, fin, [Cible("Verso-S", "P120", "1")], _VS, annees=(2011, None),
            remarques="E-brochure Toyota Verso-S UK, janvier 2011, édition GBNGV-0111B-VS (copie publiée par xr793.com)."
                      + (" Finition non signalée dans la brochure (sans astérisque : probablement unie)." if fin == "non_precisee" else ""))
    for code, nom, teinte, fin in [
        ("070", "White Pearl", "blanc_nacre", "nacree"), ("1G3", "Decuma Grey", "gris", "metallisee"),
        ("209", "Eclipse Black", "noir", "metallisee"), ("040", "Pure White", "blanc", "non_precisee"),
        ("8S7", "Sintra Blue", "bleu", "metallisee"), ("8V9", "Satin Blue", "bleu_clair", "metallisee"),
        ("9AH", "Deep Amethyst", "violet", "metallisee"), ("1F7", "Tyrol Silver", "argent", "metallisee"),
        ("3P0", "Chilli Red", "rouge", "non_precisee"),
    ]
]
