# -*- coding: utf-8 -*-
"""
Roumanie — paie 2027 (montants en RON).

Sources (consultées le 2 janvier 2027) :
  • salaire minimum 4 325 lei de janvier à juin (HG 146/2026) ; 4 600 lei au 1er juillet : projet non adopté ;
  • CAS 25 %, CASS 10 %, impôt 10 %, CAM 2,25 % ; somme non imposable de 200 lei (janvier à juin, brut jusqu'à 4 600 lei)
    puis 100 lei (juillet à décembre, jusqu'à 4 800 lei) pour un salaire de base égal au minimum (OUG 54/2026) ;
  • deducere personală 20 / 25 / 30 / 35 / 45 % du salaire minimum selon les personnes à charge, − 0,5 point par 50 lei
    au-dessus du minimum, jusqu'au minimum + 2 000 lei ; 15 % en plus avant 26 ans, 100 lei par enfant scolarisé —
    calculatorsalariunet.ro, desteaptate.ro.
Contrôle : 4 325 → 2 699 lei, 4 500 → 2 710, 5 000 → 2 981, 6 000 → 3 523, 10 000 → 5 850 lei (calculatorsalariunet.ro).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, multiple

CODE, ANNEE = "RO", 2027
HEURES_MOIS_TEMPS_PLEIN = "166.67"
MINIMUM_HORAIRE = "25.95"                # 4 325 lei / 166,67 heures
CONGES = "20"
SALAIRE_MINIMUM = D("4325")

OPTIONS = [
    Option("fonction_base", _("Fonction de base (deducere personală appliquée)"), "bool", True),
    Option("personnes_charge", _("Personnes à charge"), "entier", 0),
    Option("moins_26", _("Moins de 26 ans"), "bool", False),
    Option("enfants_ecole", _("Enfants scolarisés déclarés à cet employeur (100 lei chacun)"), "entier", 0),
    Option("netaxabil", _("Salaire de base égal au minimum : somme non imposable"), "bool", True,
           aide=_("200 lei de janvier à juin, 100 lei de juillet à décembre ; temps plein et fonction de base.")),
]

REGLES = {
    "libelle_impot": _("Impozit pe venitul din salarii"),
    "libelle_cotisations": _("CAS et CASS"),
    "libelle_cotisations_patronales": _("CAM"),
    "impot": (_("Impozit pe salarii (ANAF)"), _("Declarația 112 et paiement au plus tard le 25 du mois suivant."),
              "j25_mois_suivant", "mois"),
    "social": (_("CAS, CASS et CAM (ANAF)"), _("Declarația 112 et paiement au plus tard le 25 du mois suivant."),
               "j25_mois_suivant", "mois"),
    "conseil": _("contabil"),
    "note": _("Paie roumaine 2027 en RON : CAS, CASS, impôt, deducere personală et CAM, arrondis au leu. Salaire minimum de "
              "janvier à juin ; cotisations minimales du temps partiel, CASS de la construction et tichete non gérés."),
}


def leu(x):
    return multiple(x, 1, "proche")


def deducere(brut, personnes=0, moins_26=False, enfants_ecole=0):
    """Deducere personală de base et suppléments."""
    total = D("100") * enfants_ecole
    if brut <= SALAIRE_MINIMUM + 2000:
        taux = D("45") if personnes >= 4 else D("20") + 5 * personnes
        taux -= multiple(max(brut - SALAIRE_MINIMUM, ZERO) / 50, 1, "haut") / 2
        total += SALAIRE_MINIMUM * max(taux, ZERO) / 100
        if moins_26:
            total += SALAIRE_MINIMUM * D("0.15")
    return total


def somme_non_imposable(p):
    semestre1 = (p.annee, p.mois) <= (2027, 6)
    montant, plafond = (D("200"), D("4600")) if semestre1 else (D("100"), D("4800"))
    eligible = p.o.netaxabil and p.o.fonction_base and p.fraction == 1 and abs(p.salaire - SALAIRE_MINIMUM) <= 1 and p.brut <= plafond
    return montant if eligible else ZERO


def calculer(p):
    o = p.o
    exonere = somme_non_imposable(p)
    a = p.base - exonere
    cas = p.sal(_g("CAS (pensie)"), a, "25", leu(a * D("0.25")), org="anaf")
    cass = p.sal(_g("CASS (sănătate)"), a, "10", leu(a * D("0.10")), org="anaf")
    p.pat(_g("CAM"), a, "2.25", leu(a * D("0.0225")), org="anaf")
    d = deducere(p.base, o.personnes_charge, o.moins_26, o.enfants_ecole) if o.fonction_base else ZERO
    p.imposable = max(a - cas - cass - d, ZERO)
    p.impot(_g("Impozit pe venit (deducere %(d)s lei)") % {"d": leu(d)}, leu(p.imposable * D("0.10")), p.imposable, 10)
    if exonere:
        p.info(_g("Somme non imposable comprise dans le brut"), exonere)
