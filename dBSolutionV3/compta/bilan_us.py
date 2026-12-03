"""
États financiers américains (US GAAP) établis à partir des rubriques internes (compta.bilan.comptes_annuels) :

    Balance Sheet (classified)  : current / noncurrent assets, current / long-term liabilities, stockholders' equity
    Income Statement (multi-step) : revenue, cost of revenue, gross profit, operating expenses, operating income,
                                    other income (expense), income before income taxes, income tax expense, net income

Les montants sont ceux du schéma interne : seule la présentation change. Schéma « abrégé » = présentation condensée.
Impôts : estimation de l'impôt fédéral (21 %) et de l'impôt de l'État de la société (barème 2026, core.etats_us),
pour une C corporation ; à remplacer par la provision calculée par le CPA.

Points de divergence avec le droit belge (à revoir par le CPA) :
  • frais d'établissement : passés en charges aux États-Unis (ASC 720-15), ici présentés en « Organization costs » ;
  • plus-values de réévaluation : non admises en US GAAP (coût historique) ;
  • subsides en capital : présentés en produits différés (Deferred government grants) dans le passif non courant ;
  • les éléments non récurrents (pas de « extraordinary items » en US GAAP) restent dans le résultat d'exploitation.
"""
from decimal import Decimal

from .bilan import _ligne

ZERO = Decimal("0.00")


def _s(d, *cles):
    return sum((d.get(k, ZERO) for k in cles), ZERO)


def _postes(ca):
    A, P, R, TR = ca["actif"], ca["passif"], ca["resultat"], ca["totaux_resultat"]
    x = {
        "cash": _s(A, "disponible"),
        "st_invest": _s(A, "placements"),
        "ar": _s(A, "creances_commerciales"),
        "inventory": _s(A, "stocks"),
        "prepaid": _s(A, "autres_creances", "regul_actif"),
        "ppe": _s(A, "terrains_constructions", "installations", "mobilier_roulant", "autres_corporelles", "en_cours"),
        "rou": _s(A, "location_financement"),
        "intangibles": _s(A, "immo_incorporelles"),
        "org_costs": _s(A, "frais_etablissement"),
        "other_assets": _s(A, "immo_financieres", "creances_plus_un_an"),
        "ap": _s(P, "dettes_commerciales"),
        "payroll": _s(P, "dettes_remunerations"),
        "taxes_payable": _s(P, "dettes_impots"),
        "deposits": _s(P, "acomptes_recus"),
        "current_ltd": _s(P, "dettes_echeant"),
        "st_debt": _s(P, "dettes_financieres"),
        "accrued_other": _s(P, "autres_dettes", "regul_passif"),
        "ltd": _s(P, "dettes_plus_un_an"),
        "other_lt": _s(P, "provisions"),
        "grants": _s(P, "subsides"),
        "common": _s(P, "capital"),
        "revaluation": _s(P, "plus_values_reevaluation"),
        "retained": _s(P, "reserves", "resultat_reporte", "resultat_exercice"),
        # Income statement
        "revenue": _s(R, "chiffre_affaires"),
        "cogs": _s(R, "approvisionnements") - _s(R, "variation_en_cours", "production_immobilisee"),
        "salaries": _s(R, "remunerations"),
        "depreciation": _s(R, "amortissements"),
        "sga": _s(R, "services", "reductions_valeur", "provisions_rc", "autres_charges_exploitation"),
        "other_op_income": _s(R, "autres_produits_exploitation"),
        "nonrecurring": _s(R, "charges_non_recurrentes_exploitation") - _s(R, "produits_non_recurrents_exploitation"),
        "fin_income": _s(R, "produits_financiers"),
        "fin_expense": _s(R, "charges_financieres"),
        "income_tax": _s(R, "impots"),
        "transfers": _s(R, "autres_resultat"),
        "net_income": TR["exercice"],
    }
    x["current_assets"] = x["cash"] + x["st_invest"] + x["ar"] + x["inventory"] + x["prepaid"]
    x["noncurrent_assets"] = x["ppe"] + x["rou"] + x["intangibles"] + x["org_costs"] + x["other_assets"]
    x["total_assets"] = x["current_assets"] + x["noncurrent_assets"]
    x["current_liab"] = (x["ap"] + x["payroll"] + x["taxes_payable"] + x["deposits"] + x["current_ltd"]
                         + x["st_debt"] + x["accrued_other"])
    x["lt_liab"] = x["ltd"] + x["other_lt"] + x["grants"]
    x["total_liab"] = x["current_liab"] + x["lt_liab"]
    x["equity"] = x["common"] + x["revaluation"] + x["retained"]
    x["total_le"] = x["total_liab"] + x["equity"]
    x["gross_profit"] = x["revenue"] - x["cogs"]
    x["opex"] = x["salaries"] + x["depreciation"] + x["sga"] + x["nonrecurring"] - x["other_op_income"]
    x["operating_income"] = x["gross_profit"] - x["opex"]
    x["other_net"] = x["fin_income"] - x["fin_expense"]
    x["pretax"] = x["operating_income"] + x["other_net"]
    return x


def presentation_us(ca, cb, schema="COMPLET"):
    """Lignes (exercice N et N-1) : Assets, Liabilities and Stockholders' Equity, Income Statement."""
    n, n1 = _postes(ca), _postes(cb)
    L = lambda lib, k, niveau=2, gras=False: _ligne("", lib, n[k], n1[k], niveau, gras)
    detail = schema != "ABREGE"

    actif = [L("Current assets", "current_assets", 0, True)]
    if detail:
        actif += [L("Cash and cash equivalents", "cash", 1), L("Short-term investments", "st_invest", 1),
                  L("Accounts receivable, net", "ar", 1), L("Inventory", "inventory", 1),
                  L("Prepaid expenses and other current assets", "prepaid", 1)]
    actif += [L("Noncurrent assets", "noncurrent_assets", 0, True)]
    if detail:
        actif += [L("Property and equipment, net", "ppe", 1),
                  L("Finance lease right-of-use assets, net", "rou", 1),
                  L("Intangible assets, net", "intangibles", 1),
                  L("Organization costs (expensed under ASC 720-15 – review)", "org_costs", 1),
                  L("Investments and other assets", "other_assets", 1)]
    actif += [L("Total assets", "total_assets", 0, True)]

    passif = [L("Current liabilities", "current_liab", 0, True)]
    if detail:
        passif += [L("Accounts payable", "ap", 1), L("Accrued payroll and related liabilities", "payroll", 1),
                   L("Income and sales taxes payable", "taxes_payable", 1), L("Customer deposits", "deposits", 1),
                   L("Current portion of long-term debt", "current_ltd", 1), L("Short-term borrowings", "st_debt", 1),
                   L("Accrued expenses and other current liabilities", "accrued_other", 1)]
    passif += [L("Long-term liabilities", "lt_liab", 0, True)]
    if detail:
        passif += [L("Long-term debt, net of current portion", "ltd", 1),
                   L("Other long-term liabilities (provisions)", "other_lt", 1),
                   L("Deferred government grants", "grants", 1)]
    passif += [L("Total liabilities", "total_liab", 0, True),
               L("Stockholders' equity", "equity", 0, True),
               L("Common stock", "common", 1),
               L("Revaluation surplus (not permitted under US GAAP – review)", "revaluation", 1),
               L("Retained earnings (including net income for the year)", "retained", 1),
               L("Total liabilities and stockholders' equity", "total_le", 0, True)]

    resultat = [L("Revenue", "revenue", 1), L("Cost of revenue", "cogs", 1),
                L("Gross profit", "gross_profit", 0, True), L("Operating expenses", "opex", 0, True)]
    if detail:
        resultat += [L("Salaries, wages and benefits", "salaries", 2),
                     L("Depreciation and amortization", "depreciation", 2),
                     L("Selling, general and administrative", "sga", 2),
                     L("Other operating (income) expense, net – nonrecurring", "nonrecurring", 2),
                     L("Other operating income (deducted)", "other_op_income", 2)]
    resultat += [L("Operating income (loss)", "operating_income", 0, True),
                 L("Interest and other financial income", "fin_income", 1),
                 L("Interest and other financial expense", "fin_expense", 1),
                 L("Income (loss) before income taxes", "pretax", 0, True),
                 L("Income tax expense", "income_tax", 1),
                 L("Other transfers", "transfers", 1),
                 L("Net income (loss)", "net_income", 0, True)]
    return actif, passif, resultat


# Poste de l'Income Statement correspondant à chaque rubrique interne (détail par compte)
IS_RUBRIQUE = {
    "chiffre_affaires": (1, "Revenue"),
    "approvisionnements": (2, "Cost of revenue"),
    "variation_en_cours": (2, "Cost of revenue"),
    "production_immobilisee": (2, "Cost of revenue"),
    "remunerations": (3, "Salaries, wages and benefits"),
    "amortissements": (4, "Depreciation and amortization"),
    "services": (5, "Selling, general and administrative"),
    "reductions_valeur": (5, "Selling, general and administrative"),
    "provisions_rc": (5, "Selling, general and administrative"),
    "autres_charges_exploitation": (5, "Selling, general and administrative"),
    "charges_non_recurrentes_exploitation": (6, "Other operating (income) expense, net"),
    "produits_non_recurrents_exploitation": (6, "Other operating (income) expense, net"),
    "autres_produits_exploitation": (7, "Other operating income"),
    "produits_financiers": (8, "Interest and other financial income"),
    "charges_financieres": (9, "Interest and other financial expense"),
    "impots": (10, "Income tax expense"),
    "autres_resultat": (11, "Other transfers"),
}


def detail_resultat_us(ca, cb, pays="US"):
    """Détail de l'Income Statement par compte du plan US GAAP, exercices N et N-1."""
    from .plans_comptables import compte_national

    dn, dn1 = ca.get("detail_resultat") or {}, cb.get("detail_resultat") or {}
    postes = {}
    for c in sorted(set(dn) | set(dn1)):
        x = dn.get(c) or dn1.get(c)
        ordre, libelle = IS_RUBRIQUE.get(x["rubrique"], (99, x["rubrique"]))
        national, intitule = compte_national(c, pays)
        g = postes.setdefault(ordre, {"libelle": libelle, "comptes": {}})
        ligne = g["comptes"].setdefault(national, _ligne(national, intitule or x["intitule"], ZERO, ZERO, 2))
        ligne["n"] += dn.get(c, {}).get("montant", ZERO)
        ligne["n1"] += dn1.get(c, {}).get("montant", ZERO)
    groupes = []
    for ordre in sorted(postes):
        g = postes[ordre]
        lignes = [g["comptes"][k] for k in sorted(g["comptes"])]
        groupes.append({
            "rubrique": _ligne("", g["libelle"], sum((l["n"] for l in lignes), ZERO),
                               sum((l["n1"] for l in lignes), ZERO), 1, True),
            "comptes": lignes,
            "produit": ordre in (1, 7, 8),
        })
    return groupes


def impots_us(ca, etat):
    """Estimation des impôts sur le résultat d'une C corporation : fédéral 21 % + État (barème 2026)."""
    from core.etats_us import (SOURCE_IMPOT_SOCIETES, SOURCE_SALES_TAX, TAUX_FEDERAL_IS, TAXES_CA_BRUT,
                               impot_etat, libelle_bareme_etat, nom_etat, normaliser_etat, taux_sales_tax)
    etat = normaliser_etat(etat)
    avant_impots = _postes(ca)["pretax"]
    base = max(avant_impots, ZERO)
    impot_e = impot_etat(etat, base)
    # L'impôt d'État est déductible de la base fédérale
    federal = (max(base - impot_e, ZERO) * TAUX_FEDERAL_IS / 100).quantize(Decimal("0.01"))
    total = federal + impot_e
    return {
        "etat": etat, "etat_nom": nom_etat(etat),
        "avant_impots": avant_impots,
        "taux_federal": TAUX_FEDERAL_IS, "impot_federal": federal,
        "bareme_etat": libelle_bareme_etat(etat), "impot_etat": impot_e,
        "total": total,
        "taux_effectif": (total / base * 100).quantize(Decimal("0.01")) if base else ZERO,
        "taxe_ca_brut": TAXES_CA_BRUT.get(etat, ""),
        "sales_tax": taux_sales_tax(etat),
        "comptabilise": _postes(ca)["income_tax"],
        "sources": [SOURCE_IMPOT_SOCIETES, SOURCE_SALES_TAX],
    }
