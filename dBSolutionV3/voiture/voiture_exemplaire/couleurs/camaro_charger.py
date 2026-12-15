# -*- coding: utf-8 -*-
"""
Chevrolet Camaro et Dodge Charger — reprises de guides de commande officiels nord-américains publiées par des sites
de presse ou de passionnés (les guides originaux sont réservés aux concessionnaires) ; relues en décembre 2026.
  • Camaro 2018 et 2021 (6e génération) : tableaux « Exterior Color Availability » de GM Authority, avec le code RPO
    et le numéro de retouche WA du guide de commande GM ;
  • Charger 2027 (LB) : transcription en ligne du « Customer Preferred Code Guide » Dodge (réédité le 27/05/2026) ;
    seules les teintes nommées sont reprises (le guide cite aussi des codes sans nom : PCD, PHC, PH9, PJF, PS9).
Les Tahoe et Escalade (pages GM Authority sans code ou codes tirés des noms d'images) ne sont pas repris.
Finition : Tricoat → tricouche ; Tintcoat ou Metallic → métallisée ; Pearl → nacrée ; sinon non précisée.
"""
from . import Cible, Couleur

CAMARO = {
    2018: "https://gmauthority.com/blog/gm/chevrolet/camaro/2018-chevrolet-camaro/2018-chevrolet-camaro-colors/2018-chevrolet-camaro-exterior-colors/",
    2021: "https://gmauthority.com/blog/gm/chevrolet/camaro/2021-chevrolet-camaro/2021-chevrolet-camaro-colors/2021-chevrolet-camaro-exterior-colors/",
}
CHARGER = "https://www.chargersixpack.com/pages/2027_DodgeCharger_OrderGuide/"

GUIDES = {
    ("Chevrolet", 2018): (Cible("Camaro", "6e gén."), "G7C G7D G7E G7Q GAN GAZ GB8 GBA GMU GPA"),
    ("Chevrolet", 2021): (Cible("Camaro", "6e gén."), "G16 G7C G9K GAZ GBA GJI GKK GKO GSK"),
    ("Dodge", 2027): (Cible("Charger", "LB"), "PXJ PBJ PFP PR6 PB5 PW7"),
}

# code : (nom, n° de retouche GM, teinte CarsCosts)
NOMS = {
    "G7C": ("Red Hot", "WA-130X", "rouge"), "G7D": ("Bright Yellow", "WA-131X", "jaune"),
    "G7E": ("Garnet Red Tintcoat", "WA-132X", "rouge_fonce"), "G7Q": ("Nightfall Gray Metallic", "WA-139X", "gris_anthracite"),
    "GAN": ("Silver Ice Metallic", "WA-636R", "argent"), "GAZ": ("Summit White", "WA-8624", "blanc"),
    "GB8": ("Mosaic Black Metallic", "WA-384A", "noir"), "GBA": ("Black", "WA-8555", "noir"),
    "GMU": ("Hyper Blue Metallic", "WA-441B", "bleu"), "GPA": ("Arctic Blue Metallic", "WA-457B", "bleu_clair"),
    "G16": ("Crush", "WA-413C", "orange"), "G9K": ("Satin Steel Gray Metallic", "WA-464C", "gris"),
    "GJI": ("Shadow Gray Metallic", "WA-626D", "gris_anthracite"), "GKK": ("Riverside Blue Metallic", "WA-627D", "bleu"),
    "GKO": ("Shock", "WA-628D", "jaune"), "GSK": ("Wild Cherry Tintcoat", "WA-252F", "rouge_fonce"),
    "PXJ": ("Diamond Black Crystal Pearl-Coat", "", "noir"), "PBJ": ("Bludicrous", "", "bleu"),
    "PFP": ("Green Machine", "", "vert"), "PR6": ("Redeye", "", "rouge"), "PB5": ("Sub-Zero", "", "autre"),
    "PW7": ("White Knuckle", "", "blanc"),
}


def finition(nom):
    n = nom.lower()
    if "tricoat" in n:
        return "tricouche"
    if "tintcoat" in n or "metallic" in n:
        return "metallisee"
    if "pearl" in n:
        return "nacree"
    return "non_precisee"


def _source(marque, annee):
    return CAMARO[annee] if marque == "Chevrolet" else CHARGER


def _construire():
    vus = {}
    for (marque, annee), (cible, codes) in sorted(GUIDES.items()):
        for code in codes.split():
            vus.setdefault((marque, cible.modele, code), {"annees": [], "cible": cible})["annees"].append(annee)
    res = []
    for (marque, _m, code), e in sorted(vus.items()):
        nom, retouche, teinte = NOMS[code]
        annees = sorted(e["annees"])
        rem = "Millésimes US cités : " + ", ".join(str(a) for a in annees) + "."
        if retouche:
            rem += " Retouche GM " + retouche + "."
        res.append(Couleur(marque, code, nom, teinte, finition(nom), [e["cible"]], _source(marque, annees[-1]),
                           annees=(annees[0], annees[-1]), remarques=rem,
                           a_verifier=["Source : reprise d'un guide de commande officiel par un site de presse ou de "
                                       "passionnés."]))
    return res


COULEURS = _construire()
