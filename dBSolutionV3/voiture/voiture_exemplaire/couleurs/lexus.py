# -*- coding: utf-8 -*-
"""
Lexus — bulletin Lexus « 1999 Lexus Paint Colors » (PA001-99, 19 mars 1999) : tableaux par modèle des teintes de
carrosserie du millésime 1999. COPIE d'un document officiel publiée sur le forum ClubLexus (le bulletin original
n'est pas publié par Lexus ou la NHTSA). L'attribution des tableaux aux modèles a été relue dans l'ordre des
tableaux du document, sans libellé net de chaque section : à vérifier. Teintes bicolores et codes d'habillage
(cladding) non repris ; lignes du tableau ES 300 écartées (ES XV20 absente du référentiel et lignes mêlées aux
bicolores). LX 470 absente du référentiel.
Les bulletins 2000 (PA001-00) et 2004 (PA003-03), aussi recopiés sur ClubLexus, donnent les codes mais leurs
coches par modèle ne sont pas lisibles : non repris.
Rapprochement : LS 400 → LS XF20 ; GS 400/300 → GS S160 ; SC 400/300 → SC Z30 ; RX 300 → RX XU10.
Finition : Pearl, Mica → nacrée ; Metallic → métallisée ; sinon non précisée.
"""
from . import Cible, Couleur

SRC = "https://clublexus.com/forums/attachments/gs-2nd-gen-1998-2005/100882d1173821480-color-codes-pa001l99.pdf"

TABLEAUX = [
    (Cible("LS", "XF20"), "051 199 202 3M9 4P1 4P7 6P7 6Q7 8L4 941"),
    (Cible("GS", "S160"), "051 199 202 3N1 4P1 4P2 6Q7 8M6"),
    (Cible("SC", "Z30"), "057 1C0 202 3L2 3M9 4P9 6Q7"),
    (Cible("RX", "XU10"), "057 1C0 202 3M8 4P2 4P3 6R1 8M8"),
]

# code : (nom, autres noms publiés dans le même bulletin, teinte CarsCosts)
NOMS = {
    "051": ("Diamond White Pearl", "", "blanc_nacre"),
    "057": ("Golden Pearl", "", "creme"),
    "199": ("Alpine Silver Metallic", "", "argent"),
    "1C0": ("Millennium Silver Metallic", "", "argent"),
    "941": ("Antique Sterling Metallic", "", "argent"),
    "202": ("Black Onyx", "", "noir"),
    "3L2": ("Renaissance Red", "", "rouge"),
    "3M8": ("Venetian Red Pearl", "", "rouge_fonce"),
    "3M9": ("Baroque Red Metallic", "", "rouge_fonce"),
    "3N1": ("Cinnabar Pearl", "", "rouge"),
    "4P1": ("Antique Bronze Metallic", "Antique Bronze Mica", "bronze"),
    "4P2": ("Burnished Gold Metallic", "", "or"),
    "4P3": ("Desert Bronze Metallic", "", "bronze"),
    "4P7": ("Mystic Gold Metallic", "", "or"),
    "4P9": ("Angora Beige Metallic", "", "beige"),
    "6P7": ("Silver Jade Pearl", "", "vert_clair"),
    "6Q7": ("Imperial Jade Mica", "", "vert"),
    "6R1": ("Woodland Pearl", "", "autre"),
    "8L4": ("Atlantis Blue Mica", "", "bleu"),
    "8M6": ("Spectra Blue Mica", "", "bleu"),
    "8M8": ("Twilight Blue Pearl", "", "bleu_fonce"),
}


def finition(nom):
    n = nom.lower()
    if "pearl" in n or "mica" in n:
        return "nacree"
    if "metallic" in n:
        return "metallisee"
    return "non_precisee"


COULEURS = [
    Couleur("Lexus", code, NOMS[code][0], NOMS[code][2], finition(NOMS[code][0]), [cible], SRC,
            annees=(1999, 1999), autres_noms=NOMS[code][1],
            remarques="Millésime US 1999. Copie d'un bulletin officiel Lexus publiée sur un forum.",
            a_verifier=["Source : copie d'un bulletin officiel sur un forum ; attribution au modèle d'après l'ordre "
                        "des tableaux du document."])
    for cible, codes in TABLEAUX for code in codes.split()
]
