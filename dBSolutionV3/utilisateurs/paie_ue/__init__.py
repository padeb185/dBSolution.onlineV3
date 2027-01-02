# -*- coding: utf-8 -*-
"""
Paies nationales européennes : un module par pays (lu.py, nl.py, ch.py…), un socle commun (base.py).
    moteur("LU") -> Moteur (même interface que utilisateurs.paie_royaume_uni)
"""
from functools import lru_cache
from importlib import import_module

PAYS = ("LU", "NL", "CH", "ES", "IT", "PT", "GR", "AT", "IE", "DK", "SE", "FI",
        "PL", "CZ", "SK", "HU", "SI", "HR", "RO", "BG",
        "CY", "MT", "EE", "LV", "LT")


def module(pays):
    return import_module(f"{__name__}.{pays.lower()}")


@lru_cache(maxsize=None)
def moteur(pays):
    from .base import Moteur
    return Moteur(module(pays))


def existe(pays):
    return (pays or "").upper() in PAYS
