# -*- coding: utf-8 -*-
"""
SEAT et CUPRA — listes de prix officielles de l'importateur suisse AMAG Import SA (pageflip.ch / heyzine, en
français), tableau « Combinaisons de peintures de carrosserie et d'intérieurs » : code commercial à quatre
caractères, nom, catégorie (couleurs normales / métallisées / spéciales / mates). Relues en décembre 2026.
Pour la CUPRA Leon phase 2, faute de liste suisse lisible : « Tarif Light Nouveau CUPRA Leon MY25.1.0 au
14.05.2024 » (cupraofficial.fr), qui ne donne que quatre peintures et pas leur finition.
Le code commercial ne remplace pas le code de retouche de l'étiquette de peinture.
Rapprochement avec le référentiel (d'après la date de validité) :
  • SEAT : NEW Ibiza AM 2027 (23.11.2026) → Ibiza KJ phase 2 ; Arona AM 2026 (01.08.2025) → Arona KJ7 phase 2 ;
    Ateca AM 2026 (10.12.2025) → Ateca KH7 phase 2 ; Leon AM 2027 (20.11.2026) → Leon KL phase 2 ;
  • CUPRA : Formentor (01.07.2026) → Formentor KM phase 2 ; Terramar (10.07.2026) → Terramar KH8 ;
    Tavascan (04.05.2026) ; Born (01.07.2026) → Born MEB phase 2 ; Raval (08.06.2026).
Noms repris tels qu'imprimés (« Manhatten Grey », « Plasma Irridescent », « Bila White »).
Finition : normale → unie ; métallisée → métallisée ; spéciale (métallisée) → spéciale ; mate → mate.
Teinte : classement CarsCosts d'après la désignation.
"""
from . import Cible, Couleur

PF = "https://pageflip.ch/{}"
FIN = {"U": "unie", "M": "metallisee", "S": "speciale", "X": "mate", "?": "non_precisee"}

# clé : (marque, cibles, source, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES = {
    "ibiza": ("SEAT", [Cible("Ibiza", "KJ", "2")],
              "https://cdnc.heyzine.com/flip-book/pdf/3fa831d28be39270aab86b03905f9c220bed32f1-10.pdf",
              "Liste de prix NEW Ibiza, année modèle 2027, valable du 23.11.2026", 2026, [
        ("B4B4", "White", "blanc", "U", ""), ("9K9K", "Fiord Blue", "bleu", "U", ""),
        ("2Y2Y", "Glacial White", "blanc", "M", ""), ("S7S7", "Magnetic Grey", "gris", "M", ""),
        ("0E0E", "Midnight Black", "noir", "M", ""),
        ("M6M6", "ONIRIC Grey", "gris", "S", ""), ("S6S6", "LIMINAL Red", "rouge", "S", ""),
        ("R1R1", "HYPNOTIC Yellow", "jaune", "S", ""), ("R6R6", "Graphene Grey", "gris_anthracite", "S", ""),
    ]),
    "arona": ("SEAT", [Cible("Arona", "KJ7", "2")], PF.format("seat/fr/preislisten/f_pl_arona/f_pl_arona.pdf"),
              "Liste de prix Arona, année modèle 2026, valable du 01.08.2025", 2025, [
        ("9K9K", "Fiord Blue", "bleu", "U", ""), ("B4B4", "White", "blanc", "U", ""),
        ("S7S7", "Magnetic Grey", "gris", "M", ""), ("0E0E", "Midnight Black", "noir", "M", ""),
        ("2Y2Y", "Glacial White", "blanc", "M", ""), ("N1N1", "Saphir Blue", "bleu", "M", ""),
        ("E1E1", "Desire Red", "rouge", "S", ""), ("R6R6", "Graphene Grey", "gris_anthracite", "S", ""),
        ("U4U4", "Cliff Grey", "gris", "S", "Pas avec toutes les combinaisons du tableau."),
    ]),
    "ateca": ("SEAT", [Cible("Ateca", "KH7", "2")], PF.format("seat/fr/preislisten/f_pl_ateca_pa/f_pl_ateca_pa.pdf"),
              "Liste de prix Ateca, année modèle 2026, valable du 10.12.2025", 2025, [
        ("K4K4", "Energy Blue", "bleu", "U", ""), ("9P9P", "Bila White", "blanc", "U", "Pas en MOVE! FR."),
        ("1Z1Z", "Magic Black", "noir", "M", ""), ("2Y2Y", "Nevada White", "blanc", "M", ""),
        ("5X5X", "Graphite Grey", "gris_anthracite", "M", ""), ("K1K1", "Velvet Red", "rouge", "S", ""),
    ]),
    "leon": ("SEAT", [Cible("Leon", "KL", "2")], PF.format("seat/fr/preislisten/f_pl_new_leon/f_pl_new_leon.pdf"),
             "Liste de prix Leon, année modèle 2027, valable du 20.11.2026", 2026, [
        ("B4B4", "Candy White", "blanc", "U", ""), ("9K9K", "Fiord Blue", "bleu", "U", ""),
        ("N1N1", "Saphir Blue", "bleu", "M", ""), ("2Y2Y", "Glacial White", "blanc", "M", ""),
        ("S7S7", "Manhatten Grey", "gris", "M", ""), ("0E0E", "Midnight Black", "noir", "M", ""),
        ("E1E1", "Desire Red", "rouge", "S", ""), ("R6R6", "Graphene Grey", "gris_anthracite", "S", ""),
    ]),
    "formentor": ("Cupra", [Cible("Formentor", "KM", "2")],
                  PF.format("cupra/fr/preislisten/f_pl_new_cupra_formentor/f_pl_new_cupra_formentor.pdf"),
                  "Liste de prix CUPRA Formentor, valable du 01.07.2026", 2026, [
        ("9K9K", "Fiord Blue", "bleu", "U", "Pas en Tribe Edition."),
        ("S7S7", "Magnetic Grey", "gris", "M", "Pas en Tribe Edition."),
        ("0E0E", "Midnight Black", "noir", "M", ""),
        ("2Y2Y", "Glacial White", "blanc", "M", "Pas en Tribe Edition."),
        ("R6R6", "Graphene Grey", "gris_anthracite", "S", "Pas en Tribe Edition."),
        ("Q5Q5", "Dark Void", "noir", "S", "Pas en Tribe Edition."),
        ("9R9R", "Magnetic Grey Matt", "gris", "X", "Pas en Tribe Edition."),
        ("L3L3", "Century Bronze Matt", "bronze", "X", "Pas en Tribe Edition."),
        ("Q7Q7", "Enceladus Grey Matt", "gris", "X", "Pas en Tribe Edition."),
        ("F2F2", "Manganese Matt", "gris_anthracite", "X", "Tribe Edition seulement."),
    ]),
    "terramar": ("Cupra", [Cible("Terramar", "KH8")], PF.format("cupra/fr/preislisten/f_pl_cupra_terramar/download.pdf"),
                 "Liste de prix CUPRA Terramar, valable du 10.07.2026", 2026, [
        ("9K9K", "Fiord Blue", "bleu", "U", ""), ("2Y2Y", "Glacial White", "blanc", "M", ""),
        ("N7N7", "Timanfaya Grey", "gris", "M", ""), ("0E0E", "Midnight Black", "noir", "M", ""),
        ("2D2D", "Cosmos Blue", "bleu", "M", ""), ("Q5Q5", "Dark Void", "noir", "S", ""),
        ("L3L3", "Century Bronze Matt", "bronze", "X", ""),
    ]),
    "tavascan": ("Cupra", [Cible("Tavascan", "MEB")], PF.format("cupra/fr/preislisten/f_pl_cupra_tavascan/download.pdf"),
                 "Liste de prix CUPRA Tavascan, valable du 04.05.2026", 2026, [
        ("1B1B", "Atacama Desert", "beige", "U", ""), ("K8K8", "White Silver", "argent", "M", ""),
        ("0E0E", "Midnight Black", "noir", "M", ""), ("5K5K", "Basalt Grey", "gris", "S", ""),
        ("D9D9", "Tavascan Blue", "bleu", "S", ""), ("Q5Q5", "Dark Void", "noir", "S", ""),
        ("L3L3", "Century Bronze Matt", "bronze", "X", "Pas sur toutes les versions."),
    ]),
    "born": ("Cupra", [Cible("Born", "MEB", "2")], PF.format("cupra/fr/preislisten/f_pl_cupra_born/download.pdf"),
             "Liste de prix CUPRA Born, valable du 01.07.2026", 2026, [
        ("2Y2Y", "Glacial White", "blanc", "U", "Classée « couleur normale » sur le Born."),
        ("0E0E", "Midnight Black", "noir", "M", ""), ("N7N7", "Timanfaya Grey", "gris", "M", ""),
        ("0F0F", "Aurora Blue", "bleu", "S", ""), ("C2C2", "Vapor Grey", "gris", "S", ""),
        ("3C3C", "Dark Forest", "vert_bouteille", "S", ""),
    ]),
    "raval": ("Cupra", [Cible("Raval", "MEB+")], PF.format("cupra/fr/preislisten/f_pl_cupra_raval/download.pdf"),
              "Liste de prix CUPRA Raval, valable du 08.06.2026", 2026, [
        ("9K9K", "Fiord Blue", "bleu", "U", ""), ("0E0E", "Midnight Black", "noir", "M", ""),
        ("S7S7", "Magnetic Grey", "gris", "M", ""), ("2Y2Y", "Glacial White", "blanc", "M", ""),
        ("8D8D", "Plasma Irridescent", "autre", "S", "Teinte irisée."),
        ("F2F2", "Manganese Matt", "gris_anthracite", "X", "Pas sur la ligne d'équipement RAVAL de base."),
        ("L3L3", "Century Bronze Matt", "bronze", "X", "Pas sur la ligne d'équipement RAVAL de base."),
    ]),
    "cupra_leon": ("Cupra", [Cible("Leon", "KL", "2")],
                   "https://www.cupraofficial.fr/content/dam/countries/fr/cupra-website/fiches-tarifaires/nouvelle-leon/fiche-tarifaire-cupra-leon-2024.pdf",
                   "Tarif Light Nouveau CUPRA Leon MY25.1.0 au 14.05.2024 (CUPRA France)", 2024, [
        ("9K9K", "Bleu Fjord", "bleu", "?", ""), ("S7S7", "Gris Magnétique", "gris", "?", ""),
        ("0E0E", "Noir Minuit", "noir", "?", ""), ("4U4U", "Gris Taïga", "gris", "?", ""),
    ]),
}

REM_GLOBALE = {
    "raval": "Toit bicolore possible en Manhattan Grey (H1) ou Midnight Black (0E).",
}

_SUISSE = set(LISTES)  # listes AMAG ci-dessus ; les suivantes portent leur propre mention d'origine

# --- Extension 2000+ (décembre 2026) : générations précédentes ---
LISTES.update({
    "formentor_km1": ("Cupra", [Cible("Formentor", "KM", "1")],
                      "https://www.seat.de/content/dam/countries/de/cupra-website/pdf/preisliste/cars-models-pricelist-KM6-NA-NA-NA.pdf",
                      "Preisliste CUPRA Formentor, Stand 27.02.2024 (CUPRA SEAT Deutschland)", 2024, [
        ("B4B4", "Weiß", "blanc", "U", ""), ("S7S7", "Magnetic Grau", "gris", "M", ""),
        ("0E0E", "Midnight Schwarz", "noir", "M", ""), ("2Y2Y", "Nevada Weiß", "blanc", "M", ""),
        ("R6R6", "Graphene Grau", "gris_anthracite", "S", "Lackierung « Exclusive »."),
        ("9R9R", "Magnetic Grau Matt", "gris", "X", ""),
    ]),
    "cupra_leon_kl1": ("Cupra", [Cible("Leon", "KL", "1")],
                       "https://cuprade.dev.aem-cloud.seat.com/content/dam/countries/de/cupra-website/pdf/preisliste/cars-models-pricelist-KL1-NA-NA-NA.pdf",
                       "Preisliste CUPRA Leon / Leon Sportstourer, Stand 21.12.2023 (CUPRA SEAT Deutschland, copie sur un serveur SEAT de préproduction)", 2023, [
        ("B4B4", "Weiß", "blanc", "U", ""), ("S7S7", "Magnetic Grau Metallic", "gris", "M", ""),
        ("0E0E", "Midnight Schwarz Metallic", "noir", "M", ""), ("2Y2Y", "Nevada Weiß Metallic", "blanc", "M", ""),
        ("R6R6", "Graphene Grau", "gris_anthracite", "S", ""), ("9R9R", "Magnetic Grau Matt", "gris", "X", ""),
    ]),
    "seat_leon_kl1": ("SEAT", [Cible("Leon", "KL", "1")],
                      "https://tools.seat.co.uk/files/live/sites/seatweb/files/assets/Pricelists/v2_cars-models-pricelist-KL1-NA-12-2021.pdf",
                      "SEAT Leon pricing and specification list 12/2021 (SEAT UK ; noms seuls, sans code)", 2021, [
        ("", "Midnight Black", "noir", "M", ""), ("", "Asphalt Blue", "bleu_fonce", "M", ""),
        ("", "Desire Red", "rouge", "M", "Pas en SE ni SE Dynamic."), ("", "Magnetic Grey", "gris", "M", ""),
        ("", "Urban Silver", "argent", "M", ""), ("", "White", "blanc", "U", ""),
        ("", "Emocion Red", "rouge", "U", ""), ("", "Nevada White", "blanc", "M", ""),
    ]),
    "tarraco_kn2": ("SEAT", [Cible("Tarraco", "KN2", "1")],
                    "https://www.ames.nl/media/26150/seat-tarraco-prijslijst-per-23-november-2021.pdf",
                    "SEAT Tarraco prijs-/specificatielijst 23.11.2021 (Pon, Pays-Bas ; copie publiée par le concessionnaire Ames)", 2021, [
        ("", "Urano Grey", "gris", "U", "Code illisible dans la copie."),
        ("A7W", "Reflex Silver", "argent", "M", "Pas sur les FR."), ("C5B", "Atlantic Blue", "bleu", "M", "Pas sur les FR."),
        ("C7Q", "Dolphine Grey", "gris", "M", ""), ("C9X", "Deep Black", "noir", "M", ""),
        ("C3J", "Merlot Red", "rouge_fonce", "M", ""), ("0K1", "Oryx White", "blanc_nacre", "S", ""),
        ("X6T", "Dark Camouflage", "vert_olive", "S", ""),
    ]),
})

# Tarifs officiels SEAT France 2018-2019, copies publiées par le site fiches-auto.fr
_FA = "https://www.fiches-auto.fr/catalogues-pdf-officiels/{}"
_FAL = " (SEAT France ; copie publiée par fiches-auto.fr)"
_ILL = "Code illisible dans la copie (« 9550 »)."
LISTES.update({
    "ibiza_kj1": ("SEAT", [Cible("Ibiza", "KJ", "1")], _FA.format("611-Ibiza-16_05_2018-tarifs-nouvelle-ibiza.pdf"),
                  "Tarif Nouvelle SEAT Ibiza 2018.2.1 au 13.03.2018, mis à jour le 06.04.2018" + _FAL, 2018, [
        ("", "Bleu Méditerranéen", "bleu", "U", _ILL), ("B4B4", "Blanc Candy", "blanc", "U", ""),
        ("0C0C", "Gris Pyrénéen", "gris", "M", ""), ("L5L5", "Gris Urbain", "gris", "M", ""),
        ("F5F5", "Orange Éclipse", "orange", "M", "PIF et PIG obligatoires sur XCELLENCE."),
        ("F8F8", "Cappuccino", "beige", "M", "Pas sur FR."), ("2Y2Y", "Blanc Nevada", "blanc", "M", ""),
        ("0E0E", "Noir Minuit", "noir", "M", ""),
        ("7Y7Y", "Bleu Électrique", "bleu", "M", "PIF et PIG obligatoires sur XCELLENCE."),
        ("E1E1", "Rouge Désir", "rouge", "S", "Teinte « personnalisée » ; PIF et PIG obligatoires sur XCELLENCE."),
    ]),
    "arona_kj7_1": ("SEAT", [Cible("Arona", "KJ7", "1")], _FA.format("628-Arona-27_03_2019-tarifs-arona.pdf"),
                    "Tarif SEAT Arona 2019.1.2 au 04.01.2019, mis à jour au 01.02.2019" + _FAL, 2019, [
        ("", "Bleu Méditerranéen", "bleu", "U", _ILL), ("B4B4", "Blanc Candy", "blanc", "U", ""),
        ("7Y7Y", "Bleu Électrique", "bleu", "M", ""), ("2Y2Y", "Blanc Nevada", "blanc", "M", ""),
        ("S7S7", "Gris Magnétique", "gris", "M", ""), ("L5L5", "Gris Urbain", "gris", "M", ""),
        ("0E0E", "Noir Minuit", "noir", "M", ""), ("F8F8", "Cappuccino", "beige", "M", "Pas sur FR."),
        ("F5F5", "Orange Éclipse", "orange", "M", ""), ("E1E1", "Rouge Désir", "rouge", "S", "Teinte « personnalisée »."),
    ]),
    "ateca_kh7_1": ("SEAT", [Cible("Ateca", "KH7", "1")], _FA.format("557-Ateca-09_04_2019-ateca-april-2019.pdf"),
                    "Tarif SEAT Ateca 2019.1.3 au 04.01.2019, mis à jour au 05.04.2019" + _FAL, 2019, [
        ("K4K4", "Bleu Energy", "bleu", "U", ""), ("9P9P", "Blanc Bila", "blanc", "U", "Pas sur FR."),
        ("0F0F", "Bleu Lave", "bleu_fonce", "M", "Pas sur FR."), ("J0J0", "Orange Samoa", "orange", "M", ""),
        ("8E8E", "Argent Reflex", "argent", "M", "Pas sur FR."), ("F6F6", "Gris Rodium", "gris", "M", ""),
        ("1Z1Z", "Noir Magique", "noir", "M", ""), ("2Y2Y", "Blanc Nevada", "blanc", "M", ""),
        ("K1K1", "Rouge Velvet", "rouge_fonce", "S", "Teinte « personnalisée »."),
        ("0J0J", "Brun Magnétique", "marron", "M", "Pas sur FR."),
    ]),
})

LISTES["leon_5f2"] = ("SEAT", [Cible("Leon", "5F", "2")],
    _FA.format("364-Leon-3-10_04_2019-Tarifs_SEAT_Leon_2018.4_au_20_juin_2018-%281%29.pdf"),
    "Tarif SEAT Leon 2018.4 au 20.06.2018" + _FAL, 2018, [
    ("B4B4", "Blanc Candy", "blanc", "U", ""), ("L5L5", "Gris Urbain", "gris", "M", ""),
    ("0E0E", "Noir Minuit", "noir", "M", ""), ("7Y7Y", "Bleu Electrique", "bleu", "M", "Pas sur XPERIENCE."),
    ("F5F5", "Orange Eclipse", "orange", "M", ""), ("E1E1", "Rouge Désir", "rouge", "S", "Teinte « personnalisée » ; pas sur XPERIENCE."),
    ("S7S7", "Gris Magnétique", "gris", "M", ""), ("2Y2Y", "Blanc Nevada", "blanc", "M", ""),
    ("C0C0", "Aubergine", "violet", "M", "Pas sur XPERIENCE."), ("", "Bleu Méditerranéen", "bleu", "U", _ILL),
])
LISTES["leon_5f2_cupra"] = ("SEAT", [Cible("Leon", "5F", "2")], _FA.format("364-Leon-3-28_09_2017-tarifs-leon-cupra.pdf"),
    "Tarif Nouvelle SEAT Leon CUPRA 2017.2.1 au 02.06.2017, mis à jour au 08.09.2017" + _FAL, 2017, [
    ("0C0C", "Gris Pyrénéen", "gris", "M", "Teinte relevée sur la Leon CUPRA ; les autres teintes de ce tarif figurent déjà ci-dessus."),
])

COULEURS = [
    Couleur(marque, code, nom, teinte, FIN[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (
                f"{libelle}{' (AMAG, Suisse)' if cle in _SUISSE and 'France' not in libelle else ''}.", rem,
                REM_GLOBALE.get(cle, "") if f != "X" else "") if x))
    for cle, (marque, cibles, src, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]
