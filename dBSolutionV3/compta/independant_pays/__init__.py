# -*- coding: utf-8 -*-
"""
Comptabilité simplifiée de l'indépendant hors Belgique : un module par pays (régime, livres, barème sourcé et
paramétrable, options de l'indépendant, estimation des cotisations sociales et de l'impôt sur le revenu).
La Belgique garde son module détaillé (compta.independant).
"""
from importlib import import_module

PAYS = {"FR": "fr", "DE": "de", "LU": "lu", "NL": "nl", "GB": "gb", "US": "us", "IT": "it", "CH": "ch", "GR": "gr", "ES": "es",
        "AT": "at", "PT": "pt", "IE": "ie", "DK": "dk", "SE": "se", "FI": "fi",
        "PL": "pl", "CZ": "cz", "SK": "sk", "HU": "hu",
        "SI": "si", "HR": "hr", "RO": "ro", "BG": "bg",
        "CY": "cy", "MT": "mt", "EE": "ee", "LV": "lv", "LT": "lt"}


def module_pays(code):
    nom = PAYS.get((code or "").upper())
    return import_module(f"{__name__}.{nom}") if nom else None


def estimation(module, res, saisies, surcharges, annee, devise):
    """Estimation complète d'un pays : barème effectif (défauts + valeurs modifiées), options, calcul."""
    from .base import bareme_effectif, options_effectives
    b, annee_b, modifiees = bareme_effectif(module, annee, surcharges)
    o = options_effectives(module, saisies)
    r = module.estimer(res, o, b, annee, devise)
    r.update({"bareme": b, "annee_bareme": annee_b, "modifiees": modifiees, "options": o,
              "seuil": module.seuil(b, o), "regime": module.REGIME, "livres": module.LIVRES,
              "sources": module.SOURCES, "pays": module.CODE})
    r["seuil_depasse"] = r["seuil"] is not None and res["produits"] > r["seuil"]
    return r
