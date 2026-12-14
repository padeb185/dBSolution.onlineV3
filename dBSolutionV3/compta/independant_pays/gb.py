# -*- coding: utf-8 -*-
"""
Royaume-Uni (Angleterre, pays de Galles, Irlande du Nord) — sole trader, Self Assessment.

Sources (consultées en décembre 2026) :
  • personal allowance 12 570 £ (réduite de 1 £ pour 2 £ au-delà de 100 000 £), basic rate 20 % jusqu'à 50 270 £,
    higher rate 40 % jusqu'à 125 140 £, additional rate 45 % — gov.uk, LITRG, Hillier Hopkins rates card 2026/27 ;
  • Class 4 NIC 2026/27 : 6 % de 12 570 £ à 50 270 £, 2 % au-delà ; Class 2 volontaire 3,65 £ par semaine —
    LITRG, FreeAgent ;
  • trading allowance 1 000 £ (ITTOIA 2005, partie 6A).
L'année fiscale court du 6 avril au 5 avril : l'estimation applique les taux 2026/27 au bénéfice de l'exercice.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, q, ZERO

CODE = "GB"
REGIME = _("Sole trader – Self Assessment (cash basis)")
LIVRES = _("Registre des recettes et des dépenses (cash basis par défaut), pièces justificatives ; à partir de "
           "Making Tax Digital for Income Tax, tenue numérique et envois trimestriels au-delà du seuil de revenus. "
           "Pièces à conserver au moins cinq ans après la date limite de la déclaration.")
SOURCES = [
    ("LITRG – Tax and NIC rates and bands", "https://www.litrg.org.uk/tax-guides/tax-basics/what-tax-rates-apply-me"),
    ("GOV.UK – Personal Allowance and basic rate limit 2026-2028", "https://www.gov.uk/government/publications/the-personal-allowance-and-basic-rate-limit-for-income-tax-and-certain-national-insurance-contributions-nics-thresholds-from-6-april-2026-to-5-apr"),
    ("FreeAgent – UK tax rates tracker", "https://www.freeagent.com/rates/national-insurance/"),
]

BAREMES = {2026: [
    Param("personal_allowance", _("Personal allowance"), "12570", "montant"),
    Param("pa_taper", _("Début de la réduction de la personal allowance"), "100000", "montant"),
    Param("basic_band", _("Basic rate band (revenu imposable)"), "37700", "montant"),
    Param("additional_threshold", _("Seuil de l'additional rate"), "125140", "montant"),
    Param("basic_rate", _("Basic rate"), "20", "%"),
    Param("higher_rate", _("Higher rate"), "40", "%"),
    Param("additional_rate", _("Additional rate"), "45", "%"),
    Param("c4_lpl", _("Class 4 – lower profits limit"), "12570", "montant"),
    Param("c4_upl", _("Class 4 – upper profits limit"), "50270", "montant"),
    Param("c4_main", _("Class 4 – taux principal"), "6", "%"),
    Param("c4_add", _("Class 4 – taux au-delà de l'upper limit"), "2", "%"),
    Param("c2_semaine", _("Class 2 volontaire (par semaine)"), "3.65", "montant"),
    Param("trading_allowance", _("Trading allowance"), "1000", "montant"),
]}

OPTIONS = [
    Option("trading_allowance", _("Déduire la trading allowance (1 000 £) au lieu des frais réels"), "bool", False),
    Option("class2", _("Payer la Class 2 volontaire"), "bool", False),
    Option("autres_revenus", _("Autres revenus imposables (salaires…)"), "decimal", "0"),
]


def seuil(b, o):
    return None


def estimer(res, o, b, annee, devise):
    c = Calcul()
    s = c.section(_g("Trading profit"))
    if o["trading_allowance"]:
        profit = max(res["produits"] - b.n("trading_allowance"), ZERO)
        c.ligne(s, _g("Recettes"), res["produits"])
        c.ligne(s, _g("Trading allowance"), min(b.n("trading_allowance"), res["produits"]), signe="−")
    else:
        profit = res["benefice"]
        c.ligne(s, _g("Bénéfice (recettes − frais admis)"), profit)
    c.ligne(s, _g("Trading profit"), profit, gras=True)

    s = c.section(_g("National Insurance"))
    lpl, upl = b.n("c4_lpl"), b.n("c4_upl")
    c4 = q(max(min(profit, upl) - lpl, ZERO) * b.n("c4_main") / 100 + max(profit - upl, ZERO) * b.n("c4_add") / 100)
    c.ligne(s, _g("Class 4 (%(a)s %% de %(l)s à %(u)s, %(b)s %% au-delà)") % {"a": pct(b.c4_main), "b": pct(b.c4_add), "l": mt(lpl, devise), "u": mt(upl, devise)}, c4)
    c2 = q(b.n("c2_semaine") * 52) if o["class2"] else ZERO
    if c2:
        c.ligne(s, _g("Class 2 volontaire (52 semaines)"), c2)
    nic = c4 + c2
    c.ligne(s, _g("Total National Insurance"), nic, gras=True)

    s = c.section(_g("Income Tax"))
    autres = d(o["autres_revenus"])
    revenu = max(profit, ZERO) + autres
    pa = b.n("personal_allowance")
    if revenu > b.n("pa_taper"):
        pa = max(pa - (revenu - b.n("pa_taper")) / 2, ZERO)
    pa = q(pa)
    imposable = max(revenu - pa, ZERO)
    if autres:
        c.ligne(s, _g("Autres revenus"), autres, signe="+")
    c.ligne(s, _g("Personal allowance"), pa, signe="−")
    c.ligne(s, _g("Revenu imposable"), imposable, gras=True)
    band, add = b.n("basic_band"), b.n("additional_threshold")
    it = (min(imposable, band) * b.n("basic_rate") + max(min(imposable, add) - band, ZERO) * b.n("higher_rate")
          + max(imposable - add, ZERO) * b.n("additional_rate")) / 100
    it = q(it)
    c.ligne(s, _g("Income Tax (%(a)s / %(b)s / %(c)s %%)") % {"a": pct(b.basic_rate), "b": pct(b.higher_rate), "c": pct(b.additional_rate)}, it)
    impot = q(it * max(profit, ZERO) / revenu) if autres and revenu > 0 else it
    if autres:
        c.ligne(s, _g("Part due au trading profit (au prorata)"), impot, gras=True)
    c.notes.append(_g("Écosse : taux et tranches propres non appliqués. Non calculés : marriage allowance, "
                      "Gift Aid, pension relief, payments on account (acomptes du 31 janvier et du 31 juillet)."))
    return {"calcul": c, "cotisations": nic, "impot": impot, "net": q(profit - nic - impot), "base": profit,
            "base_libelle": _g("Trading profit")}
