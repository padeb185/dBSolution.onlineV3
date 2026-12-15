# -*- coding: utf-8 -*-
"""
Hyundai, Kia et Mazda — listes PARTIELLES : seules les teintes citées dans des bulletins officiels publiés par la
NHTSA (extensions de garantie ou campagnes de reprise de peinture) ou dans une déclaration de Mazda.
  • Hyundai : bulletin TSB 26-BD-002H (extension de garantie Z05, peinture blanche), tableau « Applicable Vehicles » ;
    rapprochement des plateformes nord-américaines : Elantra UD → MD, Elantra ADA → AD, Santa Fe Sport AN → DM
    (à vérifier), Santa Fe TMA (2019) → TM phase 1, Santa Fe Hybrid TM HEV → TM phase 2 (versions hybrides),
    Tucson TL → TL, Palisade LX2 → LX2 ; Sonata LFA absente du référentiel.
  • Kia : campagne SC166 (juillet 2018), Stinger CK 2018 Sunset Yellow, code S7Y.
  • Mazda : code 46V de la Soul Red Crystal, cité par Mazda (Jacob Brown, Repairer Driven News, 9 juin 2017), teinte
    lancée sur le CX-5 2017 ; disponibilité sur les autres modèles non couverte.
Ces bulletins ne listent pas toutes les teintes des modèles : les autres couleurs restent à relever sur l'étiquette.
"""
from . import Cible, Couleur

HY = "https://static.nhtsa.gov/odi/tsbs/2026/MC-11032529-0001.pdf"
KIA = "https://static.nhtsa.gov/odi/tsbs/2018/MC-10143480-9999.pdf"
MAZDA = "https://www.repairerdrivennews.com/2017/06/09/mazdas-slick-new-soul-red-crystal-color-might-be-trickier-for-painters/"
PARTIEL = "Liste partielle : teinte citée dans un bulletin d'extension de garantie peinture (NHTSA)."


def _h(code, nom, teinte, finition, cible, annees, autres="", verif=None, rem=""):
    return Couleur("Hyundai", code, nom, teinte, finition, [cible], HY, annees=annees, autres_noms=autres,
                   remarques=(rem + " " if rem else "") + PARTIEL, a_verifier=verif or [])


COULEURS = [
    _h("W8", "Quartz White Pearl", "blanc_nacre", "nacree", Cible("Elantra", "MD"), (2015, 2016), "WW8",
       rem="Code publié « W8 ou WW8 ». Millésimes US 2015-2016 (UD)."),
    _h("W8", "Quartz White Pearl", "blanc_nacre", "nacree", Cible("Elantra", "AD"), (2017, 2018), "WW8",
       rem="Code publié « W8 ou WW8 ». Millésimes US 2017-2018 (ADA, usine HMMA)."),
    _h("W8", "Quartz White Pearl", "blanc_nacre", "nacree", Cible("Santa Fe", "TM", "1"), (2019, 2019), "WW8",
       rem="Code publié « W8 ou WW8 ». Millésime US 2019 (TMA)."),
    _h("SWP", "Frost White Pearl", "blanc_nacre", "nacree", Cible("Santa Fe", "DM"), (2017, 2018),
       verif=["Santa Fe Sport (AN, marché nord-américain) rapproché du Santa Fe DM."],
       rem="Millésimes US 2017-2018 (Santa Fe Sport)."),
    _h("PDW", "Dazzling White", "blanc", "non_precisee", Cible("Tucson", "TL"), (2017, 2021),
       rem="Millésimes US 2017-2021."),
    _h("WW2", "Cream White", "creme", "non_precisee", Cible("Tucson", "TL"), (2017, 2021),
       rem="Millésimes US 2017-2021."),
    _h("WW2", "Cream White", "creme", "non_precisee", Cible("Santa Fe", "TM", "2", r"[Hh]ybrid|HEV"), (2021, 2023),
       rem="Millésimes US 2021-2023 (Santa Fe Hybrid)."),
    _h("WC9", "Hyper White", "blanc", "non_precisee", Cible("Palisade", "LX2"), (2020, 2023),
       rem="Millésimes US 2020-2023."),
    Couleur("Kia", "S7Y", "Sunset Yellow", "jaune", "non_precisee", [Cible("Stinger", "CK", "1")], KIA,
            annees=(2018, 2018), remarques="Millésime US 2018. Liste partielle : teinte citée dans la campagne "
            "de reprise de peinture SC166 (NHTSA)."),
    Couleur("Mazda", "46V", "Soul Red Crystal Metallic", "rouge", "metallisee", [Cible("Mazda CX-5", "KF")], MAZDA,
            annees=(2017, None), remarques="Liste partielle : code cité par Mazda pour la Soul Red Crystal, lancée "
            "sur le CX-5 2017.", a_verifier=["Source : déclaration de Mazda rapportée par la presse spécialisée."]),
]

# --- Hyundai : brochures Hyundai Motor UK, copies publiées par xr793.com ou manualmachine.com ; noms anglais, sans code ---
_FK = {"U": "unie", "M": "metallisee", "N": "nacree", "?": "non_precisee"}
_HY = "https://xr793.com/wp-content/uploads/2022/09/{}"
_ED = "https://manualmachine.com/hyundai/i30/10030451-user-manual"
LISTES_HY_UK = {
    "i30_gd_1": ([Cible("i30", "GD", "1")], _HY.format("2013-Hyundai-i30-UK.pdf"), "Brochure Hyundai i30 UK, janvier 2013 (tarif avril 2013)", 2013, [
        ("Creamy White", "blanc", "U", ""), ("Cool Red", "rouge", "U", ""), ("Phantom Black", "noir", "N", ""), ("Steel Grey", "gris_anthracite", "M", ""),
        ("Ice Blue", "bleu_clair", "M", ""), ("Sleek Silver", "argent", "M", ""), ("Blueberry Blue", "bleu_fonce", "M", "5 portes et Tourer seulement."),
        ("Cashmere", "beige", "N", "5 portes et Tourer seulement."), ("Aqua Blue", "bleu", "M", ""),
    ]),
    "i10_pa_2": ([Cible("i10", "PA", "2")], _HY.format("2011-Hyundai-i10-UK.pdf"), "Brochure Hyundai i10 UK, réf. HB2436, juin 2011", 2011, [
        ("Electric Red", "rouge", "U", ""), ("Crystal White", "blanc", "U", ""), ("Sapphire Blue", "bleu", "M", ""), ("Carbon Grey", "gris_anthracite", "M", ""),
        ("Sleek Silver", "argent", "M", ""), ("Phantom Black", "noir", "M", ""), ("Ice Silver", "argent", "M", ""),
    ]),
    "ix35_lm_1": ([Cible("ix35", "LM", "1")], _HY.format("2012-Hyundai-ix35-UK.pdf"), "Brochure Hyundai ix35 UK, réf. HB2450, avril 2012", 2012, [
        ("Creamy White", "blanc", "U", ""), ("Sleek Silver", "argent", "M", ""), ("Ice Blue", "bleu_clair", "M", ""),
        ("Steel Grey", "gris_anthracite", "M", ""), ("Phantom Black", "noir", "N", ""),
    ]),
    "i10_pa_1": ([Cible("i10", "PA", "1")], _ED, "Brochure séries spéciales « Edition » i10/i20/i30 Hyundai UK, janvier 2010 (copie manualmachine.com) ; répartition par modèle incertaine", 2010, [
        ("Electric Red", "rouge", "U", ""), ("Oyster Grey", "gris", "M", ""),
    ]),
    "i20_pb_1": ([Cible("i20", "PB", "1")], _ED, "Brochure séries spéciales « Edition » i10/i20/i30 Hyundai UK, janvier 2010 (copie manualmachine.com) ; répartition par modèle incertaine", 2010, [
        ("Electric Red", "rouge", "U", ""), ("Crystal White", "blanc", "U", ""), ("Alpine Blue", "bleu", "M", ""),
    ]),
    "i30_fd_2": ([Cible("i30", "FD", "2")], _ED, "Brochure séries spéciales « Edition » i10/i20/i30 Hyundai UK, janvier 2010 (copie manualmachine.com) ; répartition par modèle incertaine", 2010, [
        ("Shine Red", "rouge", "U", ""), ("Continental Silver", "argent", "M", ""),
    ]),
}
COULEURS += [
    Couleur("Hyundai", "", nom, teinte, _FK[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} ; noms anglais, sans code.", rem) if x))
    for cle, (cibles, src, libelle, annee, lignes) in LISTES_HY_UK.items() for nom, teinte, f, rem in lignes
]

# --- Kia : brochures Kia Motors UK, copies publiées par xr793.com ; noms anglais, sans code ---
LISTES_KIA_UK = {
    "ceed_jd": ([Cible("Ceed", "JD", "1")], "https://xr793.com/wp-content/uploads/2022/10/2014-Kia-Ceed-Range-UK.pdf",
                "Brochure gamme Kia cee'd UK, décembre 2013 ; répartition par finition peu lisible", 2013, [
        ("Phantom Black", "noir", "M", ""), ("Arctic White", "blanc", "U", ""), ("Silver Storm", "argent", "M", ""), ("Infra Red", "rouge", "M", ""),
        ("Planet Blue", "bleu", "M", ""), ("Dark Gun Metal", "gris_anthracite", "M", ""), ("Sirius Silver", "argent", "M", "cee'd Sportswagon seulement."),
        ("Matrix Brown", "marron", "M", "cee'd 5 portes seulement."), ("Track Red", "rouge", "U", "Rubrique GT."), ("Fusion White", "blanc", "M", "Rubrique GT."),
    ]),
    "rio_ub": ([Cible("Rio", "UB", "1")], "https://xr793.com/wp-content/uploads/2022/10/2015-Kia-Rio-UK.pdf", "Brochure Kia Rio UK, juillet 2015", 2015, [
        ("Bright Silver", "argent", "M", "Disponibilité selon le moteur."), ("Midnight Black", "noir", "M", ""), ("Blaze Red", "rouge", "M", ""),
        ("Clear White", "blanc", "U", ""), ("Graphite", "gris_anthracite", "M", ""), ("Urban Blue", "bleu", "M", ""),
        ("Yellow Zest", "jaune", "U", "Disponibilité selon le moteur."),
    ]),
}
COULEURS += [
    Couleur("Kia", "", nom, teinte, _FK[f], cibles, src, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Kia UK ; copie publiée par xr793.com) ; noms anglais, sans code.", rem) if x))
    for cle, (cibles, src, libelle, annee, lignes) in LISTES_KIA_UK.items() for nom, teinte, f, rem in lignes
]

# --- Mazda : fiches techniques et brochures Mazda Motors UK, copies publiées par xr793.com (code couleur imprimé) ---
# « Mica » (teinte micacée) classée en nacrée.
_MZ = "https://xr793.com/wp-content/uploads/2022/10/{}"
_MIC = "« Mica »."
LISTES_MAZDA_UK = {
    "m6_gg": ([Cible("Mazda6", "GG", "1")], "2006-Mazda-Mazda6-Specs-UK.pdf", "Fiche technique Mazda6 UK, octobre 2005", 2005, [
        ("A4D", "Arctic White", "blanc", "U", ""), ("16W", "Black Mica", "noir", "N", _MIC), ("25B", "Blue Pacific Mica", "bleu", "N", _MIC),
        ("32G", "Tungsten Grey Mica", "gris_anthracite", "N", _MIC), ("27C", "Nordic Green Mica", "vert", "N", _MIC),
        ("32C", "Phantom Blue Mica", "bleu_fonce", "N", _MIC), ("25H", "Silver Contrail Metallic", "argent", "M", ""),
        ("27A", "Velocity Red Mica", "rouge", "N", _MIC),
    ]),
    "mx5_nc": ([Cible("Mazda MX-5", "NC", "1")], "2006-Mazda-MX-5-Specs-UK.pdf", "Fiche technique Mazda MX-5 UK, réf. MCAG 834B, octobre 2005", 2005, [
        ("A3F", "Brilliant Black", "noir", "U", ""), ("A4A", "True Red", "rouge", "U", ""), ("27B", "Winning Blue Metallic", "bleu", "M", ""),
        ("22V", "Sunlight Silver Metallic", "argent", "M", ""), ("32S", "Galaxy Grey Mica", "gris_anthracite", "N", _MIC),
    ]),
    "m3_bk": ([Cible("Mazda3", "BK", "1")], "2006-Mazda-Mazda3-Specs-UK.pdf", "Fiche technique Mazda3 UK, réf. MCAG1064B, octobre 2005", 2005, [
        ("A4D", "Arctic White", "blanc", "U", ""), ("27A", "Velocity Red Mica", "rouge", "N", _MIC), ("27B", "Winning Blue Metallic", "bleu", "M", ""),
        ("27C", "Nordic Green Mica", "vert", "N", _MIC), ("29Y", "Titanium Grey II Mica", "gris", "N", _MIC),
        ("22V", "Sunlight Silver Metallic", "argent", "M", ""), ("16W", "Black Mica", "noir", "N", _MIC),
    ]),
    "mx5_nb": ([Cible("Mazda MX-5", "NB", "1")], "2004-Mazda-MX-5-Specs-UK.pdf", "Fiche technique Mazda MX-5 UK, réf. 837B, janvier 2004", 2004, [
        ("A3F", "Brilliant Black", "noir", "U", ""), ("A3E", "Eternal Red", "rouge", "U", ""), ("18J", "Racing Green Mica", "vert_bouteille", "N", _MIC),
        ("29Y", "Titanium Grey Metallic", "gris", "M", "1.8i Sport seulement."), ("25E", "Strato Blue Mica", "bleu", "N", _MIC),
        ("22V", "Sunlight Silver Metallic", "argent", "M", ""), ("28W", "Radiant Ebony Mica", "gris_anthracite", "N", _MIC),
    ]),
    "m6_gh": ([Cible("Mazda6", "GH", "1")], "2012-Mazda-Mazda6-UK.pdf", "Brochure Mazda6 UK, réf. MCAG1055A, novembre 2011", 2011, [
        ("A3F", "Brilliant Black", "noir", "U", ""), ("16W", "Black Mica", "noir", "N", _MIC), ("40B", "Clear Water Blue Metallic", "bleu", "M", ""),
        ("32V", "Copper Red Mica", "rouge_fonce", "N", _MIC), ("34K", "Crystal White Pearlescent", "blanc_nacre", "N", ""),
        ("38R", "Graphite Mica", "gris_anthracite", "N", _MIC), ("35J", "Stormy Blue Mica", "bleu_fonce", "N", _MIC),
        ("22V", "Sunlight Silver Metallic", "argent", "M", ""),
    ]),
    "m2_de": ([Cible("Mazda2", "DE", "1")], "2012-Mazda-Mazda2-UK.pdf", "Brochure Mazda2 UK, octobre 2011", 2011, [
        ("A3F", "Brilliant Black", "noir", "U", "En supplément."), ("A4A", "True Red", "rouge", "U", ""), ("36A", "Spirited Green Metallic", "vert_clair", "M", ""),
        ("22V", "Sunlight Silver Metallic", "argent", "M", ""), ("40B", "Clear Water Blue Metallic", "bleu", "M", "À partir de la production de décembre 2011."),
        ("40E", "Aquatic Blue Mica", "bleu", "N", _MIC), ("28W", "Radiant Ebony Mica", "gris_anthracite", "N", _MIC),
        ("36C", "Metropolitan Grey Mica", "gris", "N", _MIC), ("34K", "Crystal White Pearlescent", "blanc_nacre", "N", ""),
    ]),
}
COULEURS += [
    Couleur("Mazda", code, nom, teinte, _FK[f], cibles, _MZ.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Mazda UK ; copie publiée par xr793.com).", rem) if x))
    for cle, (cibles, fichier, libelle, annee, lignes) in LISTES_MAZDA_UK.items() for code, nom, teinte, f, rem in lignes
]
