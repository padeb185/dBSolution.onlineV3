# -*- coding: utf-8 -*-
"""
Tesla — codes peinture des manuels d'atelier et guides de réparation carrosserie publics (service.tesla.com,
pages « Vehicle and Wheel Paint Codes »), relus en décembre 2026. Le code figure dans « Détails du véhicule » et
sur l'étiquette de certification (montant de porte conducteur).
Model S / Model X : le manuel donne une liste unique pour toute la gamme ; seules les années indiquées par Tesla
sont reprises, la disponibilité des autres teintes par année n'est pas précisée.
Cybertruck : carrosserie en acier inoxydable non peinte (aucun code peinture).
"""
from . import Cible, Couleur

M3_2017 = "https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-769C9625-76EE-467B-B756-C9032AC2B99A.html"
M3_2024 = "https://service.tesla.com/docs/Model3/ServiceManual/2024/en-us/GUID-769C9625-76EE-467B-B756-C9032AC2B99A.html"
MY_2020 = "https://service.tesla.com/docs/ModelY/ServiceManual/en-au/air/GUID-769C9625-76EE-467B-B756-C9032AC2B99A.html"
MY_2025 = "https://service.tesla.com/docs/ModelY/ServiceManual/2025/en-us/GUID-769C9625-76EE-467B-B756-C9032AC2B99A.html"
MS_2012 = "https://service.tesla.com/docs/ModelS/ServiceManual/en-au/air/GUID-769C9625-76EE-467B-B756-C9032AC2B99A.html"
MS_PALL = ("https://service.tesla.com/docs/BodyRepair/Body_Repair_Procedures/Model_S_Palladium/HTML/en-us/"
           "GUID-769C9625-76EE-467B-B756-C9032AC2B99A.html")
MX_2015 = "https://service.tesla.com/docs/ModelX/ServiceManual/en-au/air/GUID-769C9625-76EE-467B-B756-C9032AC2B99A.html"
MX_PALL = ("https://service.tesla.com/docs/BodyRepair/Body_Repair_Procedures/Model_X_Palladium/HTML/en-us/"
           "GUID-769C9625-76EE-467B-B756-C9032AC2B99A.html")

FINITION = {"Solid": "unie", "Metallic": "metallisee", "Tricoat Metallic": "tricouche",
            "Quadcoat Metallic": "quadricouche"}

# code : (nom officiel, autres appellations, teinte CarsCosts)
NOMS = {
    "PBCW": ("Base White", "", "blanc"),
    "PPSW": ("Pearl White Multi-Coat", "", "blanc_nacre"),
    "PM00": ("Pearl White Pro Multi-Coat", "", "blanc_nacre"),
    "PMSS": ("Silver Metallic", "Silver", "argent"),
    "PN00": ("Quicksilver", "", "argent"),
    "PN02": ("Lunar Silver", "", "argent"),
    "PN03": ("Cosmic Silver", "", "argent"),
    "PPTI": ("Titanium Silver", "", "argent"),
    "PMTG": ("Gray", "", "gris"),
    "PMNG": ("Midnight Silver Metallic", "Gray, Steel Gray", "gris_anthracite"),
    "PN01": ("Stealth Gray", "", "gris_anthracite"),
    "PBSB": ("Solid Black", "Base Black", "noir"),
    "PMBL": ("Obsidian Black", "", "noir"),
    "PX02": ("Diamond Black", "", "noir"),
    "PB00": ("Frost Blue Metallic", "", "bleu_clair"),
    "PB01": ("Glacier Blue", "", "bleu_clair"),
    "PB03": ("Coastal Blue", "", "bleu"),
    "PMMB": ("Blue", "", "bleu"),
    "PPSB": ("Deep Blue Metallic", "Blue, Ocean Blue", "bleu_fonce"),
    "PB02": ("Marine Blue", "", "bleu_fonce"),
    "PMSG": ("Green", "", "vert"),
    "PPMR": ("Red Multi-Coat", "Base Red", "rouge"),
    "PR01": ("Ultra Red", "", "rouge"),
    "PPSR": ("Signature Red", "", "rouge"),
    "PR00": ("Midnight Cherry Red", "", "rouge_fonce"),
    "PR02": ("Garnet Red", "", "rouge_fonce"),
    "PMAB": ("Brown", "", "marron"),
}


def _lot(cibles, source, lignes):
    """lignes : (code, finition Tesla, années)"""
    res = []
    for code, finition, annees in lignes:
        nom, autres, teinte = NOMS[code]
        res.append(Couleur("Tesla", code, nom, teinte, FINITION[finition], cibles, source,
                           annees=annees or (None, None), autres_noms=autres))
    return res


SANS = None
LISTE_3_Y_2017 = [("PPSB", "Metallic", SANS), ("PR00", "Quadcoat Metallic", SANS), ("PMNG", "Metallic", SANS),
                  ("PPSW", "Tricoat Metallic", SANS), ("PN00", "Tricoat Metallic", SANS),
                  ("PPMR", "Tricoat Metallic", SANS), ("PMSS", "Metallic", SANS), ("PBSB", "Solid", SANS),
                  ("PN01", "Metallic", SANS), ("PR01", "Tricoat Metallic", SANS)]

LISTE_S_X = [("PPMR", "Tricoat Metallic", SANS), ("PBCW", "Solid", SANS), ("PPSB", "Metallic", SANS),
             ("PX02", "Metallic", SANS), ("PB00", "Metallic", SANS), ("PMNG", "Metallic", SANS),
             ("PN02", "Metallic", SANS), ("PMBL", "Metallic", SANS), ("PPSW", "Tricoat Metallic", SANS),
             ("PPSR", "Tricoat Metallic", SANS), ("PMSS", "Metallic", SANS), ("PBSB", "Solid", SANS),
             ("PN01", "Metallic", SANS)]

COULEURS = [
    # Model 3 2017–2023
    *_lot([Cible("Model 3", "Model 3", "1")], M3_2017, LISTE_3_Y_2017),
    # Model 3 2024+ (Highland)
    *_lot([Cible("Model 3", "Model 3", "2")], M3_2024, [
        ("PPSB", "Metallic", SANS), ("PX02", "Metallic", SANS), ("PB00", "Metallic", SANS),
        ("PB02", "Metallic", SANS), ("PPSW", "Tricoat Metallic", SANS), ("PN00", "Tricoat Metallic", SANS),
        ("PBSB", "Solid", SANS), ("PN01", "Metallic", SANS), ("PR01", "Tricoat Metallic", SANS)]),
    # Model Y 2020–2024
    *_lot([Cible("Model Y", "Model Y", "1")], MY_2020, LISTE_3_Y_2017),
    # Model Y 2025+ (Juniper) ; le Model Y L (autre liste) n'est pas dans le référentiel
    *_lot([Cible("Model Y", "Model Y", "2")], MY_2025, [
        ("PB03", "Metallic", SANS), ("PX02", "Metallic", SANS), ("PB00", "Metallic", SANS),
        ("PB01", "Metallic", SANS), ("PB02", "Metallic", SANS), ("PPSW", "Tricoat Metallic", SANS),
        ("PN00", "Tricoat Metallic", SANS), ("PN01", "Metallic", SANS), ("PR01", "Tricoat Metallic", SANS)]),
    # Model S 2012–2021 (phases 1 et 2)
    *_lot([Cible("Model S", "Model S", "1"), Cible("Model S", "Model S", "2")], MS_2012, LISTE_S_X + [
        ("PMMB", "Metallic", (2012, 2015)), ("PMAB", "Metallic", (2012, 2014)), ("PMTG", "Metallic", (2012, 2014)),
        ("PMSG", "Metallic", (2012, 2014)), ("PPTI", "Metallic", (2015, 2017))]),
    # Model S 2021+ (Palladium)
    *_lot([Cible("Model S", "Model S", "3")], MS_PALL, LISTE_S_X + [
        ("PR02", "Tricoat Metallic", SANS), ("PR01", "Tricoat Metallic", SANS)]),
    # Model X 2015–2021
    *_lot([Cible("Model X", "Model X", "1")], MX_2015, LISTE_S_X + [("PPTI", "Metallic", (2016, 2017))]),
    # Model X 2021+ (Palladium)
    *_lot([Cible("Model X", "Model X", "2")], MX_PALL, LISTE_S_X + [
        ("PR02", "Tricoat Metallic", SANS), ("PR01", "Tricoat Metallic", SANS)]),
]

# Model S / X : liste commune à toute la gamme dans le manuel → disponibilité par année non garantie
for _c in COULEURS:
    if _c.cibles[0].modele in ("Model S", "Model X") and _c.annees == (None, None):
        _c.remarques = "Liste du manuel commune à toutes les années de la gamme : disponibilité par millésime non précisée."
