"""
Comptes annuels suisses (Code des obligations : bilan art. 959a, compte de résultat par nature art. 959b al. 2)
établis à partir des rubriques internes (compta.bilan.comptes_annuels) : mêmes montants, autre présentation.

    Bilan : actif circulant et actif immobilisé (art. 959a al. 1), capitaux étrangers à court et à long terme et
            capitaux propres (art. 959a al. 2)
    Compte de résultat : méthode de l'affectation des charges par nature, postes 1 à 11 de l'art. 959b al. 2

    COMPLET : tous les postes minimaux des art. 959a / 959b
    ABREGE  : regroupements (actif circulant, actif immobilisé, capitaux étrangers, capitaux propres)

Correspondances retenues (à valider par la fiduciaire) :
  • frais d'établissement → immobilisations incorporelles ; créances à plus d'un an → immobilisations financières ;
  • plus-values de réévaluation → réserve légale issue du capital (réserve de réévaluation, art. 670 CO) ;
  • réserves → réserve légale issue du bénéfice et réserves facultatives ; subsides en capital → passifs de
    régularisation ; dettes fiscales, salariales et sociales, acomptes reçus → autres dettes à court terme ;
  • produits et charges non récurrents → poste 9 (exceptionnels, uniques ou hors période) ; amortissements et
    réductions de valeur → poste 6.

Impôts sur le bénéfice (estimation, société de capitaux) :
  • impôt fédéral direct 8,5 % du bénéfice net après impôts (art. 68 LIFD), les impôts étant déductibles (art. 59
    al. 1 let. a LIFD) : 8,5 / 108,5 = 7,834 % du bénéfice avant impôts diminué des impôts cantonaux ;
  • impôts cantonaux et communaux : taux effectif saisi (de 4 % à 13 % environ selon le canton et la commune),
    appliqué au bénéfice avant impôts ; impôt sur le capital non calculé.
"""
from decimal import Decimal

from .bilan import _ligne

ZERO = Decimal("0.00")
Q2 = Decimal("0.01")

IFD = Decimal("8.5")


def _s(d, *cles):
    return sum((d.get(k, ZERO) for k in cles), ZERO)


def _postes(ca):
    A, P, R, TR = ca["actif"], ca["passif"], ca["resultat"], ca["totaux_resultat"]
    x = {
        "tresorerie": _s(A, "disponible", "placements"),
        "creances_ventes": _s(A, "creances_commerciales"),
        "autres_creances": _s(A, "autres_creances"),
        "stocks": _s(A, "stocks"),
        "regul_actif": _s(A, "regul_actif"),
        "financieres": _s(A, "immo_financieres", "creances_plus_un_an"),
        "corporelles": _s(A, "terrains_constructions", "installations", "mobilier_roulant", "location_financement",
                          "autres_corporelles", "en_cours"),
        "incorporelles": _s(A, "frais_etablissement", "immo_incorporelles"),
        "dettes_achats": _s(P, "dettes_commerciales"),
        "dettes_interet_ct": _s(P, "dettes_echeant", "dettes_financieres"),
        "autres_dettes_ct": _s(P, "dettes_impots", "dettes_remunerations", "autres_dettes", "acomptes_recus"),
        "regul_passif": _s(P, "regul_passif", "subsides"),
        "dettes_interet_lt": _s(P, "dettes_plus_un_an"),
        "provisions": _s(P, "provisions"),
        "capital": _s(P, "capital"),
        "reserve_capital": _s(P, "plus_values_reevaluation"),
        "reserves_benefice": _s(P, "reserves"),
        "report": _s(P, "resultat_reporte"),
        "benefice_exercice": _s(P, "resultat_exercice"),
        "produits": _s(R, "chiffre_affaires"),
        "variation": _s(R, "variation_en_cours", "production_immobilisee"),
        "materiel": _s(R, "approvisionnements"),
        "personnel": _s(R, "remunerations"),
        "autres_charges": _s(R, "services", "provisions_rc", "autres_charges_exploitation") - _s(R, "autres_produits_exploitation"),
        "amortissements": _s(R, "amortissements", "reductions_valeur"),
        "financier": _s(R, "produits_financiers") - _s(R, "charges_financieres"),
        "exceptionnel": _s(R, "produits_non_recurrents_exploitation") - _s(R, "charges_non_recurrentes_exploitation"),
        "impots": _s(R, "impots"),
        "autres_impots": _s(R, "autres_resultat"),
        "resultat": TR["exercice"],
    }
    x["circulant"] = x["tresorerie"] + x["creances_ventes"] + x["autres_creances"] + x["stocks"] + x["regul_actif"]
    x["immobilise"] = x["financieres"] + x["corporelles"] + x["incorporelles"]
    x["total_actif"] = x["circulant"] + x["immobilise"]
    x["court_terme"] = x["dettes_achats"] + x["dettes_interet_ct"] + x["autres_dettes_ct"] + x["regul_passif"]
    x["long_terme"] = x["dettes_interet_lt"] + x["provisions"]
    x["etrangers"] = x["court_terme"] + x["long_terme"]
    x["propres"] = x["capital"] + x["reserve_capital"] + x["reserves_benefice"] + x["report"] + x["benefice_exercice"]
    x["total_passif"] = x["etrangers"] + x["propres"]
    x["avant_impots"] = (x["produits"] + x["variation"] - x["materiel"] - x["personnel"] - x["autres_charges"]
                         - x["amortissements"] + x["financier"] + x["exceptionnel"])
    x["apres_impots"] = x["avant_impots"] - x["impots"]
    return x


def presentation_ch(ca, cb, schema="COMPLET"):
    """Lignes (exercice N et N-1) : bilan (art. 959a CO) et compte de résultat par nature (art. 959b al. 2 CO)."""
    n, n1 = _postes(ca), _postes(cb)
    L = lambda code, lib, k, niveau=2, gras=False: _ligne(code, lib, n[k], n1[k], niveau, gras)  # noqa: E731
    M = lambda code, lib, k, niveau=1, gras=False: _ligne(code, lib, -n[k], -n1[k], niveau, gras)  # noqa: E731
    complet = schema != "ABREGE"

    actif = [L("1.", "Actif circulant", "circulant", 0, True)]
    if complet:
        actif += [L("a.", "Trésorerie et actifs cotés en bourse détenus à court terme", "tresorerie", 1),
                  L("b.", "Créances résultant de la vente de biens et de prestations de services", "creances_ventes", 1),
                  L("c.", "Autres créances à court terme", "autres_creances", 1),
                  L("d.", "Stocks et prestations de services non facturées", "stocks", 1),
                  L("e.", "Actifs de régularisation", "regul_actif", 1)]
    actif += [L("2.", "Actif immobilisé", "immobilise", 0, True)]
    if complet:
        actif += [L("a.", "Immobilisations financières", "financieres", 1),
                  L("c.", "Immobilisations corporelles", "corporelles", 1),
                  L("d.", "Immobilisations incorporelles", "incorporelles", 1)]
    actif += [L("", "Total de l'actif", "total_actif", 0, True)]

    passif = [L("1.", "Capitaux étrangers à court terme", "court_terme", 0, True)]
    if complet:
        passif += [L("a.", "Dettes résultant de l'achat de biens et de prestations de services", "dettes_achats", 1),
                   L("b.", "Dettes à court terme portant intérêt", "dettes_interet_ct", 1),
                   L("c.", "Autres dettes à court terme", "autres_dettes_ct", 1),
                   L("d.", "Passifs de régularisation", "regul_passif", 1)]
    passif += [L("2.", "Capitaux étrangers à long terme", "long_terme", 0, True)]
    if complet:
        passif += [L("a.", "Dettes à long terme portant intérêt", "dettes_interet_lt", 1),
                   L("c.", "Provisions et postes analogues prévus par la loi", "provisions", 1)]
    passif += [L("3.", "Capitaux propres", "propres", 0, True)]
    if complet:
        passif += [L("a.", "Capital social", "capital", 1),
                   L("b.", "Réserve légale issue du capital", "reserve_capital", 1),
                   L("c.", "Réserve légale issue du bénéfice et réserves facultatives", "reserves_benefice", 1),
                   L("e.", "Bénéfice reporté ou perte reportée", "report", 1),
                   L("e.", "Bénéfice ou perte de l'exercice", "benefice_exercice", 1)]
    passif += [L("", "Total du passif", "total_passif", 0, True)]

    resultat = [L("1.", "Produits nets des ventes de biens et de prestations de services", "produits", 1),
                L("2.", "Variation des stocks de produits finis et semi-finis et des prestations de services non facturées",
                  "variation", 1),
                M("3.", "Charges de matériel", "materiel"),
                M("4.", "Charges de personnel", "personnel"),
                M("5.", "Autres charges d'exploitation (nettes des autres produits d'exploitation)", "autres_charges"),
                M("6.", "Amortissements et corrections de valeur sur les postes de l'actif immobilisé", "amortissements"),
                L("7.", "Charges et produits financiers", "financier", 1),
                L("9.", "Charges et produits exceptionnels, uniques ou hors période", "exceptionnel", 1),
                L("", "Résultat avant impôts", "avant_impots", 0, True),
                M("10.", "Impôts directs", "impots"),
                L("11.", "Bénéfice ou perte de l'exercice", "apres_impots", 0, True)]
    if n["autres_impots"] or n1["autres_impots"]:
        resultat += [M("", "Autres impôts et ajustements (rubrique interne « autres résultats »)", "autres_impots"),
                     L("", "Résultat de l'exercice (comptabilité)", "resultat", 0, True)]
    return actif, passif, resultat


CR_RUBRIQUE = {
    "chiffre_affaires": (1, "1.", "Produits nets des ventes de biens et de prestations de services"),
    "variation_en_cours": (2, "2.", "Variation des stocks et des prestations non facturées"),
    "production_immobilisee": (2, "2.", "Variation des stocks et des prestations non facturées"),
    "approvisionnements": (3, "3.", "Charges de matériel"),
    "remunerations": (4, "4.", "Charges de personnel"),
    "services": (5, "5.", "Autres charges d'exploitation"),
    "provisions_rc": (5, "5.", "Autres charges d'exploitation"),
    "autres_charges_exploitation": (5, "5.", "Autres charges d'exploitation"),
    "autres_produits_exploitation": (5, "5.", "Autres produits d'exploitation (en déduction)"),
    "amortissements": (6, "6.", "Amortissements et corrections de valeur"),
    "reductions_valeur": (6, "6.", "Amortissements et corrections de valeur"),
    "produits_financiers": (7, "7.", "Produits financiers"),
    "charges_financieres": (8, "7.", "Charges financières"),
    "produits_non_recurrents_exploitation": (9, "9.", "Produits exceptionnels, uniques ou hors période"),
    "charges_non_recurrentes_exploitation": (10, "9.", "Charges exceptionnelles, uniques ou hors période"),
    "impots": (11, "10.", "Impôts directs"),
    "autres_resultat": (12, "", "Autres impôts et ajustements"),
}


def detail_resultat_ch(ca, cb, pays="CH"):
    """Détail du compte de résultat par compte du plan comptable PME, exercices N et N-1."""
    from .plans_comptables import compte_national

    dn, dn1 = ca.get("detail_resultat") or {}, cb.get("detail_resultat") or {}
    postes = {}
    for c in sorted(set(dn) | set(dn1)):
        x = dn.get(c) or dn1.get(c)
        ordre, code, libelle = CR_RUBRIQUE.get(x["rubrique"], (99, "", x["rubrique"]))
        national, intitule = compte_national(c, pays)
        g = postes.setdefault((ordre, libelle), {"code": code, "libelle": libelle, "comptes": {}})
        ligne = g["comptes"].setdefault(national, _ligne(national, intitule or x["intitule"], ZERO, ZERO, 2))
        ligne["n"] += dn.get(c, {}).get("montant", ZERO)
        ligne["n1"] += dn1.get(c, {}).get("montant", ZERO)
    groupes = []
    for cle in sorted(postes):
        g = postes[cle]
        lignes = [g["comptes"][k] for k in sorted(g["comptes"])]
        groupes.append({
            "rubrique": _ligne(g["code"], g["libelle"], sum((l["n"] for l in lignes), ZERO),
                               sum((l["n1"] for l in lignes), ZERO), 1, True),
            "comptes": lignes,
            "produit": cle[0] in (1, 2, 7, 9) or cle[1].startswith("Autres produits"),
        })
    return groupes


def impots_ch(ca, taux_cantonal=None):
    """IFD (8,5 % du bénéfice après impôts) et impôts cantonaux / communaux au taux effectif saisi."""
    x = _postes(ca)
    base = max(x["avant_impots"], ZERO)
    cantonal = (base * Decimal(taux_cantonal) / 100).quantize(Q2) if taux_cantonal not in (None, "") else None
    # l'IFD et les impôts cantonaux sont déductibles : IFD = 8,5 % × (bénéfice − IFD − cantonal)
    ifd = ((base - (cantonal or ZERO)) * IFD / (100 + IFD)).quantize(Q2)
    total = ifd + (cantonal or ZERO)
    return {
        "avant_impots": x["avant_impots"], "base": base, "ifd": ifd, "taux_ifd": IFD,
        "taux_ifd_effectif": (IFD / (100 + IFD) * 100).quantize(Decimal("0.001")),
        "cantonal": cantonal, "taux_cantonal": Decimal(taux_cantonal) if cantonal is not None else None,
        "total": total, "taux_effectif": (total / base * 100).quantize(Q2) if base else ZERO,
        "comptabilise": x["impots"],
    }
