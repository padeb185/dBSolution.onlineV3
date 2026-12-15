# -*- coding: utf-8 -*-
"""
Škoda — « Product Guides » officiels de Škoda Ireland (skoda.ie/_doc/…), diapositive « Exterior Colours » :
chaque teinte y est donnée sous la forme « Nom (CODE – Solid / Metallic / Exclusive) ». Relus en décembre 2026.
Le code est le code commercial à quatre caractères (caisse + toit identiques) ; il ne remplace pas le code de
retouche de l'étiquette de peinture.
Rapprochement avec le référentiel (d'après la date du guide) :
  • Fabia (janv. 2027) → Fabia PJ ; Kamiq Facelift (janv. 2027) → Kamiq NW4 phase 2 ;
  • Scala Facelift (déc. 2025, copie du guide officiel publiée par le concessionnaire MSL Motor Group, msl.ie)
    → Scala NW phase 2 ; New Octavia (janv. 2027) → Octavia NX phase 2 ; Karoq (janv. 2027) → Karoq NU phase 2 ;
  • Kodiaq (janv. 2027) → Kodiaq PS ; Superb (janv. 2027) → Superb 3Y ;
  • Enyaq (avr. 2025) → Enyaq MEB phase 2 ; Elroq (janv. 2027) → Elroq MEB ; Epiq (mai 2026) et Peaq (août 2026).
Le Mamba Green de l'Octavia RS n'est pas repris : le guide lui donne le code 9P9P, déjà celui du Candy White
(coquille ; le guide Elroq donne I3I3 pour le Mamba Green).
Finition : Solid → unie ; Metallic → métallisée ; Exclusive → spéciale (les listes suisses disent « metallizzato
speciale ») ; Matt → mate. Teinte : classement CarsCosts d'après la désignation.
"""
from . import Cible, Couleur

IE = "https://www.skoda.ie/_doc/{}"
FIN = {"S": "unie", "M": "metallisee", "E": "speciale", "X": "mate"}

# clé : (cibles, source, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES = {
    "fabia": ([Cible("Fabia", "PJ")], IE.format("89218d64-1263-4c3b-aad7-6f47923cbde9"), "Fabia Product Guide, janvier 2027", 2027, [
        ("K4K4", "Energy Blue", "bleu", "S", "Pas en Monte Carlo."),
        ("9P9P", "Candy White", "blanc", "S", "Pas en Monte Carlo."),
        ("0B0B", "Timiano Green", "vert_clair", "S", ""),
        ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""), ("1Z1Z", "Black Magic", "noir", "M", ""),
        ("8X8X", "Race Blue", "bleu", "M", ""), ("B3B3", "Smokey Diamond Silver", "argent", "M", ""),
        ("2Y2Y", "Moon White", "blanc", "M", ""), ("K1K1", "Velvet Red", "rouge", "E", ""),
    ]),
    "kamiq": ([Cible("Kamiq", "NW4", "2")], IE.format("a861e8b9-11e3-4829-9a77-c5ddff0c08c4"), "Kamiq Facelift Product Guide, janvier 2027", 2027, [
        ("K4K4", "Energy Blue", "bleu", "S", ""), ("9P9P", "Candy White", "blanc", "S", ""),
        ("1Z1Z", "Black Magic", "noir", "M", ""), ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""),
        ("8X8X", "Race Blue", "bleu", "M", ""), ("2Y2Y", "Moon White", "blanc", "M", ""),
        ("B3B3", "Smokey Diamond Silver", "argent", "M", ""),
        ("K1K1", "Velvet Red", "rouge", "E", ""), ("2X2X", "Phoenix Orange", "orange", "E", ""),
    ]),
    "scala": ([Cible("Scala", "NW", "2")], "https://www.msl.ie/assets/1/product-brochures/skoda/edit_scala_my26_pg_december_cw48_2025.pdf",
              "Scala Facelift Product Guide, décembre 2025 (copie du guide Škoda Ireland publiée par MSL Motor Group)", 2025, [
        ("K4K4", "Energy Blue", "bleu", "S", ""), ("9P9P", "Candy White", "blanc", "S", ""),
        ("M3M3", "Steel Grey", "gris", "S", ""), ("1Z1Z", "Black Magic", "noir", "M", ""),
        ("8X8X", "Race Blue", "bleu", "M", ""), ("2Y2Y", "Moon White", "blanc", "M", ""),
        ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""), ("B3B3", "Smokey Diamond Silver", "argent", "M", ""),
        ("K1K1", "Velvet Red", "rouge", "E", ""),
    ]),
    "octavia": ([Cible("Octavia", "NX", "2")], IE.format("84f89261-ee2b-4e9d-8e34-519ef6ed35ea"), "New Octavia Product Guide, janvier 2027", 2027, [
        ("K4K4", "Energy Blue", "bleu", "S", "Pas en RS."), ("9P9P", "Candy White", "blanc", "S", "De série en RS."),
        ("M3M3", "Steel Grey", "gris", "S", ""), ("1Z1Z", "Black Magic", "noir", "M", ""),
        ("2Y2Y", "Moon White", "blanc", "M", ""), ("8X8X", "Race Blue", "bleu", "M", ""),
        ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""), ("B3B3", "Smokey Diamond Silver", "argent", "M", ""),
        ("K1K1", "Velvet Red", "rouge", "E", ""),
    ]),
    "karoq": ([Cible("Karoq", "NU", "2")], IE.format("2f1e9c3b-cb20-4c6c-b77e-e2c5287af939"), "Karoq Product Guide, janvier 2027", 2027, [
        ("K4K4", "Energy Blue", "bleu", "S", "Pas en Sportline."), ("M3M3", "Steel Grey", "gris", "S", ""),
        ("B3B3", "Smokey Diamond Silver", "argent", "M", ""), ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""),
        ("1Z1Z", "Black Magic", "noir", "M", ""), ("2Y2Y", "Moon White", "blanc", "M", ""),
        ("8X8X", "Race Blue", "bleu", "M", ""),
        ("K1K1", "Velvet Red", "rouge", "E", ""), ("2X2X", "Phoenix Orange", "orange", "E", ""),
    ]),
    "kodiaq": ([Cible("Kodiaq", "PS")], IE.format("43f4f086-3207-4b73-b662-08e53b774816"), "Kodiaq Product Guide, janvier 2027", 2027, [
        ("K4K4", "Energy Blue", "bleu", "S", ""), ("M3M3", "Steel Grey", "gris", "S", ""),
        ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""), ("B3B3", "Smokey Diamond Silver", "argent", "M", ""),
        ("8X8X", "Race Blue", "bleu", "M", ""), ("P4P4", "Bronx Gold", "or", "M", ""),
        ("2Y2Y", "Moon White", "blanc", "M", ""), ("1Z1Z", "Black Magic", "noir", "M", ""),
        ("K1K1", "Velvet Red", "rouge", "E", ""),
    ]),
    "superb": ([Cible("Superb", "3Y")], IE.format("2d9df154-7675-4ddc-b85a-9467dacb8499"), "Superb Product Guide, janvier 2027", 2027, [
        ("K4K4", "Energy Blue", "bleu", "S", ""), ("0Q0Q", "Purity White", "blanc", "S", ""),
        ("0A0A", "Cobalt Blue", "bleu", "M", ""), ("0E0E", "Ebony Black", "noir", "M", ""),
        ("W0W0", "Carmine Red", "rouge", "M", ""), ("F0F0", "Pebble Silver", "argent", "M", ""),
        ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""), ("S3S3", "Ice Tea Yellow", "jaune", "M", ""),
    ]),
    "enyaq": ([Cible("Enyaq", "MEB", "2")], IE.format("672fd0a9-0ca3-4911-90c2-40aa7c0f7576"), "Enyaq Product Guide, avril 2025", 2025, [
        ("K4K4", "Energy Blue", "bleu", "S", ""), ("M3M3", "Steel Gray", "gris", "S", ""),
        ("2Y2Y", "Moon White", "blanc", "M", ""), ("8E8E", "Brilliant Silver", "argent", "M", ""),
        ("1Z1Z", "Black Magic", "noir", "M", ""), ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""),
        ("8X8X", "Race Blue", "bleu", "M", ""),
        ("K1K1", "Velvet Red", "rouge", "E", ""), ("R2R2", "Olibo Green", "vert_olive", "E", ""),
    ]),
    "elroq": ([Cible("Elroq", "MEB")], IE.format("81a94000-312f-4eb2-9366-28e4fc70eafc"), "Elroq Product Guide, janvier 2027", 2027, [
        ("K4K4", "Energy Blue", "bleu", "S", ""), ("M3M3", "Steel Grey", "gris", "S", ""),
        ("0B0B", "Timiano Green", "vert_clair", "S", ""), ("I3I3", "Mamba Green", "vert_clair", "S", "RS seulement."),
        ("2Y2Y", "Moon White", "blanc", "M", ""), ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""),
        ("B3B3", "Smokey Diamond Silver", "argent", "M", ""), ("1Z1Z", "Black Magic", "noir", "M", ""),
        ("8X8X", "Race Blue", "bleu", "M", ""),
        ("K1K1", "Velvet Red", "rouge", "E", ""), ("R2R2", "Olibo Green", "vert_olive", "E", ""),
        ("O3O3", "Graphite Matt Grey", "gris_anthracite", "X", "RS seulement (option 5K6)."),
    ]),
    "epiq": ([Cible("Epiq", "MEB+")], IE.format("22a18f44-4e0b-417e-a1af-69d8a0737767"), "Epiq Product Guide, mai 2026", 2026, [
        ("6U6U", "Marble Grey", "gris", "S", ""), ("0B0B", "Timiano Green", "vert_clair", "S", ""),
        ("F0F0", "Pebble Silver", "argent", "M", ""), ("2T2T", "Mystery Black", "noir", "M", ""),
        ("3L3L", "Platinum White", "blanc", "M", ""), ("P8P8", "Jasper Red", "rouge", "E", ""),
    ]),
    "peaq": ([Cible("Peaq", "MEB+")], IE.format("e2d5d3c6-2542-46ed-a74d-68281d97bf80"), "Peaq Product Guide, août 2026", 2026, [
        ("K4K4", "Energy Blue", "bleu", "S", ""), ("M3M3", "Steel Grey", "gris", "S", ""),
        ("2Y2Y", "Moon White", "blanc", "M", ""), ("B3B3", "Smokey Diamond Silver", "argent", "M", ""),
        ("1Z1Z", "Black Magic", "noir", "M", ""), ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""),
        ("8X8X", "Race Blue", "bleu", "M", ""),
        ("4P4P", "Rosewood Beige", "beige", "E", ""), ("R2R2", "Olibo Green", "vert_olive", "E", ""),
        ("K1K1", "Velvet Red", "rouge", "E", ""),
    ]),
}

# --- Lot 2 (décembre 2026) : générations précédentes, anciens Product Guides de Škoda Ireland ----------------------
LISTES.update({
    "octavia_nx1": ([Cible("Octavia", "NX", "1")], "https://skoda.ie/_doc/a9d2a8eb-8b15-43a2-bd8e-4eb286b78490",
                    "Octavia Product Guide, juin 2023", 2020, [
        ("K4K4", "Energy Blue", "bleu", "S", "Pas en RS."), ("9P9P", "Candy White", "blanc", "S", ""),
        ("I3I3", "Mamba Green", "vert_clair", "S", "RS et Sportline seulement."),
        ("1Z1Z", "Black Magic", "noir", "M", ""), ("2Y2Y", "Moon White", "blanc", "M", ""),
        ("0F0F", "Lava Blue", "bleu", "M", "Pas en RS."), ("8X8X", "Race Blue", "bleu", "M", ""),
        ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""), ("8E8E", "Brilliant Silver", "argent", "M", ""),
        ("K1K1", "Velvet Red", "rouge", "E", ""), ("2X2X", "Phoenix Orange", "orange", "E", ""),
    ]),
    "kodiaq_ns2": ([Cible("Kodiaq", "NS", "2")], IE.format("2a1a16b3-8ab3-42c8-b4b7-2237abbc4707"),
                   "Kodiaq Product Guide, avril 2023", 2021, [
        ("K4K4", "Energy Blue", "bleu", "S", "Pas en Sportline."), ("M3M3", "Steel Grey", "gris", "S", ""),
        ("2Y2Y", "Moon White", "blanc", "M", ""), ("8E8E", "Brilliant Silver", "argent", "M", ""),
        ("0F0F", "Lava Blue", "bleu", "M", ""), ("1Z1Z", "Black Magic", "noir", "M", ""),
        ("8X8X", "Race Blue", "bleu", "M", ""), ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""),
        ("K1K1", "Velvet Red", "rouge", "E", ""),
    ]),
    "superb_3v2": ([Cible("Superb", "3V", "2")], IE.format("837b2f51-f0da-432c-9be4-e893a1e424ed"),
                   "Superb Product Guide, mars 2022", 2019, [
        ("K4K4", "Energy Blue", "bleu", "S", "Pas en Sportline."), ("M3M3", "Steel Grey", "gris", "S", "Sportline seulement."),
        ("0F0F", "Lava Blue", "bleu", "M", ""), ("8E8E", "Brilliant Silver", "argent", "M", ""),
        ("2Y2Y", "Moon White", "blanc", "M", ""), ("8X8X", "Race Blue", "bleu", "M", ""),
        ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""), ("1Z1Z", "Black Magic", "noir", "M", ""),
        ("K1K1", "Velvet Red", "rouge", "E", ""),
    ]),
    "enyaq_1": ([Cible("Enyaq", "MEB", "1")], IE.format("32ed18ce-c227-40d1-884a-94d5ccd637d7"),
                "Enyaq Product Guide, octobre 2023", 2020, [
        ("K4K4", "Energy Blue", "bleu", "S", ""), ("2Y2Y", "Moon White", "blanc", "M", ""),
        ("8E8E", "Brilliant Silver", "argent", "M", ""), ("1Z1Z", "Black Magic", "noir", "M", ""),
        ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""), ("K1K1", "Velvet Red", "rouge", "E", ""),
        ("2X2X", "Phoenix Orange", "orange", "E", ""), ("I3I3", "Mamba Green", "vert_clair", "S", "RS seulement."),
        ("H6H6", "Artic Silver", "argent", "M", "Imprimé « Artic »."), ("8X8X", "Race Blue", "bleu", "M", ""),
    ]),
})

LISTES["kamiq_nw4_1"] = ([Cible("Kamiq", "NW4", "1")], IE.format("3674cab9-700f-485a-b409-9812accc99ad"),
                         "Kamiq Product Guide, novembre 2022", 2019, [
    ("K4K4", "Energy Blue", "bleu", "S", ""), ("9P9P", "Candy White", "blanc", "S", ""),
    ("1Z1Z", "Black Magic", "noir", "M", ""), ("K1K1", "Velvet Red", "rouge", "E", ""),
    ("2Y2Y", "Moon White", "blanc", "M", ""), ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""),
    ("8X8X", "Race Blue", "bleu", "M", ""), ("8E8E", "Brilliant Silver", "argent", "M", ""),
    ("2X2X", "Phoenix Orange", "orange", "E", ""),
])

COULEURS = [
    Couleur("Skoda", code, nom, teinte, FIN[f], cibles, src, annees=(annee, None),
            remarques=f"{libelle} (Škoda Ireland). {'Couleur « Exclusive ». ' if f == 'E' else ''}{rem}".strip())
    for cle, (cibles, src, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]

# --- Brochures et listes Škoda UK, copies publiées par xr793.com : code couleur Škoda (doublé) imprimé ---
_FS = {"U": "unie", "M": "metallisee", "N": "nacree", "?": "non_precisee"}
_NVRS = "Pas en vRS."
LISTES_SK_UK = {
    "octavia_1u_2": ([Cible("Octavia", "1U", "2")], "https://xr793.com/wp-content/uploads/2022/09/2004-Skoda-Octavia-UK.pdf",
                     "Brochure Škoda Octavia UK, édition 09/03", 2003, [
        ("F7F7", "Stone Grey Metallic", "gris", "M", _NVRS), ("M7M7", "Eucalyptus Metallic", "vert_clair", "M", _NVRS),
        ("X9X9", "Admiral Blue Metallic", "bleu_fonce", "M", _NVRS + " Plus produite à partir de la semaine 46."),
        ("9P9P", "Candy White", "blanc", "U", "Pas en vRS ni Laurin & Klement."),
        ("7Q7Q", "Cayenne Metallic", "rouge_fonce", "M", _NVRS + " Plus produite à partir de la semaine 04/2004."),
        ("8Q8Q", "Lemon Yellow", "jaune", "U", "vRS seulement."), ("6D6D", "Dynamic Blue", "bleu", "U", "Pas en vRS ni Laurin & Klement."),
        ("D7D7", "Dark Blue Metallic", "bleu_fonce", "M", _NVRS), ("1B1B", "Diamond Silver Metallic", "argent", "M", ""),
        ("1Z1Z", "Black Magic Pearl-effect", "noir", "N", ""), ("8T8T", "Corrida Red", "rouge", "U", "Pas en Laurin & Klement."),
        ("U9U9", "Graphite Grey Metallic", "gris_anthracite", "M", _NVRS + " À partir de la semaine 32."), ("3Y3Y", "Nature Green Metallic", "vert", "M", _NVRS),
    ]),
    "superb_3t_1": ([Cible("Superb", "3T", "1")], "https://xr793.com/wp-content/uploads/2022/09/2010-Skoda-Superb-Specs-Prices-UK.pdf",
                    "Spécifications et prix Škoda Superb UK, édition 01/10 ; une mention « Estate only » non rattachable à une teinte", 2010, [
        ("7R7R", "Amazonian Green metallic", "vert_bouteille", "M", ""), ("9P9P", "Candy White", "blanc", "?", "Type non imprimé."),
        ("Z5Z5", "Pacific Blue", "bleu_fonce", "?", "Type non imprimé."), ("4K4K", "Cappuccino metallic", "beige", "M", ""),
        ("1Z1Z", "Black Magic pearl effect", "noir", "N", ""), ("6Q6Q", "Mocca metallic", "marron", "M", ""),
        ("X7X7", "Rosso Brunello metallic", "rouge_fonce", "M", ""), ("8D8D", "Storm Blue metallic", "bleu_fonce", "M", ""),
        ("2G2G", "Steel Grey metallic", "gris", "M", ""), ("8E8E", "Brilliant Silver metallic", "argent", "M", ""),
        ("3X3X", "Amethyst Purple", "violet", "?", "Type non imprimé."),
    ]),
}
COULEURS += [
    Couleur("Skoda", code, nom, teinte, _FS[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (copie publiée par xr793.com) ; noms anglais.", rem) if x))
    for cle, (cibles, src, libelle, annee, lignes) in LISTES_SK_UK.items() for code, nom, teinte, f, rem in lignes
]
