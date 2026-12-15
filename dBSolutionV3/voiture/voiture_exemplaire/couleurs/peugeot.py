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
FIN = {"U": "unie", "M": "metallisee", "S": "speciale", "N": "nacree", "?": "non_precisee"}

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

# --- Extension 2000+ (décembre 2026) : tarifs officiels Peugeot France archivés sur peugeot.fr ---------------------
_ITALIA = set(LISTES)
_FR = "https://www.peugeot.fr/content/dam/peugeot/france/b2c/documentation/catalogues/{}"
_CAT = "Finition déduite du code (M0… métallisée, M5… vernis coloré, M6… nacrée/spéciale) : le tarif ne la précise pas."
LISTES.update({
    "208_p21_1": ([Cible("208", "P21", "1")], _FR.format("2302/208.pdf"), "Tarif PEUGEOT 208 applicable au 01/02/2023 (Peugeot France)", 2023, [
        ("M02T", "Jaune Faro", "jaune", "U", "Teinte gratuite, donnée « opaque » par le tarif malgré le préfixe M."),
        ("M0F4", "Gris Artense", "gris", "M", ""), ("M0VL", "Gris Platinium", "gris", "M", "Versions thermiques seulement."),
        ("M6SM", "Bleu Vertigo", "bleu", "S", "Électrique seulement en Like, Active et Style."),
        ("M09V", "Noir Perla Nera", "noir", "M", "Pas avec le toit Black Diamond."),
        ("M5VH", "Rouge Elixir", "rouge", "S", "Pas en Like."), ("P0WP", "Blanc Banquise", "blanc", "U", ""),
    ]),
    "2008_p24_1": ([Cible("2008", "P24", "1")], _FR.format("2301/2008.pdf"), "Tarif PEUGEOT 2008 applicable au 03/01/2023 (Peugeot France)", 2023, [
        ("M02S", "Orange Fusion", "orange", "M", "Teinte gratuite."), ("M0F4", "Gris Artense", "gris", "M", "Pas sur les versions électriques."),
        ("M0VL", "Gris Platinium", "gris", "M", ""), ("M6N9", "Blanc Nacré", "blanc_nacre", "N", ""),
        ("M6SM", "Bleu Vertigo", "bleu", "S", ""), ("M09V", "Noir Perla Nera", "noir", "M", ""),
        ("M5VH", "Rouge Elixir", "rouge", "S", ""),
    ]),
    "3008_p84_2": ([Cible("3008", "P84", "2")], _FR.format("2302/3008.pdf"), "Tarif PEUGEOT SUV 3008 applicable au 01/02/2023 (Peugeot France)", 2023, [
        ("M0SY", "Bleu Célèbes", "bleu", "M", "Teinte gratuite."), ("M0F4", "Gris Artense", "gris", "M", ""),
        ("M09V", "Noir Perla Nera", "noir", "M", "Pas avec le toit Black Diamond."), ("M0VL", "Gris Platinium", "gris", "M", ""),
        ("M6N9", "Blanc Nacré", "blanc_nacre", "N", ""), ("M5F3", "Rouge Ultimate", "rouge", "S", ""),
    ]),
    "5008_p87_2": ([Cible("5008", "P87", "2")], _FR.format("2302/5008.pdf"), "Tarif PEUGEOT SUV 5008 applicable au 01/02/2023 (Peugeot France)", 2023, [
        ("M0LG", "Metallic Copper", "bronze", "M", "Teinte gratuite."), ("M0F4", "Gris Artense", "gris", "M", ""),
        ("M09V", "Noir Perla Nera", "noir", "M", "Pas avec le toit Black Diamond."), ("M0SY", "Bleu Célèbes", "bleu", "M", ""),
        ("M0VL", "Gris Platinium", "gris", "M", ""), ("M6N9", "Blanc Nacré", "blanc_nacre", "N", ""),
    ]),
    "508_r8_1": ([Cible("508", "R8", "1")], _FR.format("2301/508.pdf"), "Tarif PEUGEOT 508 applicable au 03/01/2023 (Peugeot France)", 2023, [
        ("M0KU", "Bleu Encre", "bleu_fonce", "M", "Teinte gratuite."), ("M0F4", "Gris Artense", "gris", "M", ""),
        ("M0VL", "Gris Platinium", "gris", "M", ""), ("M6N9", "Blanc Nacré", "blanc_nacre", "N", ""),
        ("M09V", "Noir Perla Nera", "noir", "M", ""), ("M5VH", "Rouge Elixir", "rouge", "S", "Vernis coloré."),
    ]),
    "508_r8_2": ([Cible("508", "R8", "2")], _FR.format("2306/CT_508.pdf"), "Tarif NOUVELLE PEUGEOT 508 applicable au 17/04/2023 (Peugeot France)", 2023, [
        ("M0SU", "Blanc Okénite", "blanc", "M", ""), ("M0F4", "Gris Artense", "gris", "M", "Pas sur PSE."),
        ("M01J", "Gris Titane", "gris", "M", "Pas sur PSE."), ("M0LD", "Gris Selenium", "gris_anthracite", "M", "Sans supplément sur PSE."),
        ("M5VH", "Rouge Elixir", "rouge", "S", "Vernis coloré ; pas sur PSE."), ("M09V", "Noir Perla Nera", "noir", "M", ""),
        ("M06L", "Bleu Eclipse", "bleu_fonce", "M", "Teinte gratuite hors PSE (alignement du tableau incertain)."),
    ]),
    "308_p5_1": ([Cible("308", "P5", "1")], _FR.format("2306/CT308.pdf"), "Tarif PEUGEOT 308 applicable au 06/06/2023 (Peugeot France)", 2023, [
        ("M0M1", "Vert Olivine", "vert_olive", "M", "Teinte gratuite ; berline seulement."),
        ("M0BK", "Bleu Avatar", "bleu", "M", "Teinte gratuite ; SW seulement."),
        ("M09V", "Noir Perla Nera", "noir", "M", ""), ("M0F4", "Gris Artense", "gris", "M", ""),
        ("M0LD", "Gris Sélénium", "gris_anthracite", "M", ""), ("M0SU", "Blanc Okénite", "blanc", "M", ""),
        ("M5VH", "Rouge Elixir", "rouge", "S", ""), ("M6SM", "Bleu Vertigo", "bleu", "S", "Berline seulement."),
    ]),
})
for _cle in ("208_p21_1", "2008_p24_1", "3008_p84_2", "5008_p87_2"):
    LISTES[_cle] = LISTES[_cle][:4] + ([(c, n, t, f, " ".join(x for x in (r, _CAT) if x)) for c, n, t, f, r in LISTES[_cle][4]],)

# Tarifs officiels Peugeot France 2019-2020 (copies publiées par le site Forum-Peugeot.com)
_FP = "https://www.forum-peugeot.com/wp-content/uploads/{}"
_FPL = " (Peugeot France ; copie publiée par Forum-Peugeot.com)"
_REPRIS = "Code absent de la copie, repris des autres tarifs Peugeot France de la même période."
LISTES.update({
    "308_t9_2": ([Cible("308", "T9", "2")], _FP.format("2020/02/prix30819dv3.pdf"), "Tarif PEUGEOT 308 Berline & SW 19D V3.0 applicable au 02/01/2020" + _FPL, 2020, [
        ("P09G", "Gris Hurricane", "gris", "U", ""), ("P0WP", "Blanc Banquise", "blanc", "U", ""),
        ("M0F4", "Gris Artense", "gris", "M", ""), ("M0VL", "Gris Platinium", "gris", "M", ""),
        ("M0KU", "Dark Blue", "bleu_fonce", "M", ""), ("M09V", "Noir Perla Nera", "noir", "M", ""),
        ("M0EG", "Bleu Magnetic", "bleu", "M", ""),
        ("M5F3", "Rouge Ultimate", "rouge", "S", "Vernis coloré ; incompatible avec la Hi-Fi Denon."),
        ("M6N9", "Blanc Nacré", "blanc_nacre", "N", ""),
    ]),
    "3008_p84_1": ([Cible("3008", "P84", "1")], _FP.format("2019/04/prix300819b.pdf"), "Tarif SUV PEUGEOT 3008 19B V2.0 applicable au 29/04/2019" + _FPL, 2019, [
        ("P09G", "Gris Hurricane", "gris", "U", _REPRIS), ("P0WP", "Blanc Banquise", "blanc", "U", _REPRIS),
        ("M0F4", "Gris Artense", "gris", "M", _REPRIS), ("M0VL", "Gris Platinium", "gris", "M", _REPRIS),
        ("", "Gris Amazonite", "gris", "M", "Code absent de la copie."),
        ("M09V", "Noir Perla Nera", "noir", "M", "Pas avec le toit Black Diamond."),
        ("M0EG", "Bleu Magnetic", "bleu", "M", ""), ("M0LG", "Metallic Copper", "bronze", "M", ""),
        ("M5F3", "Rouge Ultimate", "rouge", "S", ""), ("M6N9", "Blanc Nacré", "blanc_nacre", "N", ""),
    ]),
    "208_a9_2": ([Cible("208", "A9", "2")], _FP.format("2019/04/prix20819b.pdf"), "Tarif PEUGEOT 208 19B V2.0 (2019)" + _FPL, 2019, [
        ("P09G", "Gris Hurricane", "gris", "U", "Teinte de série."), ("P0WP", "Blanc Banquise", "blanc", "U", ""),
        ("M09V", "Noir Perla Nera", "noir", "M", ""), ("M0F4", "Gris Artense", "gris", "M", ""),
        ("M0VL", "Gris Platinium", "gris", "M", "Pas en Like."),
        ("M0KU", "Dark Blue", "bleu_fonce", "M", "Pas en Tech Edition ni GT Line (tableau en partie décalé)."),
        ("M04T", "Orange Power", "orange", "M", "Pas sur les finitions hautes (tableau en partie décalé)."),
        ("M5VH", "Rouge Elixir", "rouge", "S", "Vernis coloré ; pas en Like ni GT Line."),
        ("M6FC", "Blanc Perle Nacré", "blanc_nacre", "N", "À partir d'Allure."),
    ]),
    "2008_a94_2": ([Cible("2008", "A94", "2")], _FP.format("2019/08/prix200819c.pdf"), "Tarif SUV PEUGEOT 2008 19C V1.0 applicable au 01/07/2019" + _FPL, 2019, [
        ("P09G", "Gris Hurricane", "gris", "U", "Teinte de série sur la plupart des finitions."),
        ("P0WP", "Blanc Banquise", "blanc", "U", "Pas sur toutes les finitions."),
        ("M09V", "Noir Perla Nera", "noir", "M", ""), ("M0VL", "Gris Platinium", "gris", "M", ""),
        ("M0F4", "Gris Artense", "gris", "M", ""), ("M0QB", "Bleu Quasar", "bleu", "M", ""),
        ("M5F3", "Rouge Ultimate", "rouge", "S", "Vernis coloré."), ("M6N9", "Blanc Nacré", "blanc_nacre", "N", ""),
    ]),
})

LISTES.update({
    "rifter_k9_1": ([Cible("Rifter", "K9", "1")], "https://www.peugeot.fr/content/dam/peugeot/france/b2c/documentation/tarifs/novembre-2021/ct_rifter_-amp-e-rifter-tarif-de-novembre-2021.pdf",
                    "Tarif PEUGEOT RIFTER & e-RIFTER applicable au 02/11/2021 (Peugeot France)", 2021, [
        ("P0WP", "Blanc Banquise", "blanc", "U", "Teinte de série."), ("M0JG", "Deep Blue", "bleu_fonce", "M", ""),
        ("M0F4", "Gris Artense", "gris", "M", ""), ("M0VL", "Gris Platinium", "gris", "M", ""),
        ("M0LG", "Metallic Copper", "bronze", "M", ""), ("M0EU", "Silky Grey", "gris_clair", "M", ""),
        ("M09V", "Noir Perla Nera", "noir", "M", ""),
    ]),
    "expert_k0_1": ([Cible("Expert", "K0", "1")], "https://www.peugeot.fr/content/dam/peugeot/france/b2c/documentation/brochures/EXPERT-COMBI_BROCHURE.pdf",
                    "Tarif PEUGEOT EXPERT COMBI 20D V1.0 applicable au 30/11/2020 (Peugeot France)", 2020, [
        ("P0WP", "Blanc Banquise", "blanc", "U", ""), ("M0F4", "Gris Artense", "gris", "M", ""),
        ("M0VL", "Gris Platinium", "gris", "M", ""), ("M09V", "Noir Perla Nera", "noir", "M", ""),
    ]),
})

# --- Archives 2010-2016 (décembre 2026) : tarifs Peugeot France, copies publiées par Forum-Peugeot.com ------------------
_ORDRE = "Codes et noms imprimés en deux listes ; appariés dans l'ordre. " + _CAT
_HARIA = "Gris Haria : M0F6 au tarif RCZ 15B, M0EH au tarif 508 RXH 16B ; l'un des deux appariements est probablement décalé."
LISTES.update({
    "308_t7_2": ([Cible("308", "T7", "2")], _FP.format("2016/11/prix30812c.pdf"), "Tarif PEUGEOT 308 Berline 12C applicable au 30/04/2012" + _FPL, 2012, [
        ("P0WP", "Blanc Banquise", "blanc", "U", _ORDRE), ("P09G", "Gris Hurricane", "gris", "U", _ORDRE),
        ("M0VG", "Vapor Grey", "gris_clair", "M", _ORDRE), ("M0U5", "Bleu Philae", "bleu_fonce", "M", _ORDRE),
        ("M0T4", "Bleu Bourrasque", "bleu", "M", _ORDRE), ("M0J9", "Brun Terre d'Ombre", "marron", "M", _ORDRE),
        ("M0ZR", "Gris Aluminium", "argent", "M", _ORDRE), ("M09P", "Gris Shark", "gris_anthracite", "M", _ORDRE),
        ("M09V", "Noir Perla Nera", "noir", "M", _ORDRE), ("M5P9", "Rouge Babylone", "rouge_fonce", "S", "Vernie en option. " + _ORDRE),
    ]),
    "207_a7_2": ([Cible("207", "A7", "2")], _FP.format("2016/11/caractech207mars2013.pdf"),
                 "Tarif PEUGEOT 207+ applicable au 04/03/2013" + _FPL, 2013, [
        ("P01N", "Rouge Aden", "rouge", "U", _ORDRE), ("P0WP", "Blanc Banquise", "blanc", "U", _ORDRE),
        ("M0U3", "Bleu Belle-Île", "bleu", "M", _ORDRE), ("M0XL", "Noir Obsidien", "noir", "M", _ORDRE),
        ("M09P", "Gris Shark", "gris_anthracite", "M", _ORDRE), ("M0ZR", "Gris Aluminium", "argent", "M", _ORDRE),
    ]),
    "207_a7_2_cc": ([Cible("207", "A7", "2")], _FP.format("2016/11/prix207cc11b.pdf"),
                    "Tarif PEUGEOT 207 CC 11B applicable au 28/02/2011" + _FPL + " ; teintes absentes du tarif 207+", 2011, [
        ("M0U6", "Bleu Inari", "bleu_clair", "M", "207 CC. " + _ORDRE), ("M09N", "Gris Ermitage", "gris", "M", "207 CC. " + _ORDRE),
        ("M09H", "Gris Thorium", "gris_anthracite", "M", "207 CC. " + _ORDRE),
    ]),
    "3008_t84_2": ([Cible("3008", "T84", "2")], _FP.format("2016/11/prix300815f.pdf"), "Tarif PEUGEOT Crossover 3008 15F applicable au 02/11/2015" + _FPL, 2015, [
        ("P0WP", "Blanc Banquise", "blanc", "U", _ORDRE), ("M0T4", "Bleu Bourrasque", "bleu", "M", _ORDRE),
        ("M0G6", "Rich Oak", "marron", "M", _ORDRE), ("M0VG", "Vapor Grey", "gris_clair", "M", _ORDRE),
        ("M0ZR", "Gris Aluminium", "argent", "M", _ORDRE), ("M09P", "Gris Shark", "gris_anthracite", "M", _ORDRE),
        ("M09V", "Noir Perla Nera", "noir", "M", _ORDRE), ("M6N9", "Blanc Nacré", "blanc_nacre", "N", _ORDRE),
    ]),
    "rcz_t75_2": ([Cible("RCZ", "T75", "2")], _FP.format("2017/04/prixrcz15b.pdf"), "Tarif PEUGEOT RCZ 15B applicable au 02/02/2015" + _FPL, 2015, [
        ("P0N8", "Blanc Opale", "blanc", "U", _ORDRE), ("M09V", "Noir Perla Nera", "noir", "M", _ORDRE),
        ("M0X6", "Rouge Erythrée", "rouge_fonce", "M", _ORDRE), ("M0ZA", "Gris Sidobre", "gris", "M", _ORDRE),
        ("M0F6", "Gris Haria", "gris", "M", _ORDRE), ("M0N6", "Bleu Tuanake", "bleu", "M", _ORDRE),
        ("M0K2", "Brun Guaranja", "marron", "M", _ORDRE), ("M6N9", "Blanc Nacré", "blanc_nacre", "N", "Option OMM6. " + _ORDRE),
    ]),
    "508_w2_2": ([Cible("508", "W2", "2")], _FP.format("2016/05/prix508rxh16b.pdf"), "Tarif PEUGEOT 508 RXH 16B (14/01/2016)" + _FPL, 2016, [
        ("P0WP", "Blanc Banquise", "blanc", "U", "508 RXH. " + _ORDRE), ("M6N9", "Blanc Nacré", "blanc_nacre", "N", "508 RXH. " + _ORDRE),
        ("M0K2", "Brun Guaranja", "marron", "M", "508 RXH. " + _ORDRE), ("M0EH", "Gris Haria", "gris", "M", "508 RXH. " + _ORDRE),
        ("M0F4", "Gris Artense", "gris", "M", "508 RXH ; BlueHDi seulement. " + _ORDRE),
        ("M01S", "Gris Moka", "gris_anthracite", "M", "508 RXH. " + _ORDRE), ("M09V", "Noir Perla Nera", "noir", "M", "508 RXH. " + _ORDRE),
    ]),
})
VERIF.update({("rcz_t75_2", "M0F6"): _HARIA, ("508_w2_2", "M0EH"): _HARIA})

_MEP = "Type déduit de la mise en page (colonnes « opaques » / « métallisés (en option) ») ; nom seulement."
LISTES.update({
    "107_pn_1": ([Cible("107", "PN", "1")], _FP.format("2016/11/cat107octobre2006.pdf"), "Catalogue PEUGEOT 107, tarif 06C (octobre 2006)" + _FPL, 2006, [
        ("", "Bleu Linarite", "bleu", "M", _MEP), ("", "Noir Caldera", "noir", "M", _MEP), ("", "Gris Gallium", "argent", "M", _MEP),
        ("", "Gris Carlinite", "gris_anthracite", "M", _MEP), ("", "Rouge Scarlet", "rouge", "U", _MEP),
        ("", "Jaune Citrus", "jaune", "U", _MEP), ("", "Blanc Lipizan", "blanc", "U", _MEP),
    ]),
    "1007_km_1": ([Cible("1007", "KM", "1")], _FP.format("2016/11/cat1007mars2008.pdf"), "Catalogue PEUGEOT 1007, tarif 08A (03/03/2008)" + _FPL, 2008, [
        ("", "Gris Aluminium", "argent", "M", _MEP), ("", "Gris Shark", "gris_anthracite", "M", _MEP),
        ("", "Noir Obsidien", "noir", "M", _MEP), ("", "Crème Parthénon", "creme", "M", _MEP),
        ("", "Rouge Aden", "rouge", "?", "Classée « métallisée » par la mise en page, mais opaque (P01N) au tarif 207+ ; nom seulement."),
        ("", "Bleu Neysha", "bleu_clair", "U", _MEP), ("", "Jaune Lacerta", "jaune", "U", _MEP),
    ]),
    "2008_a94_1": ([Cible("2008", "A94", "1")], _FP.format("2016/07/prix2008beluxaout2016.pdf"),
                   "Prix PEUGEOT 2008 juillet-août 2016 (Peugeot Belgique ; copie publiée par Forum-Peugeot.com) ; codes d'option seulement", 2016, [
        ("", "Blanc Banquise", "blanc", "U", ""), ("", "Gris Hurricane", "gris", "U", "Option 0MP0."),
        ("", "Emerald Crystal", "vert", "M", "Option 0MM0."), ("", "Gris Artense", "gris", "M", "Option 0MM0."),
        ("", "Gris Platinium", "gris", "M", "Option 0MM0."), ("", "Spirit Grey", "gris", "M", "Option 0MM0."),
        ("", "Noir Perla Nera", "noir", "M", "Option 0MM0."), ("", "Blanc Nacré", "blanc_nacre", "N", "Option 0MM6 ; pas en Access."),
        ("", "Rouge Ultimate", "rouge", "S", "Vernis coloré, option 0MM5 ; pas en Access."),
    ]),
    "807_eb_1": ([Cible("807", "EB", "1")], _FP.format("2016/11/807-descriptif-%C3%A9quipements-2008-11-tarifs-accessoires.pdf"),
                 "Tarif PEUGEOT 807 08C applicable au 03/11/2008" + _FPL, 2008, [
        ("P0WP", "Blanc Banquise", "blanc", "U", ""), ("M03P", "Bleu de Rhodes", "bleu_fonce", "M", ""),
        ("M0T6", "Bleu Kyanos", "bleu", "M", ""), ("M0ZR", "Gris Aluminium", "argent", "M", ""),
        ("M0YJ", "Gris Aster", "gris", "M", ""), ("M0ZW", "Gris Fer", "gris_anthracite", "M", ""),
        ("M0ZQ", "Gris Manitoba", "gris", "M", ""), ("M09Q", "Gris Moondust", "gris_clair", "M", ""),
        ("M0H8", "Golden White", "creme", "M", ""),
    ]),
})

LISTES.update({
    "407_6d_2": ([Cible("407", "6D", "2")], _FP.format("2016/11/caractech407juillet2010.pdf"), "Tarif PEUGEOT 407 10C applicable au 05/07/2010" + _FPL, 2010, [
        ("P0WP", "Blanc Banquise", "blanc", "U", _ORDRE), ("M0ZR", "Gris Aluminium", "argent", "M", _ORDRE),
        ("M09Q", "Gris Moondust", "gris_clair", "M", _ORDRE), ("M09H", "Gris Thorium", "gris_anthracite", "M", _ORDRE),
        ("M0YP", "Gris Oruro", "gris", "M", _ORDRE), ("M09V", "Noir Perla Nera", "noir", "M", _ORDRE),
    ]),
    "308_t7_1": ([Cible("308", "T7", "1")], _FP.format("2016/11/prix308sw09c.pdf"), "Tarif PEUGEOT 308 SW, additif au 09C applicable au 31/08/2009" + _FPL, 2009, [
        ("P0WP", "Blanc Banquise", "blanc", "U", "308 SW. " + _ORDRE), ("P09G", "Gris Hurricane", "gris", "U", "308 SW. " + _ORDRE),
        ("M05S", "Bleu Abysse", "bleu_fonce", "M", "308 SW. " + _ORDRE), ("M0VG", "Vapor Grey", "gris_clair", "M", "308 SW. " + _ORDRE),
        ("M09H", "Gris Thorium", "gris_anthracite", "M", "308 SW. " + _ORDRE), ("M0ZR", "Gris Aluminium", "argent", "M", "308 SW. " + _ORDRE),
        ("M09P", "Gris Shark", "gris_anthracite", "M", "308 SW. " + _ORDRE), ("M09V", "Noir Perla Nera", "noir", "M", "308 SW. " + _ORDRE),
        ("M5P9", "Rouge Babylone", "rouge_fonce", "S", "308 SW ; vernie en option. " + _ORDRE),
    ]),
    "5008_t87_1": ([Cible("5008", "T87", "1")], "https://forum-peugeot.com/images/File/tarifs-5008-09D.pdf",
                   "Additif au tarif PEUGEOT 5008 09D applicable au 05/11/2009" + _FPL + " ; seules les teintes en option payante y sont nommées", 2009, [
        ("M5P9", "Rouge Babylone", "rouge_fonce", "S", "Peinture vernie en option. " + _REPRIS),
        ("M6N9", "Blanc Nacré", "blanc_nacre", "N", "Peinture nacrée en option. " + _REPRIS),
    ]),
})

COULEURS = [
    Couleur("Peugeot", code, nom, teinte, FIN[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{' (Peugeot Italia)' if cle in _ITALIA else ''}.", rem) if x),
            a_verifier=[v for v in (VERIF.get((cle, code)),) if v])
    for cle, (cibles, src, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]

_PF = {"U": "unie", "M": "metallisee", "N": "nacree", "?": "non_precisee"}
_PXR = "https://xr793.com/wp-content/uploads/{}"
_PNT = "Type non attribuable (mise en page du document illisible)."
LISTES_XR_P = {
    "307_t5_1": ([Cible("307", "T5", "1")], _PXR.format("2022/12/2003-Peugeot-307-UK.pdf"),
                 "Brochure Peugeot 307 UK, réf. MCP 2101, mai 2003 (copie publiée par xr793.com)", 2003, [
        ("Bianca White", "blanc", "U", ""), ("Flamenco Red", "rouge", "U", ""), ("Indigo Blue", "bleu_fonce", "U", ""),
        ("Aluminium", "argent", "M", ""), ("Mercury Grey", "gris", "M", ""), ("Oakland Green", "vert_bouteille", "M", ""),
        ("Apple Green", "vert_clair", "M", ""), ("Sahara Yellow", "jaune", "M", ""),
        ("China Blue", "bleu", "N", ""), ("Aegean Blue", "bleu_fonce", "N", ""), ("Diablo Red", "rouge_fonce", "N", ""),
        ("Onyx Black", "noir", "N", ""),
    ]),
    "308_t9_1": ([Cible("308", "T9", "1")], _PXR.format("2022/12/2014-Peugeot-308-Range-UK.pdf"),
                 "Brochure Nouvelle Peugeot 308 UK, 2014 (copie publiée par xr793.com) ; types non imprimés", 2014, [
        ("Bianca White", "blanc", "?", ""), ("Nera Black", "noir", "?", ""), ("Hurricane Grey", "gris_anthracite", "?", ""),
        ("Rich Oak", "marron", "?", ""), ("Twilight Blue", "bleu_fonce", "?", ""), ("Aluminium", "argent", "?", ""),
        ("Cumulus Grey", "gris_clair", "?", ""), ("Rioja Red", "rouge_fonce", "?", ""), ("Tornado Grey", "gris", "?", ""),
        ("Pearlescent White", "blanc_nacre", "N", "Type donné par le nom."),
    ]),
    "208_a9_1": ([Cible("208", "A9", "1")], _PXR.format("2022/12/2014-Peugeot-208-Range-UK.pdf"),
                 "Brochure Peugeot 208 UK, réf. MCP3750, juillet 2014 (copie publiée par xr793.com)", 2014, [
        ("Satin White", "blanc_nacre", "N", ""), ("Bianca White", "blanc", "U", ""), ("Shark Grey", "gris_anthracite", "M", ""),
        ("Aluminium", "argent", "M", ""), ("Rioja Red", "rouge_fonce", "M", ""),
        ("Spirit Grey", "gris", "?", "Type non imprimé."), ("Rose Quartz", "rose", "?", "Type non imprimé."),
        ("Virtual Blue", "bleu", "?", "Type non imprimé."), ("Nera Black", "noir", "?", "Type non imprimé."),
    ]),
    "expert_g9_1": ([Cible("Expert", "G9", "1")], _PXR.format("2023/07/2010-Peugeot-Expert-AUS.pdf"),
                    "Brochure Peugeot Expert Australie, réf. EXPERTBRO0410, avril 2010 (copie publiée par xr793.com)", 2010, [
        ("Bianca White", "blanc", "?", _PNT), ("Aluminium Grey", "argent", "?", _PNT), ("Ardent Red", "rouge", "?", _PNT),
        ("Onyx Black", "noir", "?", _PNT), ("Iron Grey", "gris_anthracite", "?", _PNT), ("Clipper Blue", "bleu_fonce", "?", _PNT),
        ("Dragoon Blue", "bleu", "?", _PNT),
    ]),
    "3008_t84_1": ([Cible("3008", "T84", "1")], _PXR.format("2023/07/2010-Peugeot-3008-AUS.pdf"),
                   "Brochure Peugeot 3008 Australie, mai 2010 (copie publiée par xr793.com)", 2010, [
        ("Babylon Red", "rouge_fonce", "?", _PNT), ("Shark Grey", "gris_anthracite", "?", _PNT), ("Vapour Grey", "gris_clair", "?", _PNT),
        ("Aluminium Grey", "argent", "?", _PNT), ("Abyssal Blue", "bleu_fonce", "?", _PNT), ("Hickory Brown", "marron", "?", _PNT),
        ("Perla Nera Black", "noir", "?", _PNT), ("Pearl White", "blanc_nacre", "?", _PNT), ("Hurricane Grey", "gris_anthracite", "?", _PNT),
    ]),
    "4008_1": ([Cible("4008", "4008", "1")], "https://australiancar.reviews/_pdfs/Peugeot_4008_2012_Brochure_201205.pdf",
               "Brochure Peugeot 4008 Australie, mai 2012 (copie publiée par australiancar.reviews)", 2012, [
        ("Titanium Grey", "gris", "?", _PNT), ("Garrigue Green", "vert_olive", "?", _PNT), ("Pearl Black", "noir", "?", _PNT + " Nacrée probable."),
        ("Pearl White", "blanc_nacre", "?", _PNT + " Nacrée probable."), ("Mangaro Brown", "marron", "?", _PNT), ("Azuki Red", "rouge_fonce", "?", _PNT),
        ("Arctic Silver", "argent", "?", _PNT), ("Antarctic White", "blanc", "?", _PNT),
    ]),
}
COULEURS += [
    Couleur("Peugeot", "", nom, teinte, _PF[f], cibles, url, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} ; noms anglais imprimés, sans code.", rem) if x))
    for cle, (cibles, url, libelle, annee, lignes) in LISTES_XR_P.items() for nom, teinte, f, rem in lignes
]

_P07 = "Diablo Red : la brochure indique un remplacement par Ruby Red en cours d'année."
LISTES_XR_P2 = {
    "407_6d_1": ([Cible("407", "6D", "1")], _PXR.format("2022/12/2004-Peugeot-407-UK.pdf"),
                 "Brochure Peugeot 407 berline UK, réf. MCP 2218, avril 2004 (copie publiée par xr793.com)", 2004, [
        ("Bianca White", "blanc", "U", "Seule teinte non métallisée."), ("Moonstone", "gris_clair", "M", ""), ("Aluminium", "argent", "M", ""),
        ("Iron Grey", "gris_anthracite", "M", ""), ("White Gold", "beige", "M", ""), ("Dolomites Bronze", "bronze", "M", ""),
        ("Diablo Red", "rouge_fonce", "M", _P07), ("Halcyon Blue", "bleu", "M", ""), ("China Blue", "bleu", "M", ""),
        ("Cypress Green", "vert_bouteille", "M", ""), ("Mulberry", "rouge_fonce", "M", ""), ("Onyx Black", "noir", "M", ""),
    ]),
    "406_d8_2": ([Cible("406", "D8", "2")], _PXR.format("2022/12/2002-Peugeot-406-Estate-UK.pdf"),
                 "Brochure Peugeot 406 Estate (break) UK, réf. MCP 1983, juin 2002 (copie publiée par xr793.com)", 2002, [
        ("Meteor Grey", "gris", "M", ""), ("Platinum Silver", "argent", "M", ""), ("Delft Blue", "bleu_fonce", "M", ""),
        ("Samarkand Blue", "bleu_fonce", "M", ""), ("Dolomites Bronze", "bronze", "M", ""), ("Diablo Red", "rouge_fonce", "M", ""),
        ("Vulcan Red", "rouge", "M", ""), ("China Blue", "bleu", "M", ""), ("Onyx Black", "noir", "M", ""),
        ("Moonstone", "gris_clair", "M", ""), ("Jade", "vert", "M", ""), ("Oakland Green", "vert_bouteille", "M", ""),
        ("Monaco Blue", "bleu", "?", "Finition Rapier seulement ; type non imprimé."),
        ("Bianca White", "blanc", "?", "Type non imprimé (probablement unie)."), ("Flamenco Red", "rouge", "?", "Type non imprimé (probablement unie)."),
        ("Brandon Green", "vert_bouteille", "?", "Type non imprimé (probablement unie)."),
    ]),
    "partner_m59_1": ([Cible("Partner", "M59", "1")], _PXR.format("2022/12/2003-Peugeot-Partner-Combi-UK.pdf"),
                      "Brochure Peugeot Partner Combi UK, réf. MCP 2112, juin 2003 (copie publiée par xr793.com)", 2003, [
        ("Bianca White", "blanc", "U", ""), ("Ardent Red", "rouge", "U", ""), ("Silverstone Green", "vert_bouteille", "U", ""),
        ("Clipper Blue", "bleu_fonce", "U", ""), ("Black", "noir", "U", "En supplément."), ("Aluminium", "argent", "M", ""),
        ("Moonstone", "gris_clair", "M", ""), ("Kingfisher Blue", "bleu", "M", ""), ("Lichen", "vert_olive", "M", ""),
        ("Sahara Yellow", "jaune", "M", ""), ("Diablo Red", "rouge_fonce", "N", ""),
    ]),
    "206_2": ([Cible("206", "206", "2")], _PXR.format("2022/12/2003-Peugeot-206-UK.pdf"),
              "Brochure Peugeot 206 UK, réf. MCP 2106, mai 2003 (copie publiée par xr793.com) ; types en partie illisibles", 2003, [
        ("Aegean Blue", "bleu_fonce", "N", ""), ("China Blue", "bleu", "N", ""), ("Diablo Red", "rouge_fonce", "N", ""),
        ("Tie Break Green", "vert", "M", "Série spéciale Roland Garros seulement."), ("Aluminium", "argent", "M", ""),
        ("Bianca White", "blanc", "?", _PNT), ("Flamenco Red", "rouge", "?", _PNT), ("Indigo Blue", "bleu_fonce", "?", _PNT),
        ("Lunar Mist", "gris_clair", "?", _PNT), ("Moonstone", "gris_clair", "?", _PNT), ("Cypress Green", "vert_bouteille", "?", _PNT),
        ("Sahara Yellow", "jaune", "?", _PNT), ("Onyx Black", "noir", "?", _PNT), ("Mercury Grey", "gris", "?", _PNT),
    ]),
    "107_pn_2": ([Cible("107", "PN", "2")], _PXR.format("2022/12/2011-Peugeot-107-UK.pdf"),
                 "Brochure Peugeot 107 UK, réf. MCP 3425, non datée (fichier intitulé 2011 ; copie publiée par xr793.com)", 2011, [
        ("Electra Blue", "bleu", "?", _PNT), ("Citrus Yellow", "jaune", "?", _PNT), ("Diamond White", "blanc", "?", _PNT),
        ("Raven Black", "noir", "?", _PNT), ("Forclaz Blue", "bleu_clair", "?", _PNT), ("Carbon Grey", "gris_anthracite", "?", _PNT),
        ("Zircon Grey", "gris", "?", _PNT), ("Laser Red", "rouge", "?", _PNT),
    ]),
}
COULEURS += [
    Couleur("Peugeot", "", nom, teinte, _PF[f], cibles, url, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} ; noms anglais imprimés, sans code.", rem) if x))
    for cle, (cibles, url, libelle, annee, lignes) in LISTES_XR_P2.items() for nom, teinte, f, rem in lignes
]

_MP = "Astérisque « métallisée ou nacrée en option » : type exact non précisé."
LISTES_XR_P3 = {
    "307_t5_1_cc": ([Cible("307", "T5", "1", variantes="CC")], _PXR.format("2022/12/2003-Peugeot-307-CC-UK.pdf"),
                    "Brochure Peugeot 307 CC UK, réf. MCP 2109, septembre 2003 (copie publiée par xr793.com)", 2003, [
        ("Babylon Red", "rouge_fonce", "S" , "« Special paint »."), ("Slate", "gris_anthracite", "M", ""), ("Mulberry", "rouge_fonce", "N", ""),
        ("Iron Grey", "gris_anthracite", "N", ""), ("Flamenco Red", "rouge", "?", "Type non imprimé (probablement unie)."),
        ("Aegean Blue", "bleu_fonce", "N", ""), ("Aluminium", "argent", "M", ""), ("Onyx Black", "noir", "N", ""),
    ]),
    "607_9d_1": ([Cible("607", "9D", "1")], _PXR.format("2022/12/2003-Peugeot-607-UK.pdf"),
                 "Brochure Peugeot 607 UK, réf. MCP 2087, juillet 2003 (copie publiée par xr793.com)", 2003, [
        ("Bianca White", "blanc", "?", "Sans astérisque (probablement unie)."), ("Mercury Grey", "gris", "?", _MP),
        ("Monaco Blue", "bleu", "?", _MP), ("Moonstone", "gris_clair", "?", _MP), ("Oakland Green", "vert_bouteille", "?", _MP),
        ("Vulcan Red", "rouge", "?", _MP), ("China Blue", "bleu", "?", _MP), ("Dolomites Bronze", "bronze", "?", _MP),
        ("Onyx Black", "noir", "?", _MP),
    ]),
    "4007_1": ([Cible("4007", "4007", "1")], _PXR.format("2022/12/2007-Peugeot-4007-UK.pdf"),
               "Brochure Peugeot 4007 UK, juillet 2007 (copie publiée par xr793.com) ; types non imprimés", 2007, [
        ("Antarctic White", "blanc", "?", ""), ("Arctic Silver", "argent", "?", ""), ("Baikal Blue", "bleu_fonce", "?", ""),
        ("Barkhane Bronze", "bronze", "?", ""), ("Garrigue Green", "vert_olive", "?", ""), ("Pearl Black", "noir", "?", ""),
        ("Pilbara Grey", "gris", "?", ""), ("Istria Blue", "bleu", "?", ""),
    ]),
    "bipper_aa_1": ([Cible("Bipper", "AA", "1")], _PXR.format("2022/12/2009-Peugeot-Bipper-Tepee-UK.pdf"),
                    "Brochure Peugeot Bipper Tepee UK, réf. MCP2958, septembre 2009 (copie publiée par xr793.com)", 2009, [
        ("Volcano Red", "rouge", "?", _PNT), ("Coral Orange", "orange", "?", _PNT), ("Garbato Silver", "argent", "?", _PNT),
        ("Graphite Grey", "gris_anthracite", "?", _PNT), ("Nocturne Blue", "bleu_fonce", "?", _PNT), ("Neysha Blue", "bleu", "?", _PNT),
        ("Sicilian Red", "rouge_fonce", "?", _PNT), ("Lacerta Yellow", "jaune", "?", _PNT),
    ]),
}
_PF["S"] = "speciale"
COULEURS += [
    Couleur("Peugeot", "", nom, teinte, _PF[f], cibles, url, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} ; noms anglais imprimés, sans code.", rem) if x))
    for cle, (cibles, url, libelle, annee, lignes) in LISTES_XR_P3.items() for nom, teinte, f, rem in lignes
]
COULEURS.append(Couleur("Peugeot", "", "Bianca White", "blanc", "non_precisee", [Cible("Bipper", "AA", "1")],
    _PXR.format("2022/12/2011-Peugeot-Bipper-Range-UK.pdf"), annees=(2011, None),
    remarques="Brochure Peugeot Bipper (fourgon) UK, réf. MCP3423, non datée (copie publiée par xr793.com) ; " + _PNT))
_deja = {c.nom for c in COULEURS if any((t.modele, t.generation, t.phase) == ("107", "PN", "1") for t in c.cibles)}
COULEURS += [
    Couleur("Peugeot", "", nom, teinte, "non_precisee", [Cible("107", "PN", "1")], _PXR.format("2022/12/2008-Peugeot-107-UK.pdf"),
            annees=(2007, None), remarques="Brochure Peugeot 107 UK, août 2007 (copie publiée par xr793.com) ; " + _PNT)
    for nom, teinte in [("Laser Red", "rouge"), ("Zircon Grey", "gris"), ("Raven Black", "noir"),
                        ("Antigua Blue", "bleu")] if nom not in _deja  # Citrus Yellow = Jaune Citrus, déjà présente
]
