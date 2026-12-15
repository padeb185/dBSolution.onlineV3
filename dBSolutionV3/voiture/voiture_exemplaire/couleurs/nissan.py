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
