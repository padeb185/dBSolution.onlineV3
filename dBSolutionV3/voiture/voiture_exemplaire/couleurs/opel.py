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
FIN = {"U": "unie", "M": "metallisee", "T": "tricouche", "?": "non_precisee", "N": "nacree"}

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

# --- Extension 2000+ (décembre 2026) : Preislisten Opel plus anciennes ---------------------------------------------
LISTES.update({
    "astra_l1": ([Cible("Astra", "Astra L", "1")], "https://opel.de/content/dam/opel/germany/fahrzeuge/astra-l/downloads/231016_6603_Astra_ICE_23_PRL-D_WEB.pdf",
                 "Preisliste Opel Astra, Stand 16. Oktober 2023 (Opel Deutschland)", 2023, [
        ("M5PQ", "Kardio Rot", "rouge", "M", "Sans supplément."), ("P0WP", "Arktis Weiß", "blanc", "U", ""),
        ("M49V", "Karbon Schwarz", "noir", "M", "Code imprimé M49V (M09V ailleurs) : repris tel qu'imprimé."),
        ("M0VL", "Vulkan Grau", "gris", "M", ""), ("M0ZR", "Kristall Silber", "argent", "M", ""),
        ("M6SM", "Kobalt Blau", "bleu", "M", ""), ("M0RV", "Kult Gelb", "jaune", "M", "5 portes seulement."),
    ]),
    "mokka_b1": ([Cible("Mokka", "Mokka B", "1")], "https://www.opel.de/content/dam/opel/germany/fahrzeuge/mokka-new/downloads/231113_6493_Mokka_ICE_PRL-D_Web.pdf",
                 "Preisliste Opel Mokka, Stand 13. November 2023 (Opel Deutschland)", 2023, [
        ("M0HU", "Ikone Grün", "vert", "M", ""), ("P0WP", "Arktis Weiß", "blanc", "U", ""),
        ("M09V", "Karbon Schwarz", "noir", "M", ""), ("M0F4", "Kontrast Grau", "gris", "M", ""),
        ("", "Kosmos Rot", "rouge", "M", "Code non relevé dans la liste."), ("", "Voltaik Blau", "bleu", "M", "Code non relevé dans la liste."),
    ]),
    "grandland_x1": ([Cible("Grandland", "Grandland X", "1")],
                     "https://stage2-www.opel.de/content/dam/opel/germany/fahrzeuge/grandland/downloads/OV-DE_Grandland-Hybrid_Preisliste_23A_web.pdf",
                     "Preisliste Opel Grandland Hybrid / Hybrid4, 8. April 2022 (Opel Deutschland, lue sur le serveur de préproduction d'opel.de) ; codes Opel à trois caractères", 2022, [
        ("GDU", "Rubin Rot", "rouge", "M", ""), ("G2O", "Jade Weiß", "blanc", "U", "Lu « G20 » dans l'extraction ; G2O comme sur la Preisliste Corsa 2022."),
        ("G4I", "Quarz Silber", "argent", "M", ""),
        ("G7O", "Diamant Schwarz", "noir", "M", "Lu « G70 » dans l'extraction ; G7O comme sur la Preisliste Corsa 2022."),
        ("G8Z", "Vertigo Blau", "bleu", "M", ""),
    ]),
    "corsa_f1": ([Cible("Corsa", "Corsa F", "1")],
                 "https://stage2-www.opel.de/content/dam/opel/germany/fahrzeuge/corsa-f/downloads/Corsa_ICE_23_PRL-D_Web.pdf",
                 "Preisliste Opel Corsa, 4. November 2022 (Opel Deutschland, lue sur le serveur de préproduction d'opel.de) ; codes Opel à trois caractères", 2022, [
        ("GPQ", "Dynamik Orange", "orange", "U", "Sans supplément ; Edition et Elegance."),
        ("G2O", "Arktis Weiß", "blanc", "U", "Edition et Elegance."),
        ("G7O", "Karbon Schwarz", "noir", "M", "Pas avec le Style-Paket."), ("G1R", "Kardio Rot", "rouge", "M", ""),
        ("GAU", "Kristall Silber", "argent", "M", "Edition et Elegance."), ("G6L", "Voltaik Blau", "bleu", "M", "Edition et Elegance."),
        ("G4I", "Kontrast Grau", "gris", "M", "GS et Ultimate."),
    ]),
    "crossland": ([Cible("Crossland", "Crossland", "1")], "https://www.denzel.at/sites/denzel.at/files/downloads/Opel-Crossland-Preisliste_0.pdf",
                  "Preisliste Opel Crossland MYG2-01 vom 08.02.2024 (Opel Österreich ; copie publiée par le concessionnaire Denzel)", 2024, [
        ("P0WP", "Arktis Weiß", "blanc", "U", ""), ("M0PQ", "Kardio Rot", "rouge", "M", ""),
        ("M0F4", "Quartz Grau", "gris", "M", ""), ("M09V", "Karbon Schwarz", "noir", "M", "Pas avec le toit noir."),
        ("M0ZR", "Kristall Silber", "argent", "M", ""),
    ]),
})

# --- Archives (décembre 2026) : Preislisten Opel et guides de prix Vauxhall (Royaume-Uni) des générations précédentes ---
VX = "https://www.vauxhall.co.uk/content/dam/vauxhall/Home/{}"
_BR, _PR = "Teinte « Brilliant » (unie bicouche).", "Peinture « premium » bicouche ; finition non précisée."
_ORD = "Codes imprimés en groupe pour plusieurs teintes : attribués dans l'ordre des noms (GAN = Argon Silber confirmé par le guide Vauxhall Astra 2020)."
LISTES.update({
    "insignia_b_22": ([Cible("Insignia", "Insignia B", "1")], "https://stage2-www.opel.de/content/dam/opel/germany/fahrzeuge/insignia-b/downloads/DE_Insignia_Range_Preisliste_MY22B_220426.pdf",
                      "Preisliste Opel Insignia MY22B vom 6. April 2022 (Opel Deutschland)", 2022, [
        ("G2O", "Jade Weiß", "blanc", "U", "Teinte sans supplément."), ("G7O", "Diamant Schwarz", "noir", "M", _ORD),
        ("GAN", "Argon Silber", "argent", "M", _ORD + " Pas en Ultimate. Aussi au tarif Insignia GSi 2020."),
        ("G4O", "Mondstein Grau", "gris", "M", _ORD), ("G4B", "Nautic Blau", "bleu_fonce", "M", _ORD),
    ]),
    "insignia_b_gsi": ([Cible("Insignia", "Insignia B", "1")], "https://professional.auto-motor-und-sport.de/static-download/news/8370522/Opel-Insignia-GSi-Preisliste-21.0.pdf",
                       "Preisliste Opel Insignia GSi vom 2. März 2020 (Opel Deutschland ; copie publiée par auto-motor-und-sport.de)", 2020, [
        ("GAZ", "Schnee Weiß", "blanc", "U", "Teinte sans supplément."), ("GB9", "Onyx Schwarz", "noir", "M", _ORD),
        ("GF6", "Licht Grau", "gris_clair", "M", _ORD), ("G1R", "Chili Rot", "rouge", "M", ""),
        ("GP6", "Abalone Weiß", "blanc_nacre", "T", "« Dreischicht-Perleffekt »."),
    ]),
    "astra_k_2": ([Cible("Astra", "Astra K", "2")], VX.format("PDFs/Cars/astra/price_guides/New_Astra_Spec_ePG_7_August_2020_Library-1602146665.pdf"),
                  "Vauxhall Astra Price and Specification Guide du 7 août 2020, MY21 (Royaume-Uni)", 2020, [
        ("GAN", "Sovereign Silver", "argent", "M", "Teinte sans supplément."), ("GAZ", "Summit White", "blanc", "U", _BR),
        ("G1R", "Hot Red", "rouge", "?", _PR), ("GF5", "Cosmic Grey", "gris", "M", ""),
        ("G4B", "Navy Blue", "bleu_fonce", "M", ""), ("GB9", "Mineral Black", "noir", "M", ""),
    ]),
    "astra_k_1": ([Cible("Astra", "Astra K", "1")], VX.format("PDFs/Cars/astra/price_guides/Astra_Spec_ePG_1_May_2019_Library-1557934292.pdf"),
                  "Vauxhall Astra Price/Specification Guide du 1er mai 2019 (Royaume-Uni) ; noms seulement", 2019, [
        ("", "Aegean Blue", "bleu", "U", "Teinte de série."), ("", "Summit White", "blanc", "U", _BR), ("", "Lava Red", "rouge", "U", _BR),
        ("", "Sovereign Silver", "argent", "M", ""), ("", "Mineral Black", "noir", "M", ""),
        ("", "Flip Chip Silver", "argent", "M", "Pas en SRi VX-Line."), ("", "Cosmic Grey", "gris", "M", ""),
        ("", "Darkmoon Blue", "bleu_fonce", "?", _PR), ("", "Dark Caramel", "marron", "?", _PR), ("", "Emerald Green", "vert_bouteille", "?", _PR),
    ]),
    "corsa_e": ([Cible("Corsa", "Corsa E", "1")], VX.format("PDFs/Cars/corsa/price-guides/GML_10935891_Corsa_Spec_PG_1_April_2018-1522319225.pdf"),
                "Vauxhall Corsa Price/Specification Guide du 1er avril 2018 (Royaume-Uni) ; noms seulement", 2018, [
        ("", "Aegean Blue", "bleu", "U", "Teinte de série."), ("", "Flaming Yellow", "jaune", "U", _BR + " 3 portes seulement."),
        ("", "Mandarina", "orange", "U", _BR), ("", "Lava Red", "rouge", "U", _BR), ("", "Summit White", "blanc", "U", _BR),
        ("", "Mineral Black", "noir", "M", ""), ("", "Sovereign Silver", "argent", "M", ""), ("", "Satin Steel Grey", "gris", "M", ""),
        ("", "Persian Blue", "bleu_fonce", "M", ""), ("", "Quantum Grey", "gris", "M", ""),
        ("", "Darkmoon Blue", "bleu_fonce", "?", _PR), ("", "Lime Green", "vert_clair", "?", _PR),
        ("", "Abalone White", "blanc_nacre", "T", "Tricouche ; 5 portes seulement."),
    ]),
    "zafira_c": ([Cible("Zafira", "Zafira C", "1")], VX.format("PDFs/historical-brochures/discounted-models/zafira-tourer/Zafira_Tourer_Spec_PG_1_April_2018.pdf"),
                 "Vauxhall Zafira Tourer Price/Specification Guide du 1er avril 2018, MY2018.5 (Royaume-Uni) ; noms seulement", 2018, [
        ("", "Aegean Blue", "bleu", "U", "Teinte de série."), ("", "Summit White", "blanc", "U", _BR), ("", "Lava Red", "rouge", "U", _BR),
        ("", "Sovereign Silver", "argent", "M", ""), ("", "Satin Steel Grey", "gris", "M", ""), ("", "Mineral Black", "noir", "M", ""),
        ("", "Flip Chip Silver", "argent", "M", ""), ("", "Cosmic Grey", "gris", "M", ""),
        ("", "Dark Caramel", "marron", "?", _PR), ("", "Rioja Red", "rouge_fonce", "?", _PR), ("", "Emerald Green", "vert_bouteille", "?", _PR),
        ("", "Darkmoon Blue", "bleu_fonce", "?", _PR), ("", "Abalone White", "blanc_nacre", "T", "Tricouche."),
    ]),
    "mokka_a": ([Cible("Mokka", "Mokka A", "1")], VX.format("PDFs/historical-brochures/discounted-models/mokka/Mokka_X_Spec_PG_22_June_2016.pdf"),
                "Vauxhall Mokka X Price/Specification Guide du 22 juin 2016, MY2017 (Royaume-Uni) ; noms seulement", 2016, [
        ("", "Royal Blue", "bleu", "U", ""), ("", "Summit White", "blanc", "U", _BR), ("", "Lava Red", "rouge", "U", _BR),
        ("", "Sovereign Silver", "argent", "M", ""), ("", "Quantum Grey", "gris", "M", ""), ("", "Boracay Blue", "bleu_clair", "M", ""),
        ("", "Amaretto", "marron", "M", ""), ("", "Amber Orange", "orange", "M", ""), ("", "Velvet Red", "rouge_fonce", "M", ""),
        ("", "Mineral Black", "noir", "M", ""), ("", "Abalone White", "blanc_nacre", "T", "Tricouche."),
    ]),
    "karl": ([Cible("Karl", "Karl", "1")], VX.format("brochure-library/cars/viva/VIVA_Spec_PG_1_July_2016.pdf"),
             "Vauxhall Viva (Opel Karl) Price/Specification Guide du 1er juillet 2016, MY2017 (Royaume-Uni) ; noms seulement", 2016, [
        ("", "Pastel Green", "vert_clair", "U", ""), ("", "Limelight Green", "vert_clair", "U", ""),
        ("", "Summit White", "blanc", "U", _BR), ("", "Absolute Red", "rouge", "U", _BR),
        ("", "Sovereign Silver", "argent", "M", ""), ("", "Quantum Grey", "gris", "M", ""), ("", "Sparkling Blue", "bleu", "M", ""),
        ("", "Mushroom", "beige", "M", ""), ("", "Mineral Black", "noir", "M", ""), ("", "Mystic Violet", "violet", "M", ""),
    ]),
})

LISTES.update({
    "insignia_a_2": ([Cible("Insignia", "Insignia A", "2")], VX.format("PDFs/historical-brochures/discounted-models/insignia-a/Insignia_Spec_PG_1_July_2016.pdf"),
                     "Vauxhall Insignia Price/Specification Guide du 1er juillet 2016, MY2017 (Royaume-Uni) ; noms seulement", 2016, [
        ("", "Royal Blue", "bleu", "U", ""), ("", "Lava Red", "rouge", "U", _BR + " Pas avec les selleries Saddle Up ni Brandy Nappa."),
        ("", "Summit White", "blanc", "U", _BR), ("", "Sovereign Silver", "argent", "M", ""), ("", "Flip Chip Silver", "argent", "M", ""),
        ("", "Cosmic Grey", "gris", "M", ""), ("", "Shiny Rock", "gris", "M", "Pas avec la sellerie Brandy Nappa."),
        ("", "Aurum Green", "vert_olive", "M", ""), ("", "Mineral Black", "noir", "M", ""),
        ("", "Macadamia", "beige", "N", "Nacrée bicouche."), ("", "Dark Sea Blue", "bleu_fonce", "N", "Nacrée bicouche."),
        ("", "Emerald Green", "vert_bouteille", "N", "Nacrée bicouche."),
    ]),
    "adam": ([Cible("Adam", "Adam", "1")], VX.format("brochure-library/cars/adam/ADAM_Spec_PG_1_July_2016.pdf"),
             "Vauxhall ADAM Price/Specification Guide du 1er juillet 2016, MY2017 (Royaume-Uni) ; noms seulement", 2016, [
        ("", "Orange Alert", "orange", "U", ""), ("", "Red 'n' Roll", "rouge", "U", _BR + " Aussi en couleur de toit."),
        ("", "Saturday White Fever", "blanc", "U", _BR), ("", "White my Fire", "blanc", "U", _BR + " Aussi en couleur de toit."),
        ("", "James Blonde", "creme", "U", _BR), ("", "Black Jack", "noir", "M", "Aussi en couleur de toit."),
        ("", "Shades of Grey", "gris", "M", "Aussi en couleur de toit."), ("", "Goldbusters", "or", "M", ""),
        ("", "Heavy Metal", "gris_anthracite", "N", "Nacrée bicouche."), ("", "Pump up the Blue", "bleu", "N", "Nacrée bicouche."),
        ("", "Let it Blue", "bleu_clair", "N", "Nacrée bicouche ; aussi en couleur de toit."), ("", "Purple Fiction", "violet", "N", "Nacrée bicouche."),
    ]),
})

LISTES.update({
    "cascada": ([Cible("Cascada", "Cascada", "1")], VX.format("PDFs/historical-brochures/discounted-models/cascada/Cascada_Spec_PG_1_April_2018.pdf"),
                "Vauxhall Cascada Price/Specification Guide du 1er avril 2018 (Royaume-Uni) ; noms seulement", 2018, [
        ("", "Summit White", "blanc", "U", ""), ("", "Mineral Black", "noir", "M", ""),
        ("", "Sovereign Silver", "argent", "M", ""), ("", "Cosmic Grey", "gris", "M", "Pas avec la capote Malbec."),
        ("", "Darkmoon Blue", "bleu_fonce", "?", _PR + " Pas avec la capote Malbec."), ("", "Rioja Red", "rouge_fonce", "?", _PR),
    ]),
    "corsa_d_1": ([Cible("Corsa", "Corsa D", "1")], VX.format("PDFs/historical-brochures/discounted-models/corsa-d/CorsaD_April_2010.pdf"),
                  "Brochure Vauxhall Corsa d'avril 2010 (Royaume-Uni) ; noms seulement", 2010, [
        ("", "Flame Red", "rouge", "U", ""), ("", "Glacier White", "blanc", "U", ""), ("", "Royal Blue", "bleu", "U", "Pas en Expression, SXi ni SRi."),
        ("", "Metro Blue", "bleu", "M", "Pas en Expression."), ("", "Technical Grey", "gris", "M", "Pas en Expression."),
        ("", "Star Silver", "argent", "M", "Pas en Expression."), ("", "Silver Lake", "argent", "M", "Pas en Expression."),
        ("", "Beech Green", "vert", "M", "Exclusiv et SE seulement."),
        ("", "Black Sapphire", "noir", "N", "Nacrée ; pas en Expression."), ("", "Oriental Blue", "bleu_fonce", "N", "Nacrée ; pas en Expression, SXi ni SRi."),
    ]),
})

_NAC = "Nacrée."
LISTES.update({
    "meriva_a": ([Cible("Meriva", "Meriva A", "1")], "https://stage1-www.vauxhall.co.uk/content/dam/vauxhall/Home/PDFs/historical-brochures/discounted-models/meriva-a/Meriva_August_2009_Models_Edition1.pdf",
                 "Brochure Vauxhall Meriva d'août 2009, modèles 2010 (Royaume-Uni) ; noms seulement", 2009, [
        ("", "Flame Red", "rouge", "U", ""), ("", "Royal Blue", "bleu", "U", ""),
        ("", "Silver Lightning", "argent", "M", ""), ("", "Star Silver", "argent", "M", ""), ("", "Metro Blue", "bleu", "M", ""),
        ("", "Lancelot", "gris", "M", ""), ("", "Green Spirit", "vert", "M", ""),
        ("", "Ultra Blue", "bleu", "N", _NAC), ("", "Steel Blue", "bleu", "N", _NAC), ("", "Air Blue", "bleu_clair", "N", _NAC),
        ("", "Black Sapphire", "noir", "N", _NAC),
    ]),
    "zafira_b": ([Cible("Zafira", "Zafira B", "1")], "https://stage2-www.vauxhall.co.uk/content/dam/vauxhall/Home/PDFs/historical-brochures/discounted-models/zafira/Zafira_August_2012.pdf",
                 "Brochure Vauxhall Zafira d'août 2012 (Royaume-Uni) ; noms seulement", 2012, [
        ("", "Royal Blue", "bleu", "U", ""), ("", "Power Red", "rouge", "U", ""), ("", "Summit White", "blanc", "U", _BR),
        ("", "Sovereign Silver", "argent", "M", ""), ("", "Carbon Flash", "noir", "M", ""), ("", "Sculpture Bronze", "bronze", "M", ""),
        ("", "Asteroid Grey", "gris", "N", _NAC + " Pas en Excite."),
    ]),
    "agila_b": ([Cible("Agila", "Agila B", "1")], "https://stage1-www.vauxhall.co.uk/content/dam/vauxhall/Home/brochure-library/cars/agila/Agila_BP_August_2009.pdf",
                "Brochure Vauxhall Agila d'août 2009, modèles 2010 (Royaume-Uni) ; noms seulement", 2009, [
        ("", "Galaxy White", "blanc", "U", "Pas en Design."), ("", "Blaze Red", "rouge", "U", ""),
        ("", "Atlanta Blue", "bleu", "M", ""), ("", "Meteorite Grey", "gris", "M", ""), ("", "Steel Silver", "argent", "M", ""),
        ("", "Moroccan Blue", "bleu_fonce", "M", ""), ("", "Sugar White", "blanc_nacre", "N", _NAC),
        ("", "Lemon Grass", "vert_clair", "N", _NAC), ("", "Cosmic Black", "noir", "N", _NAC),
    ]),
})

_TYP = "Type de peinture illisible dans le document (métallisée ou nacrée)."
_XAS = "Pas en Expression, Excite, Limited Edition, Tech Line GT ni BiTurbo."
LISTES.update({
    "antara": ([Cible("Antara", "Antara", "1")], VX.format("PDFs/historical-brochures/discounted-models/antara/Antara_May_2015.pdf"),
               "Brochure Vauxhall Antara de mai 2015 (Royaume-Uni) ; noms seulement", 2015, [
        ("", "Summit White", "blanc", "U", _BR), ("", "Sovereign Silver", "argent", "M", ""),
        ("", "Smoke Grey", "gris", "M", ""), ("", "Carbon Black", "noir", "M", ""),
    ]),
    "astra_j": ([Cible("Astra", "Astra J", "1")], "https://stage1-www.vauxhall.co.uk/content/dam/vauxhall/Home/brochure-library/cars/astra/Astra__Models_Ed_2015.pdf",
                "Brochure Vauxhall Astra, édition modèles 2015 (Royaume-Uni) ; noms seulement", 2015, [
        ("", "Royal Blue", "bleu", "U", "Pas en Limited Edition, Tech Line GT ni BiTurbo."), ("", "Power Red", "rouge", "U", "Pas en Expression."),
        ("", "Summit White", "blanc", "U", _BR + " Pas en Expression."),
        ("", "Deep Sky Blue", "bleu", "?", _TYP + " Pas en Expression, Limited Edition, Tech Line GT ni BiTurbo."),
        ("", "Soft Bronze", "bronze", "?", _TYP + " " + _XAS), ("", "Carbon Flash", "noir", "M", "Pas en Expression."),
        ("", "Sovereign Silver", "argent", "M", "Pas en Expression."), ("", "Silver Lake", "argent", "M", "Pas en Expression."),
        ("", "Seashell", "beige", "?", _TYP + " 5 portes seulement ; " + _XAS[0].lower() + _XAS[1:]),
        ("", "Flip Chip Silver", "argent", "?", _TYP + " Pas en Expression."),
        ("", "Macadamia", "beige", "?", _TYP + " " + _XAS), ("", "Emerald Green", "vert_bouteille", "?", _TYP + " " + _XAS),
        ("", "Asteroid Grey", "gris", "N", "Nacrée bicouche ; pas en Expression."),
    ]),
    "tigra_twintop": ([Cible("Tigra", "Tigra TwinTop", "1")], VX.format("PDFs/historical-brochures/discounted-models/tigra/Tigra_March_2008.pdf"),
                      "Brochure Vauxhall Tigra de mars 2008, modèles 2008 (Royaume-Uni) ; noms seulement", 2008, [
        ("", "Flame Red", "rouge", "U", ""), ("", "Sunny Melon", "orange", "U", "Air seulement."),
        ("", "Star Silver", "argent", "M", ""), ("", "Spearmint Silver", "argent", "M", "Pas en Sport Rouge."),
        ("", "Metro Blue", "bleu", "M", "Pas en Exclusiv."), ("", "Black Sapphire", "noir", "N", _NAC),
        ("", "Antigua", "bleu", "N", _NAC + " Pas en Sport Rouge."), ("", "Iceberg Blue", "bleu_clair", "N", _NAC + " Pas en Sport Rouge."),
    ]),
    "ampera": ([Cible("Ampera", "Ampera", "1")], VX.format("PDFs/historical-brochures/discounted-models/ampera/AMPERA_April_2012.pdf"),
               "Brochure Vauxhall Ampera d'avril 2012 (Royaume-Uni) ; noms seulement, catégories (unie brillante, métallisée bicouche, tricouche) non attribuées par teinte", 2012, [
        ("", "Black", "noir", "?", ""), ("", "Summit White", "blanc", "?", ""), ("", "Sovereign Silver", "argent", "?", ""),
        ("", "Cyber Grey", "gris", "?", ""), ("", "Power Blue", "bleu", "M", "Pas avec la sellerie Spice Red."),
        ("", "Crystal Red", "rouge", "M", "Pas avec la sellerie Spice Red."), ("", "Lithium White", "blanc_nacre", "?", ""),
    ]),
})

COULEURS = [
    Couleur("Opel", code, nom, teinte, FIN[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x),
            a_verifier=[v for v in (VERIF.get((cle, code)),) if v])
    for cle, (cibles, src, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]

# --- Brochures Vauxhall (Royaume-Uni) des archives vauxhall.co.uk : générations 2002–2013 ---
_XC = "Optionnelle, sauf sur Exterior Pack."
_NXP = "Non disponible sur les modèles Exterior Pack."
_SES = "Seulement sur S, Exclusiv et SE ; en supplément."
LISTES_VX2 = {
    "astra_h": ([Cible("Astra", "Astra H", "1")], "https://stage1-www.vauxhall.co.uk/content/dam/vauxhall/Home/brochure-library/cars/astra/Astra_H_BP_February_2010.pdf",
                "Brochure Vauxhall Astra Estate, février 2010 (archives vauxhall.co.uk)", 2010, [
        ("Olympic White", "blanc", "U", ""), ("Power Red", "rouge", "U", "Unie bicouche."),
        ("Technical Grey", "gris_anthracite", "M", ""), ("Sovereign Silver", "argent", "M", ""), ("Metro Blue", "bleu_fonce", "M", ""),
        ("Silver Lightning", "argent", "M", ""), ("Ultra Blue", "bleu", "N", ""),
        ("Black Sapphire", "noir", "N", "Supprime le film noir des montants de porte."), ("Panacotta", "beige", "N", ""),
    ]),
    "vectra_c": ([Cible("Vectra", "Vectra C", "1")], "https://stage2-www.vauxhall.co.uk/content/dam/vauxhall/Home/PDFs/historical-brochures/discounted-models/vectra/Vectra_February_2008.pdf",
                 "Brochure Vauxhall Vectra 2008 Models Edition 2, février 2008 (archives vauxhall.co.uk)", 2008, [
        ("Glacier White", "blanc", "U", _NXP), ("Flame Red", "rouge", "U", ""),
        ("Star Silver", "argent", "M", ""), ("Silver Lightning", "argent", "M", ""), ("Metro Blue", "bleu_fonce", "M", ""),
        ("Peacock", "bleu", "N", _NXP), ("Black Sapphire", "noir", "N", ""), ("Panacotta", "beige", "N", _NXP),
        ("Pomegranate Red", "rouge_fonce", "N", _NXP), ("Ultra Blue", "bleu", "N", ""),
    ]),
    "meriva_b": ([Cible("Meriva", "Meriva B", "1")], VX.format("brochure-library/cars/meriva/Meriva_BP_June_2010.pdf"),
                 "Brochure de lancement Vauxhall Meriva, juin 2010", 2010, [
        ("Glacier White", "blanc", "U", ""), ("Flame Red", "rouge", "U", ""),
        ("Technical Grey", "gris_anthracite", "M", _SES), ("Star Silver", "argent", "M", _SES), ("Pepperdust", "beige", "M", _SES),
        ("Silver Lake", "argent", "M", _SES), ("Oriental Blue", "bleu_fonce", "N", _SES), ("Black Sapphire", "noir", "N", _SES),
    ]),
    "insignia_a_1": ([Cible("Insignia", "Insignia A", "1")], VX.format("PDFs/historical-brochures/discounted-models/insignia-a/Insignia_February_2013.pdf"),
                     "Brochure Vauxhall Insignia 2013 Models Edition 2, février 2013", 2013, [
        ("Royal Blue", "bleu", "U", ""), ("Power Red", "rouge", "U", "Unie bicouche ; seulement SRi VX-Line Red."),
        ("Summit White", "blanc", "U", _BR), ("Flip Chip Silver", "argent", "M", ""), ("Silver Lake", "argent", "M", ""),
        ("Carbon Flash", "noir", "M", ""), ("Waterworld", "bleu", "N", ""), ("Asteroid Grey", "gris_anthracite", "N", ""),
        ("Mercure Red", "rouge_fonce", "N", ""), ("Luxor Blue", "bleu_fonce", "N", ""), ("Macadamia", "beige", "N", ""),
    ]),
    "corsa_d_2": ([Cible("Corsa", "Corsa D", "2")], VX.format("PDFs/Cars/corsa/brochures/New_Corsa_2011_Edition_2.pdf"),
                  "Brochure Vauxhall New Corsa 2011 Edition 2, avril 2011", 2011, [
        ("Lime Green", "vert_clair", "N", ""), ("Black Sapphire", "noir", "N", ""), ("Oriental Blue", "bleu_fonce", "N", "Exclusiv seulement."),
        ("Guacamole", "vert", "U", _BR), ("Sunny Melon", "jaune", "U", _BR), ("Pepperdust", "beige", "M", "Exclusiv et SE."),
        ("Technical Grey", "gris_anthracite", "M", ""), ("Waterworld", "bleu", "N", ""),
        ("Flame Red", "rouge", "U", ""), ("Glacier White", "blanc", "U", _BR), ("Star Silver", "argent", "M", ""),
        ("Chilli Orange", "orange", "M", ""), ("Royal Blue", "bleu", "U", "S, Exclusiv et SE."), ("Silver Lake", "argent", "M", ""),
    ]),
}
COULEURS += [
    Couleur("Opel", "", nom, teinte, FIN[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} ; noms Vauxhall, sans code.", rem) if x))
    for cle, (cibles, src, libelle, annee, lignes) in LISTES_VX2.items() for nom, teinte, f, rem in lignes
]
