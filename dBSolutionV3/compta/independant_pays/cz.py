# -*- coding: utf-8 -*-
"""
Tchéquie — OSVČ (živnostník).

Sources (consultées le 2 janvier 2027) :
  • sociální pojištění 29,2 % de 55 % du bénéfice, minimum 5 281 Kč par mois (activité principale), base annuelle maximale
    2 479 824 Kč ; zdravotní pojištění 13,5 % de 50 %, minimum 3 488 Kč — e15.cz, kurzy.cz, dokladbot.cz ;
  • impôt 15 %, 23 % au-delà de 1 859 868 Kč ; sleva na poplatníka 30 840 Kč — ucto.cz, ucetio.cz ; exemples 2027 — osvc.dashboard.cz ;
  • výdajový paušál 80 % (1 600 000 Kč au plus), 60 %, 40 %, 30 % — ucto.cz ; plafonds de 1 200 000, 800 000 et 600 000 Kč : valeurs
    usuelles ;
  • activité secondaire : minimum 1 660 Kč — kurzy.cz ; seuil d'affiliation de 123 992 Kč déduit de la règle 2,4 × salaire moyen.
"""
from decimal import ROUND_CEILING

from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, plancher, q, ZERO

CODE = "CZ"
REGIME = _("OSVČ – daňová evidence ou výdajový paušál")
LIVRES = _("Daňová evidence (recettes, dépenses, patrimoine et dettes), ou seulement les recettes et les créances avec le forfait de frais ; pièces à "
           "conserver trois ans au moins, dix ans pour la TVA.")
SOURCES = [
    ("Kurzy.cz – Zálohy OSVČ 2027", "https://www.kurzy.cz/podnikani/osvc-zalohy-2027/"),
    ("Ucto.cz – Sazby a limity", "https://ucto.cz/sazby-a-limity"),
    ("Kalkulačka OSVČ 2027", "https://osvc.dashboard.cz/"),
]

BAREMES = {2027: [
    Param("social", _("Sociální pojištění"), "29.2", "%"),
    Param("social_part", _("Part du bénéfice soumise au social"), "55", "%"),
    Param("social_min", _("Social – minimum mensuel, activité principale"), "5281", "montant"),
    Param("social_min_sec", _("Social – minimum mensuel, activité secondaire"), "1660", "montant"),
    Param("social_seuil_sec", _("Social – bénéfice minimal, activité secondaire"), "123992", "montant"),
    Param("social_max", _("Social – base annuelle maximale"), "2479824", "montant"),
    Param("sante", _("Zdravotní pojištění"), "13.5", "%"),
    Param("sante_part", _("Part du bénéfice soumise à la santé"), "50", "%"),
    Param("sante_min", _("Santé – minimum mensuel"), "3488", "montant"),
    Param("taux1", _("Impôt – taux de base"), "15", "%"),
    Param("taux2", _("Impôt – taux supérieur"), "23", "%"),
    Param("seuil23", _("Impôt – seuil du taux supérieur"), "1859868", "montant"),
    Param("sleva", _("Sleva na poplatníka"), "30840", "montant"),
    Param("p80", _("Forfait de 80 % – maximum"), "1600000", "montant"),
    Param("p60", _("Forfait de 60 % – maximum"), "1200000", "montant"),
    Param("p40", _("Forfait de 40 % – maximum"), "800000", "montant"),
    Param("p30", _("Forfait de 30 % – maximum"), "600000", "montant"),
]}

OPTIONS = [
    Option("frais", _("Frais déduits"), "choix", "REELS",
           [("REELS", _("Frais réels")), ("80", _("Forfait 80 % (agriculture, métiers artisanaux)")), ("60", _("Forfait 60 % (autres živnosti)")),
            ("40", _("Forfait 40 % (professions libérales)")), ("30", _("Forfait 30 % (location)"))]),
    Option("secondaire", _("Activité secondaire (salarié, étudiant, pensionné…)"), "bool", False),
    Option("autres_reductions", _("Autres réductions d'impôt (slevy)"), "decimal", "0"),
]


def seuil(b, o):
    return None


def _haut(x):
    return d(x).to_integral_value(rounding=ROUND_CEILING)


def estimer(res, o, b, annee, devise):
    c = Calcul()
    recettes, benefice = res["produits"], res["benefice"]
    s = c.section(_g("Bénéfice fiscal"))
    if o["frais"] == "REELS":
        zisk = max(benefice, ZERO)
        c.ligne(s, _g("Bénéfice (frais réels)"), zisk, gras=True)
    else:
        forfait = min(q(recettes * d(o["frais"]) / 100), b.n("p" + o["frais"]))
        zisk = max(recettes - forfait, ZERO)
        c.ligne(s, _g("Recettes"), recettes)
        c.ligne(s, _g("Forfait de frais (%(t)s %%)") % {"t": o["frais"]}, forfait, signe="−")
        c.ligne(s, _g("Bénéfice fiscal"), zisk, gras=True)

    s = c.section(_g("Cotisations sociales"))
    base_s = min(zisk * b.n("social_part") / 100, b.n("social_max"))
    social = _haut(base_s * b.n("social") / 100)
    if o["secondaire"]:
        social = max(social, b.n("social_min_sec") * 12) if zisk >= b.n("social_seuil_sec") else ZERO
    else:
        social = max(social, b.n("social_min") * 12)
    c.ligne(s, _g("Sociální pojištění (%(t)s %% de %(p)s %% du bénéfice)") % {"t": pct(b.social), "p": pct(b.social_part)}, social)
    sante = _haut(zisk * b.n("sante_part") / 100 * b.n("sante") / 100)
    if not o["secondaire"]:
        sante = max(sante, b.n("sante_min") * 12)
    c.ligne(s, _g("Zdravotní pojištění (%(t)s %% de %(p)s %% du bénéfice)") % {"t": pct(b.sante), "p": pct(b.sante_part)}, sante)
    cot = social + sante
    c.ligne(s, _g("Total des cotisations"), cot, gras=True)

    s = c.section(_g("Daň z příjmů"))
    base = plancher(zisk, 100)
    brut = _haut((min(base, b.n("seuil23")) * b.n("taux1") + max(base - b.n("seuil23"), ZERO) * b.n("taux2")) / 100)
    c.ligne(s, _g("Impôt (%(a)s %%, %(b)s %% au-delà de %(m)s)") % {"a": pct(b.taux1), "b": pct(b.taux2), "m": mt(b.seuil23, devise)}, brut)
    c.ligne(s, _g("Sleva na poplatníka"), b.n("sleva"), signe="−")
    if o["autres_reductions"]:
        c.ligne(s, _g("Autres réductions"), o["autres_reductions"], signe="−")
    impot = max(brut - b.n("sleva") - d(o["autres_reductions"]), ZERO)
    c.ligne(s, _g("Impôt total"), impot, gras=True)
    c.notes.append(_g("Les cotisations ne sont pas déductibles du bénéfice fiscal. Non calculés : paušální daň (forfait mensuel unique), nemocenské "
                      "pojištění volontaire, minimum réduit des débutants, bonus pour enfants."))
    return {"calcul": c, "cotisations": q(cot), "impot": q(impot), "net": q(benefice - cot - impot), "base": zisk, "base_libelle": _g("Bénéfice fiscal")}
