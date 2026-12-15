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
