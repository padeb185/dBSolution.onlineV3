# -*- coding: utf-8 -*-
"""Outil commun aux listes de monte d'origine sourcées (une ligne par pneu, plusieurs modèles fusionnés)."""
from .mercedes import analyser_mercedes


def construire(liste, homologations):
    """
    Lignes "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code homologation>"
    → pneus au format du référentiel (+ « vehicules »). <code> est une clé de `homologations`.
    """
    res = {}
    for ligne in liste.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 6:
            continue
        modele, manufacturier, gamme, dimension, saison, code = champs
        d = analyser_mercedes(dimension)
        if not d:
            continue
        d["homologation"] = homologations[code]
        if code and code not in d["marquages"].split():
            d["marquages"] = " ".join(d["marquages"].split() + [code])
        cle = (manufacturier, gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"],
               d["indice_charge"], d["indice_vitesse"], code)
        if cle in res:
            if modele not in res[cle]["vehicules"].split(" ; "):
                res[cle]["vehicules"] += f" ; {modele}"
            continue
        res[cle] = {"manufacturier": manufacturier, "nom_type": gamme, "type_pneus": saison, **d,
                    "vehicules": modele}
    return list(res.values())
