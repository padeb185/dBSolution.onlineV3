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
FIN = {"U": "unie", "M": "metallisee", "S": "speciale", "N": "nacree"}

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

COULEURS = [
    Couleur("Peugeot", code, nom, teinte, FIN[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{' (Peugeot Italia)' if cle in _ITALIA else ''}.", rem) if x),
            a_verifier=[v for v in (VERIF.get((cle, code)),) if v])
    for cle, (cibles, src, libelle, annee, lignes) in LISTES.items() for code, nom, teinte, f, rem in lignes
]
