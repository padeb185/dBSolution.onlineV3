# -*- coding: utf-8 -*-
"""
Irlande — sole trader, self-assessment (Form 11).

Sources (consultées le 2 janvier 2027) :
  • Budget 2027, Department of Finance (gov.ie, Tax Policy Changes Book) : standard rate 20 % jusqu'à 46 500 € (personne seule), 40 %
    au-delà ; personal credit et earned income credit 2 125 € chacun ; USC 0,5 % jusqu'à 12 012 €, 2 % jusqu'à 30 300 €, 3 % jusqu'à
    70 044 €, 8 % au-delà, plus 3 % au-delà de 100 000 € pour les indépendants ;
  • PRSI Class S : 4,35 %, puis 4,5 % à partir du 1er octobre 2027, soit 4,3875 % en moyenne ; minimum 650 € ; rien sous 5 000 € de
    revenus — citizensinformation.ie, aftertax.ie. Le tableau officiel du Budget 2027 donne les mêmes montants.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "IE"
REGIME = _("Sole trader – self-assessment (Form 11)")
LIVRES = _("Registre des ventes et des achats, pièces justificatives à conserver six ans ; déclaration et paiement au plus tard le 31 octobre.")
SOURCES = [
    ("Department of Finance – Budget 2027 Tax Policy Changes", "https://assets.gov.ie/static/documents/c6792805/20261012_Budget_2027_Tax_Policy_Changes_Book.pdf"),
    ("Citizens Information – Understanding your tax as a business owner", "https://www.citizensinformation.ie/en/employment/types-of-employment/self-employment/understanding-your-tax-as-a-business-owner/"),
]

BAREMES = {2027: [
    Param("cutoff", _("Standard rate cut-off – personne seule"), "46500", "montant"),
    Param("cutoff_parent", _("Standard rate cut-off – parent seul"), "50500", "montant"),
    Param("cutoff_couple", _("Standard rate cut-off – couple avec un revenu"), "55500", "montant"),
    Param("standard", _("Standard rate"), "20", "%"),
    Param("higher", _("Higher rate"), "40", "%"),
    Param("personal_credit", _("Personal tax credit (doublé pour un couple)"), "2125", "montant"),
    Param("earned_credit", _("Earned income credit"), "2125", "montant"),
    Param("usc_exemption", _("USC – revenu exonéré jusqu'à"), "13000", "montant"),
    Param("usc1", _("USC – limite de la tranche à 0,5 %"), "12012", "montant"),
    Param("usc2", _("USC – limite de la tranche à 2 %"), "30300", "montant"),
    Param("usc3", _("USC – limite de la tranche à 3 %"), "70044", "montant"),
    Param("usc_surcharge", _("USC – surtaxe au-delà de 100 000 €"), "3", "%"),
    Param("prsi", _("PRSI Class S (moyenne de l'année)"), "4.3875", "%"),
    Param("prsi_min", _("PRSI – minimum"), "650", "montant"),
    Param("prsi_seuil", _("PRSI – revenu minimal"), "5000", "montant"),
]}

OPTIONS = [
    Option("situation", _("Situation"), "choix", "SEUL",
           [("SEUL", _("Personne seule")), ("PARENT", _("Parent seul")), ("COUPLE", _("Couple avec un seul revenu"))]),
    Option("autres_credits", _("Autres tax credits"), "decimal", "0", aide=_("Par exemple home carer ou single person child carer.")),
]


def seuil(b, o):
    return None


def usc(revenu, b):
    if revenu <= b.n("usc_exemption"):
        return ZERO
    return q(bareme(revenu, [(b.usc1, "0.5"), (b.usc2, 2), (b.usc3, 3), (None, 8)])
             + max(revenu - 100000, ZERO) * b.n("usc_surcharge") / 100)


def estimer(res, o, b, annee, devise):
    c = Calcul()
    benefice = res["benefice"]
    revenu = max(benefice, ZERO)

    s = c.section(_g("PRSI et USC"))
    prsi = ZERO
    if revenu >= b.n("prsi_seuil"):
        prsi = max(q(revenu * b.n("prsi") / 100), b.n("prsi_min"))
    c.ligne(s, _g("PRSI Class S (%(t)s %%, minimum %(m)s)") % {"t": pct(b.prsi), "m": mt(b.prsi_min, devise)}, prsi)
    charge = usc(revenu, b)
    c.ligne(s, _g("Universal Social Charge"), charge)

    s = c.section(_g("Income tax"))
    cutoff = b.n({"SEUL": "cutoff", "PARENT": "cutoff_parent", "COUPLE": "cutoff_couple"}[o["situation"]])
    brut = q((min(revenu, cutoff) * b.n("standard") + max(revenu - cutoff, ZERO) * b.n("higher")) / 100)
    c.ligne(s, _g("Bénéfice imposable"), revenu, gras=True)
    c.ligne(s, _g("Impôt (%(a)s %% jusqu'à %(m)s, %(b)s %% au-delà)") % {"a": pct(b.standard), "b": pct(b.higher), "m": mt(cutoff, devise)}, brut)
    personnel = b.n("personal_credit") * (2 if o["situation"] == "COUPLE" else 1)
    earned = min(b.n("earned_credit"), q(revenu * b.n("standard") / 100))
    credits = personnel + earned + max(d(o["autres_credits"]), ZERO)
    c.ligne(s, _g("Personal tax credit"), personnel, signe="−")
    c.ligne(s, _g("Earned income credit"), earned, signe="−")
    if o["autres_credits"]:
        c.ligne(s, _g("Autres tax credits"), o["autres_credits"], signe="−")
    it = max(brut - credits, ZERO)
    c.ligne(s, _g("Income tax"), it, gras=True)
    impot = q(it + charge)
    c.notes.append(_g("La USC est comptée avec l'impôt. Non calculés : capital allowances, pension, autres revenus, preliminary tax et "
                      "surcharge pour dépôt tardif."))
    return {"calcul": c, "cotisations": prsi, "impot": impot, "net": q(benefice - prsi - impot), "base": benefice,
            "base_libelle": _g("Bénéfice")}
