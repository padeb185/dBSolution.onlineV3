# -*- coding: utf-8 -*-
"""
Chevrolet Corvette et Jeep Wrangler — guides de commande officiels nord-américains (GM « Order Guide », Stellantis
« Customer Preferred Code Guide »), COPIES publiées sur des sites et forums de passionnés (les guides originaux sont
réservés aux concessionnaires) ; relus en décembre 2026.
  • Corvette 2016 (C7) : tableau « Color and Trim » (code RPO et numéro de retouche WA) ;
  • Corvette 2023 (C8 Stingray) : tableau des peintures extérieures ;
  • Corvette 2027 (C8) : seuls les codes cités en note du guide sont repris (tableau des peintures absent de la partie
    lisible) : liste partielle ;
  • Wrangler 4 portes 2025 et 2 portes 2026 (JL phase 2) : section « Monotone paint – Primary color ».
Noms : tels que publiés (abréviations des guides Jeep développées : « Met. » → « Metallic », « C/C » → « Clear Coat »).
Finition : Tricoat → tricouche ; Tintcoat ou Metallic → métallisée ; Pearl → nacrée ; sinon non précisée.
"""
from . import Cible, Couleur

SRC = {
    ("vette", 2016): "https://www.corvetteforum.com/forums/attachments/c7-general-discussion/47881199d1430106711-2016-corvette-order-guide-pdf-color-and-trim.pdf",
    ("vette", 2023): "https://www.corvetteblogger.com/docs/2023-corvette-stingray-order-guide.pdf",
    ("vette", 2027): "https://www.corvetteblogger.com/docs/2027CorvetteOrderGuide.pdf",
    ("jeep", 2025): "https://www.jlwranglerforums.com/forum/attachments/wrangler-4dr-order-guide-pdf.921754/",
    ("jeep", 2026): "https://www.jeepgladiatorforum.com/forum/attachments/2026-2-door-wrangler-pdf.446483/",
}
GUIDES = {
    ("vette", 2016): (Cible("Corvette", "C7"), "G1B G1E G1H G7H G8G GAN GBA GC6 GKZ GXH"),
    ("vette", 2023): (Cible("Corvette", "C8"), "G1W G48 G8G G9F GA7 GAR GBA GC5 GD0 GKZ GMO GPH GS7 GSJ"),
    ("vette", 2027): (Cible("Corvette", "C8"), "GBA GKZ G8G GTR GBK G26 GPH"),
    ("jeep", 2025): (Cible("Wrangler", "JL", "2"), "PJ5 PDS PX8 PW7 PPS PRC PAU PBJ"),
    ("jeep", 2026): (Cible("Wrangler", "JL", "2"), "PJ5 PDS PX8 PW7 PRC PYC PAU PBJ PGE PHT"),
}
MARQUE = {"vette": "Chevrolet Corvette", "jeep": "Jeep"}

# code : (nom, n° de retouche GM, teinte CarsCosts)
NOMS = {
    "G1B": ("Shark Gray Metallic", "WA-400Y", "gris"), "G1E": ("Long Beach Red Metallic Tintcoat", "WA-405Y", "rouge"),
    "G1H": ("Daytona Sunrise Orange Metallic", "WA-408Y", "orange"),
    "G7H": ("Laguna Blue Metallic Tintcoat", "WA-135X", "bleu"), "G8G": ("Arctic White", "WA-9567", "blanc"),
    "GAN": ("Blade Silver Metallic", "WA-636R", "argent"), "GBA": ("Black", "WA-8555", "noir"),
    "GC6": ("Corvette Racing Yellow Tintcoat", "WA-386A", "jaune"), "GKZ": ("Torch Red", "WA-9075", "rouge"),
    "GXH": ("Night Race Blue Metallic", "WA-122V", "bleu_fonce"),
    "G1W": ("White Pearl Metallic Tricoat", "WA-140X", "blanc_nacre"), "G48": ("Caffeine Metallic", "WA-613G", "marron"),
    "G9F": ("Ceramic Matrix Gray Metallic", "WA-459C", "gris_clair"),
    "GA7": ("Hypersonic Gray Metallic", "WA-623G", "gris"), "GAR": ("Carbon Flash Metallic", "WA-501Q", "gris_anthracite"),
    "GC5": ("Amplify Orange Tintcoat", "WA-625G", "orange"), "GD0": ("Accelerate Yellow Metallic", "WA-622D", "jaune"),
    "GMO": ("Rapid Blue", "WA-632D", "bleu"), "GPH": ("Red Mist Metallic Tintcoat", "WA-245F", "rouge_fonce"),
    "GS7": ("Elkhart Lake Blue Metallic", "WA-625D", "bleu"), "GSJ": ("Silver Flare Metallic", "WA-251F", "argent"),
    "GTR": ("Admiral Blue Metallic", "", "bleu_fonce"), "GBK": ("Competition Yellow Tintcoat Metallic", "", "jaune"),
    "G26": ("Sebring Orange Tintcoat", "", "orange"),
    "PJ5": ("'41", "", "vert_olive"), "PDS": ("Anvil Clear Coat", "", "gris"), "PX8": ("Black Clear Coat", "", "noir"),
    "PW7": ("Bright White Clear Coat", "", "blanc"), "PPS": ("Fathom Blue Pearl Coat", "", "bleu_fonce"),
    "PRC": ("Firecracker Red Clear Coat", "", "rouge"),
    "PAU": ("Granite Crystal Metallic Clear Coat", "", "gris_anthracite"),
    "PBJ": ("Hydro Blue Pearl Coat", "", "bleu"), "PYC": ("Goldilocks", "", "autre"),
    "PGE": ("Mojito! Clear Coat", "", "vert_clair"), "PHT": ("Reign", "", "autre"),
}


def finition(nom):
    n = nom.lower()
    if "tricoat" in n:
        return "tricouche"
    if "tintcoat" in n or "metallic" in n:
        return "metallisee"
    if "pearl" in n:
        return "nacree"
    return "non_precisee"


def _construire():
    vus = {}
    for (gr, annee), (cible, codes) in sorted(GUIDES.items()):
        for code in codes.split():
            e = vus.setdefault((gr, cible.generation, code), {"annees": [], "cible": cible})
            e["annees"].append(annee)
    res = []
    for (gr, _g, code), e in sorted(vus.items()):
        nom, retouche, teinte = NOMS[code]
        annees = sorted(e["annees"])
        rem = "Millésimes US cités : " + ", ".join(str(a) for a in annees) + "."
        if retouche:
            rem += " Retouche GM " + retouche + "."
        if annees == [2027]:
            rem += " Liste 2027 partielle (codes cités en note du guide)."
        res.append(Couleur(MARQUE[gr], code, nom, teinte, finition(nom), [e["cible"]], SRC[(gr, annees[-1])],
                           annees=(annees[0], annees[-1]), remarques=rem,
                           a_verifier=["Source : copie d'un guide de commande officiel publiée par un site de passionnés."]))
    return res


COULEURS = _construire()
