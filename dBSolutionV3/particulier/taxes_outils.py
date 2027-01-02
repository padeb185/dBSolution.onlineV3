"""Petits outils communs aux barèmes de taxes par pays (taxes_pays.py, taxes_suisse.py, taxes_europe.py)."""
import math
from decimal import Decimal as D

from django.utils.translation import gettext as _

ELEC = "electrique"


def co2_manquant(v):
    return [] if v["energie"] == ELEC or v["co2"] else [_("CO2 inconnu : la taxe calculée est trop basse. Saisissez la valeur du certificat.")]


def est_import(v):
    """Taxe de première immatriculation dans le pays : due pour une voiture neuve ou importée."""
    return not v["age_exact"] or v["importe"]


def alerte_occasion(v):
    return [] if est_import(v) else [_("Occasion déjà immatriculée dans le pays : pas de taxe de première immatriculation. Cochez "
                                       "« Véhicule importé » si elle vient de l'étranger.")]


def paliers(valeur, tranches):
    """Calcul progressif : tranches = [(largeur ou None, taux)]."""
    total, reste = D(0), D(str(valeur))
    for largeur, taux in tranches:
        part = reste if largeur is None else min(reste, D(largeur))
        total, reste = total + part * D(taux), reste - part
    return total


def entames(valeur, pas):
    """Nombre de tranches entamées (0 si la valeur est négative)."""
    return max(math.ceil(D(str(valeur)) / D(str(pas))), 0)


def interpoler(x, points):
    """Valeur interpolée entre les points publiés d'un barème, bornée aux extrémités."""
    x = D(str(x))
    if x <= points[0][0]:
        return D(points[0][1])
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x <= x1:
            return D(y0) + (D(y1) - D(y0)) * (x - x0) / (x1 - x0)
    return D(points[-1][1])


def devise(nom):
    return _("Montants en %(devise)s : saisissez aussi le prix dans cette monnaie.") % {"devise": nom}
