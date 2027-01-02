# -*- coding: utf-8 -*-
"""
Slovaquie — paie 2027 (pracovný pomer).

Sources (consultées le 2 janvier 2027) :
  • salaire minimum 972 € ; salarié 9,4 % (social) et 5 % (santé) ; employeur 25,2 % (dont 0,8 % d'accidents sans plafond)
    et 11 % ; plafond social 17 820 € — autoerp.sk, tomaskost.sk ;
  • impôt 19 / 25 / 30 / 35 % : 3 808,34 / 5 225,39 / 6 494,84 € par mois ; nezdaniteľná časť 516,64 €, réduite d'un tiers
    du dépassement de 2 258,43 € — ako-uctovat.sk, fakturaonline.sk ;
  • daňový bonus 100 € (moins de 15 ans) et 50 € (15 à 18 ans), limité à 29 % de la base pour un enfant, 36 % pour deux —
    fakturaonline.sk. Sa réduction au-delà de 2 430 € de base n'est pas publiée en détail : montant à saisir.
Contrôle : 972 € → net 772,11 €, coût 1 323,85 € ; 1 800 € et deux enfants → 1 546,21 € ; 1 500 € → 1 138,20 €.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, bareme, multiple

CODE, ANNEE = "SK", 2027
HEURES_MOIS_TEMPS_PLEIN = "174"
MINIMUM_HORAIRE = "5.59"                 # 972 € / 174 heures
CONGES = "20"                            # 25 jours à partir de 33 ans ou avec un enfant à charge
PLAFOND = D("17820")
TRANCHES = [("3808.34", 19), ("5225.39", 25), ("6494.84", 30), (None, 35)]
NCZ, NCZ_SEUIL = D("516.64"), D("2258.43")

OPTIONS = [
    Option("vyhlasenie", _("Déclaration signée (vyhlásenie) : nezdaniteľná časť appliquée"), "bool", True),
    Option("zdravotne", _("Salarié handicapé (santé 2,5 % et 5,5 %)"), "bool", False),
    Option("bonus", _("Daňový bonus pour enfants, avant plafond (par mois)"), "decimal", "0",
           aide=_("100 € par enfant de moins de 15 ans, 50 € de 15 à 18 ans ; plus faible si la base dépasse 2 430 € par mois.")),
    Option("plafond_bonus", _("Plafond du bonus (% de la base)"), "decimal", "29",
           aide=_("29 % pour un enfant, 36 % pour deux ; davantage ensuite.")),
]

REGLES = {
    "libelle_impot": _("Preddavok na daň"),
    "libelle_cotisations": _("Odvody zamestnanca"),
    "libelle_cotisations_patronales": _("Odvody zamestnávateľa"),
    "impot": (_("Preddavok na daň (daňový úrad)"),
              _("Paiement dans les cinq jours qui suivent le jour de paie ; prehľad à la fin du mois suivant."),
              "j15_mois_suivant", "mois"),
    "social": (_("Sociálna poisťovňa et caisse de santé"),
               _("Paiement au plus tard le jour de paie convenu (le 8 du mois suivant s'il n'est pas fixé)."),
               "j8_mois_suivant", "mois"),
    "organismes": {"sp": _("Sociálna poisťovňa"), "sante": _("Caisse de santé – zdravotné poistenie")},
    "conseil": _("mzdová účtovníčka"),
    "note": _("Paie slovaque 2027 : odvody, impôt par tranches, nezdaniteľná časť et daňový bonus saisi. Dohody, "
              "contribution de repas et fonds social non gérés."),
}


def calculer(p):
    o = p.o
    a = min(p.base, PLAFOND)
    odvody = ZERO
    for libelle, taux in ((_g("Nemocenské poistenie"), "1.4"), (_g("Starobné poistenie"), "4"),
                          (_g("Invalidné poistenie"), "3"), (_g("Poistenie v nezamestnanosti"), "1")):
        # chaque cotisation est arrondie au cent inférieur
        odvody += p.sal(libelle, a, taux, multiple(a * D(taux) / 100, "0.01"), org="sp")
    odvody += p.sal(_g("Zdravotné poistenie"), p.base, "2.5" if o.zdravotne else "5", org="sante")
    p.pat(_g("Sociálne poistenie"), a, "24.4", org="sp")
    p.pat(_g("Úrazové poistenie"), p.base, "0.8", org="sp")
    p.pat(_g("Zdravotné poistenie"), p.base, "5.5" if o.zdravotne else "11", org="sante")

    base = p.base - odvody
    ncz = max(NCZ - max(base - NCZ_SEUIL, ZERO) / 3, ZERO) if o.vyhlasenie else ZERO
    p.imposable = max(base - ncz, ZERO)
    p.impot(_g("Preddavok na daň"), bareme(p.imposable, TRANCHES), p.imposable)
    if o.bonus:
        p.impot(_g("Daňový bonus pour enfants"), -min(o.bonus, base * (o.plafond_bonus or ZERO) / 100))
