# -*- coding: utf-8 -*-
"""
Croatie — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • salaire minimum 1 130 € (NN 124/2026) ; MIO 15 % + 5 %, santé de l'employeur 16,5 % — dina.hr, rb-unigenito.hr ;
  • réduction de la base MIO I jusqu'à 1 300 € : 300 € jusqu'à 700 €, puis 0,5 × (1 300 − brut) — porezna-uprava.gov.hr ;
  • base mensuelle maximale 12 996 € — rrif.hr, racunovodstvo.hr ; osobni odbitak 600 €, 300 € pour le premier enfant,
    420 € pour le deuxième — n1info.hr ; coefficients suivants : 1,0 / 1,4 / 1,9 × 600 € ;
  • taux de la commune : 20 % et 30 % à défaut de décision, 23 % et 33 % à Zagreb, seuil de 5 000 € par mois.
Contrôle : 1 130 € → net 853,40 € (20 %), 843,90 € (Zagreb), coût 1 316,45 € ; 1 800 € → 1 272,00 et 1 246,80 € (assemblio.hr).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO

CODE, ANNEE = "HR", 2027
HEURES_MOIS_TEMPS_PLEIN = "174"
MINIMUM_HORAIRE = "6.50"                 # 1 130 € / 174 heures
CONGES = "20"
BASE_MAX = D("12996")
ENFANTS = (D("300"), D("420"), D("600"), D("840"), D("1140"))

OPTIONS = [
    Option("taux_bas", _("Taux inférieur de la commune du salarié (%)"), "decimal", "20", aide=_("Zagreb : 23 %.")),
    Option("taux_haut", _("Taux supérieur de la commune du salarié (%)"), "decimal", "30", aide=_("Zagreb : 33 %.")),
    Option("deux_piliers", _("Affilié aux deux piliers de pension"), "bool", True),
    Option("odbitak", _("Osobni odbitak de la carte PK, s'il diffère (par mois)"), "decimal", None,
           aide=_("Vide : 600 € et les enfants à charge indiqués plus haut.")),
    Option("reduction_mio", _("Réduction de la base MIO I (brut jusqu'à 1 300 €, seul employeur)"), "bool", True),
    Option("neoporezivo", _("Primes non imposables versées en plus (par mois)"), "decimal", "0",
           aide=_("Repas, récompenses, transport… dans les limites légales : mention sur la fiche.")),
]

REGLES = {
    "libelle_impot": _("Porez na dohodak"),
    "libelle_cotisations": _("Mirovinsko osiguranje (MIO)"),
    "libelle_cotisations_patronales": _("Zdravstveno osiguranje"),
    "impot": (_("Porez na dohodak (Porezna uprava)"), _("JOPPD et paiement le jour de la paie, au plus tard à la fin du "
                                                        "mois suivant."), "fin_mois_suivant", "mois"),
    "social": (_("Doprinosi (MIO et santé)"), _("Payés avec la paie, au plus tard le dernier jour du mois suivant."),
               "fin_mois_suivant", "mois"),
    "organismes": {"mio": _("MIO – pension"), "hzzo": _("HZZO – santé")},
    "conseil": _("računovođa"),
    "note": _("Paie croate 2027 : doprinosi, porez selon la commune de résidence et osobni odbitak. L'allègement des moins "
              "de 30 ans (remboursé après l'année) et les indemnités non imposables ne sont pas calculés."),
}


def reduction(brut):
    """Réduction de la base du premier pilier."""
    if brut <= 700:
        return min(D("300"), brut)
    return max((1300 - brut) / 2, ZERO)


def calculer(p):
    o = p.o
    a = min(p.base, BASE_MAX)
    base1 = a - (reduction(p.base) if o.reduction_mio else ZERO)
    mio = p.sal(_g("MIO I. stup"), base1, "15" if o.deux_piliers else "20", org="mio")
    if o.deux_piliers:
        mio += p.sal(_g("MIO II. stup"), a, "5", org="mio")
    p.pat(_g("Zdravstveno osiguranje"), p.base, "16.5", org="hzzo")
    odbitak = o.odbitak
    if odbitak is None:
        odbitak = D("600") + sum((ENFANTS[min(i, 4)] for i in range(p.enfants)), ZERO)
    p.imposable = max(p.base - mio - odbitak, ZERO)
    bas = min(p.imposable, D("5000"))
    p.impot(_g("Porez na dohodak (taux inférieur)"), bas * (o.taux_bas or ZERO) / 100, bas, o.taux_bas)
    haut = p.imposable - bas
    p.impot(_g("Porez na dohodak (taux supérieur)"), haut * (o.taux_haut or ZERO) / 100, haut, o.taux_haut)
    if o.neoporezivo:
        p.info(_g("Primes non imposables à verser en plus du net"), o.neoporezivo)
