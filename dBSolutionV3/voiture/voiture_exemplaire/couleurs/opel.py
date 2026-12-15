# -*- coding: utf-8 -*-
"""
Opel — « Preis- und Ausstattungsübersicht » officielles d'Opel Allemagne (opel.de/content/dam/opel/germany/…),
section « Außenfarben » : code teinte Stellantis à quatre caractères (M… métallisée, P… unie), nom allemand,
type (Uni / Metallic). Pour l'Astra phase 2 : listino Opel Italia (nota MKT-2026-055 del 13/03/2026), lu sur une
copie publiée par hwupgrade.it (signalé). Relus en décembre 2026. Code de commande : il ne remplace pas le code de
retouche de l'étiquette de peinture.
La Preisliste Frontera a été lue sur le serveur de préproduction d'opel.de (stage1-www.opel.de, même chemin) :
signalé en remarque.
Rapprochement : Corsa (Stand 06.02.2026) → Corsa F phase 2 ; Mokka (03.02.2026) → Mokka B phase 2 ;
Frontera (28.04.2025) → Frontera (2024) ; Grandland (01.12.2026) → Grandland (2024) ; Astra (13/03/2026) → Astra L
phase 2.
Teinte : classement CarsCosts d'après la désignation.
"""
from . import Cible, Couleur

DE = "https://www.opel.de/content/dam/opel/germany/{}"
FIN = {"U": "unie", "M": "metallisee"}

# clé : (cibles, source, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES = {
    "corsa": ([Cible("Corsa", "Corsa F", "2")], DE.format("fahrzeuge/corsa-mcm/downloads/PreislisteCorsaJ2-260206.pdf"),
              "Preisliste Opel Corsa, Stand 06. Februar 2026 (Opel Deutschland)", 2026, [
        ("M0AV", "Voltaik Blau", "bleu", "M", ""), ("P0SD", "Grafik Grau", "gris", "U", ""),
        ("P0WP", "Arktis Weiß", "blanc", "U", ""), ("M0ZR", "Kristall Silber", "argent", "M", ""),
        ("M0SU", "Kontur Weiß", "blanc", "M", ""), ("M09V", "Karbon Schwarz", "noir", "M", ""),
        ("M08N", "Koral Orange", "orange", "M", "Exclusivement sur la Corsa YES."),
        ("M0HC", "Eukalyptus Grün", "vert", "M", "Exclusivement sur la Corsa YES."),
    ]),
    "mokka": ([Cible("Mokka", "Mokka B", "2")], DE.format("fahrzeuge/mokka-new/downloads/Preisliste_Mokka_62-260203.pdf"),
              "Preisliste Opel Mokka & Mokka GSE, Stand 03. Februar 2026 (Opel Deutschland)", 2026, [
        ("M06Z", "Kolibri Blau", "bleu", "M", "De série."),
        ("P0SD", "Grafik Grau", "gris", "U", ""), ("P0WP", "Arktis Weiß", "blanc", "U", ""),
        ("M0YQ", "Tropikal Grün", "vert", "M", ""), ("M0F4", "Kontrast Grau", "gris", "M", ""),
        ("M09V", "Karbon Schwarz", "noir", "M", "Pas avec le toit (JD20) ni le capot (7N02) Karbon Schwarz."),
    ]),
    "frontera": ([Cible("Frontera", "Frontera (2024)")],
                 "https://stage1-www.opel.de/content/dam/opel/germany/fahrzeuge/frontera/Preisliste_FronteraB0-50428.pdf",
                 "Preisliste Opel Frontera, Stand 28. April 2025 (Opel Deutschland, lue sur le serveur stage1-www.opel.de)", 2025, [
        ("M0TW", "Kanyon Orange", "orange", "M", "De série en EDITION et GS."),
        ("P0WP", "Arktis Weiß", "blanc", "U", ""), ("M0RD", "Effekt Blau", "bleu", "M", ""),
        ("M09V", "Karbon Schwarz", "noir", "M", ""), ("M0GQ", "Khaki Grün", "vert_olive", "M", ""),
        ("M0ZR", "Kristall Silber", "argent", "M", ""),
    ]),
    "grandland": ([Cible("Grandland", "Grandland (2024)")], DE.format("tools/preislisten/grandland-preisliste.pdf"),
                  "Preisliste Opel Grandland, 1. Dezember 2026 (Opel Deutschland)", 2026, [
        ("P0WP", "Arktis Weiß", "blanc", "U", ""), ("P0SD", "Grafik Grau", "gris", "U", ""),
        ("M0ZR", "Kristall Silber", "argent", "M", ""), ("M06U", "Impakt Kupfer", "bronze", "M", ""),
        ("M0ZG", "Spektrum Blau", "bleu", "M", "De série."),
        ("M09V", "Karbon Schwarz", "noir", "M", "Pas avec le toit couleur carrosserie (JD02)."),
    ]),
    "astra": ([Cible("Astra", "Astra L", "2")], "https://www.hwupgrade.it/immagini/Listino_Astra_2026_X.pdf",
              "Listino Opel Italia Nuova Astra, nota MKT-2026-055 del 13/03/2026 (copie publiée par hwupgrade.it)", 2026, [
        ("P0WP", "Arktis White", "blanc", "U", ""), ("M0SU", "Kontur White", "blanc", "M", ""),
        ("M49V", "Karbon Black", "noir", "M", ""), ("M0ZR", "Kristall Silver", "argent", "M", ""),
        ("P0SD", "Grafik Grey", "gris", "U", ""),
        ("M0AT", "Klover Green", "vert", "M", "Sports Tourer seulement."),
        ("M06S", "Athletik Blue", "bleu", "M", "De série."),
        ("M0RV", "Kult Yellow", "jaune", "M", "Cinq portes seulement."),
    ]),
}

VERIF = {("astra", "M49V"): "Code imprimé M49V ; le Karbon Schwarz/Black est M09V sur tous les autres tarifs Opel."}

COULEURS = [
    Couleur("Opel", code, nom, teinte, FIN[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x),
            a_verifier=[v for v in (VERIF.get((cle, code)),) if v])
    for cle, (cibles, src, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]
