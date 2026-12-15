# -*- coding: utf-8 -*-
"""
Dacia — listes de prix officielles de Dacia (cdn.group.renault.com) : Dacia Suisse pour le Duster (« Prezzi ed
equipaggiamenti Nº 1.12 / da maggio 2025 », couleurs en français) et Dacia Italia pour le Bigster (« Listino
Prezzi del 10/11/2026 ») et le Jogger (« Listino Prezzi del 20/11/2026 »). Code peinture Renault à trois
caractères (369, KQG, 676…), celui de l'étiquette du véhicule. Relus en décembre 2026.
Seules les paires code + nom sûres sont reprises :
  • Jogger : le texte extrait mélange les colonnes ; seuls KPW Grigio Road et KQG Grigio Scisto (recoupés sur
    les listini Renault 4 et Bigster) sont repris.
  • Duster : KQM Kaki Lichen et HNV Sandstone sont imprimés sur la même ligne, appariés dans l'ordre.
  • DQK s'appelle « Vert Cèdre » sur le Duster suisse et « Verde Oxide » sur le Bigster italien : repris tel quel.
  • Spring (listino du 18/11/2026) non repris : seuls les noms sont lisibles, pas leur code.
Finition : 369 (blanc glacier, « opaca ») → unie ; 676, CNZ, DQK, KQG → métallisée (renvoi « Vernice
metallizzata » du listino Duster) ; autres → non précisée.
Rapprochement : Duster et Bigster → CMF-B ; Jogger → RJI phase 2.
"""
from . import Cible, Couleur

CH = "https://cdn.group.renault.com/dac/ch/dacia-new-cars/pricelists/Duster_PL_i.pdf.pdf"
IT = "https://cdn.group.renault.com/dac/it/listini/{}.pdf"
METAL = {"676", "CNZ", "DQK", "KQG"}

# clé : (cibles, source, libellé, année, [(code, nom, teinte, remarque)])
LISTES = {
    "duster": ([Cible("Duster", "CMF-B")], CH, "Dacia Suisse, Duster prezzi ed equipaggiamenti Nº 1.12, da maggio 2025", 2025, [
        ("369", "Blanc Glacier", "blanc", "Teinte sans supplément."),
        ("KQM", "Kaki Lichen", "vert_olive", ""), ("HNV", "Sandstone", "beige", ""),
        ("676", "Noir Nacré", "noir", ""), ("CNZ", "Brun Terracotta", "marron", ""),
        ("DQK", "Vert Cèdre", "vert_bouteille", ""), ("KQG", "Gris Schiste", "gris", ""),
    ]),
    "bigster": ([Cible("Bigster", "CMF-B")], IT.format("bigster"), "Dacia Italia, Listino Bigster del 10/11/2026", 2026, [
        ("369", "Bianco Ghiaccio", "blanc", "Teinte sans supplément."),
        ("KQG", "Grigio Scisto", "gris", ""), ("DQK", "Verde Oxide", "vert", "Pas sur toutes les versions."),
        ("676", "Nero Nacré", "noir", "Pas avec l'option bi-ton (toit noir)."),
        ("CNZ", "Terracotta", "marron", ""), ("RRQ", "Blu Indigo", "bleu_fonce", "Pas sur toutes les versions."),
    ]),
    "jogger": ([Cible("Jogger", "RJI", "2")], IT.format("jogger-my25"), "Dacia Italia, Listino Nuovo Jogger MY25 del 20/11/2026", 2026, [
        ("KPW", "Grigio Road", "gris", ""), ("KQG", "Grigio Scisto", "gris", ""),
    ]),
}

COULEURS = [
    Couleur("Dacia", code, nom, teinte,
            "unie" if code == "369" else ("metallisee" if code in METAL else "non_precisee"),
            cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x))
    for cle, (cibles, src, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, rem in lignes
]

# --- Extension 2000+ (décembre 2026) : autres tarifs officiels Dacia (Suisse, Autriche, Allemagne) -----------------
FIN2 = {"U": "unie", "M": "metallisee", "?": "non_precisee"}
# clé : (cibles, url, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES2 = {
    "sandero_bji1": ([Cible("Sandero", "BJI", "1")],
        "https://cdn.group.renault.com/dac/ch/dacia-new-cars/pricelists/Neuer_Sandero_PL_d.pdf.asset.pdf/a47f78088c.pdf",
        "Dacia Suisse, Sandero / Sandero Stepway Preise Nr. 11.5, gültig ab Januar 2025", 2025, [
        ("369", "Blanc Glacier", "blanc", "U", ""), ("KPW", "Gris Urbain", "gris", "U", ""),
        ("676", "Noir Nacré", "noir", "M", ""), ("RQH", "Bleu Iron", "bleu", "M", ""),
        ("KQG", "Gris Schiste", "gris", "M", ""), ("DQK", "Vert Cèdre", "vert", "M", ""),
        ("KQM", "Kaki Lichen", "vert_olive", "U", "Proposée sur une partie des finitions (tableau peu lisible)."),
        ("HNY", "Beige Safari", "beige", "M", "Proposée sur une partie des finitions (tableau peu lisible)."),
    ]),
    "spring_bbg3": ([Cible("Spring", "BBG", "3")],
        "https://cdn.group.renault.com/dac/at/downloadcenter/neuer-spring-twd/neuer-spring-preisliste.pdf",
        "Dacia Österreich, Preisliste Spring, Datenstand 23.09.2026", 2026, [
        ("369", "Gletscher-Weiß", "blanc", "U", ""), ("DQQ", "Agave", "vert", "?", ""),
        ("GNE", "Diamant-Schwarz", "noir", "?", ""), ("KQG", "Schiefer-Grau", "gris", "?", ""),
    ]),
    "spring_bbg2": ([Cible("Spring", "BBG", "2")],
        "https://cdn.group.renault.com/dac/de/vehicles/broschueren-download/pdf-neuer-spring/preisliste-dacia-spring-11a-rz.pdf.asset.pdf/4ff2f7d894.pdf",
        "Dacia Deutschland, Neuer Dacia Spring Preise und Ausstattungen gültig ab 05.04.2024", 2024, [
        ("QPA", "Kaolin-Weiß", "blanc", "U", ""), ("DQH", "Oliv-Grün", "vert_olive", "?", "« Sonderlackierung »."),
        ("HNW", "Safari-Beige", "beige", "?", "« Sonderlackierung » ; Expression et Extreme."),
        ("NPR", "Brick Red", "rouge_fonce", "?", "« Sonderlackierung » ; Expression et Extreme."),
        ("RRN", "Schiefer-Blau", "bleu", "?", "« Sonderlackierung » ; Expression et Extreme."),
        ("KQE", "Lightning-Grau", "gris", "M", "Expression et Extreme."),
    ]),
}
LISTES2.update({
    "jogger_rji1": ([Cible("Jogger", "RJI", "1")],
        "https://cdn.group.renault.com/dac/ch/dacia-new-cars/pricelists/Dacia_Jogger_PL_d.pdf.asset.pdf/07b6a1c1fd.pdf",
        "Dacia Suisse, Jogger Preise und Ausstattungen (TCe 110 / hybrid 140)", 2024, [
        ("369", "Blanc Glacier", "blanc", "U", ""), ("CNZ", "Brun Terracotta", "marron", "M", ""),
        ("KQG", "Gris Schiste", "gris", "M", ""), ("676", "Noir Nacré", "noir", "M", ""),
        ("DQK", "Vert Cèdre", "vert", "M", ""), ("KPW", "Gris Urbain", "gris", "U", ""),
        ("KQM", "Kaki Lichen", "vert_olive", "U", ""),
    ]),
    "duster_hjd": ([Cible("Duster", "HJD", "1")],
        "https://cdn.group.renault.com/dac/ch/dacia-new-cars/pricelists/Dacia_Duster_PL_d.pdf.asset.pdf/87ada4b968.pdf",
        "Dacia Suisse, Duster Preise und Ausstattungen (Duster II, jantes Tergan, Media Nav)", 2023, [
        ("369", "Blanc Glacier", "blanc", "U", ""), ("KNA", "Gris Comète", "gris", "M", ""),
        ("676", "Noir Nacré", "noir", "M", ""), ("KPW", "Gris Urbain", "gris", "U", ""),
        ("KQM", "Kaki Lichen", "vert_olive", "U", ""),
    ]),
})
COULEURS += [
    Couleur("Dacia", code, nom, teinte, FIN2[f], cibles, url, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x))
    for cle, (cibles, url, libelle, annee, lignes) in LISTES2.items() for code, nom, teinte, f, rem in lignes
]
