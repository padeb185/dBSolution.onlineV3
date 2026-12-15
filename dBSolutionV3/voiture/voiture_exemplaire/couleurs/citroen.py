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

# --- Archives 2001-2015 (décembre 2026) : brochures et fiches officielles Citroën Australie, copies publiées par
#     australiancar.reviews ; noms seulement (pas de code peinture), types tels qu'imprimés ---------------------------------
AU = "https://australiancar.reviews/_pdfs/{}"
_AU = " (Citroën Australie ; copie publiée par australiancar.reviews) ; noms seulement"
_FIN3 = {"U": "unie", "M": "metallisee", "N": "nacree", "S": "speciale", "?": "non_precisee"}
LISTES_AU = {
    "c3_sc_2": ([Cible("C3", "SC", "2")], "Citroen_C3_Mk2-II_Brochure_201402.pdf", "Brochure Citroën C3, février 2014", 2014, [
        ("Blanc Banquise", "blanc", "U", ""), ("Bleu Encre", "bleu_fonce", "M", ""),
        ("Noir Perla Nera", "noir", "?", "Imprimée « metallic » puis « pearlescent » selon la page."),
        ("Gris Aluminium", "argent", "M", ""), ("Rouge Rubi", "rouge", "?", "Imprimée « metallic » puis « pearlescent » selon la page."),
        ("Gris Shark", "gris_anthracite", "M", ""), ("Blanc Nacré", "blanc_nacre", "N", "« Premium Pearlescent »."),
        ("Brun Hickory", "marron", "M", ""),
    ]),
    "c4_picasso_u_2": ([Cible("C4 Picasso", "U", "2")], "Citroen_GrandC4Picasso_2007_Brochure_201101.pdf",
                       "Brochure Citroën Grand C4 Picasso, janvier 2011", 2011, [
        ("Blanc Banquise", "blanc", "U", ""), ("Gris Aluminium", "argent", "M", ""), ("Rouge Lucifer", "rouge", "N", ""),
        ("Bleu Kyanos", "bleu", "M", "Imprimée « kyanos Blue »."), ("Noir Onyx", "noir", "U", ""), ("Gris Fer", "gris_anthracite", "N", ""),
    ]),
    "c4_l_2": ([Cible("C4", "L", "2")], "Citroen_C4_Mk1-II_Brochure_200912.pdf", "Brochure Citroën C4, décembre 2009", 2009, [
        ("Bleu Abysse", "bleu_fonce", "N", ""), ("Rouge Lucifer", "rouge", "N", ""), ("Gris Aluminium", "argent", "M", ""),
        ("Mativoire", "beige", "M", ""), ("Gris Thorium", "gris_anthracite", "M", ""), ("Noir Perla Nera", "noir", "N", ""),
        ("Bleu Bourrasque", "bleu", "M", "Imprimée « bourrasque »."), ("Blanc Banquise", "blanc", "U", "Sans marque de type : unie par déduction."),
    ]),
    "c5_dc_1": ([Cible("C5", "DC", "1")], "Citroen_C5_Mk1-I_Brochure_200109.pdf", "Brochure Citroën C5, septembre 2001", 2001, [
        ("Gris Tempête Matinol", "gris", "?", "Type non indiqué."), ("Blanc Banquise", "blanc", "?", "Type non indiqué."),
        ("Gris Quartz", "argent", "M", ""), ("Bleu Léman", "bleu", "M", ""), ("Vert Longchamp", "vert", "M", ""),
        ("Bleu Mauritius", "bleu", "S", "« Lacquer » (vernie)."), ("Rouge Lucifer", "rouge", "S", "« Lacquer » (vernie)."),
        ("Gris Fulminator", "gris_anthracite", "M", ""), ("Noir Onyx", "noir", "?", "Type non indiqué."),
        ("Gris Orageux", "gris", "M", ""), ("Vert Galant", "vert_bouteille", "M", ""),
    ]),
    "c4_picasso_b78_1": ([Cible("C4 Picasso", "B78", "1")], "Citroen_C4Picasso_2015_Specifications_201502.pdf",
                         "Fiche de spécifications Citroën C4 Picasso, février 2015", 2015, [
        ("Blanc Banquise", "blanc", "U", "« Solid Paint »."), ("Bleu Teles", "bleu", "?", "« Premium Paint »."),
        ("Noir Onyx", "noir", "?", "« Premium Paint »."), ("Bleu Kyanos", "bleu", "?", "« Premium Paint »."),
        ("Gris Aluminium", "argent", "?", "« Premium Paint »."), ("Rouge Rubi", "rouge", "?", "« Premium Paint »."),
        ("Gris Shark", "gris_anthracite", "?", "« Premium Paint »."),
    ]),
}
COULEURS += [
    Couleur("Citroën", "", nom, teinte, _FIN3[f], cibles, AU.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{_AU}.", rem) if x))
    for cle, (cibles, fichier, libelle, annee, lignes) in LISTES_AU.items() for nom, teinte, f, rem in lignes
]

_CONTRA = "Type contradictoire dans le document (« metallic » et « pearlescent »)."
_PREM = "« Premium Paint » : finition non précisée."
LISTES_AU2 = {
    "c5_rd_2": ([Cible("C5", "RD", "2")], "Citroen_C5_Mk2II_Specifications_201404.pdf", "Fiche de spécifications Citroën C5, avril 2014", 2014, [
        ("Blanc Nacré", "blanc_nacre", "N", "« Premium Pearlescent »."), ("Brun Guaranja", "marron", "?", _CONTRA),
        ("Blanc Banquise", "blanc", "U", ""), ("Gris Shark", "gris_anthracite", "M", ""), ("Mativoire", "beige", "M", ""),
        ("Gris Thorium", "gris_anthracite", "M", "Marque « M » imprimée après « Polar White / Thorium Grey »."),
        ("Bleu Bourrasque", "bleu", "M", "Imprimée « Bourrasque »."), ("Noir Perla Nera", "noir", "?", _CONTRA),
        ("Gris Aluminium", "argent", "M", ""), ("Gris Haria", "gris", "M", ""),
    ]),
    "c4_b7_2": ([Cible("C4", "B7", "2")], "Citroen_C4_Mk2-II_Specifications_201508.pdf", "Fiche de spécifications Citroën C4, juillet 2015", 2015, [
        ("Noir Perla Nera", "noir", "?", _PREM), ("Blanc Nacré", "blanc_nacre", "N", "« Premium Pearlescent »."),
        ("Blanc Banquise", "blanc", "U", ""), ("Gris Aluminium", "argent", "?", _PREM), ("Gris Platinium", "gris", "?", _PREM),
        ("Gris Galet", "gris", "?", _PREM), ("Bleu Bourrasque", "bleu", "?", _PREM + " Imprimée « Bourrasque »."),
        ("Rouge Rubi", "rouge", "?", _PREM),
    ]),
    "berlingo_b9_2": ([Cible("Berlingo", "B9", "2")], "Citroen_Berlingo_Mk2_Specifications_201404.pdf",
                      "Fiche de spécifications Citroën Berlingo, avril 2014", 2014, [
        ("Blanc Banquise", "blanc", "U", ""), ("Noir Onyx", "noir", "U", "« Signature Solid »."),
        ("Rouge Ardent", "rouge", "U", "« Signature Solid »."), ("Gris Aluminium", "argent", "M", ""),
        ("Arctic Steel", "gris_clair", "M", "Nom anglais imprimé."), ("Iron Grey", "gris_anthracite", "N", "Nom anglais imprimé (« pearlescent »)."),
    ]),
}
COULEURS += [
    Couleur("Citroën", "", nom, teinte, _FIN3[f], cibles, AU.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{_AU}.", rem) if x))
    for cle, (cibles, fichier, libelle, annee, lignes) in LISTES_AU2.items() for nom, teinte, f, rem in lignes
]

COULEURS += [
    Couleur("Citroën", "", nom, teinte, "non_precisee", [Cible("C5", "DC", "2")], AU.format("Citroen_C5_Mk1-II_PressKit_200502.pdf"),
            annees=(2005, None),
            remarques="Dossier de presse Citroën C5, février 2005 (Citroën Australie ; copie publiée par australiancar.reviews) ;"
                      " 8 teintes annoncées (1 unie, 2 métallisées, 5 nacrées) dont seules ces trois sont nommées, sans leur type.")
    for nom, teinte in [("Ganache", "marron"), ("Rouge Profond", "rouge_fonce"), ("Sable de Langrune", "beige")]
]

COULEURS.append(Couleur(
    "Citroën", "", "Gris Shark", "gris_anthracite", "non_precisee", [Cible("Berlingo", "B9", "2")],
    AU.format("Citroen_Berlingo_Mk2-II_Specifications_201511.pdf"), annees=(2015, None),
    remarques="Fiche de spécifications Citroën Berlingo, novembre 2015" + _AU + "."
              " Marquée « P » ; la même fiche marque aussi « P » Noir Onyx et Rouge Ardent, notés « Signature Solid » en 2014 :"
              " finition laissée non précisée."))

XR = "https://xr793.com/wp-content/uploads/2022/09/{}"
_XR = " (Citroën UK ; copie publiée par xr793.com) ; noms anglais imprimés, sans code"
_SANS = "Aucune marque de type imprimée (probablement unie)."
LISTES_XR = {
    "xsara_picasso_n68_2": ([Cible("Xsara Picasso", "N68", "2")], "2009-Citroen-Xsara-Picasso-Tech-Specs.pdf",
                            "Fiche technique Citroën Xsara Picasso, décembre 2008", 2008, [
        ("Iron Grey", "gris_anthracite", "N", ""), ("Black", "noir", "N", ""), ("Nocciola", "marron", "M", ""),
        ("Polar White", "blanc", "?", _SANS), ("Arctic Steel", "gris_clair", "M", ""),
    ]),
    "c4_picasso_u_1": ([Cible("C4 Picasso", "U", "1")], "2007-Citroen-C4-Picasso-7-Seat-Tech-Specs-UK.pdf",
                       "Fiche technique et tarif Citroën C4 Picasso 7 places, réf. K10718 (2007)", 2007, [
        ("Polar White", "blanc", "?", _SANS), ("Icare", "gris", "M", ""), ("Arctic Steel", "gris_clair", "M", ""),
        ("Oriental Blue", "bleu_fonce", "N", ""), ("Black", "noir", "?", _SANS), ("Wicked Red", "rouge", "N", ""),
        ("Nocciola", "marron", "M", ""), ("Burlat", "rouge_fonce", "N", ""), ("Iron Grey", "gris_anthracite", "N", ""),
        ("Anodized Gold", "or", "M", ""),
    ]),
    "c4_l_1": ([Cible("C4", "L", "1")], "2007-Citroen-C4-UK.pdf", "Brochure Citroën C4, septembre 2006", 2006, [
        ("Polar White", "blanc", "?", "Mise en page ambiguë : type non attribuable."),
        ("Iron Grey", "gris_anthracite", "N", "Marque « pearlescent » probable (mise en page ambiguë)."),
        ("Sable Gold", "or", "N", "Berline (Hatchback) seulement."), ("Black", "noir", "N", ""),
        ("Arctic Steel", "gris_clair", "M", ""),
        ("Scott Yellow", "jaune", "M", "Mention « VTS models » imprimée à côté, rattachement incertain."),
        ("Oriental Blue", "bleu_fonce", "N", ""), ("Iridis", "bleu", "M", "Non disponible sur VTS et Exclusive."),
        ("Wicked Red", "rouge", "N", ""), ("Icelandic Grey", "gris_clair", "M", "Non disponible sur VTS et Exclusive."),
        ("Admiral Blue", "bleu_fonce", "?", "Aucune marque de type imprimée ; non disponible sur VTR+, VTS et Exclusive."),
        ("Normandy Green", "vert", "M", ""), ("Olive Green", "vert_olive", "N", "Non disponible sur VTS et Exclusive."),
    ]),
    "c5_rd_1": ([Cible("C5", "RD", "1")], "2010-Citroen-C5-UK.pdf", "Brochure Citroën C5, novembre 2009", 2009, [
        ("Abyss Blue", "bleu_fonce", "N", ""), ("Polar White", "blanc", "?", _SANS),
        ("Bourrasque Blue", "bleu", "M", ""), ("Storm Grey", "gris_anthracite", "M", ""), ("Mativoire Beige", "beige", "M", ""),
        ("Thorium Grey", "gris_anthracite", "M", ""), ("Cherry Red", "rouge_fonce", "N", ""), ("Arctic Steel", "gris_clair", "M", ""),
        ("Pearlescent White", "blanc_nacre", "N", "Imprimée « White (pearlescent) » ; distincte de Polar White à confirmer."),
        ("Perla Nera Black", "noir", "N", ""),
    ]),
    "c_crosser_vu_1": ([Cible("C-Crosser", "VU", "1")], "2011-Citroen-C-Crosser-UK.pdf", "Brochure Citroën C-Crosser, juillet 2011", 2011, [
        ("Muzzano Blue", "bleu", "M", ""), ("Antarctica White", "blanc", "?", _SANS), ("Cool Silver", "argent", "M", ""),
        ("Garrigue Grey", "gris", "M", ""), ("Mangaro Brown", "marron", "M", ""), ("Black", "noir", "N", ""),
        ("Purplish Grey", "gris", "N", ""),
    ]),
    "c8_ea_1": ([Cible("C8", "EA", "1")], "2009-Citroen-C8-Tech-Specs-UK.pdf", "Fiche technique Citroën C8, janvier 2009", 2009, [
        ("Manitoba Grey", "gris", "M", ""), ("Iron Grey", "gris_anthracite", "N", ""), ("Calypso Blue", "bleu", "N", ""),
        ("Gunmetal", "gris_anthracite", "M", ""), ("Rossini Grey", "gris", "M", ""), ("Kyanos Blue", "bleu", "M", ""),
        ("Arctic Steel", "gris_clair", "M", ""), ("Polar White", "blanc", "?", _SANS), ("Black", "noir", "?", _SANS),
    ]),
}
COULEURS += [
    Couleur("Citroën", "", nom, teinte, _FIN3[f], cibles, XR.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{_XR}.", rem) if x))
    for cle, (cibles, fichier, libelle, annee, lignes) in LISTES_XR.items() for nom, teinte, f, rem in lignes
]

XR0 = "https://xr793.com/wp-content/uploads/{}"
_COMBI = "Combi et Combi SX seulement."
LISTES_XR2 = {
    "c1_ps_1": ([Cible("C1", "PS", "1")], "2020/09/2015-Citroen-C1.pdf", "Brochure Citroën C1, réf. K12533, mai 2015", 2015, [
        ("Sunrise Red", "rouge", "?", _SANS), ("Scarlet Red", "rouge", "?", _SANS), ("Lipizzan White", "blanc", "?", _SANS),
        ("Blue Lagoon", "bleu_clair", "?", _SANS), ("Caldera Black", "noir", "M", ""), ("Smalt Blue", "bleu_fonce", "M", ""),
        ("Gallium Grey", "gris", "M", ""), ("Carlinite Grey", "gris_anthracite", "M", ""),
    ]),
    "c3_sc_1": ([Cible("C3", "SC", "1")], "2022/09/2011-Citroen-C3-UK.pdf", "Brochure Citroën C3, juillet 2011", 2011, [
        ("Botticelli Blue", "bleu_clair", "?", _SANS + " Exclusive seulement."), ("Polar White", "blanc", "?", _SANS),
        ("Wicked Red", "rouge", "N", ""), ("Obsidian Black", "noir", "N", ""), ("Belle Ile Blue", "bleu", "M", ""),
        ("Arctic Steel", "gris_clair", "M", ""), ("Thorium Grey", "gris_anthracite", "M", ""),
        ("Manitoba Grey", "gris", "M", ""), ("Mativoire Beige", "beige", "M", ""),
    ]),
    "nemo_aa_1": ([Cible("Nemo", "AA", "1")], "2022/09/2012-Citroen-Nemo-UK.pdf", "Brochure Citroën Nemo (fourgon), avril 2012", 2012, [
        ("Graphito Grey", "gris_anthracite", "M", ""), ("Garbato Grey", "gris_clair", "M", ""), ("Exuberant Red", "rouge", "M", ""),
        ("Nocturne Blue", "bleu_fonce", "M", ""), ("Tuscan Blue", "bleu", "N", ""), ("Speed Red", "rouge", "?", _SANS),
        ("Polar White", "blanc", "?", _SANS), ("Pacific Blue", "bleu", "?", _SANS),
    ]),
    "jumper_250_1": ([Cible("Jumper", "250", "1")], "2022/09/2008-Citroen-Relay-Tech-Specs-UK.pdf",
                     "Fiche technique Citroën Relay (Jumper), octobre 2008", 2008, [
        ("Polar White", "blanc", "?", _SANS), ("Pacific Blue", "bleu", "?", _SANS), ("Tiziano Red", "rouge", "?", _SANS),
        ("Carioca Yellow", "jaune", "?", _SANS), ("Arctic Steel", "gris_clair", "M", ""), ("Iron Grey", "gris_anthracite", "N", ""),
        ("Batik Orange", "orange", "M", ""), ("Golden White", "blanc", "M", ""), ("Imperial Blue", "bleu_fonce", "?", _SANS),
        ("Cream", "creme", "?", _SANS), ("Lake Blue", "bleu", "M", ""), ("Deep Red", "rouge_fonce", "N", ""),
    ]),
    "jumpy_g9_1": ([Cible("Jumpy", "G9", "1")], "2022/09/2014-Citroen-Dispatch-UK.pdf",
                   "Brochure Citroën Dispatch (Jumpy), réf. K12297, janvier 2014", 2014, [
        ("Iron Grey", "gris_anthracite", "N", "Marque « P » non définie dans le document (nacrée probable)."),
        ("Arctic Steel", "gris_clair", "M", ""), ("Golden White", "blanc", "M", _COMBI), ("Hickory Brown", "marron", "M", _COMBI),
        ("Gunmetal", "gris_anthracite", "M", _COMBI), ("Polar White", "blanc", "?", _SANS),
        ("Imperial Blue", "bleu_fonce", "?", _SANS), ("Black", "noir", "?", _SANS),
        ("Passion Red", "rouge", "?", _SANS + " Non disponible en Combi et Combi SX."),
        ("Pacific Blue", "bleu", "?", _SANS + " Non disponible en Combi et Combi SX."),
    ]),
}
COULEURS += [
    Couleur("Citroën", "", nom, teinte, _FIN3[f], cibles, XR0.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}{_XR}.", rem) if x))
    for cle, (cibles, fichier, libelle, annee, lignes) in LISTES_XR2.items() for nom, teinte, f, rem in lignes
]

COULEURS += [
    Couleur("Citroën", "", nom, teinte, _FIN3[f], [Cible("C4", "B7", "1")], XR0.format("2020/09/2012-Citroen-C4.pdf"),
            annees=(2012, None), remarques=" ".join(x for x in ("Brochure Citroën C4, mai 2012" + _XR + ".", rem) if x))
    for nom, teinte, f, rem in [
        ("Bourrasque Blue", "bleu", "M", ""), ("Polar White", "blanc", "?", _SANS), ("Perla Nera Black", "noir", "N", ""),
        ("Arctic Steel", "gris_clair", "M", ""), ("Babylon Red", "rouge_fonce", "N", ""), ("Mativoire Beige", "beige", "M", ""),
        ("Fluid Grey", "gris", "M", ""), ("Hickory Brown", "marron", "N", ""), ("Shark Grey", "gris_anthracite", "M", ""),
    ]
]
COULEURS += [
    Couleur("Citroën", "", nom, teinte, _FIN3[f], [Cible("C2", "JM", "1")], "https://blog.le-parnass.com/catalogue_pdf/c2%20brochure.pdf",
            annees=(2009, None),
            remarques=" ".join(x for x in ("Brochure Citroën C2, réf. K11271, juillet 2009 (Citroën UK ; copie publiée par un"
                                           " concessionnaire, le-parnass.com) ; seules les teintes en option sont listées.", rem) if x))
    for nom, teinte, f, rem in [
        ("Sport Red", "rouge", "?", "Listée sous « Metallic/Pearlescent paint », sans type précis."),
        ("Obsidian Black", "noir", "N", ""), ("Arctic Steel", "gris_clair", "M", ""),
    ]
]
COULEURS += [
    Couleur("Citroën", "", nom, teinte, _FIN3[f], [Cible("Berlingo", "M", "2")], XR.format("2006-Citroen-Van-Tech-Specs-UK.pdf"),
            annees=(2006, None),
            remarques=" ".join(x for x in ("Fiche technique des utilitaires Citroën, réf. K10416, février 2006" + _XR + ";"
                                           " seules les teintes communes à toute la gamme sont reprises (tableau illisible pour les autres).", rem) if x))
    for nom, teinte, f, rem in [("Arctic Steel", "gris_clair", "M", ""), ("Polar White", "blanc", "?", _SANS)]
]

LISTES_XR3 = {
    "c4_cactus_e3_1": ([Cible("C4 Cactus", "E3", "1")], XR.format("2016-Citroen-C4-Cactus-UK.pdf"),
                       "Brochure Citroën C4 Cactus, réf. K12602A, février 2016" + _XR, 2016, [
        ("Arctic Steel", "gris_clair", "M", ""), ("Shark Grey", "gris_anthracite", "M", ""), ("Obsidian Black", "noir", "M", ""),
        ("Deep Purple", "violet", "M", ""), ("Pearl White", "blanc_nacre", "N", ""),
        ("Hello Yellow", "jaune", "U", "« Flat »."), ("Polar White", "blanc", "U", "« Flat »."), ("Sport Red", "rouge", "U", "« Flat »."),
        ("Tapenade Grey", "gris", "U", "« Flat »."), ("Blue Lagoon", "bleu_clair", "U", "« Flat »."), ("Jelly Red", "rouge", "U", "« Flat »."),
    ]),
    "c1_pm_3": ([Cible("C1", "PM", "3")], "https://blog.le-parnass.com/catalogue_pdf/citroen_c1_uk.pdf",
                "Brochure Citroën C1, réf. K12057, septembre 2012 (Citroën UK ; copie publiée par un concessionnaire, le-parnass.com) ;"
                " noms anglais imprimés, sans code", 2012, [
        ("Botticelli Blue", "bleu_clair", "?", _SANS), ("Scarlet Red", "rouge", "?", _SANS), ("Lipizzan White", "blanc", "?", _SANS),
        ("Gallium Grey", "gris", "M", ""), ("Carlinite Grey", "gris_anthracite", "M", ""), ("Caldera Black", "noir", "M", ""),
        ("Electra Blue", "bleu", "M", ""),
    ]),
    "c_zero_1": ([Cible("C-Zero", "C-Zero", "1")], "https://schools.leicester.gov.uk/media/5711/citreon-c-zero.pdf",
                 "Brochure Citroën C-Zero, réf. K12781, octobre 2017 (Citroën UK ; copie publiée par le conseil municipal de Leicester) ;"
                 " noms anglais imprimés, sans code", 2017, [
        ("Cool Silver", "argent", "M", ""), ("Electric Blue", "bleu", "M", ""),
        ("Antarctica White", "blanc", "U", "« Flat paint » dans l'encart de prix."),
        ("Black", "noir", "?", "« M » dans la brochure, « Pearl Black » nacré dans l'encart de prix."),
        ("Pearl White", "blanc_nacre", "N", ""), ("Chili Red", "rouge", "M", ""),
    ]),
}
COULEURS += [
    Couleur("Citroën", "", nom, teinte, _FIN3[f], cibles, url, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x))
    for cle, (cibles, url, libelle, annee, lignes) in LISTES_XR3.items() for nom, teinte, f, rem in lignes
]

LISTES_CE = {
    "c_elysee_dd_2": ([Cible("C-Elysée", "DD", "2")],
                      "https://assetseu-h2.izmocars.com/toolkitPDFs/2017/CITROEN/C-Elysee/2017-CITROEN-C-Elysee-Berline--1036.pdf",
                      "Catalogue Nouvelle Citroën C-Elysée, janvier 2017 (Citroën France ; copie publiée par izmocars.com) ; noms seulement",
                      2017, [
        ("Blanc Banquise", "blanc", "U", ""), ("Gris Shark", "gris_anthracite", "N", ""), ("Bleu Lazuli", "bleu", "N", "Imprimée « Lazuli Blue »."),
        ("Brun Nocciola", "marron", "M", ""), ("Noir Onyx", "noir", "U", ""), ("Gris Acier", "gris", "M", ""),
    ]),
    "c_elysee_dd_1": ([Cible("C-Elysée", "DD", "1")], "https://www.citroen.ba/brosure/c-elysee.pdf",
                      "Catalogue Citroën C-Elysée slovène, réf. C_ELYSEE_1115 (novembre 2015), publié sur le site officiel citroen.ba ;"
                      " noms slovènes rendus par les noms français Citroën", 2015, [
        ("Noir Onyx", "noir", "U", "Imprimée « Črna Onyx » ; en supplément."), ("Blanc Banquise", "blanc", "U", "Imprimée « Bela Banquise »."),
        ("Bleu Kyanos", "bleu", "M", "Imprimée « Modra Kyanos »."), ("Bleu Teles", "bleu", "M", "Imprimée « Modra Teles »."),
        ("Gris Aluminium", "argent", "M", "Imprimée « Siva Aluminium »."), ("Gris Shark", "gris_anthracite", "N", "Imprimée « Siva Shark »."),
        ("Brun Nocciola", "marron", "M", "Imprimée « Rjava Nocciola »."),
    ]),
}
COULEURS += [
    Couleur("Citroën", "", nom, teinte, _FIN3[f], cibles, url, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x))
    for cle, (cibles, url, libelle, annee, lignes) in LISTES_CE.items() for nom, teinte, f, rem in lignes
]

COULEURS += [
    Couleur("Citroën", "", nom, teinte, _FIN3[f], [Cible("C1", "PM", "2")], "https://www.manualslib.com/manual/397812/Citroen-C1.html?page=12",
            annees=(2009, None),
            remarques=" ".join(x for x in ("Brochure Citroën C1 (Citroën UK ; copie publiée par manualslib.com), non datée ;"
                                           " phase déduite de la finition VTR citée (gamme 2009–2012) ; noms anglais imprimés, sans code.", rem) if x))
    for nom, teinte, f, rem in [
        ("Gallium Grey", "gris", "M", ""), ("Caldera Black", "noir", "M", ""), ("Scarlet Red", "rouge", "?", _SANS),
        ("Mica Green", "vert", "M", ""), ("Carlinite Grey", "gris_anthracite", "M", ""), ("Electra Blue", "bleu", "M", ""),
    ]
]
COULEURS.append(Couleur(
    "Citroën", "", "Wicked Red", "rouge", "nacree", [Cible("Xsara Picasso", "N68", "2")],
    XR.format("2010-Citroen-Xsara-Picasso-Tech-Specs-UK.pdf"), annees=(2010, None),
    remarques="Fiche technique Citroën Xsara Picasso 2010" + _XR + "."))
