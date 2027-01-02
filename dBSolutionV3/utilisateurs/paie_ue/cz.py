# -*- coding: utf-8 -*-
"""
Tchéquie — paie 2027 (pracovní poměr, montants en CZK).

Sources (consultées le 2 janvier 2027) :
  • salaire minimum 24 900 Kč (148,30 Kč par heure) ; social 7,1 % et 24,8 %, santé 4,5 % et 9 %, plafond social annuel
    2 479 824 Kč ; avance d'impôt 15 %, 23 % au-delà de 154 989 Kč par mois ; slevy 2 570 Kč, étudiant 335 Kč, enfants
    1 267 / 1 860 / 2 320 Kč — tovarnik.cz, prevedeno.cz, uctovani.net, cistamzda2027.cz ;
  • arrondis et bonus (revenu de 12 450 Kč au moins, bonus de 50 Kč au moins) — pteurope.cz.
Contrôle (pteurope.cz) : 24 900 → 20 846, 45 000 → 35 600, 160 000 → 119 609 Kč ; trois enfants et 45 000 → 41 047 Kč.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, multiple

CODE, ANNEE = "CZ", 2027
HEURES_MOIS_TEMPS_PLEIN = "168"
MINIMUM_HORAIRE = "148.30"
CONGES = "20"
PLAFOND_SOCIAL, SEUIL_23 = D("2479824"), D("154989")
ENFANTS = (D("1267"), D("1860"), D("2320"))

OPTIONS = [
    Option("prohlaseni", _("Déclaration signée (prohlášení poplatníka) : réductions appliquées"), "bool", True),
    Option("etudiant", _("Étudiant (335 Kč)"), "bool", False),
    Option("autres_slevy", _("Autres réductions (invalidité, ZTP/P, par mois)"), "decimal", "0"),
    Option("assurance", _("Assurance légale de responsabilité de l'employeur (‰)"), "decimal", "0",
           aide=_("Taux de votre activité, payé chaque trimestre à l'assureur.")),
]

REGLES = {
    "libelle_impot": _("Záloha na daň"),
    "libelle_cotisations": _("Sociální a zdravotní pojištění (zaměstnanec)"),
    "libelle_cotisations_patronales": _("Sociální a zdravotní pojištění (zaměstnavatel)"),
    "impot": (_("Záloha na daň z příjmů (finanční úřad)"), _("Versement au plus tard le 20 du mois suivant."),
              "j20_mois_suivant", "mois"),
    "social": (_("ČSSZ et caisse de santé"), _("Paiement au plus tard le 20 du mois suivant."), "j20_mois_suivant", "mois"),
    "organismes": {"cssz": _("ČSSZ – sociální pojištění"), "sante": _("Caisse de santé – zdravotní pojištění"),
                   "assurance": _("Assurance légale de responsabilité")},
    "conseil": _("mzdová účetní"),
    "note": _("Paie tchèque 2027 en CZK : assurance sociale et santé, avance d'impôt, réductions et bonus pour enfants. "
              "Contrats DPP et DPČ et complément de santé sous le salaire minimum non gérés."),
}


def haut(x, pas=1):
    return multiple(x, pas, "haut")


def calculer(p):
    o = p.o
    cumul = D((p.cumul or {}).get("brut"))
    social = min(p.base, max(PLAFOND_SOCIAL - cumul, ZERO))
    p.sal(_g("Sociální pojištění"), social, "7.1", haut(social * D("0.071")), org="cssz")
    sante = p.sal(_g("Zdravotní pojištění"), p.base, "4.5", haut(p.base * D("0.045")), org="sante")
    p.pat(_g("Sociální pojištění"), social, "24.8", haut(social * D("0.248")), org="cssz")
    p.pat(_g("Zdravotní pojištění"), p.base, "9", haut(p.base * D("0.135")) - sante, org="sante")
    p.pat(_g("Assurance légale de responsabilité"), p.base, (o.assurance or ZERO) / 10, org="assurance", compte="459000")

    p.imposable = haut(p.base, 100)
    impot = haut(min(p.imposable, SEUIL_23) * D("0.15") + max(p.imposable - SEUIL_23, ZERO) * D("0.23"))
    if not o.prohlaseni:
        p.impot(_g("Záloha na daň (sans réductions)"), impot, p.imposable)
        return
    reductions = 2570 + (335 if o.etudiant else 0) + (o.autres_slevy or ZERO)
    impot = max(impot - reductions, ZERO)
    enfants = sum((ENFANTS[min(i, 2)] for i in range(p.enfants)), ZERO)
    p.impot(_g("Záloha na daň après réductions"), max(impot - enfants, ZERO), p.imposable)
    bonus = enfants - impot
    if bonus >= 50 and p.base >= 12450:
        p.impot(_g("Daňový bonus pour enfants"), -bonus)
