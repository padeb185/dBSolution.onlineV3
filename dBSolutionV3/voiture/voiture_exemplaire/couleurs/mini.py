# -*- coding: utf-8 -*-
"""
Mini — couleurs extérieures SANS code peinture : noms officiels repris des listes de prix de MINI Austria (mini.at,
« Preisliste »), section « Lackierung ». Ces listes ne donnent pas de code option à trois caractères : le code reste
à relever sur l'étiquette du véhicule. Relues en décembre 2026.
Rapprochement avec le référentiel :
  • Countryman (E, SE ALL4, C, S ALL4, JCW ALL4, D), Preisstand 03/2026 → Countryman U25 ;
  • Cooper E / SE / JCW E (électrique), Preisstand 05/2026 → Cooper J01 (la Cooper thermique F66 n'est pas couverte) ;
  • Aceman E / SE, Preisstand 07/2024 → Aceman J05.
Les teintes « Inspired White » et « Statement Grey » sont réservées à la Paul Smith Edition de la Cooper E/SE.
Les couleurs de toit (contrastées, multitone) ne sont pas reprises : pas de liste complète ni de code.
Finition : « metallic » → métallisée ; sinon non précisée (les listes 2026 ne l'indiquent pas). Teinte : classement
CarsCosts d'après le nom (« autre » si le nom ne permet pas de classer).
"""
from . import Cible, Couleur

SRC = {
    "countryman": "https://www.mini.at/content/dam/MINI/marketDSM_AT/mini_at/home/2026_PDFs/"
                  "U25_MINI_Countryman_0326_online.pdf.asset.1774261039367.pdf",
    "cooper": "https://www.mini.at/content/dam/MINI/marketDSM_AT/mini_at/home/2026_PDFs/"
              "J01_MINI_Cooper_0526_online.pdf.asset.1774261043072.pdf",
    "aceman": "https://www.mini.at/content/dam/MINI/marketDSM_AT/common/pricelist/"
              "J05_MINI_Aceman_BEV_0524_online.pdf.asset.1722944046955.pdf",
}

# clé : (cible, Preisstand, [(nom, teinte, remarque)])
LISTES = {
    "countryman": (Cible("Countryman", "U25"), "03/2026", [
        ("Melting Silver III", "argent", ""), ("Midnight Black II", "noir", ""), ("Nanuq White", "blanc", ""),
        ("Indigo Sunset Blue", "bleu_fonce", ""), ("Chili Red II", "rouge", ""), ("Blazing Blue", "bleu", ""),
        ("British Racing Green IV", "vert_bouteille", ""), ("Legend Grey", "gris", ""),
        ("Smokey Green", "vert", ""), ("Slate Blue", "bleu", ""),
    ]),
    "cooper": (Cible("Cooper", "J01"), "05/2026", [
        ("Melting Silver III", "argent", ""), ("Midnight Black II", "noir", ""), ("Nanuq White", "blanc", ""),
        ("Indigo Sunset Blue", "bleu_fonce", ""), ("Chili Red II", "rouge", ""), ("Blazing Blue", "bleu", ""),
        ("British Racing Green IV", "vert_bouteille", ""), ("Ocean Wave Green", "vert", ""),
        ("Legend Grey", "gris", ""),
        ("Inspired White", "blanc", "Réservée à la Paul Smith Edition."),
        ("Statement Grey", "gris", "Réservée à la Paul Smith Edition."),
    ]),
    "aceman": (Cible("Aceman", "J05"), "07/2024", [
        ("Melting Silver III metallic", "argent", ""), ("Midnight Black II metallic", "noir", ""),
        ("Indigo Sunset Blue metallic", "bleu_fonce", ""), ("Ocean Wave Green metallic", "vert", ""),
        ("Nanuq White metallic", "blanc", ""), ("Rebel Red metallic", "rouge", ""),
        ("Blazing Blue metallic", "bleu", ""), ("Legend Grey metallic", "gris", ""),
    ]),
}


def finition(nom):
    return "metallisee" if "metallic" in nom.lower() else "non_precisee"


COULEURS = [
    Couleur("Mini", "", nom, teinte, finition(nom), [cible], SRC[cle], annees=(int(mois[-4:]), None),
            remarques=" ".join(x for x in (f"Liste de prix MINI Austria, Preisstand {mois}.", remarque,
                                           "Code peinture non publié par la source : à relever sur l'étiquette.") if x))
    for cle, (cible, mois, noms) in LISTES.items() for nom, teinte, remarque in noms
]

# --- Extension (décembre 2026) : listes de prix MINI Deutschland (BMW Group PressClub), avec codes à trois caractères -------
PC = "https://www.press.bmwgroup.com/deutschland/article/attachment/{}"
FIN = {"U": "unie", "M": "metallisee", "?": "non_precisee"}
_RG = "Finition non indiquée ici (« uni » au tarif MINI 3-Türer de mars 2020) ; John Cooper Works Trim seulement."
_EB = "MINI Yours ; avec supplément."
_COMMUN = {  # (nom, teinte, finition)
    "B71": ("Moonwalk Grey", "gris", "M"), "C3B": ("British Racing Green", "vert_bouteille", "M"),
    "851": ("Chili Red", "rouge", "U"), "C1C": ("Emerald Grey", "gris", "M"), "C2K": ("Melting Silver", "argent", "M"),
    "A94": ("Midnight Black", "noir", "M"), "850": ("Pepper White", "blanc", "U"), "C1B": ("Solaris Orange", "orange", "M"),
    "B62": ("Starlight Blue", "bleu_fonce", "M"), "B58": ("Thunder Grey", "gris_anthracite", "M"),
    "A62": ("White Silver", "argent", "M"), "C3Y": ("MINI Yours Enigmatic Black", "noir", "M"),
    "B47": ("Rooftop Grey", "gris", "M"), "C2M": ("Island Blue", "bleu", "M"), "C5H": ("Zesty Yellow", "jaune", "U"),
    "C44": ("Deep Laguna", "bleu_fonce", "M"), "C3X": ("Indian Summer Red", "rouge_fonce", "M"), "C19": ("Rebel Green", "vert_olive", "?"),
    "B22": ("British Racing Green", "vert_bouteille", "M"), "C1V": ("Chestnut", "marron", "U"), "B15": ("Light White", "blanc", "U"),
    "C24": ("MINI Yours Lapisluxury Blue", "bleu_fonce", "U"), "C4L": ("Sage Green", "vert", "M"), "C2C": ("Pure Burgundy", "rouge_fonce", "?"),
}
# clé : (cibles, attachement, libellé, année, [(code, remarque[, finition forcée])])
LISTES_PC = {
    "f56_2": ([Cible("Cooper", "F56", "2")], "T0305394DE/445895", "Preisliste MINI 3-Türer März 2020", 2020, [
        ("B71", "Teinte de série."), ("C3B", ""), ("851", ""), ("C1C", ""), ("C2K", ""), ("A94", ""), ("850", ""),
        ("C19", "", "U"), ("C1B", ""), ("B62", ""), ("B58", ""), ("A62", ""), ("C3Y", _EB)]),
    "f55": ([Cible("Cooper", "F55", "1")], "T0305393DE/445894", "Preisliste MINI 5-Türer März 2020", 2020, [
        ("B71", "Teinte de série."), ("C3B", ""), ("851", ""), ("C1C", ""), ("C2K", ""), ("A94", ""), ("850", ""),
        ("C1B", ""), ("B62", ""), ("B58", ""), ("A62", ""), ("C3Y", _EB)]),
    "f56_3": ([Cible("Cooper", "F56", "3")], "T0352672DE/502595", "Preisliste MINI 3-Türer November 2021", 2021, [
        ("B71", "Teinte de série."), ("A94", ""), ("B47", ""), ("C3B", ""), ("C2M", ""), ("851", ""), ("850", ""),
        ("A62", "Seulement avec toit blanc, noir, rouge ou argent."), ("C3Y", _EB + " MINI Yours Trim et JCW Trim seulement."), ("C19", _RG)]),
    "f57_2": ([Cible("Convertible", "F57", "2")], "T0333892DE/483310", "Preisliste MINI Cabrio Juli 2021", 2021, [
        ("B71", "Teinte de série."), ("A94", ""), ("C5H", ""), ("C3B", ""), ("851", ""), ("C2M", ""), ("850", ""), ("B47", ""),
        ("A62", "Seulement avec coques de rétroviseur blanches, noires, argent (ou rouges en JCW)."), ("C3Y", _EB),
        ("C44", "Sidewalk Edition seulement."), ("C19", _RG)]),
    "f54_2": ([Cible("Clubman", "F54", "2")], "T0325479DE/471697", "Preisliste MINI Clubman März 2021", 2021, [
        ("B71", "Teinte de série."), ("A94", ""), ("C3X", ""), ("C3B", ""), ("851", ""), ("C2M", ""), ("850", ""), ("B47", ""),
        ("A62", "Seulement avec toit blanc, noir ou argent (ou rouge en JCW Trim)."), ("C3Y", _EB), ("C19", _RG)]),
    "f60_1": ([Cible("Countryman", "F60", "1")], "T0267883DE/380941", "Preisliste MINI Countryman (Ausgabe 1, 14.02.2017)", 2017, [
        ("B71", "Teinte de série."), ("B22", ""), ("C1V", ""), ("851", ""), ("C2M", ""), ("B15", ""), ("C2K", ""), ("A94", ""),
        ("C19", "", "U"), ("B58", ""), ("C24", "MINI Yours.")]),
    "f60_2": ([Cible("Countryman", "F60", "2")], "T0325484DE/471696", "Preisliste MINI Countryman 2021", 2021, [
        ("B71", "Teinte de série."), ("A94", ""), ("C4L", ""), ("C3B", ""), ("851", ""), ("C2M", ""), ("B47", ""),
        ("A62", "Seulement avec toit blanc, noir ou argent (ou rouge en Classic Trim)."), ("C3Y", _EB), ("C19", _RG)]),
    "f54_1": ([Cible("Clubman", "F54", "1")], "https://www.autofrey.at/wp-content/uploads/2017/01/Preisliste-MINI-Clubman-03_2019.pdf",
              "Preisliste MINI Clubman März 2019 (MINI Österreich ; copie publiée par le concessionnaire Auto Frey)", 2019, [
        ("850", ""), ("851", ""), ("C24", "MINI Yours ; finition non indiquée ici (« uni » au tarif Countryman 2017)."), ("B71", ""),
        ("A94", ""), ("A62", "Seulement avec toit blanc ou noir."), ("B58", ""), ("B62", ""), ("C1C", ""),
        ("C2C", "Finition non indiquée."), ("C2K", "")]),
}

COULEURS += [
    Couleur("Mini", code, _COMMUN[code][0], _COMMUN[code][1], FIN[(reste[1:] or (_COMMUN[code][2],))[0]], cibles,
            att if att.startswith("https://") else PC.format(att), annees=(annee, None),
            remarques=" ".join(x for x in (libelle + ("." if att.startswith("https://") else " (MINI Deutschland, BMW Group PressClub)."),
                                           reste[0]) if x))
    for cle, (cibles, att, libelle, annee, lignes) in LISTES_PC.items() for code, *reste in lignes
]

# --- Gamme 2024+ thermique (F66, F65, F67) et F56 phase 1 -----------------------------------------------------------------
_F6X = [("C6B", "Melting Silver III", "argent"), ("C4R", "Midnight Black II", "noir"), ("C6A", "Nanuq White", "blanc"),
        ("C6F", "Indigo Sunset Blue", "bleu_fonce"), ("C74", "Chili Red II", "rouge"), ("C6M", "Ocean Wave Green", "vert"),
        ("C6K", "Blazing Blue", "bleu"), ("C3B", "British Racing Green IV", "vert_bouteille"), ("C6P", "Legend Grey", "gris"),
        ("C6L", "Icy Sunshine Blue", "bleu_clair"), ("C6N", "Sunny Side Yellow", "jaune"), ("C77", "Copper Grey", "gris")]
_F67_REM = {"C6B": "Teinte de série.", "C4R": "Pas avec coques de rétroviseur ni Sport Stripes noires.",
            "C6A": "Pas avec coques de rétroviseur blanches (3BG).", "C74": "Pas avec coques de rétroviseur rouges (3BF) ni Sport Stripes rouges (3A8)."}
_F66_REM = {"Melting Silver III": "Teinte de série.", "Midnight Black II": "Aussi dans la Blackyard Edition (C seulement).",
            "Nanuq White": "Aussi dans la Blackyard Edition (C seulement)."}
COULEURS += [
    Couleur("Mini", code, nom, teinte, "non_precisee", [Cible("Convertible", "F67", "1")],
            "https://www.press.bmwgroup.com/italy/article/attachment/T0454345IT/643217", annees=(2026, None),
            remarques=" ".join(x for x in ("Listino prezzi MINI Cooper Cabrio (F67) valable dès le 28.01.2026 (MINI Italia, BMW Group PressClub) ;"
                                           " finition non indiquée.", _F67_REM.get(code, "")) if x))
    for code, nom, teinte in _F6X
] + [
    Couleur("Mini", "", nom, teinte, "non_precisee", [Cible("Cooper", "F66", "1"), Cible("Cooper", "F65", "1")],
            "https://www.denzel.at/sites/denzel.at/files/downloads/F66_F65_MINI_Cooper_3Tuerer_5Tuerer_1125_online.pdf.asset_.1763622923617%20%281%29.pdf",
            annees=(2025, None),
            remarques=" ".join(x for x in ("Preisliste MINI Cooper 3- und 5-Türer, November 2025 (MINI Österreich ; copie publiée par le "
                                           "concessionnaire Denzel) ; noms seulement, finition non indiquée.", _F66_REM.get(nom, "")) if x))
    for code, nom, teinte in _F6X if code != "C77"
] + [
    Couleur("Mini", "", nom, teinte, fin, [Cible("Cooper", "F56", "1")], PC.format("T0206943DE/298887"), annees=(2015, None),
            remarques="Preisliste MINI 3-Türer März 2015 (MINI Deutschland, BMW Group PressClub) ; seules ces teintes y sont nommées. " + rem)
    for nom, teinte, fin, rem in [
        ("Rebel Green", "vert_olive", "speciale", "Sonderlackierung « Supersolid », effet métallisé réduit."),
        ("Blazing Red", "rouge", "speciale", "Sonderlackierung."), ("Moonwalk Grey", "gris", "speciale", "Sonderlackierung."),
        ("MINI Yours Lapisluxury Blue", "bleu_fonce", "unie", "MINI Yours.")]
]

# --- Clubman R55 phase 1 : communiqué officiel MINI UK (2007), copie publiée par MotoringFile ---------------------------------
COULEURS += [
    Couleur("Mini", "", nom, teinte, fin, [Cible("Clubman", "R55", "1")], "https://www.motoringfile.com/?p=6179", annees=(2007, None),
            remarques="Communiqué de presse MINI UK « The new MINI Clubman » (vente au 10 novembre 2007), copie publiée par MotoringFile ;"
                      " noms seulement. " + rem)
    for nom, teinte, fin, rem in [
        ("Chili Red", "rouge", "unie", ""), ("Pepper White", "blanc", "unie", ""), ("Mellow Yellow", "jaune", "unie", ""),
        ("Hot Chocolate", "marron", "metallisee", "Réservée au Clubman."), ("Astro Black", "noir", "metallisee", ""),
        ("Sparkling Silver", "argent", "metallisee", ""), ("British Racing Green", "vert_bouteille", "metallisee", ""),
        ("Pure Silver", "argent", "metallisee", ""), ("Lightning Blue", "bleu", "metallisee", ""),
        ("Nightfire Red", "rouge_fonce", "metallisee", ""), ("Dark Silver", "gris", "metallisee", ""),
        ("Laser Blue", "bleu", "metallisee", "")]
]

# --- Première génération BMW (R50 One/Cooper, R53 Cooper S, R52 Cabrio) : documents MINI UK (BMW Group PressClub) -------------
UK = "https://www.press.bmwgroup.com/united-kingdom/article/{}"
_R50_1 = UK.format("attachment/T0015976EN_GB/32139")
_R53_1 = UK.format("attachment/T0016013EN_GB/32203")
_R5X_2 = UK.format("detail/T0016536EN_GB/first-official-pictures-of-170-bhp-mini-cooper-s-convertible-and-a-minor-mini-refresh-for-hatchback-models")
_L1 = "Tableau des options MINI UK joint au communiqué « A different MINI for everyone » du 25 mai 2001 (8 teintes au lancement)."
_L2 = ("Communiqué MINI UK du 23 avril 2004 (évolution des berlines à partir de juillet 2004 et lancement du Cooper S Cabrio) ;"
       " seules les teintes nouvelles ou déplacées y sont nommées.")
_R5X = [  # (cibles, source, libellé, année, nom, teinte, finition, remarque)
    ([Cible("Cooper", "R50", "1")], _R50_1, _L1, 2001, "Black", "noir", "unie", "Sans supplément."),
    ([Cible("Cooper", "R50", "1")], _R50_1, _L1, 2001, "Chili Red", "rouge", "unie", "Sans supplément."),
    ([Cible("Cooper", "R50", "1")], _R50_1, _L1, 2001, "Liquid Yellow", "jaune", "unie", "Sans supplément."),
    ([Cible("Cooper", "R50", "1")], _R50_1, _L1, 2001, "Pure Silver", "argent", "metallisee", ""),
    ([Cible("Cooper", "R50", "1")], _R50_1, _L1, 2001, "Indi Blue", "bleu_fonce", "metallisee", ""),
    ([Cible("Cooper", "R50", "1")], _R50_1, _L1, 2001, "British Racing Green", "vert_bouteille", "metallisee", ""),
    ([Cible("Cooper", "R50", "1")], _R50_1, _L1, 2001, "Silk Green", "vert_clair", "metallisee", ""),
    ([Cible("Cooper", "R50", "1")], _R50_1, _L1, 2001, "Cosmos Black", "noir", "metallisee", ""),
    ([Cible("Cooper", "R53", "1")], _R53_1, "Communiqué MINI UK sur la MINI Cooper S (8 teintes, dont deux exclusives) ; seules les exclusives y sont nommées.",
     2002, "Electric Blue", "bleu", "metallisee", "Exclusive au Cooper S."),
    ([Cible("Cooper", "R53", "1")], _R53_1, "Communiqué MINI UK sur la MINI Cooper S (8 teintes, dont deux exclusives) ; seules les exclusives y sont nommées.",
     2002, "Dark Silver", "gris", "metallisee", "Exclusive au Cooper S."),
    ([Cible("Cooper", "R50", "2"), Cible("Cooper", "R53", "2")], _R5X_2, _L2, 2004, "Astro Black", "noir", "metallisee", "Remplace Cosmos Black."),
    ([Cible("Cooper", "R50", "2"), Cible("Cooper", "R53", "2")], _R5X_2, _L2, 2004, "Black-Eyed Purple", "violet", "metallisee",
     "Remplace Indi Blue ; « Black-Eye Purple » dans les communiqués allemands, « Purple Haze » aux États-Unis."),
    ([Cible("Cooper", "R50", "2"), Cible("Cooper", "R53", "2")], _R5X_2, _L2, 2004, "Electric Blue", "bleu", "metallisee",
     "Étendue à toutes les berlines (auparavant réservée au Cooper S)."),
    ([Cible("Cooper", "R53", "2")], _R5X_2, _L2, 2004, "Hyper Blue", "bleu", "metallisee", "Réservée au Cooper S."),
    ([Cible("Cooper", "R53", "2")], _R5X_2, _L2, 2004, "Dark Silver", "gris", "metallisee", "Réservée au Cooper S."),
    ([Cible("Convertible", "R52", "1")], _R5X_2, _L2, 2004, "Cool Blue", "bleu_clair", "non_precisee", "Teinte du Cabrio."),
    ([Cible("Convertible", "R52", "1")], _R5X_2, _L2, 2004, "Hot Orange", "orange", "non_precisee", "Teinte du Cabrio."),
    ([Cible("Convertible", "R52", "1")], _R5X_2, _L2, 2004, "Hyper Blue", "bleu", "non_precisee", "Exclusive au Cooper S Cabrio."),
    ([Cible("Convertible", "R52", "1")], _R5X_2, _L2, 2004, "Dark Silver", "gris", "non_precisee", "Exclusive au Cooper S Cabrio."),
]
COULEURS += [
    Couleur("Mini", "", nom, teinte, fin, cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (lib, "Noms seulement.", rem) if x))
    for cibles, src, lib, annee, nom, teinte, fin, rem in _R5X
]
