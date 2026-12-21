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

# --- Brochures Volkswagen UK (copies publiées par xr793.com) : code à 2 caractères imprimé, écrit ici doublé comme le reste du fichier ---
_VWF = {"U": "unie", "M": "metallisee", "N": "nacree"}
LISTES_VW_UK = {
    "passat_b5_2": ([Cible("Passat", "B5", "2")], "https://xr793.com/wp-content/uploads/2022/12/2002-VW-Passat-Saloon-UK.pdf",
                    "Brochure Volkswagen Passat Saloon UK, millésime 2003, édition du 10 mai 2002", 2002, [
        ("A1", "Black", "noir", "U", ""), ("K1", "Maritime Blue", "bleu_fonce", "U", ""), ("L7", "Racing Green", "vert_bouteille", "U", ""),
        ("B4", "Candy White", "blanc", "U", ""), ("1W", "Desert Beige", "beige", "M", ""), ("2A", "Urban Grey", "gris", "M", ""),
        ("3P", "Fresco Green", "vert", "M", ""), ("5A", "Silver Blue", "bleu_clair", "M", ""), ("8E", "Reflex Silver", "argent", "M", ""),
        ("9Y", "Pine Green", "vert_bouteille", "M", ""), ("F8", "Grey Anthracite", "gris_anthracite", "N", ""),
        ("Q7", "Colorado Red", "rouge_fonce", "N", ""), ("Z4", "Diamond Black", "noir", "N", "Type lu dans le nuancier (liste mise en page de façon confuse)."),
        ("7D", "Indigo Blue", "bleu_fonce", "N", ""), ("8J", "Inky Blue", "bleu_fonce", "N", ""),
    ]),
    "passat_b6_1": ([Cible("Passat", "B6", "1")], "https://xr793.com/wp-content/uploads/2022/12/2009-VW-Passat-UK.pdf",
                    "Brochure Volkswagen Passat UK, édition du 1er juillet 2009", 2009, [
        ("B4", "Candy White", "blanc", "U", "Aussi en R36."), ("A1", "Black", "noir", "U", ""), ("G2", "Tornado Red", "rouge", "U", "Aussi en R36."),
        ("K1", "Maritime Blue", "bleu_fonce", "U", ""), ("7B", "Silver Leaf", "argent", "M", ""), ("8E", "Reflex Silver", "argent", "M", "Aussi en R36."),
        ("9H", "Iron Grey", "gris_anthracite", "M", ""), ("C9", "Island Grey", "gris", "N", ""), ("P6", "Shadow Blue", "bleu_fonce", "M", ""),
        ("2T", "Deep Black", "noir", "N", ""), ("3Q", "Mocca Anthracite", "marron", "N", ""),
        ("7Q", "Biscay Blue", "bleu", "N", "R-Line et R36 seulement."), ("Z4", "Diamond Black", "noir", "N", "R36 seulement."),
    ]),
    "passat_b7_1": ([Cible("Passat", "B7", "1")], "https://xr793.com/wp-content/uploads/2022/12/2014-VW-Passat-1-UK.pdf",
                    "Brochure Volkswagen Passat UK, édition du 1er juillet 2014 ; liste nacrée peut-être incomplète à la lecture", 2014, [
        ("5K", "Urano Grey", "gris", "U", ""), ("B4", "Candy White", "blanc", "U", ""), ("G2", "Tornado Red", "rouge", "U", "Pas en BlueMotion."),
        ("7S", "Autumn Brown", "marron", "M", ""), ("8E", "Reflex Silver", "argent", "M", "Imprimé « Refex Silver »."),
        ("K5", "Tungsten Silver", "argent", "M", "Pas en Executive / Executive Style avec pack R-Line."),
        ("P0", "Dark Oak Brown", "marron", "M", ""), ("Z2", "Night Blue", "bleu_fonce", "M", ""),
        ("2T", "Deep Black", "noir", "N", ""), ("C9", "Island Grey", "gris", "N", ""),
    ]),
    "touran_1t_2": ([Cible("Touran", "1T", "2")], "https://xr793.com/wp-content/uploads/2022/12/2009-VW-Touran-UK.pdf",
                    "Brochure Volkswagen Touran UK, édition du 1er octobre 2009", 2009, [
        ("B4", "Candy White", "blanc", "U", ""), ("F3", "Indian Blue", "bleu", "U", ""), ("2K", "Wild Cherry", "rouge_fonce", "M", ""),
        ("7B", "Silver Leaf", "argent", "M", ""), ("8E", "Reflex Silver", "argent", "M", ""), ("P6", "Shadow Blue", "bleu_fonce", "M", ""),
        ("X9", "Slate Grey", "gris", "M", ""), ("Z3", "Mountain Grey", "gris_anthracite", "M", ""), ("2T", "Deep Black", "noir", "N", ""),
        ("7Q", "Biscay Blue", "bleu", "N", ""), ("E5", "Venetian Green", "vert", "N", ""),
    ]),
}
COULEURS += [
    Couleur("Volkswagen", code * 2, nom, teinte, _VWF[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (copie publiée par xr793.com) ; code imprimé « {code} ».", rem) if x))
    for cle, (cibles, src, libelle, annee, lignes) in LISTES_VW_UK.items() for code, nom, teinte, f, rem in lignes
]

LISTES_VW_UK2 = {
    "golf_mk5_1": ([Cible("Golf", "Mk5", "1")], "https://xr793.com/wp-content/uploads/2022/12/2008-VW-Golf-UK.pdf",
                   "Brochure Volkswagen Golf UK, édition du 1er juillet 2008", 2008, [
        ("D3", "Ink Blue", "bleu_fonce", "U", "Pas en R32 ni GT Sport."), ("G2", "Tornado Red", "rouge", "U", ""), ("A1", "Black", "noir", "U", ""),
        ("B4", "Candy White", "blanc", "U", "GTI et R32 seulement (R32 : avec toit ouvrant en option)."),
        ("8E", "Reflex Silver", "argent", "M", ""), ("P6", "Shadow Blue", "bleu_fonce", "M", ""), ("X6", "Steel Grey", "gris", "M", ""),
        ("6X", "Deep Blue", "bleu_fonce", "N", "R32 seulement."), ("W9", "Blue Graphite", "gris_anthracite", "N", "Pas en R32."),
        ("Z4", "Diamond Black", "noir", "N", ""),
    ]),
    "golf_mk6_1": ([Cible("Golf", "Mk6", "1")], "https://xr793.com/wp-content/uploads/2022/12/2009-VW-Golf-UK.pdf",
                   "Brochure Volkswagen Golf UK, édition du 1er juillet 2009", 2009, [
        ("B4", "Candy White", "blanc", "U", ""), ("G2", "Tornado Red", "rouge", "U", ""), ("A1", "Black", "noir", "U", ""),
        ("7B", "Silver Leaf", "argent", "M", ""), ("8E", "Reflex Silver", "argent", "M", ""), ("2T", "Deep Black", "noir", "N", ""),
        ("W9", "Blue Graphite", "gris_anthracite", "N", ""), ("5R", "Georgia Blue", "bleu", "M", ""), ("1U", "Passion Red", "rouge_fonce", "M", ""),
        ("P6", "Shadow Blue", "bleu_fonce", "M", ""), ("X6", "Steel Grey", "gris", "M", ""),
    ]),
    "polo_9n_2": ([Cible("Polo", "9N", "2")], "https://xr793.com/wp-content/uploads/2022/12/2008-VW-Polo-UK.pdf",
                  "Brochure Volkswagen Polo UK, édition du 1er novembre 2008 ; liste partielle lue (teintes GTI / BlueMotion surtout)", 2008, [
        ("P6", "Shadow Blue", "bleu_fonce", "M", "GTI seulement."), ("A1", "Black", "noir", "U", "BlueMotion et GTI."),
        ("B4", "Candy White", "blanc", "U", "BlueMotion et GTI."), ("D8", "Flash Red", "rouge", "U", "GTI seulement."),
        ("E1", "Summer Blue", "bleu_clair", "U", ""), ("Z4", "Diamond Black", "noir", "N", "GTI seulement."),
        ("8E", "Reflex Silver", "argent", "M", "BlueMotion et GTI."), ("F8", "Grey Anthracite", "gris_anthracite", "N", "BlueMotion seulement."),
    ]),
    "tiguan_5n_1": ([Cible("Tiguan", "5N", "1")], "https://xr793.com/wp-content/uploads/2022/12/2009-VW-Tiguan-R-Line-UK.pdf",
                    "Brochure Volkswagen Tiguan R Line UK, édition du 14 avril 2009 ; teintes de la finition R Line", 2009, [
        ("B4", "Candy White", "blanc", "U", ""), ("8E", "Reflex Silver", "argent", "M", ""), ("Z3", "Mountain Grey", "gris_anthracite", "M", ""),
        ("2T", "Deep Black", "noir", "N", ""), ("7Q", "Biscay Blue", "bleu", "N", ""),
    ]),
}
COULEURS += [
    Couleur("Volkswagen", code * 2, nom, teinte, _VWF[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (copie publiée par xr793.com) ; code imprimé « {code} ».", rem) if x))
    for cle, (cibles, src, libelle, annee, lignes) in LISTES_VW_UK2.items() for code, nom, teinte, f, rem in lignes
]
COULEURS.append(Couleur("Volkswagen", "", "Ice Silver", "argent", "metallisee", [Cible("Polo", "9N", "2")],
    "https://xr793.com/wp-content/uploads/2022/12/2008-VW-Polo-UK.pdf", annees=(2008, None),
    remarques="Brochure Volkswagen Polo UK, édition du 1er novembre 2008 (copie publiée par xr793.com) ; BlueMotion seulement ; code lu « 9020 », non repris.",
    a_verifier=["code"]))

# --- Listino prezzi Gamma Volkswagen MY26 (volkswagen.it, recueil de tous les listini) et listino ID. Polo AM 2027 ---
_GAMMA = URL.format(f="Listino-prezzi-Gamma-Volkswagen_MY26")
LISTES_GAMMA = [
    # (cibles, source, modèle et validité dans le listino, année, [(code, désignation, teinte)], remarque commune)
    ([Cible("T-Roc", "A2", "1")], _GAMMA, "Nuovo T-Roc, Anno Modello 2026, validità 02.12.2025", 2025, [
        ("U3U3", "Canary Yellow pastello", "jaune"), ("0Q0Q", "Pure White pastello", "blanc"),
        ("H5H5", "Flame Red met. (metallizzato premium)", "rouge"), ("7X7X", "Celestial Blue met.", "bleu"),
        ("A6A6", "Wolf Grey met.", "gris"), ("0E0E", "Grenadill Black met.", "noir"),
    ], "Toit noir à contraste (A1) de série sur Style, non disponible avec Grenadill Black ; Life et R-Line : toit couleur caisse."),
    ([Cible("ID.7", "ED", "1")], _GAMMA, "ID.7 et ID.7 Tourer, Anno Modello 2026, validità 10.07.2025", 2025, [
        ("C2", "Moonstone Grey pastello", "gris"), ("2Y", "Glacier White metallizzato", "blanc"),
        ("1T", "Scale Silver metallizzato", "argent"), ("5Y", "Stonewashed Blue metallizzato", "bleu"),
        ("0E0E", "Grenadill Black metallizzato", "noir"), ("8H", "Aquamarine Blue metallizzato", "turquoise"),
        ("P8", "Kings Red metallizzato", "rouge"),
    ], "Listino : seuls les deux premiers caractères du code sont donnés (« ** » = couleur du toit) ; toit noir à contraste "
       "avec le pack PA5 ou sur GTX Plus."),
    ([Cible("Tayron", "CT2", "1")], _GAMMA, "Tayron, Anno Modello 2026, validità 20.11.2025 / 01.12.2025", 2025, [
        ("5K5K", "Urano Grey pastello", "gris"), ("0Q0Q", "Pure White pastello", "blanc"),
        ("V2V2", "Nightshade Blue metallizzato", "bleu_fonce"), ("B0B0", "Dolphin Grey metallizzato", "gris"),
        ("F0F0", "Dolomite Silver metallizzato", "argent"), ("D4D4", "Velvet Green metallizzato", "vert"),
        ("Z6Z6", "Ultraviolet metallizzato", "violet"), ("0E0E", "Grenadill Black metallizzato", "noir"),
        ("0R0R", "Oryx White perlato", "blanc_nacre"),
    ], "Nuancier commun avec la Tiguan dans le listino (la Tayron a l'Ultraviolet à la place du Persimmon Red)."),
    ([Cible("ID. Polo", "MEB+", "1")], URL.format(f="Listino-prezzi-Volkswagen-ID-Polo"),
     "ID. Polo, Anno Modello 2027, validità 31.10.2026", 2026, [
        ("R1R1", "Python Yellow metallizzato", "jaune"), ("B4B4", "Candy White", "blanc"),
        ("7X7X", "Celestial Blue metallizzato", "bleu"), ("0E0E", "Grenadill Black metallizzato", "noir"),
        ("F0F0", "Dolomite Silver metallizzato", "argent"), ("S7S7", "Magnetic Grey metallizzato", "gris"),
        ("G2G2", "Tornado Red", "rouge"),
    ], "Pas de toit à contraste au listino."),
]
COULEURS += [
    Couleur("Volkswagen", code, nom, teinte, finition(nom), cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"Listino prezzi Volkswagen Italia : {libelle}.", rem,
                                            "Finition non indiquée au listino (indiquée « metallizzato » dans le tableau des prix, pas dans la légende)."
                                            if code == "G2G2" else "") if x))
    for cibles, src, libelle, annee, lignes, rem in LISTES_GAMMA for code, nom, teinte in lignes
]
