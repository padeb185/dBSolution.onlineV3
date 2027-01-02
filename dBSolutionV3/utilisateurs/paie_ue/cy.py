# -*- coding: utf-8 -*-
"""
Chypre — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • assurance sociale 8,8 % de chaque côté, plafond 6 084 € par mois (73 008 € par an) — cy.andersen.com, ramco.com ;
    GHS 2,65 % (salarié) et 2,90 % (employeur) jusqu'à 180 000 €, cohésion sociale 2 % sans plafond, licenciement 1,2 %,
    formation 0,5 %, Holiday Fund 8 % s'il s'applique, salaire minimum 979 € puis 1 088 € après six mois — t1u.com ;
  • impôt 0 % jusqu'à 22 000 €, 20 % 32 000 €, 25 % 42 000 €, 30 % 72 000 €, 35 % — heilsarecruitment.com ; cotisations
    déductibles jusqu'à un cinquième du revenu — dilosi.tax.
Contrôle (heilsarecruitment.com, par an) : 30 000 € → 25 652 € ; 50 000 € → 39 093 € ; 80 000 € → 58 119 €.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, annualiser, bareme, plafonner

CODE, ANNEE = "CY", 2027
HEURES_MOIS_TEMPS_PLEIN = "173.33"
MINIMUM_HORAIRE = "5.65"                 # 979 € par mois ; 1 088 € après six mois chez le même employeur
CONGES = "20"
TRANCHES = [(22000, 0), (32000, 20), (42000, 25), (72000, 30), (None, 35)]

OPTIONS = [
    Option("holiday_fund", _("Employeur affilié au fonds central de congés (8 %)"), "bool", False),
    Option("deductions", _("Autres déductions du formulaire IR59 (par an)"), "decimal", "0",
           aide=_("Famille, loyer, intérêts d'emprunt, assurance-vie…")),
    Option("prevoyance", _("Provident fund, part du salarié (%)"), "decimal", "0"),
    Option("prevoyance_employeur", _("Provident fund, part de l'employeur (%)"), "decimal", "0"),
]

REGLES = {
    "libelle_impot": _("PAYE"),
    "libelle_cotisations": _("Social insurance et GHS (salarié)"),
    "libelle_cotisations_patronales": _("Social insurance, GHS et fonds de l'employeur"),
    "impot": (_("PAYE (Tax Department)"), _("Paiement au plus tard à la fin du mois suivant."), "fin_mois_suivant", "mois"),
    "social": (_("Social Insurance Services et GHS"), _("Paiement au plus tard à la fin du mois suivant."),
               "fin_mois_suivant", "mois"),
    "organismes": {"prevoyance": _("Provident fund")},
    "conseil": _("accountant"),
    "note": _("Paie chypriote 2027 : social insurance, GHS, fonds de l'employeur et PAYE. Exonérations des nouveaux "
              "résidents non gérées. Le minimum contrôlé est celui des six premiers mois (979 €), puis 1 088 €."),
}


def calculer(p):
    o = p.o
    a = plafonner(p.mensuel, p.prime, 73008)
    g = plafonner(p.mensuel, p.prime, 180000)
    si = p.sal(_g("Social insurance"), a, "8.8", org="sis")
    ghs = p.sal(_g("General Healthcare System (GHS)"), g, "2.65", org="sis")
    pf = p.sal(_g("Provident fund"), p.brut, o.prevoyance, org="prevoyance", compte="459000")
    p.pat(_g("Social insurance"), a, "8.8", org="sis")
    p.pat(_g("Redundancy fund"), a, "1.2", org="sis")
    p.pat(_g("Industrial training (HRDA)"), a, "0.5", org="sis")
    p.pat(_g("Social cohesion fund"), p.base, "2", org="sis")
    p.pat(_g("General Healthcare System (GHS)"), g, "2.90", org="sis")
    if o.holiday_fund:
        p.pat(_g("Holiday fund"), a, "8", org="sis")
    p.pat(_g("Provident fund"), p.brut, o.prevoyance_employeur, org="prevoyance", compte="459000")
    cot = min(si + ghs + pf, p.base / 5)          # déduction limitée à un cinquième du revenu
    p.imposable = p.base - cot
    part = p.mensuel / p.base if p.base else D("1")
    autres = o.deductions or ZERO
    impot, prime = annualiser(lambda x: bareme(max(x - autres, ZERO), TRANCHES), p.mensuel - cot * part,
                              p.prime - cot * (1 - part))
    p.impot(_g("PAYE"), impot, p.mensuel - cot * part)
    p.impot(_g("PAYE sur le 13e mois ou la prime"), prime, p.prime)
