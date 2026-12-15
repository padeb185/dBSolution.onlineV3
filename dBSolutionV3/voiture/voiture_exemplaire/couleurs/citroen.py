# -*- coding: utf-8 -*-
"""
Citroën — listini prezzi officiels de Citroën Italia (citroen.it/content/dam/citroen/italy/listini/…,
« DIREZIONE MARKETING – Servizio MK2P, Listino Prezzi del … »), tableau « TINTE / COLORI CARROZZERIA » : code
tinte Stellantis à quatre caractères (M… métallisée, P… opaque), nom (anglais) et finition indiquée par le listino
(Pastello, Metallizzato, Perlato, Laccato). Relus en décembre 2026. Code de commande : il ne remplace pas le code
de retouche de l'étiquette de peinture.
Rapprochement (d'après la date du listino) : C3 et C3 Aircross (05/03/2026) → plate-forme CC24 ; C4 (05/03/2026)
→ C4 C41 phase 2 ; C5 Aircross (05/03/2026) → C87 ; C5 X (03/12/2025) → E43.
Le rouge Elixir est imprimé M0VH sur les listini C3 et C3 Aircross et M5VH sur le listino C4 (et chez Peugeot) :
repris tel qu'imprimé.
Finition : Pastello → unie ; Metallizzato → métallisée ; Perlato → nacrée ; Laccato → spéciale.
Teinte : classement CarsCosts d'après la désignation.
"""
from . import Cible, Couleur

IT = "https://www.citroen.it/content/dam/citroen/italy/listini/{}.pdf"
FIN = {"P": "unie", "M": "metallisee", "N": "nacree", "L": "speciale"}

# clé : (cibles, fichier, date, année, [(code, nom, teinte, finition, remarque)])
LISTES = {
    "c3": ([Cible("C3", "CC24")], "03-26/c3", "05/03/2026", 2026, [
        ("P07A", "Blue Monte Carlo", "bleu", "P", "Teinte sans supplément."),
        ("P0WP", "Polar White", "blanc", "P", ""), ("M0SX", "Mercury Grey", "gris", "M", ""),
        ("M09V", "Night Black", "noir", "M", ""), ("M0VH", "Elixir Red", "rouge", "L", ""),
        ("M0RD", "Bright Blue", "bleu", "M", "Imprimé « Brigth Blue »."),
    ]),
    "c3_aircross": ([Cible("C3 Aircross", "CC24")], "03-26/c3-aircross", "05/03/2026", 2026, [
        ("M0RD", "Bright Blue", "bleu", "M", "Teinte sans supplément."),
        ("P0WP", "Polar White", "blanc", "P", ""), ("M0SX", "Mercury Grey", "gris", "M", ""),
        ("M09V", "Pearl Black", "noir", "M", ""),
        ("M0WD", "Montana Green", "vert", "M", "Pas en YOU ; toit bicolore obligatoire."),
        ("M0VH", "Elixir Red", "rouge", "L", "Pas en YOU ; toit bicolore obligatoire."),
    ]),
    "c4": ([Cible("C4", "C41", "2")], "03-26/c4", "05/03/2026", 2026, [
        ("M0SU", "Okenite White", "blanc", "M", ""), ("M0SX", "Mercury Grey", "gris", "M", ""),
        ("P0EM", "Manhattan Green", "vert", "P", ""),
        ("M09V", "Pearl Black", "noir", "M", "Pas avec le toit contrasté JD20."),
        ("M5VH", "Rosso Elixir", "rouge", "N", ""),
        ("M06L", "Eclipse Blue", "bleu_fonce", "N", "Teinte sans supplément ; pas avec le toit contrasté JD20."),
    ]),
    "c5_aircross": ([Cible("C5 Aircross", "C87")], "03-26/c5-aircross", "05/03/2026", 2026, [
        ("M0PY", "Ruby Red", "rouge", "M", "Teinte sans supplément."),
        ("M0SU", "Okenite White", "blanc", "M", ""), ("M06L", "Eclipse Blue", "bleu_fonce", "M", ""),
        ("M09V", "Nero Perla Black", "noir", "M", "Pas avec le toit noir contrasté JD20."),
        ("M0VL", "Platinum Grey", "gris", "M", ""), ("M0X4", "Astoria Green", "vert", "M", ""),
    ]),
    "c5x": ([Cible("C5 X", "E43")], "12-25/C5X", "03/12/2025", 2025, [
        ("M6N9", "Pearl White", "blanc_nacre", "N", ""), ("M09V", "Pearl Black", "noir", "M", ""),
        ("M0VL", "Platinum Grey", "gris", "M", ""), ("M0KL", "Amazonite Grey", "gris", "M", ""),
        ("M06L", "Eclipse Blue", "bleu_fonce", "M", "Teinte sans supplément."),
    ]),
}

COULEURS = [
    Couleur("Citroën", code, nom, teinte, FIN[f], cibles, IT.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"Listino prezzi Citroën Italia del {date}.", rem) if x))
    for cle, (cibles, fichier, date, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]

# --- Extension 2000+ (décembre 2026) : autres tarifs officiels Citroën (Belgique-Luxembourg, Allemagne) -----------
# Catégorie déduite du code Stellantis quand le tarif ne la relie pas à la teinte (P… opaque, M0… métallisée).
_DEDUIT = "Finition déduite du code : le tarif ne relie pas la catégorie à la teinte."
# clé : (cibles, url, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES2 = {
    "c3_aircross_a88_2": ([Cible("C3 Aircross", "A88", "2")],
        "https://CITROEN.be/content/dam/citroen/belgium/b2c/brochure/avril24/TarifA88-C3AircrossAM7220240401BE-FR.pdf",
        "Tarif Citroën C3 Aircross Origins (A88) au 01/04/2024 (Citroën Belgique)", 2024, [
        ("P0WP", "Blanc Banquise", "blanc", "P", ""), ("M0AV", "Voltaic Blue", "bleu", "M", ""),
        ("M0PQ", "Pepper Red", "rouge", "M", "Teinte sans supplément."), ("M0F4", "Acier Grey", "gris", "M", ""),
        ("M09V", "Perla Nera Black", "noir", "M", _DEDUIT),
    ]),
    "c3_sx_2": ([Cible("C3", "SX", "2")],
        "https://citroen.lu/content/dam/citroen/belgium/b2c/pdf-showroom/jan2025/Tarif-CC21-C3-AM20-20241202-LU-FR.pdf",
        "Tarif Citroën C3 (CC21) au 02/12/2024 (Citroën Luxembourg)", 2024, [
        ("P07A", "Monte Carlo Blue", "bleu", "P", "YOU seulement. " + _DEDUIT), ("P0WP", "Polar White", "blanc", "P", _DEDUIT),
        ("M0RD", "Bright Blue", "bleu", "M", "YOU seulement. " + _DEDUIT), ("M0SX", "Mercury Grey", "gris", "M", _DEDUIT),
        ("M09V", "Perla Nera Black", "noir", "M", _DEDUIT), ("M0VH", "Elixir Red", "rouge", "L", "Vernis coloré, comme sur les listini italiens."),
    ]),
    "c5_aircross_c84_2": ([Cible("C5 Aircross", "C84", "2")],
        "https://www.citroen.de/content/dam/citroen/germany/pdfs/preislisten/07-23/20230701_Preisliste-C5_Aircross.pdf",
        "Preisliste Der neue Citroën C5 Aircross, gültig ab 01.07.2023 (Citroën Deutschland) ; codes non imprimés sauf M6N9", 2023, [
        ("", "Polar-Weiß", "blanc", "P", "Pas avec le toit bi-ton."), ("", "Perla-Nera-Schwarz", "noir", "M", "Pas avec le toit bi-ton."),
        ("", "Eclipse-Blau", "bleu_fonce", "M", ""), ("", "Platinum-Grau", "gris", "M", ""),
        ("", "Stahl-Grau", "gris", "M", ""), ("M6N9", "Perlmutt-Weiß", "blanc_nacre", "N", ""),
    ]),
}
LISTES2.update({
    "c4_c41_1": ([Cible("C4", "C41", "1")],
        "https://www.citroen.lu/content/dam/citroen/belgium/b2c/pdf-showroom/caractéristques-tarifs-july2024/Tarif-C4-lux-juillet.pdf",
        "Tarif Citroën C4, juillet 2024 (Citroën Luxembourg)", 2024, [
        ("M0SU", "Okenite White", "blanc", "M", "Teinte sans supplément."), ("M0F4", "Acier Grey", "gris", "M", ""),
        ("M0VL", "Platinium Grey", "gris", "M", ""), ("M06L", "Eclipse Blue", "bleu_fonce", "M", ""),
        ("M09V", "Perla Nera Black", "noir", "M", ""), ("M5VH", "Elixir Red", "rouge", "L", "Nacrée avec vernis coloré."),
    ]),
    "berlingo_k9_2": ([Cible("Berlingo", "K9", "2")],
        "https://www.citroen.fr/content/dam/citroen/france/showroom/b2c/technical-file/09-25/TARIF-SEPTEMBRE-2025-CITROEN-E-BERLINGO.pdf",
        "Tarif Citroën ë-Berlingo applicable au 01/09/2025 (Citroën France)", 2025, [
        ("P0PR", "Kaolin White", "blanc", "P", "Teinte sans supplément."), ("M0M6", "Kiama Blue", "bleu", "M", ""),
        ("M0F4", "Gris Acier", "gris", "M", ""), ("M04Q", "Sirkka Green", "vert", "M", ""),
        ("M09V", "Noir Perla Nera", "noir", "M", ""),
    ]),
})
COULEURS += [
    Couleur("Citroën", code, nom, teinte, FIN[f], cibles, url, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x))
    for cle, (cibles, url, libelle, annee, lignes) in LISTES2.items() for code, nom, teinte, f, rem in lignes
]
