# -*- coding: utf-8 -*-
"""
Bulgarie — paie 2027 (трудов договор, montants en euros).

Sources (consultées le 2 janvier 2027) :
  • salaire minimum 660 € par mois, 3,98 € par heure ; plafond de cotisation 2 400 € — kalkulatora.com, inbalance.bg ;
  • salarié 13,78 % (né après 1959), employeur 18,52 % plus ТЗПБ — euroready.bg, registri.bg ; ТЗПБ 0,5 % pour la
    réparation de véhicules (КИД-2025, code 95) — kalkulatora.com, kik-info.com ;
  • impôt 10 % après cotisations.
Contrôle : 660 € → net 512,14 € ; 1 500 € → 1 163,97 € ; 3 000 € → 2 402,35 € (registri.bg).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO

CODE, ANNEE = "BG", 2027
HEURES_MOIS_TEMPS_PLEIN = "165.83"       # 660 € / 3,98 €
MINIMUM_HORAIRE = "3.98"
CONGES = "20"
PLAFOND = D("2400")

OPTIONS = [
    Option("avant_1960", _("Né avant le 1er janvier 1960 (sans УПФ)"), "bool", False),
    Option("tzpb", _("Вноска ТЗПБ (%, selon l'activité)"), "decimal", "0.5",
           aide=_("0,5 % pour l'entretien et la réparation de véhicules (code 95) ; de 0,4 à 1,1 %.")),
    Option("mod", _("Base minimale de cotisation du poste (МОД, par mois)"), "decimal", "0",
           aide=_("Selon l'activité et la qualification, au prorata du temps de travail.")),
]

REGLES = {
    "libelle_impot": _("Данък върху доходите (10 %)"),
    "libelle_cotisations": _("Осигуровки (работник)"),
    "libelle_cotisations_patronales": _("Осигуровки (работодател)"),
    "impot": (_("Данък върху доходите (НАП)"), _("Paiement au plus tard le 25 du mois suivant."), "j25_mois_suivant", "mois"),
    "social": (_("ДОО, ДЗПО et здравно осигуряване (НАП)"), _("Déclarations 1 et 6, paiement au plus tard le 25 du mois "
                                                              "suivant."), "j25_mois_suivant", "mois"),
    "conseil": _("счетоводител"),
    "note": _("Paie bulgare 2027 en euros : cotisations jusqu'à 2 400 €, impôt de 10 %. Le supplément d'ancienneté (клас "
              "прослужено време) est à comprendre dans le brut ; abattements annuels pour enfants non gérés."),
}


def calculer(p):
    o = p.o
    a = min(max(p.base, o.mod or ZERO), PLAFOND)
    upf = not o.avant_1960
    # avant 1960 : les points de l'УПФ (2,2 % et 2,8 %) vont au fonds de pension
    lignes = [(_g("Фонд Пенсии"), "6.58" if upf else "8.78", "8.22" if upf else "11.02"),
              (_g("Общо заболяване и майчинство"), "1.40", "2.10"), (_g("Безработица"), "0.40", "0.60")]
    if upf:
        lignes.append((_g("Универсален пенсионен фонд (УПФ)"), "2.20", "2.80"))
    lignes.append((_g("Здравно осигуряване"), "3.20", "4.80"))
    cot = ZERO
    for libelle, sal, pat in lignes:
        cot += p.sal(libelle, a, sal, org="nap")
        p.pat(libelle, a, pat, org="nap")
    p.pat(_g("Трудова злополука (ТЗПБ)"), a, o.tzpb, org="nap")
    p.imposable = max(p.base - cot, ZERO)
    p.impot(_g("Данък върху доходите"), p.imposable / 10, p.imposable, 10)
