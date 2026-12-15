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
