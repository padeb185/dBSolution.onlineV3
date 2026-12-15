# -*- coding: utf-8 -*-
"""
Ram, Dodge, Cadillac et Chevrolet — couleurs extérieures SANS code peinture : noms officiels repris de brochures
constructeur (guides « Fleet » Ram 2023 et 2025, brochure Dodge Durango 2021), en copies hébergées par des
concessionnaires ou des sites d'annonces, et des pages « colors » de GM Authority (presse spécialisée) pour les
Cadillac Escalade et Chevrolet Tahoe 2021. Le code reste à relever sur l'étiquette du véhicule.
Rapprochement : Ram 1500 2023 → DT phase 1, 2025 → DT phase 2 ; Durango → WD ; Escalade et Tahoe 2021 → T1XX.
Noms tels que publiés (majuscules de la brochure Durango remises en casse normale, abréviations conservées :
« DB Black », « F8 Green »). Finition : Tri-Coat → tricouche ; Metallic → métallisée ; Pearl → nacrée ; sinon non
précisée. Teinte : classement CarsCosts d'après le nom (« autre » si le nom ne permet pas de classer).
"""
from . import Cible, Couleur

SRC = {
    "ram23": "https://dealerimages.dealereprocess.com/image/upload/v1665425426/dvp/1640/DEP%20Commercial%20Content%20Athens/23DOMFLT_FBG_Ram_1500.pdf",
    "ram25": "https://cache2.arabwheels.ae/system/brochures/325/original/25DOMFLT_FBG_Ram1500.pdf",
    "durango21": "https://cdn.dealereprocess.org/cdn/brochures/dodge/2021-durango.pdf",
    "escalade21": "https://gmauthority.com/blog/gm/cadillac/escalade/2021-cadillac-escalade/2021-cadillac-escalade-colors/",
    "tahoe21": "https://gmauthority.com/blog/gm/chevrolet/tahoe/2021-chevrolet-tahoe/2021-chevrolet-tahoe-colors/",
}

# clé : (marque, cible, millésime, [(nom, teinte)], vérification éventuelle)
LISTES = {
    "ram23": ("Ram", Cible("1500", "DT", "1"), 2023, [
        ("Granite Crystal Metallic", "gris_anthracite"), ("Delmonico Red Pearl", "rouge_fonce"), ("Flame Red", "rouge"),
        ("Bright White", "blanc"), ("Hydro Blue Pearl", "bleu"), ("Diamond Black Crystal Pearl", "noir"),
        ("Ivory White Tri-Coat", "creme"), ("Billet Silver Metallic", "argent"), ("Patriot Blue Pearl", "bleu_fonce"),
    ], None),
    "ram25": ("Ram", Cible("1500", "DT", "2"), 2025, [
        ("Bright White", "blanc"), ("Ivory White", "creme"), ("Flame Red Tri-Coat Pearl", "rouge"),
        ("Delmonico Red Pearl", "rouge_fonce"), ("Hydro Blue Pearl", "bleu"), ("Forged Blue Metallic", "bleu"),
        ("Billet Silver Metallic", "argent"), ("Diamond Black Crystal Pearl", "noir"),
        ("Granite Crystal Metallic", "gris_anthracite"),
    ], "Lecture des noms « Ivory White » et « Flame Red Tri-Coat Pearl » à vérifier (en 2023 : Ivory White Tri-Coat "
       "et Flame Red)."),
    "durango21": ("Dodge", Cible("Durango", "WD"), 2021, [
        ("Billet", "argent"), ("White Knuckle", "blanc"), ("Vice White", "blanc"), ("Reactor Blue Pearl", "bleu"),
        ("Redline 2-Coat Pearl", "rouge"), ("DB Black", "noir"), ("Granite", "gris_anthracite"), ("F8 Green", "vert"),
        ("Destroyer Grey", "gris"), ("Octane Red Pearl", "rouge_fonce"),
    ], None),
    "escalade21": ("Cadillac", Cible("Escalade", "T1XX"), 2021, [
        ("Crystal White Tricoat", "blanc_nacre"), ("Satin Steel Metallic", "gris"), ("Black Raven", "noir"),
        ("Shadow Gray Metallic", "gris_anthracite"), ("Sandstone Metallic", "beige"),
        ("Dark Moon Blue Metallic", "bleu_fonce"), ("Dark Mocha Metallic", "marron"), ("Infrared Tintcoat", "rouge"),
    ], None),
    "tahoe21": ("Chevrolet", Cible("Tahoe", "T1XX"), 2021, [
        ("Iridescent Pearl Tricoat", "blanc_nacre"), ("Satin Steel Metallic", "gris"), ("Summit White", "blanc"),
        ("Black", "noir"), ("Shadow Gray Metallic", "gris_anthracite"), ("Empire Beige Metallic", "beige"),
        ("Midnight Blue Metallic", "bleu_fonce"), ("Graywood Metallic", "gris"), ("Cherry Red Tintcoat", "rouge_fonce"),
    ], None),
}


def finition(nom):
    n = nom.lower()
    if "tri-coat" in n or "tricoat" in n:
        return "tricouche"
    if "metallic" in n or "tintcoat" in n:
        return "metallisee"
    if "pearl" in n:
        return "nacree"
    return "non_precisee"


COULEURS = [
    Couleur(marque, "", nom, teinte, finition(nom), [cible], SRC[cle], annees=(annee, annee),
            remarques=f"Millésime US {annee}. Code peinture non publié par la source : à relever sur l'étiquette.",
            a_verifier=[v for v in (verif,) if v])
    for cle, (marque, cible, annee, noms, verif) in LISTES.items() for nom, teinte in noms
]
