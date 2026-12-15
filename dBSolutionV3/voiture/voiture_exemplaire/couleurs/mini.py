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
