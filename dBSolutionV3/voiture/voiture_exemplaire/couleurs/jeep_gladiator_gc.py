# -*- coding: utf-8 -*-
"""
Jeep Gladiator et Grand Cherokee — « Customer Preferred Code Guide » officiels de FCA / Stellantis (marché
américain), section « Monotone paint – Primary color ». COPIES publiées sur des forums de passionnés (Gladiator) et
sur le site d'un établissement scolaire (Grand Cherokee, document d'appel d'offres) ; relues en décembre 2026.
  • Gladiator (JT) : millésimes 2020 (édition du 26/04/2019), 2021 (15/06/2021) et 2024 (23/05/2024) ;
  • Grand Cherokee 2020 (WK2 phase 2) : édition du 29/07/2019.
Noms tels que publiés, abréviations développées (« Met. » → « Metallic », « C/C » → « Clear Coat », « P/C » → « Pearl
Coat »). Un même code peut porter des noms différents selon le modèle (PRV : Snazzberry Pearl Coat sur le
Gladiator 2021, Velvet Red Pearl Coat sur le Grand Cherokee 2020) : nom repris par modèle.
Finition : Metallic → métallisée ; Pearl → nacrée ; sinon non précisée.
"""
from . import Cible, Couleur

SRC = {
    ("JT", 2020): "https://www.jeepgladiatorforum.com/forum/attachments/gladiator-4-26-19-pdf.14331/",
    ("JT", 2021): "https://www.jeepgladiatorforum.com/forum/attachments/gladiator-6-15-21-pdf.177480/",
    ("JT", 2024): "https://www.jlwranglerforums.com/forum/attachments/gladiator-order-guide-may-30-update-pdf.886710/",
    ("WK2", 2020): "https://resources.finalsite.net/images/v1702433244/escnjus/jl31j7fzxnuhmpfnqmop/2020JeepGrandCherokeeMSRP.pdf",
}
CIBLES = {"JT": Cible("Gladiator", "JT"), "WK2": Cible("Grand Cherokee", "WK2", "2")}

# (génération, millésime) : [(code, nom publié, teinte CarsCosts)]
GUIDES = {
    ("JT", 2020): [
        ("PSC", "Billet Silver Metallic Clear Coat", "argent"), ("PX8", "Black Clear Coat", "noir"),
        ("PW7", "Bright White Clear Coat", "blanc"), ("PRC", "Firecracker Red Clear Coat", "rouge"),
        ("PGV", "Gator Clear Coat", "vert_clair"), ("PUA", "Gobi Clear Coat", "beige"),
        ("PAU", "Granite Crystal Metallic Clear Coat", "gris_anthracite"), ("PBJ", "Hydro Blue Pearl Coat", "bleu"),
        ("PE4", "Punk'n Metallic Clear Coat", "orange"), ("PDN", "Sting-Gray Clear Coat", "gris"),
    ],
    ("JT", 2021): [
        ("PX8", "Black Clear Coat", "noir"), ("PW7", "Bright White Clear Coat", "blanc"),
        ("PRC", "Firecracker Red Clear Coat", "rouge"), ("PAU", "Granite Crystal Metallic Clear Coat", "gris_anthracite"),
        ("PBJ", "Hydro Blue Pearl Coat", "bleu"), ("PGG", "Sarge Green Clear Coat", "vert_olive"),
        ("PRV", "Snazzberry Pearl Coat", "rouge_fonce"), ("PDN", "Sting-Gray Clear Coat", "gris"),
    ],
    ("JT", 2024): [
        ("PDS", "Anvil Clear Coat", "gris"), ("PX8", "Black Clear Coat", "noir"), ("PW7", "Bright White Clear Coat", "blanc"),
        ("PRC", "Firecracker Red Clear Coat", "rouge"), ("PAU", "Granite Crystal Metallic Clear Coat", "gris_anthracite"),
        ("PJF", "High Velocity Clear Coat", "jaune"), ("PBJ", "Hydro Blue Pearl Coat", "bleu"),
        ("PHP", "Tuscadero Pearl Coat", "rose"),
    ],
    ("WK2", 2020): [
        ("PSC", "Billet Silver Metallic Clear Coat", "argent"), ("PW7", "Bright White Clear Coat", "blanc"),
        ("PXJ", "Diamond Black Crystal Pearl Coat", "noir"), ("PRV", "Velvet Red Pearl Coat", "rouge_fonce"),
        ("PDN", "Sting-Gray Clear Coat", "gris"), ("PAU", "Granite Crystal Metallic Clear Coat", "gris_anthracite"),
        ("PHR", "Sangria Metallic Clear Coat", "rouge_fonce"), ("PBF", "Slate Blue Pearl Coat", "bleu"),
        ("PUW", "Walnut Brown Metallic Clear Coat", "marron"), ("PFQ", "Green Metallic Clear Coat", "vert"),
        ("PRM", "Redline 2 Coat Pearl", "rouge"),
    ],
}


def finition(nom):
    n = nom.lower()
    if "metallic" in n:
        return "metallisee"
    if "pearl" in n:
        return "nacree"
    return "non_precisee"


def _construire():
    vus = {}
    for (gen, annee), lignes in sorted(GUIDES.items()):
        for code, nom, teinte in lignes:
            e = vus.setdefault((gen, code), {"annees": [], "nom": nom, "teinte": teinte})
            e["annees"].append(annee)
            e["nom"] = nom
    res = []
    for (gen, code), e in sorted(vus.items()):
        annees = sorted(e["annees"])
        res.append(Couleur("Jeep", code, e["nom"], e["teinte"], finition(e["nom"]), [CIBLES[gen]],
                           SRC[(gen, annees[-1])], annees=(annees[0], annees[-1]),
                           remarques="Millésimes US cités : " + ", ".join(str(a) for a in annees) + ".",
                           a_verifier=["Source : copie d'un guide de commande officiel publiée par un tiers."]))
    return res


COULEURS = _construire()
