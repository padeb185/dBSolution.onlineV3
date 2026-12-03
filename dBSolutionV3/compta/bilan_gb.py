"""
Comptes annuels britanniques (Companies Act 2006, SI 2008/410 et 2008/409, Schedule 1 ; FRS 102)
établis à partir des rubriques internes (compta.bilan.comptes_annuels) :

    Balance sheet  : format 1 (présentation verticale, net current assets, net assets), postes A à K
    Profit and loss account : format 2 (charges par nature), postes 1 à 8 puis intérêts, impôt et résultat

    COMPLET : postes à lettres, chiffres romains et arabes
    ABREGE  : bilan abrégé (para. 1A : lettres et chiffres romains), P&L des petites sociétés
              (postes 1 à 5 regroupés en « Gross profit or loss »)

Correspondances retenues (à valider par l'accountant) :
  • frais d'établissement → B.I Intangible assets (FRS 102 les passe normalement en charges) ;
  • créances à plus d'un an → C.II Debtors (montant à préciser en note : « due after more than one year ») ;
  • subsides en capital → J Accruals and deferred income (FRS 102 : produits différés) ;
  • dettes à plus d'un an → H ; toutes les dettes à un an au plus → E.
Corporation Tax : estimation (small profits rate 19 %, main rate 25 %, marginal relief 3/200), une seule
société, exercice de 12 mois, sans associated companies.
"""
from decimal import Decimal

from .bilan import _ligne

ZERO = Decimal("0.00")

# Corporation Tax, exercice financier 2026 (1er avril 2026 – 31 mars 2027), source : gov.uk
CT_TAUX_REDUIT = Decimal("19")
CT_TAUX_NORMAL = Decimal("25")
CT_SEUIL_BAS = Decimal("50000")
CT_SEUIL_HAUT = Decimal("250000")
CT_FRACTION = Decimal("3") / Decimal("200")
VAT_TAUX = Decimal("20")
VAT_SEUIL = Decimal("90000")


def _s(d, *cles):
    return sum((d.get(k, ZERO) for k in cles), ZERO)


def _postes(ca):
    A, P, R, TR = ca["actif"], ca["passif"], ca["resultat"], ca["totaux_resultat"]
    x = {
        "intangible": _s(A, "frais_etablissement", "immo_incorporelles"),
        "land": _s(A, "terrains_constructions"),
        "plant": _s(A, "installations"),
        "fixtures": _s(A, "mobilier_roulant", "location_financement", "autres_corporelles"),
        "construction": _s(A, "en_cours"),
        "investments_fixed": _s(A, "immo_financieres"),
        "stocks": _s(A, "stocks"),
        "trade_debtors": _s(A, "creances_commerciales"),
        "other_debtors": _s(A, "autres_creances", "creances_plus_un_an"),
        "debtors_after_year": _s(A, "creances_plus_un_an"),
        "investments_current": _s(A, "placements"),
        "cash": _s(A, "disponible"),
        "prepayments": _s(A, "regul_actif"),
        "bank_within": _s(P, "dettes_echeant", "dettes_financieres"),
        "payments_on_account": _s(P, "acomptes_recus"),
        "trade_creditors": _s(P, "dettes_commerciales"),
        "other_creditors": _s(P, "dettes_impots", "dettes_remunerations", "autres_dettes"),
        "tax_social": _s(P, "dettes_impots", "dettes_remunerations"),
        "after_year": _s(P, "dettes_plus_un_an"),
        "provisions": _s(P, "provisions"),
        "accruals": _s(P, "regul_passif", "subsides"),
        "share_capital": _s(P, "capital"),
        "revaluation": _s(P, "plus_values_reevaluation"),
        "other_reserves": _s(P, "reserves"),
        "pl_account": _s(P, "resultat_reporte", "resultat_exercice"),
        # P&L format 2
        "turnover": _s(R, "chiffre_affaires"),
        "change_stocks": _s(R, "variation_en_cours"),
        "own_work": _s(R, "production_immobilisee"),
        "other_income": _s(R, "autres_produits_exploitation", "produits_non_recurrents_exploitation"),
        "raw_materials": _s(R, "approvisionnements"),
        "external": _s(R, "services"),
        "staff": _s(R, "remunerations"),
        "depreciation": _s(R, "amortissements"),
        "other_charges": _s(R, "reductions_valeur", "provisions_rc", "autres_charges_exploitation",
                            "charges_non_recurrentes_exploitation"),
        "interest_receivable": _s(R, "produits_financiers"),
        "interest_payable": _s(R, "charges_financieres"),
        "tax": _s(R, "impots"),
        "other_taxes": _s(R, "autres_resultat"),
        "profit_year": TR["exercice"],
    }
    x["tangible"] = x["land"] + x["plant"] + x["fixtures"] + x["construction"]
    x["fixed"] = x["intangible"] + x["tangible"] + x["investments_fixed"]
    x["debtors"] = x["trade_debtors"] + x["other_debtors"]
    x["current"] = x["stocks"] + x["debtors"] + x["investments_current"] + x["cash"]
    x["within_year"] = x["bank_within"] + x["payments_on_account"] + x["trade_creditors"] + x["other_creditors"]
    x["net_current"] = x["current"] + x["prepayments"] - x["within_year"]
    x["total_less_current"] = x["fixed"] + x["net_current"]
    x["net_assets"] = x["total_less_current"] - x["after_year"] - x["provisions"] - x["accruals"]
    x["capital_reserves"] = x["share_capital"] + x["revaluation"] + x["other_reserves"] + x["pl_account"]
    x["gross_profit"] = (x["turnover"] + x["change_stocks"] + x["own_work"] + x["other_income"]
                         - x["raw_materials"] - x["external"])
    x["operating_profit"] = x["gross_profit"] - x["staff"] - x["depreciation"] - x["other_charges"]
    x["before_tax"] = x["operating_profit"] + x["interest_receivable"] - x["interest_payable"]
    x["after_tax"] = x["before_tax"] - x["tax"]
    return x


def presentation_gb(ca, cb, schema="COMPLET"):
    """Lignes (exercice N et N-1) : balance sheet (actifs puis financement) et profit and loss account."""
    n, n1 = _postes(ca), _postes(cb)
    L = lambda code, lib, k, niveau=2, gras=False: _ligne(code, lib, n[k], n1[k], niveau, gras)
    complet = schema != "ABREGE"

    actif = [L("B", "Fixed assets", "fixed", 0, True),
             L("B.I", "Intangible assets", "intangible", 1),
             L("B.II", "Tangible assets", "tangible", 1, complet)]
    if complet:
        actif += [L("B.II.1", "Land and buildings", "land"),
                  L("B.II.2", "Plant and machinery", "plant"),
                  L("B.II.3", "Fixtures, fittings, tools and equipment", "fixtures"),
                  L("B.II.4", "Payments on account and assets in course of construction", "construction")]
    actif += [L("B.III", "Investments", "investments_fixed", 1),
              L("C", "Current assets", "current", 0, True),
              L("C.I", "Stocks", "stocks", 1),
              L("C.II", "Debtors", "debtors", 1, complet)]
    if complet:
        actif += [L("C.II.1", "Trade debtors", "trade_debtors"),
                  L("C.II.4", "Other debtors", "other_debtors"),
                  L("", "of which due after more than one year", "debtors_after_year", 3)]
    actif += [L("C.III", "Investments", "investments_current", 1),
              L("C.IV", "Cash at bank and in hand", "cash", 1),
              L("D", "Prepayments and accrued income", "prepayments", 0)]

    passif = [L("E", "Creditors: amounts falling due within one year", "within_year", 0, True)]
    if complet:
        passif += [L("E.2", "Bank loans and overdrafts", "bank_within", 1),
                   L("E.3", "Payments received on account", "payments_on_account", 1),
                   L("E.4", "Trade creditors", "trade_creditors", 1),
                   L("E.8", "Other creditors including taxation and social security", "other_creditors", 1),
                   L("", "of which taxation and social security", "tax_social", 3)]
    passif += [L("F", "Net current assets (liabilities)", "net_current", 0, True),
               L("G", "Total assets less current liabilities", "total_less_current", 0, True),
               L("H", "Creditors: amounts falling due after more than one year", "after_year", 0),
               L("I", "Provisions for liabilities", "provisions", 0),
               L("J", "Accruals and deferred income", "accruals", 0),
               L("", "Net assets", "net_assets", 0, True),
               L("K", "Capital and reserves", "capital_reserves", 0, True),
               L("K.I", "Called up share capital", "share_capital", 1),
               L("K.III", "Revaluation reserve", "revaluation", 1),
               L("K.IV", "Other reserves", "other_reserves", 1),
               L("K.V", "Profit and loss account", "pl_account", 1),
               L("", "Shareholders' funds", "capital_reserves", 0, True)]

    if complet:
        pl = [L("1", "Turnover", "turnover", 1),
              L("2", "Change in stocks of finished goods and in work in progress", "change_stocks", 1),
              L("3", "Own work capitalised", "own_work", 1),
              L("4", "Other operating income", "other_income", 1),
              L("5(a)", "Raw materials and consumables", "raw_materials", 1),
              L("5(b)", "Other external charges", "external", 1)]
    else:
        pl = [L("1–5", "Gross profit or loss", "gross_profit", 0, True)]
    pl += [L("6", "Staff costs", "staff", 1),
           L("7(a)", "Depreciation and other amounts written off tangible and intangible fixed assets",
             "depreciation", 1),
           L("8", "Other operating expenses", "other_charges", 1),
           L("", "Operating profit (loss)", "operating_profit", 0, True),
           L("", "Other interest receivable and similar income", "interest_receivable", 1),
           L("", "Interest payable and similar expenses", "interest_payable", 1),
           L("", "Profit (loss) before taxation", "before_tax", 0, True),
           L("", "Tax on profit (loss)", "tax", 1),
           L("", "Profit (loss) after taxation", "after_tax", 0, True),
           L("", "Other taxes not shown under the above items", "other_taxes", 1),
           L("", "Profit (loss) for the financial year", "profit_year", 0, True)]
    return actif, passif, pl


# Poste du P&L (format 2) pour le détail par nominal code
PL_RUBRIQUE = {
    "chiffre_affaires": (1, "1", "Turnover"),
    "variation_en_cours": (2, "2", "Change in stocks of finished goods and in work in progress"),
    "production_immobilisee": (3, "3", "Own work capitalised"),
    "autres_produits_exploitation": (4, "4", "Other operating income"),
    "produits_non_recurrents_exploitation": (4, "4", "Other operating income"),
    "approvisionnements": (5, "5(a)", "Raw materials and consumables"),
    "services": (6, "5(b)", "Other external charges"),
    "remunerations": (7, "6", "Staff costs"),
    "amortissements": (8, "7(a)", "Depreciation and amounts written off fixed assets"),
    "reductions_valeur": (9, "8", "Other operating expenses"),
    "provisions_rc": (9, "8", "Other operating expenses"),
    "autres_charges_exploitation": (9, "8", "Other operating expenses"),
    "charges_non_recurrentes_exploitation": (9, "8", "Other operating expenses"),
    "produits_financiers": (10, "", "Other interest receivable and similar income"),
    "charges_financieres": (11, "", "Interest payable and similar expenses"),
    "impots": (12, "", "Tax on profit (loss)"),
    "autres_resultat": (13, "", "Other taxes not shown under the above items"),
}


def detail_resultat_gb(ca, cb, pays="GB"):
    """Détail du profit and loss account par nominal code, exercices N et N-1."""
    from .plans_comptables import compte_national

    dn, dn1 = ca.get("detail_resultat") or {}, cb.get("detail_resultat") or {}
    postes = {}
    for c in sorted(set(dn) | set(dn1)):
        x = dn.get(c) or dn1.get(c)
        ordre, code, libelle = PL_RUBRIQUE.get(x["rubrique"], (99, "", x["rubrique"]))
        national, intitule = compte_national(c, pays)
        g = postes.setdefault(ordre, {"code": code, "libelle": libelle, "comptes": {}})
        ligne = g["comptes"].setdefault(national, _ligne(national, intitule or x["intitule"], ZERO, ZERO, 2))
        ligne["n"] += dn.get(c, {}).get("montant", ZERO)
        ligne["n1"] += dn1.get(c, {}).get("montant", ZERO)
    groupes = []
    for ordre in sorted(postes):
        g = postes[ordre]
        lignes = [g["comptes"][k] for k in sorted(g["comptes"])]
        groupes.append({
            "rubrique": _ligne(g["code"], g["libelle"], sum((l["n"] for l in lignes), ZERO),
                               sum((l["n1"] for l in lignes), ZERO), 1, True),
            "comptes": lignes,
            "produit": ordre in (1, 2, 3, 4, 10),
        })
    return groupes


def corporation_tax(benefice):
    """Corporation Tax estimée (FY2026) sur un bénéfice imposable : 19 % ≤ 50 000 £, 25 % > 250 000 £,
    entre les deux : 25 % moins la marginal relief 3/200 × (250 000 − bénéfice)."""
    b = Decimal(benefice or 0)
    if b <= 0:
        return ZERO, ZERO
    if b <= CT_SEUIL_BAS:
        return (b * CT_TAUX_REDUIT / 100).quantize(Decimal("0.01")), ZERO
    impot = b * CT_TAUX_NORMAL / 100
    relief = ZERO
    if b < CT_SEUIL_HAUT:
        relief = ((CT_SEUIL_HAUT - b) * CT_FRACTION).quantize(Decimal("0.01"))
    return (impot - relief).quantize(Decimal("0.01")), relief


def impots_gb(ca):
    x = _postes(ca)
    base = max(x["before_tax"], ZERO)
    ct, relief = corporation_tax(base)
    if base <= CT_SEUIL_BAS:
        regime = "small"
    elif base < CT_SEUIL_HAUT:
        regime = "marginal"
    else:
        regime = "main"
    return {
        "avant_impots": x["before_tax"], "corporation_tax": ct, "marginal_relief": relief, "regime": regime,
        "taux_effectif": (ct / base * 100).quantize(Decimal("0.01")) if base else ZERO,
        "comptabilise": x["tax"],
        "taux_reduit": CT_TAUX_REDUIT, "taux_normal": CT_TAUX_NORMAL,
        "seuil_bas": CT_SEUIL_BAS, "seuil_haut": CT_SEUIL_HAUT,
        "turnover": x["turnover"], "vat_taux": VAT_TAUX, "vat_seuil": VAT_SEUIL,
        "vat_obligatoire": x["turnover"] > VAT_SEUIL,
    }
