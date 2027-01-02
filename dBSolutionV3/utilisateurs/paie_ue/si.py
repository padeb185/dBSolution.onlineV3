# -*- coding: utf-8 -*-
"""
Slovénie — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • salarié 23,10 % (15,50 + 6,36 + 0,14 + 0,10 + 1,00), employeur 17,10 % (8,85 + 6,56 + 0,06 + 0,10 + 0,53 + 1,00), OZP
    39,36 € par mois jusqu'en février 2027 — zaposlitev.info, karlion.si ;
  • barème 16 / 26 / 33 / 39 / 50 %, splošna olajšava 5 897,54 € — moj-racun.si ; supplément jusqu'à 18 872,12 € de
    revenu (22 129,21 − 1,17259 × revenu) ;
  • salaire minimum : 1 481,88 € (2026) ; celui de 2027 est publié au plus tard le 31 janvier — javnipodatki.si.
Contrôle (izracunplace.si) : 2 000 € → net 1 322,83 € ; 4 000 € → 2 459,96 € ; 1 536,71 € → env. 1 045 € (karlion.si).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, annualiser, bareme

CODE, ANNEE = "SI", 2027
HEURES_MOIS_TEMPS_PLEIN = "174"
MINIMUM_HORAIRE = "8.52"                 # 1 481,88 € / 174 heures (2026)
CONGES = "20"
LESTVICA = [("10326.59", 16), ("30372.32", 26), ("60744.64", 33), ("87472.28", 39), (None, 50)]
OZP = D("39.36")

OPTIONS = [
    Option("glavni", _("Employeur principal (olajšave appliquées)"), "bool", True),
    Option("olajsave", _("Olajšave pour personnes à charge et autres (par mois)"), "decimal", "0",
           aide=_("Montant mensuel déclaré par le salarié (enfants, moins de 29 ans, invalidité).")),
    Option("ozp", _("OZP retenu par cet employeur"), "bool", True),
]

REGLES = {
    "libelle_impot": _("Akontacija dohodnine"),
    "libelle_cotisations": _("Prispevki delojemalca et OZP"),
    "libelle_cotisations_patronales": _("Prispevki delodajalca"),
    "impot": (_("Akontacija dohodnine (FURS)"), _("Déclaration REK-O et paiement le jour de la paie, au plus tard le 18 "
                                                  "du mois suivant."), "j18_mois_suivant", "mois"),
    "social": (_("Prispevki za socialno varnost (FURS)"), _("Payés avec l'impôt, au plus tard le 18 du mois suivant."),
               "j18_mois_suivant", "mois"),
    "conseil": _("računovodja"),
    "note": _("Paie slovène 2027 : prispevki, OZP et akontacija dohodnine. Le salaire minimum de 2027 n'est pas encore "
              "publié (celui de 2026 est contrôlé) et l'OZP change en mars. Base minimale de cotisation, regres, "
              "indemnités de repas et de trajet non gérés."),
}


def olajsava(revenu_an):
    """Splošna olajšava annuelle, supplément des bas revenus compris."""
    supplement = max(D("22129.21") - D("1.17259") * revenu_an, ZERO) if revenu_an <= D("18872.12") else ZERO
    return D("5897.54") + supplement


def calculer(p):
    o = p.o
    prispevki = ZERO
    for libelle, sal, pat in ((_g("Pokojninsko in invalidsko zavarovanje"), "15.50", "8.85"),
                              (_g("Zdravstveno zavarovanje"), "6.36", "6.56"),
                              (_g("Zavarovanje za brezposelnost"), "0.14", "0.06"),
                              (_g("Starševsko varstvo"), "0.10", "0.10"),
                              (_g("Dolgotrajna oskrba"), "1.00", "1.00")):
        prispevki += p.sal(libelle, p.base, sal, org="furs")
        p.pat(libelle, p.base, pat, org="furs")
    p.pat(_g("Poškodbe pri delu"), p.base, "0.53", org="furs")
    ozp = p.sal(_g("Obvezni zdravstveni prispevek (OZP)"), montant=min(OZP, p.base - prispevki), org="furs") if o.ozp else ZERO
    p.imposable = p.base - prispevki - ozp
    part = p.mensuel / p.base if p.base else D("1")
    mensuel = p.mensuel - prispevki * part - ozp
    reduction = (olajsava(p.mensuel * 12) + (o.olajsave or ZERO) * 12) if o.glavni else ZERO
    impot, prime = annualiser(lambda x: bareme(max(x - reduction, ZERO), LESTVICA), mensuel,
                              p.prime - prispevki * (1 - part))
    p.impot(_g("Akontacija dohodnine"), impot, mensuel)
    p.impot(_g("Akontacija dohodnine sur la prime"), prime)
