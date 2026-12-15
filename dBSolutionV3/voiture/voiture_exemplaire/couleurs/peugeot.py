# -*- coding: utf-8 -*-
"""
Peugeot — listini prezzi officiels de Peugeot Italia (peugeot.it, « Listino prezzi, equipaggiamenti e
caratteristiche tecniche »), section « TINTE » : code tinte Stellantis à quatre caractères (M… = métallisée,
P… = opaque), nom italien et prix. Relus en décembre 2026. Ce code est le code de commande ; il ne remplace pas
le code de retouche de l'étiquette de peinture.
Le listino 3008 a été lu sur business.citroen.be, qui sert le même fichier que peugeot.it (même chemin
« /content/dam/peugeot/italy/… ») : signalé en remarque.
Rapprochement avec le référentiel (d'après la date de validité) :
  • 208 (01/12/2026) → 208 P21 phase 2 ; 2008 (03/02/2026) → 2008 P24 phase 2 ; 308 / 308 SW (01/12/2026) → 308
    P5 phase 2 ; 408 (01/12/2026) → 408 P54 ; 3008 (01/12/2026) → 3008 P64 ; 5008 (01/12/2026) → 5008 P97 ;
  • Rifter (03/02/2026) → Rifter K9 phase 2 ; Expert Combi & Traveller (01/12/2026) → Traveller et Expert K0 phase 2.
Finition : « metallizzata » → métallisée ; « tinte speciali » → spéciale ; « non metallizzata » / gratuite en P… →
unie. Teinte : classement CarsCosts d'après la désignation.
"""
from . import Cible, Couleur

IT = "https://www.peugeot.it/content/dam/peugeot/italy/b2c/our-range/info-and-price-pdf/{}"
FIN = {"U": "unie", "M": "metallisee", "S": "speciale"}

# clé : (cibles, source, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES = {
    "208": ([Cible("208", "P21", "2")], "https://peugeot.it/content/dam/peugeot/italy/b2c/our-range/info-and-price-pdf/208.pdf",
            "Listino 208 valido dal 1 dicembre 2026", 2026, [
        ("M0EQ", "Giallo Agueda", "jaune", "M", "Teinte sans supplément."),
        ("M0SU", "Bianco Okenite", "blanc", "M", ""), ("M0F4", "Grigio Artense", "gris", "M", ""),
        ("M0LD", "Grigio Selenium", "gris_anthracite", "M", ""),
        ("M09V", "Nero Perla", "noir", "M", "Pas avec le toit Black Diamond."),
        ("M0VW", "Verde Alvao", "vert", "M", "Pas en STYLE PLUS ; sans supplément en LUMIERE."),
        ("M5VH", "Rosso Elixir", "rouge", "S", "Pas en LUMIERE."),
    ]),
    "2008": ([Cible("2008", "P24", "2")], IT.format("old25/2008.pdf"), "Listino 2008 valido dal 3 febbraio 2026", 2026, [
        ("M0LD", "Grigio Selenium", "gris_anthracite", "M", ""), ("M0SU", "Bianco Okénite", "blanc", "M", ""),
        ("M0F4", "Grigio Artense", "gris", "M", ""), ("M09V", "Nero Perla", "noir", "M", ""),
        ("M5VH", "Rosso Elixir", "rouge", "S", ""),
        ("M0DP", "Blu Obsession", "bleu_fonce", "M",
         "Mise en page du listino brouillée : code lu, nom repris des listini 3008/5008 ; sans supplément en ALLURE et GT."),
    ]),
    "308": ([Cible("308", "P5", "2")], IT.format("308.pdf"), "Listino 308 e 308 SW valido dal 1 dicembre 2026", 2026, [
        ("M09V", "Nero Perla", "noir", "M", ""), ("M0F4", "Grigio Artense", "gris", "M", ""),
        ("M0LD", "Grigio Selenium", "gris_anthracite", "M", "Pas en Business ni Style."),
        ("M0SU", "Bianco Okenite", "blanc", "M", ""),
        ("M5VH", "Rosso Elisir", "rouge", "S", "Pas en Business ni Style."),
        ("M0KH", "Blu Laguna", "bleu", "M", "Berline seulement ; teinte sans supplément."),
        ("M07K", "Blu Ingaro", "bleu", "M", "SW seulement ; teinte sans supplément."),
    ]),
    "408": ([Cible("408", "P54")], IT.format("408.pdf"), "Listino 408 valido dal 1 dicembre 2026", 2026, [
        ("M0F9", "Verde Flare", "vert", "M", "Teinte sans supplément."),
        ("M09V", "Nero Perla", "noir", "M", ""), ("M0LD", "Grigio Selenium", "gris_anthracite", "M", ""),
        ("M0SU", "Bianco Okenite", "blanc", "M", ""), ("M5VH", "Rosso Elixir", "rouge", "S", ""),
    ]),
    "3008": ([Cible("3008", "P64")], "https://business.citroen.be/content/dam/peugeot/italy/b2c/our-range/info-and-price-pdf/3008.pdf",
             "Listino 3008 valido dal 1 dicembre 2026 (fichier Peugeot Italia servi par business.citroen.be)", 2026, [
        ("M0DP", "Blu Obsession", "bleu_fonce", "M", "Teinte sans supplément."),
        ("M0SU", "Bianco Okenite", "blanc", "M", ""), ("M07K", "Blu Ingaro", "bleu", "M", ""),
        ("M0F4", "Grigio Artense", "gris", "M", ""), ("M09V", "Nero Perla", "noir", "M", ""),
    ]),
    "5008": ([Cible("5008", "P97")], IT.format("5008.pdf"), "Listino 5008 valido dal 1 dicembre 2026", 2026, [
        ("M07K", "Ingaro Blu", "bleu", "M", ""), ("M0SU", "Bianco Okenite", "blanc", "M", ""),
        ("M0DP", "Blu Obsession", "bleu_fonce", "M", "Teinte sans supplément."),
        ("M0F4", "Grigio Artense", "gris", "M", ""), ("M09V", "Nero Perla", "noir", "M", ""),
    ]),
    "rifter": ([Cible("Rifter", "K9", "2")], IT.format("old25/Rifter.pdf"), "Listino Rifter valido dal 3 febbraio 2026", 2026, [
        ("P0PR", "Bianco Kaolin", "blanc", "U", "Teinte sans supplément."),
        ("M0F4", "Grigio Artense", "gris", "M", ""), ("M09V", "Nero Perla", "noir", "M", ""),
        ("M0M6", "Blu Kiama", "bleu", "M", ""), ("M04Q", "Verde Sirkka", "vert", "M", ""),
    ]),
    "traveller": ([Cible("Traveller", "K0", "2"), Cible("Expert", "K0", "2")], IT.format("Traveller.pdf"),
                  "Listino Expert Combi & Traveller valido dal 1 dicembre 2026", 2026, [
        ("P0PR", "Bianco Kaolin", "blanc", "U", "De série."),
        ("M0F4", "Grigio Artense", "gris", "M", ""), ("M01J", "Grigio Titanium", "gris", "M", ""),
        ("M09V", "Nero Perla", "noir", "M", ""),
        ("M0DU", "Verde Kapari", "vert_olive", "M", "Pas sur l'Expert Combi."),
    ]),
}

VERIF = {("2008", "M0DP"): "Nom de la teinte M0DP à confirmer sur le listino 2008."}

COULEURS = [
    Couleur("Peugeot", code, nom, teinte, FIN[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Peugeot Italia).", rem) if x),
            a_verifier=[v for v in (VERIF.get((cle, code)),) if v])
    for cle, (cibles, src, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]
