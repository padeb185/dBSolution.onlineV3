# -*- coding: utf-8 -*-
"""
Volkswagen — listini prezzi officiels de Volkswagen Italia (volkswagen.it, « Listino prezzi »), tableau des
« colori carrozzeria » : code commercial à quatre caractères et désignation (noms anglais, finition en italien).
Relus en décembre 2026. Le code commercial réunit la couleur de caisse (deux premiers caractères) et celle du toit
(deux derniers : identiques pour une teinte unie, « A1 » ou « 2T » pour un toit noir, « PA » sur le T-Roc
Cabriolet). Il ne correspond pas au code de retouche « L… » de l'étiquette de peinture.
Rapprochement avec le référentiel (d'après la date de validité du listino) :
  • Polo AM 2027 (validità 17.10.2026) → Polo AW phase 2 ; Taigo AM 2027 (15.10.2026) → Taigo CS ;
  • T-Roc AM 2026 (02.09.2025) → T-Roc A1 phase 2 ; Nuova Tiguan AM 2027 (02.12.2026) → Tiguan CT1 ;
  • Nuova Golf Allestimenti Sportivi (GTE, GTI, R) AM 2027 (27.11.2026) → Golf Mk8 phase 2 ;
  • ID.3 AM 2026 (01.08.2025) → ID.3 E1 phase 2 ; ID.4 AM 2027 (16.07.2026) → ID.4 E2 phase 2.
Le T-Roc Cabriolet AM 2027 n'est pas repris : le référentiel le fait finir en 2025 avec le T-Roc A1.
Les bicolores à toit noir (Polo, Taigo) sont indiqués en remarque de la teinte de caisse. Sur l'ID.3 toutes les
teintes sauf le Grenadill Black ont le toit noir (A1) ; sur l'ID.4 le listino ne donne que les deux premiers
caractères (« C2** ») : seul ce code de caisse est repris.
Finition : pastello / Uni → unie ; metallizzato / Met. → métallisée ; perlato / Perla → nacrée ; opaco → mate ; sinon
non précisée. Teinte : classement CarsCosts d'après la désignation.
"""
from . import Cible, Couleur

URL = "https://www.volkswagen.it/idhub/content/dam/onehub_pkw/importers/it/download/listini/{f}.pdf"

# fichier : (cibles, AM, validità, [(code, désignation, teinte, remarque)])
LISTES = {
    "Listino-prezzi-Volkswagen-Polo": ([Cible("Polo", "AW", "2")], 2027, "17.10.2026", [
        ("6U6U", "Ascot Grey", "gris", "6UA1"), ("0Q0Q", "Pure White", "blanc", "0QA1"),
        ("2T2T", "Deep Black perlato", "noir", ""), ("P8P8", "Kings Red metallizzato", "rouge", "P8A1"),
        ("0A0A", "Reef Blue metallizzato", "bleu", "0AA1"), ("8E8E", "Reflex Silver metallizzato", "argent", "8EA1"),
        ("5W5W", "Smoky Grey metallizzato", "gris", "5WA1"), ("3Y3Y", "Crystal Ice metallizzato", "bleu_clair", "3YA1"),
    ]),
    "Listino-prezzi-Volkswagen-Taigo": ([Cible("Taigo", "CS")], 2027, "15.10.2026", [
        ("6U6U", "Ascot Grey", "gris", "6U2T"), ("0Q0Q", "Pure White", "blanc", "0Q2T"),
        ("8E8E", "Reflex Silver Met.", "argent", "8E2T"), ("5W5W", "Smoky Grey Met.", "gris", "5W2T"),
        ("0A0A", "Reef Blue Met.", "bleu", "0A2T"), ("W9W9", "Visual Green Met.", "vert", "W92T"),
        ("P8P8", "Kings Red Met.", "rouge", "P82T"), ("2T2T", "Deep Black Perlato", "noir", ""),
    ]),
    "Listino-prezzi-Volkswagen-T-Roc": ([Cible("T-Roc", "A1", "2")], 2026, "02.09.2025", [
        ("6U6U", "Ascot Grey Uni", "gris", ""), ("0Q0Q", "Pure White Uni", "blanc", ""),
        ("P8P8", "Kings Red Met.", "rouge", ""), ("0E0E", "Grenadill Black Met.", "noir", ""),
        ("X3X3", "Indium Grey Met.", "gris", ""), ("K2K2", "Pyrit Silver Met.", "argent", ""),
        ("Z3Z3", "Petroleum Blue Met.", "bleu", ""), ("5Z5Z", "Ravenna Blue Met.", "bleu", ""),
        ("L9L9", "Lapiz Blue Met.", "bleu", ""), ("9709", "Indium Grey Opaco", "gris", ""),
    ]),
    "Listino-prezzi-Volkswagen-Nuova-Tiguan": ([Cible("Tiguan", "CT1")], 2027, "02.12.2026", [
        ("5K5K", "Urano Grey pastello", "gris", ""), ("0Q0Q", "Pure White pastello", "blanc", ""),
        ("V2V2", "Nightshade Blue metallizzato", "bleu_fonce", ""), ("H8H8", "Maple Red", "rouge", ""),
        ("B0B0", "Dolphin Grey metallizzato", "gris", ""), ("F0F0", "Dolomite Silver metallizzato", "argent", ""),
        ("D4D4", "Velvet Green metallizzato", "vert", ""), ("0R0R", "Oryx White perlato", "blanc_nacre", ""),
        ("0E0E", "Grenadill Black metallizzato", "noir", ""),
    ]),
    "Listino-prezzi-Volkswagen-Nuova-Golf-Allestimenti-Sportivi": ([Cible("Golf", "Mk8", "2")], 2027, "27.11.2026", [
        ("5K5K", "Urano Grey", "gris", ""), ("0Q0Q", "Pure White", "blanc", ""),
        ("3Y3Y", "Crystal Ice Blue met.", "bleu_clair", ""), ("F0F0", "Dolomite Silver met.", "argent", ""),
        ("B0B0", "Dolphin Grey met.", "gris", ""), ("5R5R", "Anemone Blue met.", "bleu", ""),
        ("0E0E", "Grenadill Black met.", "noir", ""), ("X1X1", "Dark Moss met.", "vert_olive", ""),
        ("P8P8", "Kings Red met.", "rouge", ""), ("L9L9", "Lapiz Blue met.", "bleu", ""),
        ("0R0R", "Oryx White Perla", "blanc_nacre", ""),
    ]),
    "Listino-prezzi-Volkswagen-ID3": ([Cible("ID.3", "E1", "2")], 2026, "01.08.2025", [
        ("C2A1", "Moonstone Grey", "gris", ""), ("2YA1", "Glacier White metallizzato", "blanc", ""),
        ("1TA1", "Scale Silver metallizzato", "argent", ""), ("0E0E", "Grenadill Black metallizzato", "noir", ""),
        ("3KA1", "Costa Azul metallizzato", "bleu", ""), ("P8A1", "Kings Red metallizzato", "rouge", ""),
        ("H0A1", "Dark Olivine Green metallizzato", "vert_bouteille", ""),
        ("Z6A1", "Ultraviolet metallizzato", "violet", ""),
    ]),
    "Listino-prezzi-Volkswagen-ID4": ([Cible("ID.4", "E2", "2")], 2027, "16.07.2026", [
        ("C2", "Moonstone Grey", "gris", ""), ("2Y", "Glacier White metallizzato", "blanc", ""),
        ("2P", "Blue Dusk metallizzato", "bleu_fonce", ""), ("1T", "Scale Silver metallizzato", "argent", ""),
        ("3K", "Costa Azul metallizzato", "bleu", ""), ("0E0E", "Grenadill Black metallizzato", "noir", ""),
        ("P8", "Kings Red metallizzato", "rouge", ""),
    ]),
}

REMARQUES = {
    "Listino-prezzi-Volkswagen-Nuova-Golf-Allestimenti-Sportivi": "Listino des versions GTE, GTI et R (disponibilité par "
                                                                  "version non reprise).",
    "Listino-prezzi-Volkswagen-ID3": "Toit noir (A1) sauf Grenadill Black.",
    "Listino-prezzi-Volkswagen-ID4": "Listino : seuls les deux premiers caractères du code sont donnés (toit selon "
                                     "version, noir A1 sur GTX).",
}
VERIF = {
    ("Listino-prezzi-Volkswagen-T-Roc", "9709"): "Code « 9709 » (hors format habituel) : à vérifier.",
}


def finition(nom):
    n = nom.lower()
    if "opaco" in n:
        return "mate"
    if "perla" in n:
        return "nacree"
    if "met" in n:
        return "metallisee"
    if "pastello" in n or n.endswith(" uni"):
        return "unie"
    return "non_precisee"


COULEURS = [
    Couleur("Volkswagen", code, nom, teinte, finition(nom), cibles, URL.format(f=fichier),
            annees=(int(validita[-4:]), None),
            remarques=" ".join(x for x in (
                f"Listino prezzi Volkswagen Italia, Anno Modello {am}, validità {validita}.",
                REMARQUES.get(fichier, ""),
                f"Aussi en bicolore à toit noir (code {bicolore})." if bicolore else "") if x),
            a_verifier=[v for v in (VERIF.get((fichier, code)),) if v])
    for fichier, (cibles, am, validita, lignes) in LISTES.items() for code, nom, teinte, bicolore in lignes
]
