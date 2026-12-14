# -*- coding: utf-8 -*-
"""
États-Unis — sole proprietor (Schedule C), impôt fédéral.

Sources (consultées en décembre 2026) :
  • tranches et standard deduction 2026 (Rev. Proc. 2025-32, One Big Beautiful Bill) : célibataire 10 % jusqu'à
    12 400 $, 12 % jusqu'à 50 400 $, 22 % jusqu'à 105 700 $, 24 % jusqu'à 201 775 $, 32 % jusqu'à 256 225 $, 35 %
    jusqu'à 640 600 $, 37 % au-delà (couple : 24 800 / 100 800 / 211 400 / 403 550 / 512 450 / 768 700 $) ;
    standard deduction 16 100 $ / 32 200 $ — irs.gov (IR-2025-103), KPMG ;
  • self-employment tax : 92,35 % du bénéfice net, 12,4 % (OASDI) jusqu'au wage base 2026 de 184 500 $, 2,9 %
    (Medicare) sans plafond, + 0,9 % au-delà de 200 000 $ / 250 000 $ ; moitié déductible — ssa.gov ;
  • déduction QBI (section 199A) : 20 %, sans limitation sous 201 750 $ / 403 500 $ de revenu imposable en 2026 —
    Rev. Proc. 2025-32, Spidell, CRS IF13321.
L'impôt de l'État se saisit sous forme de taux moyen estimé.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "US"
REGIME = _("Sole proprietor – Schedule C (Form 1040)")
LIVRES = _("Registre des recettes et des dépenses (cash ou accrual method), justificatifs des frais, registre "
           "des immobilisations (Form 4562) ; acomptes trimestriels (Form 1040-ES). Pièces à conserver au moins "
           "trois ans (sept ans dans certains cas).")
SOURCES = [
    ("IRS – Tax inflation adjustments for tax year 2026", "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill"),
    ("SSA – Contribution and benefit base", "https://www.ssa.gov/oact/cola/cbb.html"),
    ("IRS – Rev. Proc. 2025-32", "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf"),
    ("IRS – Self-employment tax", "https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes"),
]

_S = [12400, 50400, 105700, 201775, 256225, 640600]
_M = [24800, 100800, 211400, 403550, 512450, 768700]
_T = [10, 12, 22, 24, 32, 35, 37]

BAREMES = {2026: [Param(f"s{i}", _("Célibataire – fin de la tranche à %(t)s %%") % {"t": _T[i]}, str(v), "montant") for i, v in enumerate(_S)]
           + [Param(f"m{i}", _("Couple – fin de la tranche à %(t)s %%") % {"t": _T[i]}, str(v), "montant") for i, v in enumerate(_M)]
           + [
    Param("std_single", _("Standard deduction – célibataire"), "16100", "montant"),
    Param("std_mfj", _("Standard deduction – couple"), "32200", "montant"),
    Param("se_base", _("Part du bénéfice soumise (net earnings)"), "92.35", "%"),
    Param("oasdi", _("Social Security (OASDI)"), "12.4", "%"),
    Param("wage_base", _("Social Security wage base"), "184500", "montant"),
    Param("medicare", _("Medicare"), "2.9", "%"),
    Param("add_medicare", _("Additional Medicare Tax"), "0.9", "%"),
    Param("add_medicare_single", _("Seuil Additional Medicare – célibataire"), "200000", "montant"),
    Param("add_medicare_mfj", _("Seuil Additional Medicare – couple"), "250000", "montant"),
    Param("qbi", _("Déduction QBI (section 199A)"), "20", "%"),
    Param("qbi_seuil_single", _("Seuil QBI – célibataire"), "201750", "montant"),
    Param("qbi_seuil_mfj", _("Seuil QBI – couple"), "403500", "montant"),
]}

OPTIONS = [
    Option("statut", _("Filing status"), "choix", "single",
           [("single", _("Single")), ("mfj", _("Married filing jointly"))]),
    Option("salaires_conjoint", _("Salaires et autres revenus du foyer (W-2…)"), "decimal", "0"),
    Option("taux_etat", _("Impôt de l'État : taux moyen estimé (%)"), "decimal", "0"),
]


def seuil(b, o):
    return None


def estimer(res, o, b, annee, devise):
    c = Calcul()
    couple = o["statut"] == "mfj"
    profit = res["benefice"]
    s = c.section(_g("Self-employment tax (Schedule SE)"))
    nese = q(max(profit, ZERO) * b.n("se_base") / 100)
    c.ligne(s, _g("Net earnings from self-employment (%(t)s %% du bénéfice)") % {"t": pct(b.se_base)}, nese)
    ss = q(min(nese, b.n("wage_base")) * b.n("oasdi") / 100)
    med = q(nese * b.n("medicare") / 100)
    c.ligne(s, _g("Social Security (%(t)s %% jusqu'à %(m)s)") % {"t": pct(b.oasdi), "m": mt(b.wage_base, devise)}, ss)
    c.ligne(s, _g("Medicare (%(t)s %%)") % {"t": pct(b.medicare)}, med)
    seuil_med = b.n("add_medicare_mfj" if couple else "add_medicare_single")
    add = q(max(nese - seuil_med, ZERO) * b.n("add_medicare") / 100)
    if add:
        c.ligne(s, _g("Additional Medicare Tax (%(t)s %%)") % {"t": pct(b.add_medicare)}, add)
    se_tax = ss + med + add
    c.ligne(s, _g("Total self-employment tax"), se_tax, gras=True)

    s = c.section(_g("Federal income tax (Form 1040)"))
    demi = q((ss + med) / 2)
    autres = d(o["salaires_conjoint"])
    agi = max(profit, ZERO) - demi + autres
    c.ligne(s, _g("Bénéfice Schedule C"), profit)
    c.ligne(s, _g("Moitié déductible de la self-employment tax"), demi, signe="−")
    if autres:
        c.ligne(s, _g("Autres revenus du foyer"), autres, signe="+")
    c.ligne(s, _g("Adjusted gross income"), agi, gras=True)
    std = b.n("std_mfj" if couple else "std_single")
    avant_qbi = max(agi - std, ZERO)
    c.ligne(s, _g("Standard deduction"), std, signe="−")
    qbi = q(min(max(profit - demi, ZERO), avant_qbi) * b.n("qbi") / 100)
    c.ligne(s, _g("Déduction QBI (%(t)s %%)") % {"t": pct(b.qbi)}, qbi, signe="−")
    seuil_qbi = b.n("qbi_seuil_mfj" if couple else "qbi_seuil_single")
    if avant_qbi > seuil_qbi:
        c.a_verifier.append(_g("Revenu imposable au-delà de %(s)s : la déduction QBI est limitée (W-2 wages, activités "
                               "de services spécifiées) ; montant à vérifier.") % {"s": mt(seuil_qbi, devise)})
    imposable = max(avant_qbi - qbi, ZERO)
    c.ligne(s, _g("Taxable income"), imposable, gras=True)
    pref = "m" if couple else "s"
    tranches = [(b[f"{pref}{i}"], t) for i, t in enumerate(_T[:-1])] + [(None, _T[-1])]
    fed = bareme(imposable, tranches)
    c.ligne(s, _g("Impôt fédéral selon les tranches (10 % à 37 %)"), fed)
    impot_fed = q(fed * max(profit, ZERO) / (max(profit, ZERO) + autres)) if autres and profit > 0 else fed
    if autres:
        c.ligne(s, _g("Part due à l'activité (au prorata)"), impot_fed, gras=True)
    etat = q(max(profit - demi, ZERO) * d(o["taux_etat"] or 0) / 100)
    if etat:
        c.ligne(s, _g("Impôt de l'État (taux moyen saisi %(t)s %%)") % {"t": pct(o["taux_etat"])}, etat)
    c.notes.append(_g("Non calculés : crédits d'impôt (child tax credit, EITC…), itemized deductions, déductions "
                      "pour retraite (SEP-IRA, Solo 401(k)) et assurance santé des indépendants, impôts locaux."))
    impot = impot_fed + etat
    return {"calcul": c, "cotisations": se_tax, "impot": impot, "net": q(profit - se_tax - impot), "base": profit,
            "base_libelle": _g("Net profit (Schedule C)")}
