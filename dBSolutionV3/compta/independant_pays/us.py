# -*- coding: utf-8 -*-
"""
États-Unis — sole proprietor (Schedule C) : self-employment tax, impôt fédéral, retraite et assurance santé des
indépendants, child tax credit, impôt sur le revenu de l'État, acomptes trimestriels.

Sources (consultées en décembre 2026) :
  • tranches et standard deduction 2026 (Rev. Proc. 2025-32, One Big Beautiful Bill) : célibataire 10 % jusqu'à
    12 400 $, 12 % jusqu'à 50 400 $, 22 % jusqu'à 105 700 $, 24 % jusqu'à 201 775 $, 32 % jusqu'à 256 225 $, 35 %
    jusqu'à 640 600 $, 37 % au-delà (couple : 24 800 / 100 800 / 211 400 / 403 550 / 512 450 / 768 700 $) ;
    standard deduction 16 100 $ / 32 200 $ — irs.gov (IR-2025-103), KPMG ;
  • self-employment tax : 92,35 % du bénéfice net, 12,4 % (OASDI) jusqu'au wage base 2026 de 184 500 $, 2,9 %
    (Medicare) sans plafond, + 0,9 % au-delà de 200 000 $ / 250 000 $ ; moitié déductible — ssa.gov ;
  • déduction QBI (section 199A) : 20 %, sans limitation sous 201 750 $ / 403 500 $ de revenu imposable en 2026 —
    Rev. Proc. 2025-32, Spidell, CRS IF13321 ;
  • retraite 2026 : elective deferral 401(k) 24 500 $, plafond des cotisations à un plan à cotisations définies
    (SEP-IRA, Solo 401(k)) 72 000 $ ; pour un indépendant, cotisation « employeur » de 20 % du bénéfice diminué de
    la moitié de la self-employment tax (25 % de la rémunération) — IRS IR-2025-111, Notice 2025-67, Pub. 560 ;
  • self-employed health insurance deduction (Form 7206), limitée au bénéfice — IRS ;
  • child tax credit 2026 : 2 200 $ par enfant de moins de 17 ans, dont 1 700 $ remboursables (15 % des revenus
    d'activité au-delà de 2 500 $), réduit de 50 $ par tranche de 1 000 $ d'AGI au-delà de 200 000 $ / 400 000 $ —
    IRS, Tax Policy Center, Kiplinger ;
  • impôt de l'État 2026 : 8 États sans impôt sur le revenu ; taux uniques et déductions des États à flat tax —
    Tax Foundation, « State Individual Income Tax Rates and Brackets, 2026 ».
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from core.etats_us import ETATS_US, nom_etat

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "US"
REGIME = _("Sole proprietor – Schedule C (Form 1040)")
LIVRES = _("Registre des recettes et des dépenses (cash ou accrual method), justificatifs des frais, registre "
           "des immobilisations (Form 4562) ; acomptes trimestriels (Form 1040-ES) aux 15 avril, 15 juin, "
           "15 septembre et 15 janvier. Pièces à conserver au moins trois ans (sept ans dans certains cas).")
SOURCES = [
    ("IRS – Tax inflation adjustments for tax year 2026", "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill"),
    ("SSA – Contribution and benefit base", "https://www.ssa.gov/oact/cola/cbb.html"),
    ("IRS – Rev. Proc. 2025-32", "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf"),
    ("IRS – Self-employment tax", "https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes"),
    ("IRS – 401(k) limit increases to $24,500 for 2026 (IR-2025-111)", "https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500"),
    ("IRS – Publication 560 (retirement plans for small business)", "https://www.irs.gov/publications/p560"),
    ("Tax Policy Center – Child tax credit", "https://taxpolicycenter.org/briefing-book/what-child-tax-credit"),
    ("Tax Foundation – State income tax rates 2026", "https://taxfoundation.org/data/all/state/state-income-tax-rates-2026/"),
]

_S = [12400, 50400, 105700, 201775, 256225, 640600]
_M = [24800, 100800, 211400, 403550, 512450, 768700]
_T = [10, 12, 22, 24, 32, 35, 37]

# Impôt de l'État 2026 (Tax Foundation) : États sans impôt sur le revenu, et États à taux unique :
# (taux %, déduction ou exemption personnelle d'un célibataire, doublée pour un couple – approximation)
ETATS_SANS_IMPOT = {"AK", "FL", "NV", "NH", "SD", "TN", "TX", "WY", "WA"}
ETATS_FLAT = {
    "AZ": ("2.5", "8350"), "CO": ("4.4", "16100"), "GA": ("5.19", "12000"), "ID": ("5.3", "16100"),
    "IL": ("4.95", "2925"), "IN": ("2.95", "1000"), "IA": ("3.8", "16100"), "KY": ("3.5", "3360"),
    "LA": ("3.0", "12875"), "MI": ("4.25", "5900"), "NC": ("3.99", "12750"), "PA": ("3.07", "0"),
}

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
    Param("retraite_pct", _("Cotisation employeur SEP / Solo 401(k) (part du bénéfice net)"), "20", "%"),
    Param("dc_limit", _("Plafond annuel des cotisations (plan à cotisations définies)"), "72000", "montant"),
    Param("deferral", _("Solo 401(k) – elective deferral"), "24500", "montant"),
    Param("ctc", _("Child tax credit par enfant"), "2200", "montant"),
    Param("actc", _("Part remboursable du child tax credit par enfant"), "1700", "montant"),
    Param("ctc_seuil_single", _("Child tax credit – début de la réduction (célibataire)"), "200000", "montant"),
    Param("ctc_seuil_mfj", _("Child tax credit – début de la réduction (couple)"), "400000", "montant"),
]}

OPTIONS = [
    Option("statut", _("Filing status"), "choix", "single",
           [("single", _("Single")), ("mfj", _("Married filing jointly"))]),
    Option("salaires_conjoint", _("Salaires et autres revenus du foyer (W-2…)"), "decimal", "0"),
    Option("enfants", _("Enfants de moins de 17 ans (child tax credit)"), "entier", 0),
    Option("retraite", _("Plan de retraite de l'indépendant"), "choix", "AUCUN",
           [("AUCUN", _("Aucun")), ("SEP", _("SEP-IRA")), ("SOLO", _("Solo 401(k)"))]),
    Option("retraite_montant", _("Cotisation de retraite souhaitée (plafonnée au maximum autorisé)"), "decimal", "0"),
    Option("sante", _("Primes d'assurance santé de l'indépendant et de sa famille"), "decimal", "0"),
    Option("etat", _("État de résidence fiscale"), "choix", "",
           [("", _("État de la société (fiche société)"))] + list(ETATS_US)),
    Option("taux_etat", _("Impôt de l'État : taux moyen estimé (%) pour les États à barème progressif"), "decimal", "0"),
]


def seuil(b, o):
    return None


def etat_retenu(o):
    if o.get("etat"):
        return o["etat"]
    try:
        from core.pays import etat_societe
        return etat_societe() or ""
    except Exception:
        return ""


def max_retraite(o, base_nette, b):
    """Cotisation maximale SEP-IRA / Solo 401(k) : 20 % du bénéfice net (+ deferral pour le Solo 401(k)), plafonnée."""
    if o["retraite"] == "AUCUN" or base_nette <= 0:
        return ZERO
    employeur = q(base_nette * b.n("retraite_pct") / 100)
    if o["retraite"] == "SOLO":
        return min(employeur + min(b.n("deferral"), base_nette - employeur), b.n("dc_limit"), base_nette)
    return min(employeur, b.n("dc_limit"))


def child_tax_credit(enfants, agi, impot, revenu_activite, couple, b):
    """(crédit non remboursable imputé, part remboursable) du child tax credit."""
    if enfants <= 0:
        return ZERO, ZERO
    seuil_ctc = b.n("ctc_seuil_mfj" if couple else "ctc_seuil_single")
    depassement = max(agi - seuil_ctc, ZERO)
    reduction = (depassement / 1000).to_integral_value(rounding="ROUND_CEILING") * 50
    credit = max(b.n("ctc") * enfants - reduction, ZERO)
    impute = min(credit, impot)
    rembours = min(credit - impute, b.n("actc") * enfants, max(revenu_activite - 2500, ZERO) * d("0.15"))
    return q(impute), q(max(rembours, ZERO))


def estimer(res, o, b, annee, devise):
    c = Calcul()
    couple = o["statut"] == "mfj"
    profit = res["benefice"]
    p = max(profit, ZERO)
    s = c.section(_g("Self-employment tax (Schedule SE)"))
    nese = q(p * b.n("se_base") / 100)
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

    demi = q((ss + med) / 2)
    base_nette = max(p - demi, ZERO)
    retraite = ZERO
    if o["retraite"] != "AUCUN":
        s = c.section(_g("Retraite de l'indépendant"))
        maxi = max_retraite(o, base_nette, b)
        retraite = min(d(o["retraite_montant"] or 0), maxi)
        c.ligne(s, _g("Cotisation maximale %(p)s (plafond %(m)s)") % {"p": "SEP-IRA" if o["retraite"] == "SEP" else "Solo 401(k)",
                                                                          "m": mt(b.dc_limit, devise)}, maxi)
        c.ligne(s, _g("Cotisation retenue (déductible)"), retraite, gras=True)
    sante = min(d(o["sante"] or 0), max(base_nette - retraite, ZERO))

    s = c.section(_g("Federal income tax (Form 1040)"))
    autres = d(o["salaires_conjoint"] or 0)
    agi = p - demi - retraite - sante + autres
    c.ligne(s, _g("Bénéfice Schedule C"), profit)
    c.ligne(s, _g("Moitié déductible de la self-employment tax"), demi, signe="−")
    if retraite:
        c.ligne(s, _g("Cotisation de retraite"), retraite, signe="−")
    if sante:
        c.ligne(s, _g("Self-employed health insurance deduction"), sante, signe="−")
    if autres:
        c.ligne(s, _g("Autres revenus du foyer"), autres, signe="+")
    c.ligne(s, _g("Adjusted gross income"), agi, gras=True)
    std = b.n("std_mfj" if couple else "std_single")
    avant_qbi = max(agi - std, ZERO)
    c.ligne(s, _g("Standard deduction"), std, signe="−")
    qbi = q(min(max(p - demi - retraite - sante, ZERO), avant_qbi) * b.n("qbi") / 100)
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
    enfants = int(o.get("enfants") or 0)
    impute, rembours = child_tax_credit(enfants, agi, fed, base_nette + autres, couple, b)
    if enfants:
        c.ligne(s, _g("Child tax credit (%(n)s enfant(s))") % {"n": enfants}, impute, signe="−")
        if rembours:
            c.ligne(s, _g("Additional child tax credit (remboursable)"), rembours, signe="−")
    fed_net = fed - impute - rembours
    impot_fed = q(fed_net * p / (p + autres)) if autres and p > 0 else fed_net
    if autres:
        c.ligne(s, _g("Impôt fédéral du foyer"), fed_net)
        c.ligne(s, _g("Part due à l'activité (au prorata)"), impot_fed, gras=True)
    else:
        c.ligne(s, _g("Impôt fédéral net"), impot_fed, gras=True)

    s = c.section(_g("Impôt sur le revenu de l'État"))
    code = etat_retenu(o)
    base_etat = max(p - demi - retraite - sante, ZERO)
    if code in ETATS_SANS_IMPOT:
        etat = ZERO
        c.ligne(s, _g("%(e)s : pas d'impôt sur le revenu des personnes physiques") % {"e": nom_etat(code)}, ZERO)
    elif code in ETATS_FLAT:
        taux, ded = ETATS_FLAT[code]
        deduction = d(ded) * (2 if couple else 1)
        etat = q(max(base_etat - deduction, ZERO) * d(taux) / 100)
        c.ligne(s, _g("%(e)s : taux unique de %(t)s %% après déduction de %(d)s") % {
            "e": nom_etat(code), "t": pct(taux), "d": mt(deduction, devise)}, etat)
        c.notes.append(_g("Impôt de l'État à taux unique : base approchée (revenu fédéral de l'activité moins la "
                          "déduction de l'État, doublée pour un couple) ; impôts de comté ou de ville (Indiana, "
                          "Michigan, Pennsylvanie…) non calculés."))
    else:
        etat = q(base_etat * d(o["taux_etat"] or 0) / 100)
        if etat:
            c.ligne(s, _g("%(e)s : taux moyen saisi %(t)s %%") % {"e": nom_etat(code) or _g("État"), "t": pct(o["taux_etat"])}, etat)
        else:
            c.ligne(s, _g("%(e)s : barème progressif, taux moyen non saisi – non calculé")
                    % {"e": nom_etat(code) or _g("État non renseigné")}, None)

    impot = impot_fed + etat
    s = c.section(_g("Acomptes trimestriels (Form 1040-ES)"))
    c.ligne(s, _g("Acompte fédéral par trimestre (self-employment tax et impôt fédéral) ÷ 4"),
            q(max(se_tax + impot_fed, ZERO) / 4))
    c.notes.append(_g("Non calculés : EITC et autres crédits, itemized deductions, IRA personnelle, HSA, impôts locaux. "
                      "Pour éviter la pénalité, les acomptes doivent couvrir 90 % de l'impôt de l'année ou 100 % "
                      "(110 % au-delà de 150 000 $ d'AGI) de celui de l'année précédente."))
    return {"calcul": c, "cotisations": se_tax, "impot": impot, "net": q(profit - se_tax - impot), "base": profit,
            "base_libelle": _g("Net profit (Schedule C)")}
