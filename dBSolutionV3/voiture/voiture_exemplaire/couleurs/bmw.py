# -*- coding: utf-8 -*-
"""
BMW — listes de prix officielles de BMW Austria (bmw.at, « Preisliste », Preisstand 11/2026 et 12/2026), section des
peintures extérieures : code à trois caractères et désignation allemande (« uni », « metallic », BMW Individual).
Relues en décembre 2026 (X4 : Preisstand 08/2025 ; Z4 : 01/2026). Le code générique 490 « BMW Individual Lackierung » (peinture sur demande) n'est pas repris.
Rapprochement avec le référentiel :
  • 1er → Série 1 F70 ; X1 → X1 U11 ; X3 → X3 G45 ; 5er Limousine → Série 5 et i5 G60 ; X5 (avec iX5) → X5 et iX5 G65 ;
  • 2er Gran Coupé (nouvelle génération F74, absente du référentiel) → Série 2 F44 « Gran Coupé » : à vérifier ;
  • 3er Limousine 11/2026 → Série 3 G20 phase 2 : génération à vérifier (teintes nouvelles en 2026) ;
  • 3er Touring → Série 3 G20 phase 2 ; 4er Coupé, Gran Coupé et Cabrio → Série 4 G22 ; 5er Touring → Série 5 et
    i5 G60 ; 7er (avec i7) → Série 7 et i7 G70 ; i4 → i4 G26 phase 2 ; fichier « iX1 » (liste iX 03/2022) → iX I20
    phase 1 ; X4 → X4 G02 phase 2 ; Z4 → Z4 G29 ; XM → XM G09. Les versions M (M2, M3, M4, M5) figurent dans
    certaines listes mais ne sont pas rattachées aux modèles M du référentiel.
Une teinte donnée par plusieurs listes pour les mêmes cibles n'est inscrite qu'une fois.
La Frozen Portimao Blau porte le code C6R sur la plupart des listes et X1E sur celles des 4er et 5er (de même
X16 pour la Frozen Brillant White de la 4er) : codes X repris, à vérifier. Le 3er Limousine 11/2026 partage ses
teintes nouvelles (C7T, C7U, C7V) avec l'iX3 NA5 « Neue Klasse » : il s'agit probablement de la nouvelle génération.
Bicolores BMW Individual (codes SX., « … mit … ») : teinte « autre », finition spéciale. Finition : « uni » → unie ;
« metallic » → métallisée. Teinte : classement CarsCosts d'après la désignation (« autre » si elle ne permet pas de
classer).
"""
from . import Cible, Couleur

URL = "https://www.bmw.at/content/dam/bmw/marketAT/bmw_at/topics/pricelists-brochures/pricelists/{f}.pdf"

# fichier : (cibles, mois du Preisstand, codes, vérification)
LISTES = {
    "BMW_1er": ([Cible("Série 1", "F70")], "11/2026",
                "300 668 475 C31 C4P C4W C56 C5Y C68 C3N C3Z C5A C6R", None),
    "BMW_2er_Gran_Coupe": ([Cible("Série 2", "F44")], "11/2026",
                           "300 668 475 C31 C4P C4W C56 C5Y C68 C3N C3Z C5A C6R",
                           "Liste du 2er Gran Coupé F74 (nouvelle génération) rattachée au F44 du référentiel."),
    "BMW_X1": ([Cible("X1", "U11")], "11/2026", "300 668 A96 475 C5Y C31 C67 C3N C5A C68 C6R C7A C7R", None),
    "BMW_X3": ([Cible("X3", "G45")], "12/2026", "A96 475 A90 C4F C4P C4W C68 C7A 300 C3Z C5A C64", None),
    "BMW_3er_Limousine": ([Cible("Série 3", "G20", "2")], "11/2026", "300 475 A96 C4P C67 C68 C7T C7U C7V C89",
                          "Liste 3er Limousine 11/2026 rattachée au G20 phase 2 : génération à vérifier."),
    "BMW_5er_Limousine": ([Cible("Série 5", "G60"), Cible("i5", "G60")], "11/2026",
                          "300 416 C4P A90 C4A C68 A96 475 C3Z C64 C5Y C1M C1K C4G C3N", None),
    "BMW_X5": ([Cible("X5", "G65"), Cible("iX5", "G65")], "12/2026",
               "300 475 A96 C84 C8A C67 416 C7Y C36 C3Z C7W", None),
    "BMW_2er_Coupe": ([Cible("Série 2", "G42")], "12/2026", "300 C4H C6E 475 A96 C56 C68 C31 C4P C4W C5A C6R", None),
    "BMW_2er_Active_Tourer": ([Cible("Série 2", "U06")], "11/2026", "300 668 C4E C31 C68 C7R C3N C4W C55 475 A96",
                              None),
    "BMW_4er_Coupe": ([Cible("Série 4", "G22")], "11/2026",
                      "300 668 C4H 475 A96 C31 C3G C4F C4G C4P C4W C57 C5Y C68 X1E X16 C3Z C36", None),
    "BMW_X2": ([Cible("X2", "U10")], "11/2026", "300 668 C5Y A96 C6R C3N C7A C4W C4P C31 475 C5A C68", None),
    "BMW_X6": ([Cible("X6", "G06", "2")], "12/2026", "300 475 416 A96 C1K C3D C3G C3Z C4G C4P C4W C57 C5A C36", None),
    "BMW_X7": ([Cible("X7", "G07", "2")], "12/2026", "300 C4P C35 C1K C5A C4W 475 C55 C3Z C3D C36 A96 C57 416", None),
    "BMW_iX": ([Cible("iX", "I20", "2")], "11/2026", "C5A C7A A96 C4F C64 A90 C3N C57 C3Z 300 416 475 C67", None),
    "BMW_iX3": ([Cible("iX3", "NA5")], "11/2026", "300 475 A96 C67 C68 C7U C7T C7V C4P C7W C7X", None),
    "BMW_3er_Touring": ([Cible("Série 3", "G20", "2")], "11/2026",
                        "A96 300 668 C4W C57 475 C31 X16 X1E C4G X1F C4H C3G C36 C3Z X1G C68 C4F C4P", None),
    "BMW_4er_Gran_Coupe": ([Cible("Série 4", "G22")], "11/2026",
                           "300 668 475 A96 C31 C4P C36 C3Z X1F X1E C68 C5Y C4W",
                           "Liste du 4er Gran Coupé (G26) rattachée à la Série 4 G22 du référentiel."),
    "BMW_4er_Cabrio": ([Cible("Série 4", "G22")], "11/2026",
                       "300 668 C4H 475 A96 C31 C3G C4F C4G C4P C4W C57 C5Y C68 C3Z C36 X1E X16", None),
    "BMW_5er_Touring": ([Cible("Série 5", "G60"), Cible("i5", "G60")], "11/2026",
                        "300 416 475 A90 A96 C4A C3Z C64 C5Y C4P C1M C68 C1K C4G X1E C3N", None),
    "BMW_X4": ([Cible("X4", "G02", "2")], "08/2025", "300 668 C4H 475 A90 A96 416 C1M C1K C3G C4P C57 C3Z", None),
    "BMW_Z4": ([Cible("Z4", "G29")], "01/2026", "300 475 C37 C34 C4W C31 C7L C4E C56", None),
    "BMW_7er_Limousine": ([Cible("Série 7", "G70"), Cible("i7", "G70")], "11/2026",
                          "300 475 A96 416 C4P C4A C57 C84 C3Z C36 C7W X1G C64 SXB SXC SXD SXE SXF SXG SXH SXK SXL "
                          "SXM SXN SXS SXX SXU SXV SXW", None),
    "BMW_i4": ([Cible("i4", "G26", "2")], "11/2026", "300 668 475 C4P C4W C31 C36 X1E X1F A96 C3Z C68 C5Y", None),
    "BMW_iX1": ([Cible("iX", "I20", "1")], "03/2022", "300 475 A90 A96 C4A C1M C35 C3N C57",
                "Fichier nommé « iX1 » mais contenant la liste de l'iX (Preisstand 03/2022) : à vérifier."),
    "BMW_XM": ([Cible("XM", "G09")], "12/2026", "C4H 475 A96 416 C1K C3G C4G C4P C5Y C36", None),
}

# code : (désignation, teinte CarsCosts)
NOMS = {
    "300": ("Alpinweiß uni", "blanc"), "668": ("Schwarz uni", "noir"), "475": ("Saphirschwarz metallic", "noir"),
    "416": ("M Carbonschwarz metallic", "noir"), "A96": ("Mineralweiß metallic", "blanc"),
    "A90": ("Sophistograu Brillanteffekt metallic", "gris_anthracite"),
    "C31": ("M Portimao Blau metallic", "bleu"), "C4P": ("M Brooklyn Grau metallic", "gris"),
    "C4W": ("Skyscraper Grau metallic", "gris"), "C56": ("Thundernight metallic", "violet"),
    "C5Y": ("Cape York Grün metallic", "vert"), "C68": ("Fire Red metallic", "rouge"),
    "C67": ("Spacesilber metallic", "argent"), "C7A": ("Dune Grey metallic", "gris"),
    "C7R": ("Night Dusk Blue metallic", "bleu_fonce"), "C4F": ("Arctic Race Blue metallic", "bleu"),
    "C4A": ("Oxidgrau metallic", "gris"), "C1M": ("Phytonicblau metallic", "bleu"),
    "C1K": ("M Marina Bay Blau metallic", "bleu"), "C4G": ("M Isle of Man Grün metallic", "vert"),
    "C7T": ("Polarized Grau metallic", "gris"), "C7U": ("Ocean Wave Blau metallic", "bleu"),
    "C7V": ("Eucalyptus Grün metallic", "vert"), "C89": ("M Le Castellet Blau", "bleu"),
    "C84": ("Vancouver Green metallic", "vert"), "C8A": ("Grey Pine metallic", "gris"),
    "C3N": ("BMW Individual Storm Bay metallic", "gris"), "C3Z": ("BMW Individual Tansanitblau metallic", "bleu_fonce"),
    "C5A": ("BMW Individual Frozen Pure Grey metallic", "gris"),
    "C6R": ("BMW Individual Frozen Portimao Blue metallic", "bleu"),
    "C64": ("BMW Individual Frozen Deep Grey metallic", "gris_anthracite"),
    "C7Y": ("Frozen Tanzanite Blue III metallic", "bleu_fonce"), "C36": ("BMW Individual Dravitgrau metallic", "gris"),
    "C7W": ("Frozen Space Silver metallic", "argent"),
    "C4H": ("M Sao Paulo Gelb uni", "jaune"), "C6E": ("M Zandvoort Blau uni", "bleu"),
    "C4E": ("Sanremo Green metallic", "vert"), "C55": ("Sparkling Kupfergrau metallic", "gris"),
    "C3G": ("M Toronto Rot metallic", "rouge"), "C57": ("Aventurinrot metallic", "rouge_fonce"),
    "X1E": ("BMW Individual Frozen Portimao Blau metallic", "bleu"),
    "X16": ("BMW Individual Frozen Brillant White metallic", "blanc"),
    "C3D": ("Manhattan metallic", "autre"), "C35": ("Blue Ridge Mountain metallic", "bleu"),
    "C7X": ("Frozen Ocean Wave Blue metallic", "bleu"),
    "C34": ("San Francisco Rot metallic", "rouge"), "C37": ("BMW Individual Frozen Grey II metallic", "gris"),
    "C7L": ("Frozen Deep Green metallic", "vert_bouteille"),
    "X1F": ("BMW Individual Frozen Pure Grey metallic", "gris"),
    "X1G": ("BMW Individual Frozen Tansanitblau metallic", "bleu_fonce"),
    "SXB": ("BMW Individual Two-Tone Oxidgrau II metallic mit Saphirschwarz metallic", "autre"),
    "SXC": ("BMW Individual Two-Tone Aventurinrot III metallic mit Saphirschwarz metallic", "autre"),
    "SXD": ("BMW Individual Two-Tone Vancouver Green metallic mit Saphirschwarz metallic", "autre"),
    "SXE": ("BMW Individual Two-Tone Dravitgrau metallic mit Saphirschwarz metallic", "autre"),
    "SXF": ("BMW Individual Two-Tone Tansanitblau II metallic mit Saphirschwarz metallic", "autre"),
    "SXG": ("BMW Individual Two-Tone Dravitgrau mit Oxidgrau II metallic", "autre"),
    "SXH": ("BMW Individual Two-Tone Saphirschwarz metallic mit Oxidgrau II metallic", "autre"),
    "SXK": ("BMW Individual Two-Tone Saphirschwarz metallic mit Spacesilber metallic", "autre"),
    "SXL": ("BMW Individual Two-Tone Aventurinrot III metallic mit Spacesilber metallic", "autre"),
    "SXM": ("BMW Individual Two-Tone Tansanitblau II metallic mit Spacesilber metallic", "autre"),
    "SXN": ("BMW Individual Two-Tone Vancouver Green metallic mit Spacesilber metallic", "autre"),
    "SXS": ("BMW Individual Frozen Tanzaniteblue III metallic mit Frozen Spacesilver metallic", "autre"),
    "SXX": ("BMW Individual Frozen Spacesilver metallic mit Frozen Tanzaniteblue III metallic", "autre"),
    "SXU": ("BMW Individual Dual-Finish Frozen Tansanitblau III metallic mit Tansanitblau II metallic", "autre"),
    "SXV": ("BMW Individual Frozen Spacesilver metallic mit Spacesilber metallic", "autre"),
    "SXW": ("BMW Individual Frozen Black mit Saphirschwarz metallic", "autre"),
}
AUTRES = {"C5A": "BMW Individual Frozen Pure Grau metallic", "C6R": "BMW Individual Frozen Portimao Blau metallic",
          "C4H": "Sao Paulo Gelb uni", "C4W": "M Skyscraper Grau metallic", "C3D": "Manhattan",
          "X16": "BMW Individual Brillantweiß metallic", "X1F": "Pure Grey II metallic",
          "X1G": "Tanzanite Blue metallic", "475": "Black Sapphire metallic"}
VERIF_CODE = {"X1E": "Code X1E (la même teinte porte le code C6R sur d'autres listes) : à vérifier.",
              "X16": "Code en X d'une teinte BMW Individual : à vérifier.",
              "X1F": "Code X1F (la Frozen Pure Grey porte le code C5A sur d'autres listes) : à vérifier.",
              "X1G": "Code en X d'une teinte BMW Individual : à vérifier."}


def finition(nom):
    n = nom.lower()
    if " mit " in n:  # bicolores BMW Individual (codes SX.)
        return "speciale"
    if n.endswith(" uni"):
        return "unie"
    if "metallic" in n:
        return "metallisee"
    return "non_precisee"


def _regrouper():
    """Un même code sur les mêmes cibles (ex. 4er Coupé, Gran Coupé et Cabrio sur la G22) → une seule entrée.
    Le doute d'une liste n'est gardé que si toutes les listes qui donnent ce code pour ces cibles le portent."""
    groupes = {}
    for fichier, (cibles, mois, codes, verif) in LISTES.items():
        for code in codes.split():
            cle = (code, tuple(repr(c) for c in cibles))
            groupes.setdefault(cle, (cibles, []))[1].append((fichier, mois, verif))
    resultat = []
    for (code, _), (cibles, sources) in groupes.items():
        fichier0, mois0, _ = sources[0]
        doutes = [v for _, _, v in sources]
        verif = doutes[0] if all(doutes) else None
        listes = " ; ".join(f"{f.replace('BMW_', '').replace('_', ' ')} (Preisstand {m})" for f, m, _ in sources)
        resultat.append(Couleur(
            "BMW", code, NOMS[code][0], NOMS[code][1], finition(NOMS[code][0]), list(cibles), URL.format(f=fichier0),
            annees=(min(int(m[-4:]) for _, m, _ in sources), None), autres_noms=AUTRES.get(code, ""),
            remarques=f"Liste(s) de prix BMW Austria : {listes}.",
            a_verifier=[v for v in (verif, VERIF_CODE.get(code)) if v]))
    return resultat


COULEURS = _regrouper()

# --- Listes de prix BMW UK (« Price List »), copies publiées par xr793.com ou pièces jointes du site presse BMW Group UK ---
_FB = {"U": "unie", "M": "metallisee", "?": "non_precisee"}
_NMS, _OMS = "Pas sur M Sport.", "M Sport seulement."
_IND = "BMW Individual."
LISTES_UK = {
    "e90_2": ([Cible("Série 3", "E90", "2")], "https://xr793.com/wp-content/uploads/2022/12/2009-BMW-3-Series-Touring-UK.pdf",
              "Liste de prix BMW Série 3 Touring UK, mars 2009 (copie publiée par xr793.com)", 2009, [
        ("668", "Jet Black", "noir", "U", _NMS), ("300", "Alpine White", "blanc", "U", ""), ("A61", "Crimson Red", "rouge", "U", _NMS),
        ("X03", "BMW Individual Ruby Black", "noir", "M", _IND), ("X04", "BMW Individual Moonstone", "gris_clair", "M", _IND),
        ("A53", "Platinum Bronze", "bronze", "M", _NMS), ("A51", "Montego Blue", "bleu", "M", _NMS),
        ("S34", "BMW Individual Azurite Black", "noir", "M", _IND), ("A39", "Barbera Red", "rouge_fonce", "M", _NMS),
        ("A81", "Tasman", "vert", "M", _NMS), ("S58", "BMW Individual Aventurine Silver", "argent", "M", _IND),
        ("354", "Titanium Silver", "argent", "M", ""), ("A52", "Space Grey", "gris_anthracite", "M", ""), ("A35", "Monaco Blue", "bleu_fonce", "M", _NMS),
        ("896", "Bluewater", "bleu", "M", ""), ("381", "Le Mans Blue", "bleu", "M", _OMS), ("475", "Black Sapphire", "noir", "M", ""),
    ]),
    "f30_1": ([Cible("Série 3", "F30", "1")], "https://xr793.com/wp-content/uploads/2022/12/2014-BMW-3-Series-Saloon-Price-List-UK.pdf",
              "Liste de prix BMW Série 3 Saloon UK, 2014 (copie publiée par xr793.com) ; codes non imprimés", 2014, [
        ("", "Alpine White", "blanc", "U", ""), ("", "Jet Black", "noir", "U", ""), ("", "Black Sapphire", "noir", "M", ""),
        ("", "Glacier Silver", "argent", "M", ""), ("", "Melbourne Red", "rouge_fonce", "M", ""), ("", "Mineral Grey", "gris_anthracite", "M", ""),
        ("", "Estoril Blue", "bleu", "M", _OMS), ("", "Havanna", "marron", "M", _NMS), ("", "Imperial Blue", "bleu_fonce", "M", _NMS),
        ("", "Liquid Blue", "bleu", "M", _NMS), ("", "Mineral White", "blanc", "M", _NMS), ("", "Orion Silver", "argent", "M", _NMS),
        ("", "Sparkling Bronze", "bronze", "M", _NMS), ("", "BMW Individual Brilliant White", "blanc", "?", _IND),
        ("", "BMW Individual Citrine Black", "noir", "?", _IND), ("", "BMW Individual Moonstone", "gris_clair", "?", _IND),
        ("", "BMW Individual Smoked Topaz", "marron", "?", _IND), ("", "BMW Individual Tanzanite Blue", "bleu_fonce", "?", _IND),
    ]),
    "f20_2": ([Cible("Série 1", "F20", "2")], "https://www.press.bmwgroup.com/united-kingdom/article/attachment/T0215025EN_GB/374157",
              "Liste de prix nouvelle BMW Série 1 Sports Hatch UK, avril 2015 (site presse BMW Group UK) ; codes non imprimés", 2015, [
        ("", "Alpine White", "blanc", "U", ""), ("", "Crimson Red", "rouge", "U", "SE et Sport seulement."), ("", "Jet Black", "noir", "U", "SE et Sport seulement."),
        ("", "Black Sapphire", "noir", "M", ""), ("", "Deep Sea Blue", "bleu_fonce", "M", "SE et Sport seulement."),
        ("", "Estoril Blue", "bleu", "M", "M Sport et M135i seulement."), ("", "Glacier Silver", "argent", "M", ""),
        ("", "Midnight Blue", "bleu_fonce", "M", "SE et Sport seulement."), ("", "Mineral Grey", "gris_anthracite", "M", ""),
        ("", "Mineral White", "blanc", "M", "SE et Sport seulement."), ("", "Platinum Silver", "argent", "M", "SE et Sport seulement."),
        ("", "Sparkling Brown", "marron", "M", "SE et Sport seulement."), ("", "Valencia Orange", "orange", "M", ""),
    ]),
}
COULEURS += [
    Couleur("BMW", code, nom, teinte, _FB[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x))
    for cle, (cibles, src, libelle, annee, lignes) in LISTES_UK.items() for code, nom, teinte, f, rem in lignes
]

LISTES_UK2 = {
    "e60_2": ([Cible("Série 5", "E60", "2")], "https://xr793.com/wp-content/uploads/2022/12/2009-BMW-5-Series-Saloon-UK.pdf",
              "Liste de prix BMW Série 5 Saloon UK, mars 2009 (copie publiée par xr793.com)", 2009, [
        ("300", "Alpine White", "blanc", "U", ""), ("668", "Jet Black", "noir", "U", ""), ("381", "Le Mans Blue", "bleu", "M", _OMS),
        ("A39", "Barbera Red", "rouge_fonce", "M", _NMS), ("A52", "Space Grey", "gris_anthracite", "M", ""), ("A68", "Platinum Grey", "gris", "M", ""),
        ("475", "Black Sapphire", "noir", "M", _NMS), ("A35", "Monaco Blue", "bleu_fonce", "M", _NMS), ("354", "Titanium Silver", "argent", "M", ""),
        ("S34", "BMW Individual Azurite Black", "noir", "M", _IND), ("A76", "Deep Sea Blue", "bleu_fonce", "M", ""),
        ("A53", "Platinum Bronze", "bronze", "M", _NMS), ("S58", "BMW Individual Aventurine Silver", "argent", "M", _IND),
        ("A85", "Neptune Blue", "bleu", "M", _NMS), ("405", "Imola Red", "rouge", "U", _OMS), ("X03", "BMW Individual Ruby Black", "noir", "M", _IND),
        ("416", "Carbon Black", "noir", "M", _OMS), ("X04", "BMW Individual Moonstone", "gris_clair", "M", _IND), ("A43", "Deep Green", "vert_bouteille", "M", _NMS),
    ]),
    "x3_e83_2": ([Cible("X3", "E83", "2")], "https://www.press.bmwgroup.com/united-kingdom/article/attachment/T0076675EN_GB/111634",
                 "Liste de prix BMW X3 UK, janvier 2010 (site presse BMW Group UK) ; codes non imprimés", 2010, [
        ("", "Alpine White", "blanc", "U", ""), ("", "Jet Black", "noir", "U", ""),
        ("", "Carbon Black", "noir", "M", "De série sur Limited Sport Edition seulement."), ("", "Black Sapphire", "noir", "M", ""),
        ("", "Mineral Green", "vert", "M", "Edition Exclusive seulement."), ("", "Monaco Blue", "bleu_fonce", "M", ""), ("", "Montego Blue", "bleu", "M", ""),
        ("", "Platinum Bronze", "bronze", "M", _NMS), ("", "Space Grey", "gris_anthracite", "M", ""), ("", "Titanium Silver", "argent", "M", ""),
        ("", "Vermilion Red", "rouge", "M", _NMS), ("", "BMW Individual Moonstone", "gris_clair", "M", _IND), ("", "BMW Individual Ruby Black", "noir", "M", _IND),
    ]),
    "x3_f25_2": ([Cible("X3", "F25", "2")], "https://xr793.com/wp-content/uploads/2022/12/2014-BMW-X3-Price-List-UK.pdf",
                 "Liste de prix BMW X3 UK, décembre 2014 (copie publiée par xr793.com) ; codes non imprimés", 2014, [
        ("", "Alpine White", "blanc", "U", ""), ("", "Jet Black", "noir", "U", ""), ("", "Black Sapphire", "noir", "M", ""),
        ("", "Glacier Silver", "argent", "M", ""), ("", "Melbourne Red", "rouge_fonce", "M", ""), ("", "Space Grey", "gris_anthracite", "M", ""),
        ("", "Carbon Black", "noir", "M", _OMS), ("", "Deep Sea Blue", "bleu_fonce", "M", _NMS), ("", "Mineral Silver", "argent", "M", _NMS),
        ("", "Mineral White", "blanc", "M", _NMS), ("", "Sparkling Brown", "marron", "M", _NMS),
    ]),
    "f10_2": ([Cible("Série 5", "F10", "2")], "https://xr793.com/wp-content/uploads/2022/12/2014-BMW-5-Series-Touring-Price-List-UK.pdf",
              "Liste de prix BMW Série 5 Touring UK, 2014 (copie publiée par xr793.com) ; codes non imprimés", 2014, [
        ("", "Alpine White", "blanc", "U", ""), ("", "Jet Black", "noir", "U", ""), ("", "Black Sapphire", "noir", "M", _NMS),
        ("", "Callisto Grey", "gris", "M", _NMS), ("", "Carbon Black", "noir", "M", _OMS), ("", "Cashmere Silver", "beige", "M", _NMS),
        ("", "Glacier Silver", "argent", "M", ""), ("", "Imperial Blue", "bleu_fonce", "M", ""), ("", "Jatoba", "marron", "M", _NMS),
        ("", "Mineral White", "blanc", "M", _NMS), ("", "Sophisto Grey", "gris_anthracite", "M", ""), ("", "Space Grey", "gris_anthracite", "M", ""),
        ("", "BMW Individual Azurite Black", "noir", "?", _IND + " Pas sur 535i."), ("", "BMW Individual Champagne Quartz", "beige", "?", _IND + " Pas sur 535i."),
        ("", "BMW Individual Citrine Black", "noir", "?", _IND + " Pas sur 535i."), ("", "BMW Individual Moonstone", "gris_clair", "?", _IND + " Pas sur 535i."),
        ("", "BMW Individual Pyrite Brown", "marron", "?", _IND + " Pas sur 535i."),
    ]),
}
COULEURS += [
    Couleur("BMW", code, nom, teinte, _FB[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x))
    for cle, (cibles, src, libelle, annee, lignes) in LISTES_UK2.items() for code, nom, teinte, f, rem in lignes
]
