# -*- coding: utf-8 -*-
"""
Grèce — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • e-EFKA : salarié 13,37 % puis 12,87 % à partir du 1er avril 2027, employeur 21,79 %, plafond 7 761,94 € par mois —
    misthos2027.gr, dnews.gr ;
  • barème 2026-2027 (loi 5246/2025) 9 / 20 / 26 / 34 / 39 / 44 %, taux réduits selon les enfants et l'âge —
    taxrevenue.gr, naftemporiki.gr ; réduction d'impôt 777 / 900 / 1 120 / 1 340 / 1 580 €, moins 20 € par
    1 000 € au-delà de 12 000 € ;
  • salaire minimum 920 € par mois (hausse annoncée au 1er avril 2027, montant à confirmer) — alfavita.gr.
Contrôle (misthos2027.gr, à partir d'avril, 14 salaires) : 1 500 € → 1 170,63 € ; 3 000 € → 2 081,25 € ; 2 enfants et
2 000 € → 1 557,23 €.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, bareme

CODE, ANNEE = "GR", 2027
HEURES_MOIS_TEMPS_PLEIN = "166.67"       # 25 jours × 40 h / 6
MINIMUM_HORAIRE = "5.52"
CONGES = "20"
PLAFOND = D("7761.94")

OPTIONS = [
    Option("age", _("Âge du salarié"), "choix", "31",
           [("31", _("Plus de 30 ans")), ("26", _("26 à 30 ans")), ("25", _("25 ans ou moins"))]),
    Option("salaires", _("Nombre de salaires par an"), "choix", "14", [("12", "12"), ("14", "14")]),
]

REGLES = {
    "libelle_impot": _("Φόρος μισθωτών υπηρεσιών (ΦΜΥ)"),
    "libelle_cotisations": _("Cotisations e-EFKA du salarié"),
    "libelle_cotisations_patronales": _("Cotisations e-EFKA de l'employeur"),
    "impot": (_("ΦΜΥ (AADE)"), _("Déclaration et paiement au plus tard à la fin du deuxième mois qui suit la paie."),
              "fin_2e_mois_suivant", "mois"),
    "social": (_("e-EFKA (ΑΠΔ)"), _("ΑΠΔ et paiement au plus tard le dernier jour du mois suivant."),
               "fin_mois_suivant", "mois"),
    "conseil": _("λογιστής"),
    "note": _("Paie grecque 2027 : cotisations e-EFKA (baisse de 0,5 point au 1er avril), ΦΜΥ selon les enfants et "
              "l'âge, 14 salaires. Les δώρα et l'indemnité de congé se saisissent comme prime du mois. Cotisations "
              "des administrateurs et métiers pénibles (βαρέα) non gérés."),
}


def impot_annuel(revenu, enfants=0, age="31"):
    t1, t2 = D("9"), {0: D("20"), 1: D("18"), 2: D("16"), 3: D("9")}.get(enfants, ZERO)
    t3 = max(D("26") - 2 * enfants, ZERO)
    if enfants >= 4:
        t1 = ZERO
    if age == "25" or enfants == 3:      # trois enfants : exonération jusqu'à 20 000 € à partir de 2027
        t1 = t2 = ZERO
    elif age == "26":
        t2 = min(t2, D("9"))
    impot = bareme(revenu, [(10000, t1), (20000, t2), (30000, t3), (40000, 34), (60000, 39), (None, 44)])
    credit = [777, 900, 1120, 1340, 1580][enfants] if enfants <= 4 else 1580 + 220 * (enfants - 4)
    if enfants < 5:
        credit -= max(revenu - 12000, ZERO) * D("0.02")
    return max(impot - max(D(credit), ZERO), ZERO)


def calculer(p):
    o = p.o
    taux = D("12.87") if (p.annee, p.mois) >= (2027, 4) else D("13.37")
    a = min(p.mensuel, PLAFOND)
    cot = p.sal(_g("e-EFKA"), a, taux, org="efka")
    p.pat(_g("e-EFKA"), a, "21.79", org="efka")
    a2 = min(p.prime, PLAFOND)
    cot2 = p.sal(_g("e-EFKA sur la prime"), a2, taux, org="efka")
    p.pat(_g("e-EFKA sur la prime"), a2, "21.79", org="efka")
    p.imposable = p.base - cot - cot2
    n = int(o.salaires)
    mensuel, prime = p.mensuel - cot, p.prime - cot2
    annuel = mensuel * n
    impot = impot_annuel(annuel, p.enfants, o.age)
    p.impot(_g("ΦΜΥ"), impot / n, mensuel)
    if prime:
        # δώρα et indemnité de congé : déjà compris dans les 14 salaires, sinon impôt marginal
        if n == 14 and prime <= mensuel:
            p.impot(_g("ΦΜΥ sur la prime"), impot * prime / annuel, prime)
        else:
            p.impot(_g("ΦΜΥ sur la prime"), impot_annuel(annuel + prime, p.enfants, o.age) - impot, prime)
