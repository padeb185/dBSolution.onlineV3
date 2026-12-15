# -*- coding: utf-8 -*-
"""
Volvo — listes de prix officielles de Volvo Cars Ireland (« Price and Specification », fichiers servis par
azure-eu-assets.contentstack.com, liés depuis volvocars.com/ie/l/pricelists), page « Exterior » : code
peinture Volvo à trois chiffres (614, 707, 717…), qui est aussi le code de l'étiquette du véhicule.
Relues en décembre 2026.
Finition : les listes XC40, XC90 et V60 classent 614 Ice White et 626 Cloud Blue en « Solid » et toutes les
autres teintes en « Metallic » (707 « Crystal White Pearl » sur la XC90) ; ce classement est appliqué aux autres
modèles, dont la liste ne le répète pas.
Rapprochement (édition de la liste) : XC40 MY26 (juin 2025) → CMA phase 2 ; EX30 MY27 (sept. 2026) → SEA ;
EX40 et EC40 MY27.5 → CMA (EX40 phase 2) ; XC60 MY27 (nov. 2026) → SPA phase 3 ; XC90 MY27 (nov. 2026) → SPA
phase 3 ; EX90 MY27.5 → SPA2 ; ES90 MY27 (mai 2026) ; EX60 MY28 (nov. 2026) → SPA3.
Non repris : V60 MY27 (le référentiel arrête la S60 / V60 en 2024).
"""
from . import Cible, Couleur

CS = "https://azure-eu-assets.contentstack.com/v3/assets/blt84e01a6904dbd2e8/{}"
NOMS = {"614": ("Ice White", "blanc"), "626": ("Cloud Blue", "bleu_clair"), "707": ("Crystal White", "blanc_nacre"),
        "717": ("Onyx Black", "noir"), "723": ("Denim Blue", "bleu"), "736": ("Bright Dusk", "beige"),
        "739": ("Mulberry", "rouge_fonce"), "740": ("Vapour Grey", "gris"), "743": ("Sand Dune", "beige"),
        "745": ("Aurora Silver", "argent"), "746": ("Forest Lake", "vert_bouteille"), "750": ("Heather Bronze", "bronze")}

# clé : (cibles, chemin, libellé, année, [(code, remarque)])
LISTES = {
    "xc40": ([Cible("XC40", "CMA", "2")], "bltb0ffae6c34f1fd43/685420d4d6bfed58ba25e5a5/XC40_Model_Year_26_Retail_Pricelist_Updated.pdf",
             "Volvo XC40 Price and Specification, Model Year 2026, juin 2025", 2025,
             [("626", ""), ("707", ""), ("717", ""), ("723", ""), ("740", ""), ("743", ""), ("745", ""), ("746", "")]),
    "ex30": ([Cible("EX30", "SEA")], "blt156bd97401558346/6a9959f41473c497c785325b/EX30_MY27_Retail_Pricelist_1.pdf",
             "Volvo EX30 Price List, Model Year 2027, septembre 2026", 2026, [
        ("626", "De série sur l'EX30 et l'EX30 Cross Country ; pas en Black Edition."),
        ("707", ""), ("717", "De série en Black Edition."), ("740", ""), ("743", "Pas en Black Edition."),
    ]),
    "ex40": ([Cible("EX40", "CMA", "2")], "blt123d64bb6f052673/6afd7f87e61947ee8a4aec01/EX40_MY275_Retail_Pricelist.pdf",
             "Volvo EX40 Price List, MY27.5", 2026,
             [("614", ""), ("707", ""), ("717", ""), ("723", ""), ("740", ""), ("745", ""), ("746", ""), ("750", "")]),
    "ec40": ([Cible("EC40", "CMA")], "bltf3abac9154b2824b/6afd804fe619476ebb4aec11/EC40_MY275_Retail_Pricelist.pdf",
             "Volvo EC40 Price List, MY27.5", 2026,
             [("614", "De série."), ("707", ""), ("717", ""), ("723", ""), ("740", ""), ("745", ""), ("746", ""), ("750", "")]),
    "xc60": ([Cible("XC60", "SPA", "3")], "blt95a73ce4041d68c8/6afc4feccc1678adab76ed54/XC60_MY275_Retail_Pricelist.pdf",
             "Volvo XC60 Price List, Model Year 2027, novembre 2026", 2026,
             [("614", "De série."), ("707", ""), ("717", ""), ("723", ""), ("740", ""), ("745", ""), ("746", ""), ("750", "")]),
    "xc90": ([Cible("XC90", "SPA", "3")], "blte8ea637a7b46aed8/6afc5060c23ff5b0b2f248f3/XC90_MY275_Retail_Pricelist.pdf",
             "Volvo XC90 Price List, Model Year 2027, novembre 2026", 2026, [
        ("614", "De série ; pas en Black Edition."), ("707", "Imprimé « Crystal White Pearl »."),
        ("717", "De série en Black Edition."), ("723", ""), ("736", ""), ("739", ""), ("740", ""), ("745", ""), ("746", ""),
    ]),
    "ex90": ([Cible("EX90", "SPA2")], "blt7992d99f2b8fefb7/6ac4c8c002c53f11e3b1fbb5/EX90_MY275_Retail_Pricelist.pdf",
             "Volvo EX90 Price List, MY27.5", 2026,
             [("707", ""), ("717", ""), ("723", ""), ("739", ""), ("740", "Marqué de série."), ("743", ""), ("745", ""), ("746", "")]),
    "es90": ([Cible("ES90", "SPA2-ES90")], "blta6dbea385dd80c0e/6a16a0888e074d6d079ea553/ES90_Model_Year_27_Retail_Pricelist.pdf",
             "Volvo ES90 Price List, Model Year 2027, mai 2026", 2026,
             [("707", ""), ("717", ""), ("723", ""), ("739", ""), ("740", "Marqué de série."), ("743", ""),
              ("745", "Imprimé « Auora Silver »."), ("746", "")]),
    "ex60": ([Cible("EX60", "SPA3")], "blt672df0b12b151c63/6ae9b708f0730f2cefd7d371/EX60_MY28_Retail_Pricelist.pdf",
             "Volvo EX60 Price List, Model Year 2028, novembre 2026", 2026,
             [("614", "De série."), ("707", ""), ("717", ""), ("723", ""), ("740", ""), ("743", ""), ("745", ""), ("746", ""),
              ("750", "Disponible en production à partir de la semaine 26w51 (décembre 2026).")]),
}

COULEURS = [
    Couleur("Volvo", code, NOMS[code][0], NOMS[code][1], "unie" if code in ("614", "626") else "metallisee",
            cibles, CS.format(chemin), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Volvo Cars Ireland).", rem) if x))
    for cle, (cibles, chemin, libelle, annee, lignes) in LISTES.items() for code, rem in lignes
]

# --- Extension 2000+ (décembre 2026) : listes plus anciennes (tarif Volvo France via le diffuseur presse officiel
# de Volvo, mb.cision.com ; listes Volvo Car UK, copies publiées par le Volvo Owners Club, signalées) -------------
# clé : (cibles, url, libellé, année, [(code, nom, teinte, finition, remarque)])
LISTES2 = {
    "xc60_spa2": ([Cible("XC60", "SPA", "2")], "https://mb.cision.com/Public/23608/4183731/b0e35aa91f77b04d.pdf",
                  "Tarif Nouveau Volvo XC60 au 8 septembre 2021 (Volvo Car France)", 2021, [
        ("019", "Noir", "noir", "unie", "Pas sur B4 essence."), ("614", "Blanc Glace", "blanc", "unie", "Pas sur Polestar Engineered."),
        ("707", "Blanc Cristal Métallisé", "blanc_nacre", "metallisee", "Teinte « exclusive »."),
        ("717", "Noir Onyx Métallisé", "noir", "metallisee", ""),
        ("723", "Bleu Denim Métallisé", "bleu", "metallisee", "Pas sur Polestar Engineered."),
        ("724", "Gris Épicéa Métallisé", "gris", "metallisee", "Pas sur Polestar Engineered."),
        ("725", "Rouge Fusion Métallisé", "rouge", "metallisee", "Pas sur Polestar Engineered."),
        ("728", "Gris Tonnerre Métallisé", "gris_anthracite", "metallisee", ""),
        ("731", "Gris Platinium Métallisé", "gris", "metallisee", "Pas sur Polestar Engineered."),
        ("735", "Argent Aurore Métallisé", "argent", "metallisee", ""),
    ]),
    "xc60_spa1": ([Cible("XC60", "SPA", "1")], "https://www.volvoclub.org.uk/pdf/xc60/Volvo-XC60-2021.pdf",
                  "Volvo XC60 Price and Specification, Model Year 2021, Edition 9, 11/01/21 (Volvo Car UK ; copie publiée par le Volvo Owners Club)", 2021, [
        ("019", "Black Stone", "noir", "unie", "Pas sur Plug-in Hybrid."), ("614", "Ice White", "blanc", "unie", "Pas sur Polestar Engineered."),
        ("711", "Bright Silver", "argent", "metallisee", "Pas sur Polestar Engineered ni Plug-in Hybrid."),
        ("714", "Osmium Grey", "gris_anthracite", "metallisee", ""), ("717", "Onyx Black", "noir", "metallisee", ""),
        ("719", "Luminous Sand", "beige", "metallisee", ""), ("722", "Maple Brown", "marron", "metallisee", ""),
        ("723", "Denim Blue", "bleu", "metallisee", ""), ("724", "Pine Grey", "gris", "metallisee", "Pas sur Polestar Engineered."),
        ("725", "Fusion Red", "rouge", "metallisee", "Pas sur Polestar Engineered."),
        ("707", "Crystal White", "blanc_nacre", "metallisee", "« Premium metallic »."),
        ("720", "Bursting Blue", "bleu", "metallisee", "« Premium metallic » ; R-Design seulement."),
    ]),
    "xc90_spa2": ([Cible("XC90", "SPA", "2")], "https://www.volvoclub.org.uk/pdf/xc90/Volvo-XC90-2021.pdf",
                  "Volvo XC90 Price and Specification, Model Year 2021, Edition 7 (Volvo Car UK ; copie publiée par le Volvo Owners Club)", 2021, [
        ("614", "Ice White", "blanc", "unie", ""), ("492", "Savile Grey", "gris", "metallisee", ""),
        ("711", "Bright Silver", "argent", "metallisee", ""), ("717", "Onyx Black", "noir", "metallisee", ""),
        ("722", "Maple Brown", "marron", "metallisee", "Une partie des finitions seulement."),
        ("723", "Denim Blue", "bleu", "metallisee", ""), ("724", "Pine Grey", "gris", "metallisee", ""),
        ("726", "Birch Light", "beige", "metallisee", ""), ("727", "Pebble Grey", "gris_clair", "metallisee", ""),
        ("728", "Thunder Grey", "gris_anthracite", "metallisee", "Une partie des finitions seulement."),
        ("707", "Crystal White", "blanc_nacre", "metallisee", "« Premium metallic »."),
    ]),
}
_VOC = " (Volvo Car UK ; copie publiée par le Volvo Owners Club)"
LISTES2.update({
    "s60_v60_spa": ([Cible("S60 / V60", "SPA", "1")], "https://www.volvocars.com/media/united-kingdom/documents/pricelists/volvo-s60-pricelist.pdf?la=en-gb",
                    "Volvo S60 and V60 Price and Specification, Model Year 2023, Edition 2 (Volvo Car UK)", 2023, [
        ("019", "Black Stone", "noir", "unie", ""), ("717", "Onyx Black", "noir", "metallisee", ""),
        ("723", "Denim Blue", "bleu", "metallisee", ""), ("725", "Fusion Red", "rouge", "metallisee", ""),
        ("728", "Thunder Grey", "gris_anthracite", "metallisee", ""), ("731", "Platinum Grey", "gris", "metallisee", ""),
        ("735", "Silver Dawn", "argent", "metallisee", ""), ("736", "Bright Dusk", "beige", "metallisee", ""),
        ("707", "Crystal White", "blanc_nacre", "metallisee", "« Premium metallic » ; V60 Plus et Ultimate seulement."),
    ]),
    "s90_spa2": ([Cible("S90 / V90", "SPA", "2")], "https://www.volvoclub.org.uk/pdf/s90/Volvo-S90-2021.pdf",
                 "Volvo S90 Price and Specification, Model Year 2021, Edition 5" + _VOC, 2021, [
        ("614", "Ice White", "blanc", "unie", ""), ("711", "Bright Silver", "argent", "metallisee", ""),
        ("717", "Onyx Black", "noir", "metallisee", ""), ("723", "Denim Blue", "bleu", "metallisee", ""),
        ("724", "Pine Grey", "gris", "metallisee", ""), ("726", "Birch Light", "beige", "metallisee", "Inscription seulement."),
        ("728", "Thunder Grey", "gris_anthracite", "metallisee", "R-Design seulement."), ("731", "Platinum Grey", "gris", "metallisee", ""),
    ]),
    "xc40_cma1": ([Cible("XC40", "CMA", "1")], "https://www.volvoclub.org.uk/pdf/xc40/Volvo-XC40-2021.pdf",
                  "Volvo XC40 Price and Specification, Model Year 2021, Edition 8, 11/01/21" + _VOC, 2021, [
        ("019", "Black Stone", "noir", "unie", ""), ("614", "Ice White", "blanc", "unie", "Momentum Core et Momentum."),
        ("717", "Onyx Black", "noir", "metallisee", ""), ("723", "Denim Blue", "bleu", "metallisee", "Momentum et Inscription."),
        ("725", "Fusion Red", "rouge", "metallisee", ""), ("727", "Pebble Grey", "gris_clair", "metallisee", "Momentum et Inscription."),
        ("728", "Thunder Grey", "gris_anthracite", "metallisee", "Momentum Core et R-Design."),
        ("729", "Glacier Silver", "argent", "metallisee", ""), ("733", "Sage Green", "vert", "metallisee", "P8 Pure Electric First Edition seulement."),
        ("707", "Crystal White", "blanc_nacre", "metallisee", "« Premium metallic » ; R-Design et Inscription."),
        ("720", "Bursting Blue", "bleu", "metallisee", "« Premium metallic » ; R-Design seulement."),
    ]),
})
_XR = " (Volvo Car UK ; copie publiée par le site xr793.com)"
LISTES2.update({
    "xc90_spa1": ([Cible("XC90", "SPA", "1")], "https://xr793.com/wp-content/uploads/2022/12/2016-Volvo-XC90-PL-UK.pdf",
                  "All-New Volvo XC90 Price and Specification, Model Year 2016, Edition 3" + _XR, 2016, [
        ("612", "Passion Red", "rouge", "unie", "Une partie des finitions seulement."), ("614", "Ice White", "blanc", "unie", ""),
        ("467", "Magic Blue", "bleu_fonce", "metallisee", "Une partie des finitions seulement."),
        ("492", "Savile Grey", "gris", "metallisee", ""), ("700", "Twilight Bronze", "bronze", "metallisee", "Une partie des finitions seulement."),
        ("711", "Bright Silver", "argent", "metallisee", ""), ("714", "Osmium Grey", "gris_anthracite", "metallisee", ""),
        ("717", "Onyx Black", "noir", "metallisee", ""), ("719", "Luminous Sand", "beige", "metallisee", "Une partie des finitions seulement."),
        ("720", "Bursting Blue", "bleu", "metallisee", "Une partie des finitions seulement."),
        ("477", "Electric Silver", "argent", "metallisee", "« Premium metallic »."),
        ("487", "Ember Black", "noir", "metallisee", "« Premium metallic » ; une partie des finitions seulement."),
        ("707", "Crystal White", "blanc_nacre", "metallisee", "« Premium metallic »."),
    ]),
    "v40": ([Cible("V40", "P1-V40", "1")], "https://xr793.com/wp-content/uploads/2022/12/2018-Volvo-V40-PL-UK.pdf",
            "Volvo V40 Price and Specification, Model Year 2018, Edition 1" + _XR, 2017, [
        ("019", "Black Stone", "noir", "unie", "Pas en R-Design."), ("612", "Passion Red", "rouge", "unie", ""),
        ("614", "Ice White", "blanc", "unie", ""), ("621", "Amazon Blue", "bleu", "unie", "Pas en R-Design."),
        ("702", "Flamenco Red", "rouge", "metallisee", "Pas en R-Design."), ("711", "Bright Silver", "argent", "metallisee", ""),
        ("712", "Rich Java", "marron", "metallisee", "Cross Country seulement."), ("714", "Osmium Grey", "gris_anthracite", "metallisee", ""),
        ("717", "Onyx Black", "noir", "metallisee", ""), ("719", "Luminous Sand", "beige", "metallisee", "Pas en R-Design."),
        ("721", "Mussel Blue", "bleu", "metallisee", "Pas en R-Design."), ("723", "Denim Blue", "bleu", "metallisee", "Pas en R-Design."),
        ("477", "Electric Silver", "argent", "metallisee", "« Premium metallic »."),
        ("707", "Crystal White", "blanc_nacre", "metallisee", "« Premium metallic »."),
        ("720", "Bursting Blue", "bleu", "metallisee", "« Premium metallic » ; R-Design seulement."),
    ]),
})
_P3 = [("019", "Black Stone", "noir", "unie"), ("612", "Passion Red", "rouge", "unie"), ("614", "Ice White", "blanc", "unie"),
       ("467", "Magic Blue", "bleu_fonce", "metallisee"), ("492", "Savile Grey", "gris", "metallisee"),
       ("700", "Twilight Bronze", "bronze", "metallisee"), ("702", "Flamenco Red", "rouge", "metallisee"),
       ("711", "Bright Silver", "argent", "metallisee"), ("712", "Rich Java", "marron", "metallisee"),
       ("713", "Power Blue", "bleu", "metallisee"), ("714", "Osmium Grey", "gris_anthracite", "metallisee"),
       ("717", "Onyx Black", "noir", "metallisee"), ("719", "Luminous Sand", "beige", "metallisee"),
       ("721", "Mussel Blue", "bleu", "metallisee"), ("477", "Electric Silver", "argent", "metallisee"),
       ("707", "Crystal White", "blanc_nacre", "metallisee"), ("720", "Bursting Blue", "bleu", "metallisee")]
_REM_XC60 = {"019": "SE et SE Lux.", "612": "R-Design.", "467": "SE et SE Lux.", "700": "SE et SE Lux.", "702": "SE et SE Lux.",
             "711": "SE et SE Lux.", "719": "SE et SE Lux.", "721": "SE et SE Lux.", "720": "R-Design (« premium metallic »).",
             "477": "« Premium metallic ».", "707": "« Premium metallic »."}
_REM_V60 = {"019": "V60 et Cross Country.", "467": "V60.", "700": "Cross Country.", "702": "V60.", "711": "V60 et Cross Country.",
            "712": "Cross Country.", "713": "V60 et R-Design.", "719": "V60 et Cross Country.", "721": "V60 et Cross Country.",
            "720": "R-Design (« premium metallic »).", "477": "« Premium metallic ».", "707": "« Premium metallic »."}
LISTES2.update({
    "xc60_p3": ([Cible("XC60", "P3", "2")], "https://xr793.com/wp-content/uploads/2022/12/2017-Volvo-XC60-PL-ED3-UK.pdf",
                "Volvo XC60 Price and Specification, Model Year 2017, Edition 3, 18/04/16" + _XR + " ; colonnes de finitions peu lisibles", 2016,
                [(c, n, t, f, _REM_XC60.get(c, "")) for c, n, t, f in _P3]),
    "s60_v60_p3": ([Cible("S60 / V60", "P3", "1")], "https://xr793.com/wp-content/uploads/2022/12/2017-Volvo-V60-PL-ED2-UK.pdf",
                   "Volvo V60 Price and Specification, Model Year 2017, Edition 2" + _XR + " ; liste de la V60 (S60 non lue)", 2016,
                   [(c, n, t, f, _REM_V60.get(c, "")) for c, n, t, f in _P3]),
})
COULEURS += [
    Couleur("Volvo", code, nom, teinte, fin, cibles, url, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x))
    for cle, (cibles, url, libelle, annee, lignes) in LISTES2.items() for code, nom, teinte, fin, rem in lignes
]

# --- Listes de prix et brochures Volvo UK 2007-2011 (copies xr793.com et volvoclub.org.uk) : code à 3 chiffres imprimé ---
_NP = "Type non imprimé."
_NRD = "Pas en R-Design Sport ni R-Design SE Sport."
_RD9 = "Teinte proposée aussi en R-DESIGN."
LISTES3 = {
    "xc90_p2": ([Cible("XC90", "P2", "1")], "https://xr793.com/wp-content/uploads/2022/12/2011-Volvo-XC90-PL-UK.pdf",
                "Brochure et prix Volvo XC90 UK 2011 (copie publiée par xr793.com)", 2010, [
        ("467", "Magic Blue", "bleu_fonce", "metallisee", ""), ("614", "Ice White", "blanc", "non_precisee", _NP + " Aussi en Executive et R-DESIGN."),
        ("493", "Caper Green", "vert_olive", "metallisee", ""), ("612", "Passion Red", "rouge", "non_precisee", _NP + " R-DESIGN seulement."),
        ("702", "Flamenco Red", "rouge_fonce", "metallisee", ""), ("426", "Silver", "argent", "metallisee", ""),
        ("477", "Inscription Electric Silver", "argent", "speciale", "Métallisé gros grain (« coarse flake ») ; aussi en Executive et R-DESIGN."),
        ("472", "Oyster Grey", "gris", "metallisee", "Aussi en Executive."), ("492", "Savile Grey", "gris", "metallisee", "Aussi en R-DESIGN."),
        ("452", "Black Sapphire", "noir", "metallisee", "Aussi en Executive et R-DESIGN."),
        ("487", "Inscription Ember Black", "noir", "metallisee", "Aussi en Executive."), ("019", "Black Stone", "noir", "non_precisee", _NP),
    ]),
    "v70_p3": ([Cible("V70 / XC70", "P3", "1")], "https://www.volvoclub.org.uk/pdf/v70/V70MY09PriceListMay.pdf",
               "Liste de prix Volvo V70 UK, millésime 2009, édition 1, mai 2008 (copie publiée par volvoclub.org.uk) ; liste de la V70 (XC70 non lue)", 2008, [
        ("426", "Silver", "argent", "metallisee", _RD9), ("466", "Barents Blue", "bleu_fonce", "nacree", ""),
        ("454", "Ruby Red", "rouge_fonce", "nacree", _RD9), ("019", "Black Stone", "noir", "non_precisee", _NP),
        ("455", "Titanium Grey", "gris", "nacree", _RD9), ("467", "Magic Blue", "bleu_fonce", "nacree", _RD9),
        ("472", "Oyster Grey", "gris", "nacree", _RD9), ("477", "Inscription Electric Silver", "argent", "speciale", "Métallisé gros grain. " + _RD9),
        ("484", "Seashell", "beige", "metallisee", ""), ("492", "Savile Grey", "gris", "nacree", _RD9),
        ("485", "Glacier Blue", "bleu_clair", "metallisee", _RD9), ("493", "Caper Green", "vert_olive", "nacree", ""),
        ("612", "Passion Red", "rouge", "non_precisee", _NP + " " + _RD9), ("614", "Ice White", "blanc", "non_precisee", _NP + " " + _RD9),
        ("452", "Black Sapphire", "noir", "metallisee", _RD9),
    ]),
    "s40_p1": ([Cible("S40 / V50", "P1-C1", "1")], "https://www.volvoclub.org.uk/pdf/s40/S40PDFPriceListMY08.pdf",
               "Liste de prix Volvo S40 UK, millésime 2008, édition 2, juillet 2007 (copie publiée par volvoclub.org.uk) ; liste de la S40 (V50 non lue)", 2007, [
        ("462", "Flint Grey", "gris", "metallisee", _NRD), ("019", "Black Stone", "noir", "non_precisee", _NP + " " + _NRD),
        ("426", "Silver", "argent", "metallisee", ""), ("452", "Black Sapphire", "noir", "metallisee", ""),
        ("466", "Barents Blue", "bleu_fonce", "nacree", ""), ("464", "Safari Green", "vert", "metallisee", _NRD),
        ("476", "Brilliant Blue", "bleu", "nacree", ""), ("614", "Ice White", "blanc", "non_precisee", _NP),
        ("455", "Titanium Grey", "gris", "nacree", ""), ("477", "Inscription Electric Silver", "argent", "speciale", "Métallisé gros grain."),
        ("478", "Maple Red", "rouge_fonce", "nacree", _NRD), ("479", "Orinoco Blue", "bleu_fonce", "nacree", ""),
        ("488", "Gecko Green", "vert_clair", "nacree", ""), ("612", "Passion Red", "rouge", "non_precisee", _NP),
        ("489", "Matt Gold", "or", "nacree", _NRD + " Nom imprimé « Matt Gold pearl »."), ("490", "Chameleon Blue", "bleu", "nacree", _NRD),
    ]),
}
COULEURS += [
    Couleur("Volvo", code, nom, teinte, fin, cibles, url, annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle}.", rem) if x))
    for cle, (cibles, url, libelle, annee, lignes) in LISTES3.items() for code, nom, teinte, fin, rem in lignes
]
