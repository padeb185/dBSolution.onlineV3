# -*- coding: utf-8 -*-
"""
Malte — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • Class 1 : 10 % du salaire de base hebdomadaire de chaque côté, 57,43 € par semaine au plus (53,85 € si né avant 1962),
    23,99 € jusqu'à 239,85 € par semaine, une cotisation par lundi du mois ; Maternity Fund 0,30 %, 1,72 € au plus —
    myrent.mt, freemalta.com ;
  • sept barèmes d'impôt de 2027 (0 / 15 / 25 / 35 %) et salaire annuel exonéré jusqu'à 12 985 € — myrent.mt ;
  • salaire minimum 239,85 € par semaine — maltaplan.com ; primes légales de 121,16 € (mars, septembre) et 135,10 €
    (juin, décembre) ; FS5 à la fin du mois suivant — konnektpayroll.com.
Contrôle (myrent.mt) : 2 500 € sur un mois de quatre lundis → impôt 342 €, sécurité sociale 229,72 €, net 1 928,28 €.
"""
import calendar

from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, annualiser, bareme, multiple, r2

CODE, ANNEE = "MT", 2027
HEURES_MOIS_TEMPS_PLEIN = "173.33"
MINIMUM_HORAIRE = "6.00"                 # 239,85 € / 40 heures
CONGES = "24"
TABLES = {"single": (12000, 16000), "married": (15000, 23000), "parent": (13000, 17500), "married1": (20000, 30000),
          "married2": (30000, 41000), "parent1": (16000, 24500), "parent2": (24000, 33500)}
PRIMES = {3: "121.16", 6: "135.10", 9: "121.16", 12: "135.10"}

OPTIONS = [
    Option("bareme", _("Barème d'impôt (FS4)"), "choix", "single", [
        ("single", _("Single")), ("married", _("Married")), ("married1", _("Married, un enfant")),
        ("married2", _("Married, deux enfants ou plus")), ("parent", _("Parent")), ("parent1", _("Parent, un enfant")),
        ("parent2", _("Parent, deux enfants ou plus"))]),
    Option("avant_1962", _("Né avant le 1er janvier 1962"), "bool", False),
    Option("seul_revenu", _("Pas d'autre revenu (exonération jusqu'à 12 985 € par an)"), "bool", True),
    Option("dix_pour_cent", _("Temps partiel : cotisation de 10 % au lieu du montant fixe (demande du salarié)"), "bool", False),
]

REGLES = {
    "libelle_impot": _("FSS (income tax)"),
    "libelle_cotisations": _("Social security (Class 1)"),
    "libelle_cotisations_patronales": _("Social security et Maternity Fund"),
    "impot": (_("FSS (MTCA, FS5)"), _("FS5 et paiement au plus tard le dernier jour ouvrable du mois suivant."),
              "fin_mois_suivant", "mois"),
    "social": (_("Social security et Maternity Fund (MTCA, FS5)"),
               _("Avec l'impôt, au plus tard le dernier jour ouvrable du mois suivant."), "fin_mois_suivant", "mois"),
    "conseil": _("accountant"),
    "note": _("Paie maltaise 2027 : FSS, Class 1 selon le nombre de lundis du mois et Maternity Fund. Les primes légales de "
              "mars, juin, septembre et décembre se saisissent comme prime du mois ; étudiants, moins de 18 ans et heures "
              "supplémentaires à 15 % non gérés."),
}


def lundis(annee, mois):
    return sum(1 for semaine in calendar.monthcalendar(annee, mois) if semaine[0])


def cotisation_hebdo(salaire, avant_1962=False, dix=False):
    if salaire <= D("239.85") and not dix:
        return D("23.99") if salaire > 0 else ZERO
    return r2(min(salaire / 10, D("53.85") if avant_1962 else D("57.43")))


def calculer(p):
    o = p.o
    n = lundis(p.annee, p.mois)
    hebdo = r2(p.contractuel * 12 / 52)           # salaire de base, sans heures supplémentaires ni primes
    c = cotisation_hebdo(hebdo, o.avant_1962, o.dix_pour_cent) * n
    c = min(c, p.brut)
    p.sal(_g("Social security Class 1 (%(n)s lundis)") % {"n": n}, montant=c, org="mtca")
    p.pat(_g("Social security Class 1 (%(n)s lundis)") % {"n": n}, montant=c, org="mtca")
    fonds = min(r2(max(hebdo, D("239.85") if hebdo and not o.dix_pour_cent else hebdo) * D("0.003")), D("1.72"))
    p.pat(_g("Maternity Fund"), montant=fonds * n, org="mtca")
    p.imposable = p.base
    a, b = TABLES[o.bareme]

    def impot(x):
        if o.seul_revenu and x <= 12985:
            return ZERO
        return bareme(x, [(a, 0), (b, 15), (60000, 25), (None, 35)])
    mois, prime = annualiser(impot, p.mensuel, p.prime)
    p.impot(_g("Income tax (FSS)"), multiple(mois + prime, 1, "proche"), p.base)
    if p.mois in PRIMES and not p.prime:
        p.info(_g("Prime légale due ce mois pour un temps plein (à saisir comme prime)"), D(PRIMES[p.mois]))
