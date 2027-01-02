# -*- coding: utf-8 -*-
"""
Bulgarie — самоосигуряващо се лице : profession libérale (frais forfaitaires) ou едноличен търговец (ЕТ).

Sources (consultées le 2 janvier 2027) :
  • base de cotisation de 660 € à 2 400 € par mois ; 27,8 %, ou 31,3 % avec maladie et maternité — osigurovki.bg, spravkite.bg, suma.bg ;
  • frais forfaitaires 25 % (professions libérales), 40 % (droits d'auteur, avocats), 60 % (agriculteurs) ; impôt 10 %, 15 % pour un ЕТ ;
    régularisation annuelle sur le revenu réel — balance.bg.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, q, ZERO

CODE = "BG"
REGIME = _("Самоосигуряващо се лице – свободна професия ou ЕТ")
LIVRES = _("Profession libérale : registre des recettes et factures. ЕТ : comptabilité selon le Закон за счетоводството. Déclaration annuelle (чл. 50 ЗДДФЛ).")
SOURCES = [
    ("Osigurovki.bg – Самоосигуряващо се лице 2027", "https://osigurovki.bg/osigurovki-samoosiguryavashtase-litse-2026/"),
    ("Balance.bg – Осигуровки и нормативно признати разходи", "https://balance.bg/article/osigurovki-za-samoosiguryavashto-se-lice/"),
]

BAREMES = {2027: [
    Param("base_min", _("Base mensuelle minimale"), "660", "montant"),
    Param("base_max", _("Base mensuelle maximale"), "2400", "montant"),
    Param("taux", _("Cotisations sans maladie-maternité"), "27.8", "%"),
    Param("taux_ozm", _("Cotisations avec maladie-maternité"), "31.3", "%"),
    Param("impot", _("Impôt – profession libérale"), "10", "%"),
    Param("impot_et", _("Impôt – ЕТ"), "15", "%"),
]}

OPTIONS = [
    Option("frais", _("Statut et frais"), "choix", "25",
           [("25", _("Profession libérale – frais de 25 %")), ("40", _("Droits d'auteur, avocats – frais de 40 %")),
            ("60", _("Agriculteur – frais de 60 %")), ("ET", _("ЕТ – frais réels"))]),
    Option("ozm", _("Assurance maladie et maternité (ОЗМ)"), "bool", False),
]


def seuil(b, o):
    return None


def estimer(res, o, b, annee, devise):
    c = Calcul()
    recettes, benefice = res["produits"], res["benefice"]
    et = o["frais"] == "ET"
    s = c.section(_g("Revenu avant cotisations"))
    if et:
        revenu = max(benefice, ZERO)
    else:
        frais = q(recettes * d(o["frais"]) / 100)
        c.ligne(s, _g("Recettes"), recettes)
        c.ligne(s, _g("Frais forfaitaires (%(t)s %%)") % {"t": o["frais"]}, frais, signe="−")
        revenu = recettes - frais
    c.ligne(s, _g("Revenu avant cotisations"), revenu, gras=True)

    s = c.section(_g("Cotisations sociales"))
    base = q(min(max(revenu / 12, b.n("base_min")), b.n("base_max")))
    c.ligne(s, _g("Base mensuelle (de %(a)s à %(z)s)") % {"a": mt(b.base_min, devise), "z": mt(b.base_max, devise)}, base)
    taux = b.taux_ozm if o["ozm"] else b.taux
    cot = q(base * d(taux) / 100) * 12
    c.ligne(s, _g("Cotisations (%(t)s %%)") % {"t": pct(taux)}, cot, gras=True)

    s = c.section(_g("Impôt"))
    imposable = max(revenu - cot, ZERO)
    c.ligne(s, _g("Revenu imposable"), imposable, gras=True)
    t = b.impot_et if et else b.impot
    impot = q(imposable * d(t) / 100)
    c.ligne(s, _g("Impôt (%(t)s %%)") % {"t": pct(t)}, impot, gras=True)
    if not et:
        c.notes.append(_g("Les frais réels ne comptent pas dans le calcul, mais ils réduisent le montant qui vous reste."))
    c.notes.append(_g("Année complète, cotisations définitives sur le revenu de l'année. Non calculés : патентен данък, dispense des pensionnés et des salariés déjà "
                      "au plafond, abattements pour enfants."))
    return {"calcul": c, "cotisations": cot, "impot": impot, "net": q(benefice - cot - impot), "base": revenu,
            "base_libelle": _g("Revenu avant cotisations")}
