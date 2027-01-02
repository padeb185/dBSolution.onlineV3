# -*- coding: utf-8 -*-
"""
Irlande — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • bande à 20 % 46 500 € (célibataire), 55 500 € (couple, un revenu), 50 500 € (parent seul), crédits 2 125 + 2 125 €,
    USC 0,5 / 2 / 3 / 8 % (12 012 / 30 300 / 70 044 €, exonération jusqu'à 13 000 €), PRSI classe A 4,35 % puis 4,50 %
    au 1er octobre, crédit PRSI de 12 € par semaine dégressif entre 352 et 424 €, employeur 9,15 / 11,40 % puis
    9,30 / 11,55 %, seuil 600 € par semaine — irishpaye.ie, payrollcompany.ie, grantthornton.ie ;
  • salaire minimum 14,94 € par heure — sage.com ; MyFutureFund 1,5 % de chaque côté jusqu'à 80 000 € — gov.ie.
Contrôle : 35 000 € par an → net 30 147,56 € ; 55 000 € → 42 970,06 € ; 90 000 € → 60 386,63 € (irishpaye.ie).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, annualiser, bareme, plafonner

CODE, ANNEE = "IE", 2027
HEURES_MOIS_TEMPS_PLEIN = "169"          # 39 heures par semaine
MINIMUM_HORAIRE = "14.94"
CONGES = "20"
USC = [(12012, "0.5"), (30300, 2), (70044, 3), (None, 8)]

OPTIONS = [
    Option("srcop", _("Standard rate cut-off point annuel (RPN)"), "decimal", "46500",
           aide=_("46 500 € célibataire ; 55 500 € couple à un revenu ; 50 500 € parent seul.")),
    Option("credits", _("Crédits d'impôt annuels (RPN)"), "decimal", "4250",
           aide=_("Personal 2 125 € + employee 2 125 €, plus les autres crédits du RPN.")),
    Option("usc_reduit", _("USC réduit (70 ans et plus ou medical card, revenus jusqu'à 60 000 €)"), "bool", False),
    Option("myfuturefund", _("Affilié à MyFutureFund (1,5 % de chaque côté)"), "bool", True,
           aide=_("De 23 à 60 ans, à partir de 20 000 € par an, sans autre pension d'entreprise.")),
]

REGLES = {
    "libelle_impot": _("PAYE et USC"),
    "libelle_cotisations": _("PRSI et pension du salarié"),
    "libelle_cotisations_patronales": _("Employer PRSI et pension"),
    "impot": (_("PAYE, USC (Revenue)"), _("Payroll submission à chaque paie ; paiement le 14 du mois suivant "
                                          "(le 23 par ROS)."), "j14_mois_suivant", "mois"),
    "social": (_("PRSI (Revenue) et MyFutureFund"), _("PRSI payé avec le PAYE : le 14 du mois suivant (le 23 par "
                                                      "ROS) ; MyFutureFund à chaque paie."), "j14_mois_suivant", "mois"),
    "organismes": {"prsi": _("PRSI (Revenue)"), "pension": _("MyFutureFund (NAERSA)")},
    "conseil": _("accountant"),
    "note": _("Paie irlandaise 2027 : PAYE selon le RPN, USC, PRSI classe A (classe S pour un dirigeant), "
              "MyFutureFund. Illness benefit, autres classes de PRSI et base d'urgence non gérés."),
}


def usc(annuel, reduit=False):
    if annuel <= 13000:
        return ZERO
    if reduit and annuel <= 60000:
        return bareme(annuel, [(12012, "0.5"), (None, 2)])
    return bareme(annuel, USC)


def calculer(p):
    o = p.o
    octobre = D("0.15") if (p.annee, p.mois) >= (2027, 10) else ZERO
    hebdo = p.base * 12 / 52
    taux = D("4.35") + octobre
    if p.dirigeant:                      # proprietary director : classe S, pas de PRSI employeur
        p.sal(_g("PRSI classe S"), p.base, taux, org="prsi")
    else:
        if hebdo > 352:
            p.sal(_g("PRSI classe A"), p.base, taux, org="prsi")
            if hebdo <= 424:
                p.sal(_g("Crédit PRSI"), montant=-(12 - (hebdo - D("352.01")) / 6) * 52 / 12, org="prsi")
        p.pat(_g("Employer PRSI"), p.base, (D("11.40") if hebdo > 600 else D("9.15")) + octobre, org="prsi")
        if o.myfuturefund:
            a = plafonner(p.salaire, p.prime, 80000)
            p.sal(_g("MyFutureFund"), a, "1.5", org="pension", compte="459000")
            p.pat(_g("MyFutureFund"), a, "1.5", org="pension", compte="459000")
    p.imposable = p.base
    srcop, credits = o.srcop or ZERO, o.credits or ZERO
    paye, paye_prime = annualiser(
        lambda x: max(bareme(x, [(srcop, 20), (None, 40)]) - credits, ZERO), p.mensuel, p.prime)
    u, u_prime = annualiser(lambda x: usc(x, o.usc_reduit), p.mensuel, p.prime)
    p.impot(_g("PAYE"), paye + paye_prime, p.base)
    p.impot(_g("USC"), u + u_prime, p.base)
