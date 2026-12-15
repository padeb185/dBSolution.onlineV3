# -*- coding: utf-8 -*-
"""
Nissan — Preislisten officielles de Nissan Deutschland (nissan.de/content/dam/Nissan/de/Pricelists_and_Brochures/…),
tableau « Farben » (Wagenfarbe / Dachfarbe / Farbcode) : code peinture Nissan à trois caractères (QBE, GAT, KAD…),
qui est aussi celui de l'étiquette du véhicule. Les teintes bicolores ont leur propre code (ex. XKJ = QBE + toit
GAT) : repris en remarque de la teinte de caisse. Relues en décembre 2026.
La nouvelle Micra (base Renault 5) reprend les codes Renault (369, KQG, GNE, RRE).
Finition : le texte extrait de ces Preislisten ne relie pas toujours chaque teinte à sa rubrique (Solid, Metallic,
Perleffekt, Premium Uni-Effekt). Classement retenu : rubrique lisible sur nissan.de (Solid White 326, Pure White
369 → unie ; Pearl White QBE, Pearl Black GAT → nacrée ; Ceramic Grey KBY « Premium-Lackierung Uni-Effekt » →
spéciale) ; pour le Qashqai, marqueurs (M)/(P) de la Preisliste autrichienne MY26 (copie publiée par le
concessionnaire Vogl, vogl-auto.at) ; sinon → non précisée.
Rapprochement : Qashqai (Stand 03.11.2026) → J12 phase 2 ; Juke (10.11.2026) → F16 phase 2 ; Micra (10.11.2026)
→ AmpR Small ; Ariya (05.11.2026) → FE0.
"""
from . import Cible, Couleur

DE = "https://www.nissan.de/content/dam/Nissan/de/Pricelists_and_Brochures/{}"
FIN = {"U": "unie", "M": "metallisee", "N": "nacree", "S": "speciale", "?": "non_precisee"}

# clé : (cibles, chemin, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES = {
    "qashqai": ([Cible("Qashqai", "J12", "2")], "Qashqai/qashqai-preisliste.pdf", "Preisliste Nissan Qashqai, Stand 03.11.2026", 2026, [
        ("NBV", "Fuji Sunset Red", "rouge", "N", "Bicolore toit Pearl Black : YAU."),
        ("RCF", "Magnetic Blue", "bleu", "M", "Bicolore toit Pearl Black : XGZ."),
        ("FAP", "Deep Ocean", "bleu_fonce", "N", "Bicolore toit Pearl Black : YBJ."),
        ("QBE", "Pearl White", "blanc_nacre", "N", "Bicolore toit Pearl Black : XKJ."),
        ("GAT", "Pearl Black", "noir", "N", ""),
        ("KAD", "Dark Grey", "gris_anthracite", "M", ""),
        ("KBY", "Ceramic Grey", "gris_clair", "S", "Bicolore toit Pearl Black : XEX."),
    ]),
    "juke": ([Cible("Juke", "F16", "2")], "Juke/juke-preisliste.pdf", "Preisliste Nissan Juke, Stand 10.11.2026", 2026, [
        ("326", "Solid White", "blanc", "U", "Teinte sans supplément."),
        ("GAT", "Pearl Black", "noir", "N", ""),
        ("RCF", "Magnetic Blue", "bleu", "?", "Bicolore toit noir (KH3) : XGZ."),
        ("NBV", "Fuji Sunset Red", "rouge", "?", "Bicolore toit noir (KH3) : YAU."),
        ("QBE", "Pearl White", "blanc_nacre", "N", "Bicolore toit noir (KH3) : XKJ."),
        ("KAD", "Dark Grey", "gris_anthracite", "?", "Bicolore toit noir (KH3) : GAQ."),
        ("KBY", "Ceramic Grey", "gris_clair", "S", "Bicolore toit noir (KH3) : XEX."),
        ("FAP", "Deep Ocean", "bleu_fonce", "?", "Seulement en bicolore toit noir (KH3) : YBJ."),
    ]),
    "micra": ([Cible("Micra", "AmpR Small")], "Micra/micra-preisliste.pdf", "Preisliste Nissan Micra, Stand 10.11.2026", 2026, [
        ("369", "Pure White", "blanc", "U", "Teinte sans supplément ; bicolores : XUF (toit Mystery Black), YWY (toit Elegant Silver)."),
        ("RCN", "Authentic Blue", "bleu", "?", "Bicolore toit Mystery Black : YZF."),
        ("NPT", "Rebel Red", "rouge", "?", "Bicolore toit Mystery Black : YZA."),
        ("KQG", "Elegant Silver", "argent", "?", "Bicolore toit Mystery Black : YUY."),
        ("RRE", "Noble Marine", "bleu_fonce", "?", "Bicolores : YWW (toit Mystery Black), YWZ (toit Elegant Silver)."),
        ("GNE", "Mystery Black", "noir", "?", "Bicolore toit Elegant Silver : YWX."),
    ]),
    "ariya": ([Cible("Ariya", "FE0")], "Ariya/ariya-preisliste.pdf", "Preisliste Nissan Ariya, Stand 05.11.2026", 2026, [
        ("KBY", "Ceramic Grey", "gris_clair", "S", ""), ("KAD", "Dark Grey", "gris_anthracite", "?", ""),
        ("DAP", "Aurora Green", "vert", "?", ""), ("GAT", "Pearl Black", "noir", "N", ""),
    ]),
}

COULEURS = [
    Couleur("Nissan", code, nom, teinte, FIN[f], cibles, DE.format(chemin), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Nissan Deutschland).", rem) if x))
    for cle, (cibles, chemin, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]

# --- Extension 2000+ (décembre 2026) : Preislisten / prislistor Nissan plus anciennes ----------------------------
# clé : (cibles, url, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES2 = {
    "xtrail_t32": ([Cible("X-Trail", "T32", "1")], "https://www.nissan.de/content/dam/Nissan/de/brochures/pkw/x-trail-preisliste.pdf",
                   "Preisliste Nissan X-Trail, gültig ab 01. November 2021 (Nissan Deutschland)", 2021, [
        ("G41", "Black", "noir", "M", ""), ("K23", "Silver", "argent", "M", ""), ("KAD", "Dark Grey", "gris_anthracite", "M", ""),
        ("QAB", "Pearl White", "blanc_nacre", "N", ""), ("NBF", "Palatial Ruby", "rouge_fonce", "N", ""),
        ("EBB", "Monarch Orange", "orange", "N", ""), ("RAW", "Caspian Blue", "bleu", "N", ""),
        ("CAS", "Imperial Amber", "marron", "N", ""),
    ]),
    "qashqai_j11_2": ([Cible("Qashqai", "J11", "2")], "https://professional.auto-motor-und-sport.de/static-download/news/3376127/114502_Qashqai_-_Preise.pdf",
                      "Preisliste Nissan Qashqai, gültig ab 07. September 2018 (Nissan Deutschland ; copie publiée par auto motor und sport)", 2018, [
        ("Z10", "Solid Red", "rouge", "U", ""), ("326", "Solid White", "blanc", "U", ""),
        ("Z11", "Black", "noir", "M", ""), ("KAD", "Dark Grey", "gris_anthracite", "M", ""),
        ("KY0", "Silver", "argent", "M", ""), ("GAB", "Night Shade", "violet", "M", ""),
        ("NAJ", "New Red", "rouge", "M", ""), ("CAN", "Bronze", "bronze", "M", ""),
        ("RBN", "Ink Blue", "bleu_fonce", "M", ""), ("RCA", "Vivid Blue", "bleu", "M", ""),
        ("QAB", "Pearl White", "blanc_nacre", "N", ""),
    ]),
    "leaf_ze1": ([Cible("Leaf", "ZE1", "1")], "https://www.nissan.se/content/dam/Nissan/se/brochures/pricelists/LEAF_Kundprislista_MY22.pdf",
                 "Nissan LEAF Kundprislista MY22 (Nissan Sverige) ; teintes bicolores non reprises", 2022, [
        ("326", "White", "blanc", "U", ""), ("Z10", "Red", "rouge", "U", ""),
        ("KAD", "Dark Metal Grey", "gris_anthracite", "M", ""), ("RCJ", "Universal Blue", "bleu", "M", ""),
        ("Z11", "Black", "noir", "M", ""), ("QAB", "Pearl White", "blanc_nacre", "N", ""),
    ]),
}
LISTES2["xtrail_t33"] = ([Cible("X-Trail", "T33", "1")], "https://vogl-auto.at/app/uploads/2024/10/2024-05-20_X-Trail_MY24.pdf",
    "Preisliste Nissan X-Trail MY24, gültig ab 20. Mai 2024 (Nissan Österreich ; copie publiée par le concessionnaire Vogl)", 2024, [
    ("QAK", "Solid White", "blanc", "U", "Sans supplément."),
    ("G41", "Diamond Black", "noir", "N", ""), ("QBE", "Pearl White", "blanc_nacre", "N", "Bicolore toit noir : XKJ."),
    ("K23", "Silver", "argent", "M", ""), ("KAD", "Dark Grey", "gris_anthracite", "M", ""),
    ("RBY", "Blue", "bleu", "M", "Bicolore toit noir : XEU."), ("NBL", "Tinted Red", "rouge_fonce", "M", ""),
    ("KAY", "Champagne Silver", "beige", "M", "Bicolore toit noir : XEW."),
    ("KBY", "Ceramic Grey", "gris_clair", "N", "Bicolore toit noir : XEX."),
])
COULEURS += [
    Couleur("Nissan", code, nom, teinte, FIN[f], cibles, url, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x))
    for cle, (cibles, url, libelle, annee, lignes) in LISTES2.items() for code, nom, teinte, f, rem in lignes
]

# --- Brochures Nissan UK (Nissan Motor GB), copies publiées par xr793.com ; noms anglais ---
_FN = {"U": "unie", "M": "metallisee", "N": "nacree", "?": "non_precisee"}
_NXR = "https://xr793.com/wp-content/uploads/2022/10/{}"
_K13 = "Code imprimé {} (appariement nom/code incertain dans le texte du PDF)."
LISTES_NI_UK = {
    "xtrail_t30": ([Cible("X-Trail", "T30", "1")], "2003-Nissan-X-Trail-UK.pdf", "Brochure Nissan X-Trail UK, 2003", 2003, [
        ("QM1", "Alabaster", "blanc", "U", ""), ("AX6", "Chilli Pepper", "rouge", "U", ""), ("KH3", "Kuro Black", "noir", "?", "Type peu lisible (unie probable)."),
        ("KX4", "Zinc", "gris", "M", ""), ("FX0", "Cyclone", "gris_anthracite", "M", ""), ("AX5", "Merlot", "rouge_fonce", "N", "« Pearl metallic »."),
        ("DS2", "Fairway Green", "vert_bouteille", "N", "« Pearl metallic »."), ("BW6", "Aruba Blue", "bleu", "N", "« Pearl metallic »."),
    ]),
    "xtrail_t31": ([Cible("X-Trail", "T31", "1")], "2009-Nissan-X-Trail-UK.pdf", "Brochure électronique Nissan X-Trail UK, septembre 2008 ; sans code", 2008, [
        ("", "Chilli Pepper", "rouge", "U", ""), ("", "Thundercloud", "gris", "M", ""), ("", "Ebisu Black", "noir", "M", ""),
        ("", "Pearl White", "blanc_nacre", "N", "Marque « P » non définie dans la légende."), ("", "Savannah", "beige", "M", ""),
        ("", "Twilight Grey", "gris_anthracite", "M", ""), ("", "Atlas Blue", "bleu_fonce", "M", ""), ("", "Blade", "argent", "M", ""),
    ]),
    "note_e11": ([Cible("Note", "E11", "1")], "2008-Nissan-NOTE-UK.pdf", "Brochure électronique Nissan Note UK, octobre 2008 ; sans code", 2008, [
        ("", "Arctic White", "blanc", "U", ""), ("", "Blade", "argent", "M", ""), ("", "Caffé Latte", "marron", "M", ""), ("", "Cayman Blue", "bleu", "M", ""),
        ("", "Faded Denim", "bleu", "M", ""), ("", "Flame Red", "rouge", "U", ""), ("", "Intense Blue", "bleu_fonce", "M", ""),
        ("", "Pearl Black", "noir", "M", "Imprimée « M »."), ("", "Emotion Red", "rouge_fonce", "M", ""),
    ]),
    "micra_k12": ([Cible("Micra", "K12", "1")], "2006-Nissan-Micra-UK.pdf", "Brochure électronique Nissan Micra UK, février 2006 ; sans code ni type lisible", 2006, [
        ("", "Pacific Blue", "bleu", "?", ""), ("", "Blade Techno Grey", "gris", "?", ""), ("", "Arctic White", "blanc", "?", ""), ("", "Flame Red", "rouge", "?", ""),
        ("", "Vanilla", "creme", "?", ""), ("", "Emotion Red", "rouge_fonce", "?", ""), ("", "Nero Black", "noir", "?", ""), ("", "Soft Green", "vert_clair", "?", ""),
        ("", "Caffé Latte", "marron", "?", ""), ("", "Cool Blue", "bleu_clair", "?", ""), ("", "Aruba Blue", "bleu", "?", ""),
    ]),
    "micra_k13": ([Cible("Micra", "K13", "1")], "2011-Nissan-Micra-UK.pdf", "Brochure électronique nouvelle Nissan Micra UK, 2011 ; types non imprimés", 2011, [
        ("", "Shiraz", "rouge_fonce", "?", _K13.format("AY4")), ("", "Pearl White", "blanc_nacre", "N", _K13.format("QX1")),
        ("", "Alabaster White", "blanc", "?", _K13.format("QM1")), ("", "Tungsten Grey", "gris_anthracite", "?", _K13.format("FAA")),
        ("", "Tangerine", "orange", "?", _K13.format("A55")), ("", "Kuro Black", "noir", "?", _K13.format("KH3")),
        ("", "Active Blue", "bleu", "?", _K13.format("B51")), ("", "Nightshade", "violet", "?", _K13.format("GAB")),
        ("", "Spring Green", "vert_clair", "?", _K13.format("JAD")), ("", "Universal Silver", "argent", "?", _K13.format("K23")),
    ]),
}
COULEURS += [
    Couleur("Nissan", code, nom, teinte, _FN[f], cibles, _NXR.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Nissan UK ; copie publiée par xr793.com).", rem) if x))
    for cle, (cibles, fichier, libelle, annee, lignes) in LISTES_NI_UK.items() for code, nom, teinte, f, rem in lignes
]
