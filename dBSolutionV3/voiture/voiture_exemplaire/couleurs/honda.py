# -*- coding: utf-8 -*-
"""
Honda — bulletins American Honda « Honda Paint Codes » des millésimes 2002 (02-013, 7 mai 2002), 2003 (02-072,
17 décembre 2002) et 2004 (03-065, 23 septembre 2003). COPIES de documents officiels publiées sur un site
d'amateurs (s2000.club) : les bulletins originaux ne sont pas publiés par Honda ou la NHTSA.
Les tableaux sont classés par usine (Sayama, Marysville, Alliston, East Liberty, Tochigi, Suzuka, Alabama, Swindon,
Jalisco) ; seules les lignes avec les modèles indiqués sont reprises (tableaux sans colonne « modèles » écartés,
sauf la Marysville 2004 qui les indique). Modèles nord-américains rapprochés du référentiel par les années
(génération vide : tous les modèles du nom dont les années recoupent les millésimes) ; Insight 1re génération absente
du référentiel. Codes publiés avec un tiret (« B-92P ») : repris sans tiret, comme sur l'étiquette (« B92P »).
Finition : Pearl → nacrée, Metallic → métallisée, sinon non précisée. Teinte : classement CarsCosts d'après le nom.
"""
from . import Cible, Couleur

SRC = {
    2002: "https://www.s2000.club/recalls/Service%20Bulletin%2002-013%202002%20Honda%20Paint%20Codes.pdf",
    2003: "https://www.s2000.club/recalls/Service%20Bulletin%2002-072%202003%20Honda%20Paint%20Codes.pdf",
    2004: "https://www.s2000.club/recalls/Service%20Bulletin%2003-065%202004%20Honda%20Paint%20Codes.pdf",
}
MODELES = ["Accord", "CR-V", "Civic", "Odyssey", "Pilot", "Element", "S2000"]

BULLETINS = {
    2002: {
        "Accord": "B-92P B-96P G-508P NH-578 NH-623M R-507P YR-524M",
        "CR-V": "B-92P B-96P G-95P NH-578 NH-623M R-517P YR-535M",
        "Civic": "B-92P B-96P G-95P NH-578 NH-623M R-518P YR-525M Y-62P",
        "Odyssey": "BG-50M G-501M G-510P NH-578 NH-638M R-519P YR-520M",
        "S2000": "B-66P B-513M NH-547 NH-552M NH-565 R-510 Y-52P",
    },
    2003: {
        "Accord": "B-92P B-96P G-508P NH-578 NH-623M NH-658P R-522P YR-538M",
        "CR-V": "B-92P B-96P G-95P NH-578 NH-623M R-517P YR-535M",
        "Civic": "B-92P B-96P G-511M NH-578 NH-623M R-518P YR-528M R-513 BG-51M YR-525M B-520P",
        "Odyssey": "B-92P B-518P BG-50M G-510P NH-578 NH-638M NH-662P R-519P YR-542M",
        "Pilot": "B-92P BG-50M G-510P NH-578 NH-638M NH-662P R-519P YR-542M",
        "Element": "B-92P B-96P G-95P G-511M NH-578 YR-528M YR-539P",
        "S2000": "B-513M NH-547 NH-552M NH-565 NH-630M R-510 Y-52P",
    },
    2004: {
        "Accord": "B-92P B-96P G-516P NH-578 NH-623M NH-658P R-522P YR-538M B-517P R-94",
        "CR-V": "B-92P B-96P G-95P NH-578 NH-623M R-517P YR-535M",
        "Civic": "B-92P B-96P B-529P G-511M NH-578 NH-623M NH-675M R-518P YR-528M R-513 BG-51M B-520P",
        "Odyssey": "B-92P B-518P BG-50M NH-578 NH-638M NH-662P R-519P YR-542M",
        "Pilot": "B-92P B-518P NH-578 NH-638M NH-662P R-519P YR-542M",
        "Element": "B-92P B-529P G-511M NH-623M YR-528M YR-539P",
        "S2000": "B-513M NH-547 NH-552M NH-565 NH-630M R-510 Y-65P",
    },
}

# code : (nom, autres noms publiés, teinte CarsCosts)
NOMS = {
    "B-92P": ("Nighthawk Black Pearl", "Nighthawk Black", "noir"),
    "NH-547": ("Berlina Black", "", "noir"),
    "NH-578": ("Taffeta White", "", "blanc"),
    "NH-565": ("Grand Prix White", "", "blanc"),
    "NH-623M": ("Satin Silver Metallic", "", "argent"),
    "NH-638M": ("Starlight Silver Metallic", "", "argent"),
    "NH-552M": ("Sebring Silver Metallic", "", "argent"),
    "NH-630M": ("Silverstone Metallic", "", "argent"),
    "YR-525M": ("Titanium Metallic", "", "gris"),
    "NH-658P": ("Graphite Pearl", "", "gris_anthracite"),
    "NH-675M": ("Magnesium Metallic", "", "gris"),
    "NH-662P": ("Sage Brush Pearl", "", "autre"),
    "B-96P": ("Eternal Blue Pearl", "", "bleu_fonce"),
    "B-66P": ("Monte Carlo Blue Pearl", "", "bleu"),
    "B-513M": ("Suzuka Blue Metallic", "", "bleu"),
    "B-517P": ("Sapphire Blue Pearl", "", "bleu"),
    "B-518P": ("Midnight Blue Pearl", "", "bleu_fonce"),
    "B-520P": ("Vivid Blue Pearl", "", "bleu"),
    "B-529P": ("Fiji Blue Pearl", "", "bleu"),
    "BG-50M": ("Havasu Blue Metallic", "", "bleu"),
    "BG-51M": ("Opal Silver Blue Metallic", "", "bleu_clair"),
    "G-95P": ("Clover Green Pearl", "", "vert"),
    "G-501M": ("Granite Green Metallic", "", "vert"),
    "G-508P": ("Noble Green Pearl", "Nobel Green Pearl", "vert"),
    "G-510P": ("Evergreen Pearl", "", "vert_bouteille"),
    "G-511M": ("Galapagos Green Metallic", "", "vert"),
    "G-516P": ("Deep Green Pearl", "", "vert_bouteille"),
    "R-507P": ("Firepepper Red Pearl", "", "rouge"),
    "R-510": ("New Formula Red", "", "rouge"),
    "R-513": ("Rallye Red", "", "rouge"),
    "R-517P": ("Chianti Red Pearl", "", "rouge_fonce"),
    "R-518P": ("Radiant Ruby Pearl", "Radiant Ruby Red", "rouge_fonce"),
    "R-519P": ("Redrock Pearl", "", "rouge"),
    "R-522P": ("Redondo Red Pearl", "", "rouge"),
    "R-94": ("San Marino Red", "", "rouge"),
    "Y-52P": ("Spa Yellow Pearl", "", "jaune"),
    "Y-62P": ("Euro Yellow Pearl", "", "jaune"),
    "Y-65P": ("Rio Yellow Pearl", "", "jaune"),
    "YR-524M": ("Naples Gold Metallic", "", "or"),
    "YR-535M": ("Mojave Mist Metallic", "Mohave Mist Metallic", "beige"),
    "YR-538M": ("Desert Mist Metallic", "", "beige"),
    "YR-520M": ("Mesa Beige Metallic", "", "beige"),
    "YR-528M": ("Shoreline Mist Metallic", "", "beige"),
    "YR-542M": ("Sandstone Metallic", "", "beige"),
    "YR-539P": ("Sunset Orange Pearl", "", "orange"),
}


def finition(nom):
    n = nom.lower()
    if "pearl" in n:
        return "nacree"
    if "metallic" in n:
        return "metallisee"
    return "non_precisee"


def _construire():
    vus = {}
    for annee, modeles in sorted(BULLETINS.items()):
        for modele, codes in modeles.items():
            for code in codes.split():
                vus.setdefault((modele, code), []).append(annee)
    res = []
    for (modele, code), annees in sorted(vus.items()):
        nom, autres, teinte = NOMS[code]
        res.append(Couleur("Honda", code.replace("-", ""), nom, teinte, finition(nom), [Cible(modele, "")],
                           SRC[annees[-1]], annees=(annees[0], annees[-1]), autres_noms=autres,
                           remarques="Millésimes US cités : " + ", ".join(str(a) for a in annees)
                           + ". Copie d'un bulletin officiel American Honda publiée par un site tiers.",
                           a_verifier=["Source : copie d'un bulletin officiel sur un site d'amateurs."]))
    return res


COULEURS = _construire()

# --- Brochures Honda UK, copies publiées par xr793.com : noms anglais, sans code ---
_FH = {"U": "unie", "M": "metallisee", "N": "nacree", "?": "non_precisee"}
_HXR = "https://xr793.com/wp-content/uploads/2022/10/{}"
_TYPE = "Type non imprimé."
LISTES_UK = {
    "accord_cl": ([Cible("Accord", "CL", "1")], "2003-Honda-Accord-UK.pdf", "Brochure Honda Accord UK, 2003 (8 teintes annoncées, 7 nommées)", 2003, [
        ("Satin Silver Metallic", "argent", "M", ""), ("Graphite Pearl", "gris_anthracite", "N", ""), ("Nighthawk Black Pearl", "noir", "N", ""),
        ("Indigo Blue Pearl", "bleu_fonce", "N", "Pas sur 2.4 Type S."), ("Arctic Blue Pearl", "bleu_clair", "N", ""),
        ("Milano Red", "rouge", "?", _TYPE), ("Royal Ruby Red", "rouge_fonce", "?", _TYPE + " Pas sur 2.0 Sport ni 2.4 Type S."),
    ]),
    "crv_re": ([Cible("CR-V", "RE", "1")], "2008-Honda-CR-V-UK.pdf", "Brochure Honda CR-V UK, réf. BEZ-285, novembre 2007", 2007, [
        ("Milano Red", "rouge", "?", _TYPE), ("Nighthawk Black", "noir", "?", _TYPE), ("Whistler Silver Metallic", "argent", "M", ""),
        ("Royal Blue", "bleu", "?", _TYPE), ("Blueish Silver", "argent", "?", _TYPE), ("Sparkle Grey Pearl", "gris", "N", ""),
        ("Galaxy Grey", "gris_anthracite", "?", _TYPE), ("Deep Bronze Pearl", "bronze", "N", ""),
    ]),
    "jazz_gd": ([Cible("Jazz", "GD", "1")], "2004-Honda-Jazz-UK.pdf", "Brochure Honda Jazz UK, réf. CARM 0990, février 2004", 2004, [
        ("Nighthawk Black Pearl", "noir", "N", ""), ("Milano Red", "rouge", "?", _TYPE), ("Storm Silver Metallic", "gris", "M", ""),
        ("Satin Silver Metallic", "argent", "M", ""), ("Eternal Blue Pearl", "bleu_fonce", "N", ""), ("Vivid Blue Pearl", "bleu", "N", ""),
        ("Ice Blue Metallic", "bleu_clair", "M", ""), ("Mint Opal Green Metallic", "vert_clair", "M", ""), ("Iris Red Pearl", "rouge_fonce", "N", ""),
        ("Orchid Yellow", "jaune", "?", _TYPE),
    ]),
    "jazz_ge": ([Cible("Jazz", "GE", "1")], "2013-Honda-Jazz-UK.pdf", "Brochure Honda Jazz UK, réf. CAR-JAZBR-0113, janvier 2013", 2013, [
        ("Milano Red", "rouge", "U", ""), ("Crystal Black Pearl", "noir", "N", "Commande spéciale sur Jazz Hybrid."),
        ("Alabaster Silver Metallic", "argent", "M", "Pas sur Si."), ("Deep Ocean Blue", "bleu_fonce", "U", "Essence seulement."),
        ("Urban Titanium Metallic", "gris", "M", "Essence seulement."), ("Polished Metal Metallic", "gris_anthracite", "M", "Essence seulement."),
        ("White Orchid Pearl", "blanc_nacre", "N", "Versions essence."), ("Premium White Pearl", "blanc_nacre", "N", "Jazz Hybrid."),
        ("Azure Blue Metallic", "bleu", "M", ""), ("Fresh Lime Metallic", "vert_clair", "M", "Jazz Hybrid seulement."),
    ]),
    "civic_fk": ([Cible("Civic", "FK", "1")], "2008-Honda-Civic-UK.pdf", "Brochure Honda Civic UK, novembre 2007 ; types non imprimés", 2007, [
        ("Milano Red", "rouge", "?", ""), ("Champagne Silver", "beige", "?", ""), ("Nighthawk Black", "noir", "?", ""), ("Alabaster Silver", "argent", "?", ""),
        ("Royal Blue", "bleu", "?", ""), ("Blueish Silver", "argent", "?", ""), ("Galaxy Grey", "gris_anthracite", "?", ""), ("Tangerine Orange", "orange", "?", ""),
    ]),
    "civic_ep": ([Cible("Civic", "EP", "1")], "2004-Honda-Civic-UK.pdf", "Brochure Honda Civic UK, réf. CARM 0975, novembre 2003", 2003, [
        ("Taffeta White", "blanc", "?", _TYPE + " Berline 4 portes IMA."), ("Milano Red", "rouge", "?", _TYPE), ("Clover Green Pearl", "vert", "N", ""),
        ("Cosmic Grey Pearl", "gris_anthracite", "N", "À partir de janvier 2004."), ("Fluorite Silver Metallic", "argent", "M", "Berline 4 portes IMA."),
        ("Cool Jade Silver Metallic", "gris_clair", "M", "À partir de janvier 2004."), ("Vivid Blue Pearl", "bleu", "N", ""),
        ("Magnetic Blue Metallic", "bleu", "M", "Citée dans le nuancier mais dans aucune finition."), ("Eternal Blue Pearl", "bleu_fonce", "N", ""),
        ("Radiant Ruby Pearl", "rouge_fonce", "N", "Berline 4 portes IMA."), ("Satin Silver Metallic", "argent", "M", ""), ("Nighthawk Black Pearl", "noir", "N", ""),
    ]),
}
COULEURS += [
    Couleur("Honda", "", nom, teinte, _FH[f], cibles, _HXR.format(fichier), annees=(annee, None),
            remarques=" ".join(x for x in (f"{libelle} (Honda UK ; copie publiée par xr793.com) ; sans code.", rem) if x))
    for cle, (cibles, fichier, libelle, annee, lignes) in LISTES_UK.items() for nom, teinte, f, rem in lignes
]
