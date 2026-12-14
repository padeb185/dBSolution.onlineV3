# -*- coding: utf-8 -*-
"""
Outils communs aux estimations de l'indépendant par pays : arrondis, barèmes progressifs, barème paramétrable
(valeurs par défaut sourcées, surchargeables par année dans compta.BaremeIndependant), options saisies par
l'indépendant (ParametresIndependant.options) et lignes d'affichage.
"""
from dataclasses import dataclass, field
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP

ZERO = Decimal("0.00")
Q2 = Decimal("0.01")


def d(x):
    if x is None or x == "":
        return ZERO
    if isinstance(x, Decimal):
        return x
    return Decimal(str(x).replace(",", "."))


def q(x):
    return d(x).quantize(Q2, rounding=ROUND_HALF_UP)


def plancher(x, pas=1):
    """Arrondi vers le bas à un multiple de `pas` (1 €, 100 CHF…)."""
    pas = Decimal(pas)
    return (d(x) / pas).to_integral_value(rounding=ROUND_DOWN) * pas


def bareme(montant, tranches):
    """Impôt progressif : tranches = [(plafond ou None, taux %), …] ; plafonds croissants."""
    r = max(d(montant), ZERO)
    impot, bas = ZERO, ZERO
    for plafond, taux in tranches:
        haut = r if plafond is None else min(r, d(plafond))
        if haut > bas:
            impot += (haut - bas) * d(taux) / 100
        if plafond is None or r <= d(plafond):
            break
        bas = d(plafond)
    return q(impot)


@dataclass
class Param:
    """Valeur paramétrable du barème : défaut sourcé, modifiable par année (page « Barème »)."""
    cle: str
    libelle: str
    defaut: object
    unite: str = ""          # "%", "€", "montant"…
    source: str = ""


@dataclass
class Option:
    """Donnée propre à l'indépendant (situation, activité…), saisie dans les paramètres de l'estimation."""
    nom: str
    libelle: str
    type: str = "decimal"     # decimal, entier, bool, choix
    defaut: object = None
    choix: list = field(default_factory=list)
    aide: str = ""


class Bareme(dict):
    """Valeurs du barème d'une année : défauts du module, surchargés par les valeurs enregistrées."""

    def __getattr__(self, cle):
        try:
            return self[cle]
        except KeyError as exc:
            raise AttributeError(cle) from exc

    def n(self, cle):
        return d(self[cle])


def annee_bareme(module, annee):
    """Année de barème disponible la plus proche (≤ annee), sinon la plus ancienne."""
    annees = sorted(module.BAREMES)
    connues = [a for a in annees if a <= annee]
    return connues[-1] if connues else annees[0]


def bareme_effectif(module, annee, surcharges=None):
    """(Bareme, année de barème utilisée, clés surchargées)."""
    a = annee_bareme(module, annee)
    valeurs = Bareme({p.cle: p.defaut for p in module.BAREMES[a]})
    modifiees = []
    for cle, v in (surcharges or {}).items():
        if cle in valeurs and v not in (None, ""):
            valeurs[cle] = v
            modifiees.append(cle)
    return valeurs, a, modifiees


def options_effectives(module, saisies=None):
    saisies = saisies or {}
    res = {}
    for o in module.OPTIONS:
        v = saisies.get(o.nom, o.defaut)
        if o.type == "decimal":
            v = d(v) if v not in (None, "") else (d(o.defaut) if o.defaut is not None else None)
        elif o.type == "entier":
            v = int(v or 0)
        elif o.type == "bool":
            v = bool(v)
        res[o.nom] = v
    return res


class Calcul:
    """Lignes d'affichage d'une estimation, regroupées en sections."""

    def __init__(self):
        self.sections = []
        self.notes = []
        self.a_verifier = []

    def section(self, titre):
        s = {"titre": titre, "lignes": []}
        self.sections.append(s)
        return s

    @staticmethod
    def ligne(section, libelle, montant, detail="", gras=False, signe=""):
        section["lignes"].append({"libelle": libelle, "montant": q(montant) if montant is not None else None,
                                  "detail": detail, "gras": gras, "signe": signe})


def pct(x):
    """Affichage d'un pourcentage : 12.30 → « 12,3 »."""
    t = f"{d(x).normalize():f}"
    return t.replace(".", ",")


def mt(x, devise="€"):
    """Affichage d'un montant : 12345.6 → « 12 345,60 € »."""
    s = f"{q(x):,.2f}".replace(",", " ").replace(".", ",")
    return f"{s} {devise}".strip()
