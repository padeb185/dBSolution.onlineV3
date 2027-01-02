# -*- coding: utf-8 -*-
"""
Malte — self-occupied : barèmes progressifs ou activité à temps partiel (TA22).

Sources (consultées le 2 janvier 2027) :
  • sept barèmes de 2027 et cotisations Class 2 de 2027 (15 %, 37,15 € à 86,14 € par semaine, 80,77 € si né avant 1962) — myrent.mt d'après la
    MTCA ; seuil de 910 € — socialsecurity.gov.mt ;
  • TA22 : 10 % jusqu'à 12 000 € de bénéfice ; exemple à 40 000 € — fratch.io.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "MT"
REGIME = _("Self-occupied (Class 2)")
LIVRES = _("Recettes, dépenses, compte de résultat et état des actifs et dettes, à conserver neuf ans ; documents de TVA au moins six ans.")
SOURCES = [
    ("MyRent – Malta Income Tax Calculator 2027 (MTCA)", "https://www.myrent.mt/tax-calculator"),
    ("Fratch – Self-employed in Malta 2027", "https://fratch.io/en/self-employment/malta"),
]
SEMAINES = 52
# limites des tranches à 0 %, 15 % et 25 % ; 35 % au-delà
TABLES = {"single": (12000, 16000, 60000), "married": (15000, 23000, 60000), "parent": (13000, 17500, 60000),
          "married1": (20000, 30000, 60000), "married2": (30000, 41000, 60000), "parent1": (16000, 24500, 60000), "parent2": (24000, 33500, 60000)}

BAREMES = {2027: [
    Param("taux", _("Class 2 – taux"), "15", "%"),
    Param("min", _("Class 2 – minimum par semaine"), "37.15", "montant"),
    Param("max", _("Class 2 – maximum par semaine"), "86.14", "montant"),
    Param("max_1961", _("Class 2 – maximum si né avant 1962"), "80.77", "montant"),
    Param("seuil_c2", _("Class 2 – revenu annuel minimal"), "910", "montant"),
    Param("ta22", _("TA22 – impôt"), "10", "%"),
    Param("ta22_max", _("TA22 – bénéfice maximal"), "12000", "montant"),
]}

OPTIONS = [
    Option("bareme", _("Barème"), "choix", "single", [
        ("single", _("Single")), ("married", _("Married")), ("married1", _("Married, un enfant")), ("married2", _("Married, deux enfants ou plus")),
        ("parent", _("Parent")), ("parent1", _("Parent, un enfant")), ("parent2", _("Parent, deux enfants ou plus"))]),
    Option("avant_1962", _("Né avant 1962"), "bool", False),
    Option("benefice_n1", _("Bénéfice de l'année précédente"), "decimal", None, aide=_("Base des cotisations Class 2. Vide : bénéfice de l'année.")),
    Option("ta22", _("Activité à temps partiel (TA22, impôt de 10 %)"), "bool", False, aide=_("Emploi à temps plein à côté : cotisations Class 1 par l'emploi.")),
]


def seuil(b, o):
    return None


def estimer(res, o, b, annee, devise):
    c = Calcul()
    benefice = res["benefice"]
    avant = max(benefice, ZERO)
    cot = ZERO
    if not o["ta22"]:
        s = c.section(_g("Cotisations Class 2"))
        ref = d(o["benefice_n1"]) if o["benefice_n1"] is not None else avant
        c.ligne(s, _g("Bénéfice de référence"), ref)
        if ref > b.n("seuil_c2"):
            cot = min(max(q(ref * b.n("taux") / 100), b.n("min") * SEMAINES), b.n("max_1961" if o["avant_1962"] else "max") * SEMAINES)
        c.ligne(s, _g("Class 2 (%(t)s %%, minimum et maximum sur 52 semaines)") % {"t": pct(b.taux)}, cot, gras=True)

    s = c.section(_g("Income tax"))
    c.ligne(s, _g("Bénéfice"), avant)
    tranches = list(zip(TABLES[o["bareme"]], (0, 15, 25))) + [(None, 35)]
    if o["ta22"]:
        part = min(avant, b.n("ta22_max"))
        impot = q(part * b.n("ta22") / 100)
        c.ligne(s, _g("Impôt TA22 (%(t)s %% jusqu'à %(m)s)") % {"t": pct(b.ta22), "m": mt(b.ta22_max, devise)}, impot, gras=True)
        if avant > part:
            c.a_verifier.append(_g("Le bénéfice au-delà de %(m)s s'ajoute à vos autres revenus, aux taux ordinaires : il n'est pas calculé ici.") % {"m": mt(b.ta22_max, devise)})
    else:
        impot = bareme(avant, tranches)
        c.ligne(s, _g("Impôt (0 à 35 %)"), impot, gras=True)
    c.notes.append(_g("Les cotisations Class 2 ne sont pas déduites du revenu imposable : aucune source consultée ne confirme cette déduction. Les barèmes avec enfants sont "
                      "publiés, mais leur vote dans la loi reste à vérifier, comme leurs conditions."))
    return {"calcul": c, "cotisations": q(cot), "impot": impot, "net": q(benefice - cot - impot), "base": avant, "base_libelle": _g("Bénéfice")}
