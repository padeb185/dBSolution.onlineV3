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
