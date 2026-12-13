"""
Comptes annuels luxembourgeois (loi modifiée du 19 décembre 2002 ; schémas déposés via eCDF, références du PCN)
établis à partir des rubriques internes (compta.bilan.comptes_annuels) : mêmes montants, autre présentation.

    Bilan : actif A à E (frais d'établissement, actif immobilisé C.I à C.III, actif circulant D.I à D.IV,
            comptes de régularisation), passif A à D (capitaux propres A.I à A.VIII, provisions, dettes C.1 à C.8,
            comptes de régularisation)
    Compte de profits et pertes : présentation par nature, postes 1 à 18

    COMPLET : schéma complet
    ABREGE  : bilan abrégé (créances et dettes ventilées seulement à un an au plus / à plus d'un an) et compte de
              profits et pertes abrégé (postes 1 à 5 regroupés en « Résultat brut »)

Références des postes : correspondances du PCN 2020 (KPMG Luxembourg) – A] D.II.1.a) clients, P] C.8.a) TVA,
P] C.8.b) CCSS, compte de profits et pertes 5.a), 6.a), 6.b), 7.a), 8., 14.b), 15., 17.

Correspondances retenues (à valider par l'expert-comptable) :
  • mobilier, matériel roulant, location-financement et autres → C.II.3 ;
  • créances à plus d'un an → D.II.4.b) autres créances à plus d'un an ;
  • dettes à plus d'un an échéant dans l'année et dettes financières → C.2.a) établissements de crédit ≤ 1 an ;
  • dettes salariales et sociales (PCMN 454/9) → C.8.b) dettes au titre de la sécurité sociale ;
  • charges sociales : comptes PCMN 621, 622 et 624 ; le reste des rémunérations en 6.a) salaires et traitements.

Impôts (estimation, année d'imposition 2026, une seule commune, sans ajustements fiscaux) :
  • IRC : 14 % jusqu'à 175 000 €, 24 500 € + 30 % au-delà de 175 000 € jusqu'à 200 000 €, 16 % au-delà
    (ACD, « Tarif applicable aux collectivités », à partir de l'année d'imposition 2025) ;
  • contribution au fonds pour l'emploi : 7 % de l'IRC (ACD, « Charge fiscale ») ;
  • ICC : (bénéfice − abattement de 17 500 €) × 3 % × taux communal, 225 % à Luxembourg-Ville
    (ACD, « Calcul de l'impôt commercial ») ; le taux communal varie selon la commune (225 % à 350 %) ;
  • impôt sur la fortune (minimum) non calculé.
"""
from decimal import Decimal

from .bilan import _ligne

ZERO = Decimal("0.00")
Q2 = Decimal("0.01")

IRC_TAUX_REDUIT = Decimal("14")
IRC_SEUIL_BAS = Decimal("175000")
IRC_SEUIL_HAUT = Decimal("200000")
IRC_FORFAIT_TRANCHE = Decimal("24500")
IRC_TAUX_TRANCHE = Decimal("30")
IRC_TAUX_NORMAL = Decimal("16")
FONDS_EMPLOI = Decimal("7")
ICC_ABATTEMENT = Decimal("17500")
ICC_BASE_ASSIETTE = Decimal("3")
ICC_TAUX_COMMUNAL = Decimal("225")   # Luxembourg-Ville

CHARGES_SOCIALES = ("621", "622", "624")


def _s(d, *cles):
    return sum((d.get(k, ZERO) for k in cles), ZERO)


def _remunerations(ca, prefixes):
    detail = ca.get("detail_resultat") or {}
    return sum((x.get("montant", ZERO) for c, x in detail.items()
                if x.get("rubrique") == "remunerations" and str(c).startswith(prefixes)), ZERO)


def _postes(ca):
    A, P, R, TR = ca["actif"], ca["passif"], ca["resultat"], ca["totaux_resultat"]
    sociales = _remunerations(ca, CHARGES_SOCIALES)
    x = {
        # ---- Actif
        "frais_etablissement": _s(A, "frais_etablissement"),
        "incorporelles": _s(A, "immo_incorporelles"),
        "terrains": _s(A, "terrains_constructions"),
        "installations": _s(A, "installations"),
        "autres_installations": _s(A, "mobilier_roulant", "location_financement", "autres_corporelles"),
        "acomptes_en_cours": _s(A, "en_cours"),
        "financieres": _s(A, "immo_financieres"),
        "stocks": _s(A, "stocks"),
        "clients": _s(A, "creances_commerciales"),
        "autres_creances_court": _s(A, "autres_creances"),
        "autres_creances_long": _s(A, "creances_plus_un_an"),
        "valeurs_mobilieres": _s(A, "placements"),
        "avoirs": _s(A, "disponible"),
        "regul_actif": _s(A, "regul_actif"),
        # ---- Passif
        "capital": _s(P, "capital"),
        "reevaluation": _s(P, "plus_values_reevaluation"),
        "reserves": _s(P, "reserves"),
        "reportes": _s(P, "resultat_reporte"),
        "resultat_exercice": _s(P, "resultat_exercice"),
        "subventions": _s(P, "subsides"),
        "provisions": _s(P, "provisions"),
        "credit_court": _s(P, "dettes_echeant", "dettes_financieres"),
        "credit_long": _s(P, "dettes_plus_un_an"),
        "acomptes_recus": _s(P, "acomptes_recus"),
        "fournisseurs": _s(P, "dettes_commerciales"),
        "dettes_fiscales": _s(P, "dettes_impots"),
        "dettes_sociales": _s(P, "dettes_remunerations"),
        "autres_dettes_court": _s(P, "autres_dettes"),
        "regul_passif": _s(P, "regul_passif"),
        # ---- Compte de profits et pertes
        "ca": _s(R, "chiffre_affaires"),
        "variation": _s(R, "variation_en_cours"),
        "travaux": _s(R, "production_immobilisee"),
        "autres_produits": _s(R, "autres_produits_exploitation", "produits_non_recurrents_exploitation"),
        "matieres": _s(R, "approvisionnements"),
        "charges_externes": _s(R, "services"),
        "salaires": _s(R, "remunerations") - sociales,
        "charges_sociales": sociales,
        "cv_immobilisations": _s(R, "amortissements"),
        "cv_circulant": _s(R, "reductions_valeur"),
        "autres_charges": _s(R, "provisions_rc", "autres_charges_exploitation", "charges_non_recurrentes_exploitation"),
        "produits_financiers": _s(R, "produits_financiers"),
        "charges_financieres": _s(R, "charges_financieres"),
        "impots_resultat": _s(R, "impots"),
        "autres_impots": _s(R, "autres_resultat"),
        "resultat": TR["exercice"],
    }
    x["corporelles"] = x["terrains"] + x["installations"] + x["autres_installations"] + x["acomptes_en_cours"]
    x["immobilise"] = x["incorporelles"] + x["corporelles"] + x["financieres"]
    x["creances_court"] = x["clients"] + x["autres_creances_court"]
    x["creances"] = x["creances_court"] + x["autres_creances_long"]
    x["autres_creances"] = x["autres_creances_court"] + x["autres_creances_long"]
    x["circulant"] = x["stocks"] + x["creances"] + x["valeurs_mobilieres"] + x["avoirs"]
    x["total_actif"] = x["frais_etablissement"] + x["immobilise"] + x["circulant"] + x["regul_actif"]
    x["capitaux_propres"] = (x["capital"] + x["reevaluation"] + x["reserves"] + x["reportes"]
                             + x["resultat_exercice"] + x["subventions"])
    x["credit"] = x["credit_court"] + x["credit_long"]
    x["autres_dettes"] = x["dettes_fiscales"] + x["dettes_sociales"] + x["autres_dettes_court"]
    x["dettes_court"] = x["credit_court"] + x["acomptes_recus"] + x["fournisseurs"] + x["autres_dettes"]
    x["dettes"] = x["dettes_court"] + x["credit_long"]
    x["total_passif"] = x["capitaux_propres"] + x["provisions"] + x["dettes"] + x["regul_passif"]
    x["matieres_externes"] = x["matieres"] + x["charges_externes"]
    x["resultat_brut"] = x["ca"] + x["variation"] + x["travaux"] + x["autres_produits"] - x["matieres_externes"]
    x["personnel"] = x["salaires"] + x["charges_sociales"]
    x["corrections"] = x["cv_immobilisations"] + x["cv_circulant"]
    x["avant_impots"] = (x["resultat_brut"] - x["personnel"] - x["corrections"] - x["autres_charges"]
                         + x["produits_financiers"] - x["charges_financieres"])
    x["apres_impots"] = x["avant_impots"] - x["impots_resultat"]
    return x


def presentation_lu(ca, cb, schema="COMPLET"):
    """Lignes (exercice N et N-1) : bilan (actif, passif) et compte de profits et pertes."""
    n, n1 = _postes(ca), _postes(cb)
    L = lambda code, lib, k, niveau=2, gras=False: _ligne(code, lib, n[k], n1[k], niveau, gras)  # noqa: E731
    complet = schema != "ABREGE"

    actif = [L("B.", "Frais d'établissement", "frais_etablissement", 0),
             L("C.", "Actif immobilisé", "immobilise", 0, True),
             L("C.I.", "Immobilisations incorporelles", "incorporelles", 1),
             L("C.II.", "Immobilisations corporelles", "corporelles", 1, complet)]
    if complet:
        actif += [L("C.II.1.", "Terrains et constructions", "terrains"),
                  L("C.II.2.", "Installations techniques et machines", "installations"),
                  L("C.II.3.", "Autres installations, outillage et mobilier (y compris matériel roulant)",
                    "autres_installations"),
                  L("C.II.4.", "Acomptes versés et immobilisations corporelles en cours", "acomptes_en_cours")]
    actif += [L("C.III.", "Immobilisations financières", "financieres", 1),
              L("D.", "Actif circulant", "circulant", 0, True),
              L("D.I.", "Stocks", "stocks", 1),
              L("D.II.", "Créances", "creances", 1, True)]
    if complet:
        actif += [L("D.II.1.", "Créances résultant de ventes et prestations de services", "clients"),
                  L("D.II.1.a)", "dont la durée résiduelle est inférieure ou égale à un an", "clients", 3),
                  L("D.II.4.", "Autres créances", "autres_creances"),
                  L("D.II.4.a)", "dont la durée résiduelle est inférieure ou égale à un an", "autres_creances_court", 3),
                  L("D.II.4.b)", "dont la durée résiduelle est supérieure à un an", "autres_creances_long", 3)]
    else:
        actif += [L("D.II.a)", "dont la durée résiduelle est inférieure ou égale à un an", "creances_court"),
                  L("D.II.b)", "dont la durée résiduelle est supérieure à un an", "autres_creances_long")]
    actif += [L("D.III.", "Valeurs mobilières", "valeurs_mobilieres", 1),
              L("D.IV.", "Avoirs en banques, avoirs en compte de chèques postaux, chèques et encaisse", "avoirs", 1),
              L("E.", "Comptes de régularisation", "regul_actif", 0),
              L("", "Total du bilan (actif)", "total_actif", 0, True)]

    passif = [L("A.", "Capitaux propres", "capitaux_propres", 0, True),
              L("A.I.", "Capital souscrit", "capital", 1),
              L("A.III.", "Réserves de réévaluation", "reevaluation", 1),
              L("A.IV.", "Réserves", "reserves", 1),
              L("A.V.", "Résultats reportés", "reportes", 1),
              L("A.VI.", "Résultat de l'exercice", "resultat_exercice", 1),
              L("A.VIII.", "Subventions d'investissement en capital", "subventions", 1),
              L("B.", "Provisions", "provisions", 0),
              L("C.", "Dettes", "dettes", 0, True)]
    if complet:
        passif += [L("C.2.", "Dettes envers des établissements de crédit", "credit", 1),
                   L("C.2.a)", "dont la durée résiduelle est inférieure ou égale à un an", "credit_court", 3),
                   L("C.2.b)", "dont la durée résiduelle est supérieure à un an", "credit_long", 3),
                   L("C.3.", "Acomptes reçus sur commandes", "acomptes_recus", 1),
                   L("C.4.", "Dettes sur achats et prestations de services", "fournisseurs", 1),
                   L("C.8.", "Autres dettes", "autres_dettes", 1),
                   L("C.8.a)", "Dettes fiscales", "dettes_fiscales", 3),
                   L("C.8.b)", "Dettes au titre de la sécurité sociale", "dettes_sociales", 3),
                   L("C.8.c)", "Autres dettes", "autres_dettes_court", 3)]
    else:
        passif += [L("C.a)", "dont la durée résiduelle est inférieure ou égale à un an", "dettes_court", 1),
                   L("C.b)", "dont la durée résiduelle est supérieure à un an", "credit_long", 1)]
    passif += [L("D.", "Comptes de régularisation", "regul_passif", 0),
               L("", "Total du bilan (passif)", "total_passif", 0, True)]

    if complet:
        pp = [L("1.", "Chiffre d'affaires net", "ca", 1),
              L("2.", "Variation du stock de produits finis et en cours de fabrication", "variation", 1),
              L("3.", "Travaux effectués par l'entreprise pour elle-même et portés à l'actif", "travaux", 1),
              L("4.", "Autres produits d'exploitation", "autres_produits", 1),
              L("5.", "Matières premières et consommables et autres charges externes", "matieres_externes", 1),
              L("5.a)", "Matières premières et consommables", "matieres", 3),
              L("5.b)", "Autres charges externes", "charges_externes", 3)]
    else:
        pp = [L("1. à 5.", "Résultat brut", "resultat_brut", 0, True)]
    pp += [L("6.", "Frais de personnel", "personnel", 1),
           L("6.a)", "Salaires et traitements", "salaires", 3),
           L("6.b)", "Charges sociales", "charges_sociales", 3),
           L("7.", "Corrections de valeur", "corrections", 1),
           L("7.a)", "sur frais d'établissement et sur immobilisations corporelles et incorporelles",
             "cv_immobilisations", 3),
           L("7.b)", "sur éléments de l'actif circulant", "cv_circulant", 3),
           L("8.", "Autres charges d'exploitation", "autres_charges", 1),
           L("11.", "Autres intérêts et autres produits financiers", "produits_financiers", 1),
           L("14.", "Intérêts et autres charges financières", "charges_financieres", 1),
           L("15.", "Impôts sur le résultat", "impots_resultat", 1),
           L("16.", "Résultat après impôts sur le résultat", "apres_impots", 0, True),
           L("17.", "Autres impôts ne figurant pas sous les postes 1. à 16.", "autres_impots", 1),
           L("18.", "Résultat de l'exercice", "resultat", 0, True)]
    return actif, passif, pp


# Poste du compte de profits et pertes pour le détail par compte PCN : (ordre, code, libellé)
PP_RUBRIQUE = {
    "chiffre_affaires": (1, "1.", "Chiffre d'affaires net"),
    "variation_en_cours": (2, "2.", "Variation du stock de produits finis et en cours de fabrication"),
    "production_immobilisee": (3, "3.", "Travaux effectués par l'entreprise pour elle-même et portés à l'actif"),
    "autres_produits_exploitation": (4, "4.", "Autres produits d'exploitation"),
    "produits_non_recurrents_exploitation": (4, "4.", "Autres produits d'exploitation"),
    "approvisionnements": (5, "5.a)", "Matières premières et consommables"),
    "services": (6, "5.b)", "Autres charges externes"),
    "remunerations": (7, "6.", "Frais de personnel"),
    "amortissements": (8, "7.a)", "Corrections de valeur sur frais d'établissement et immobilisations"),
    "reductions_valeur": (9, "7.b)", "Corrections de valeur sur éléments de l'actif circulant"),
    "provisions_rc": (10, "8.", "Autres charges d'exploitation"),
    "autres_charges_exploitation": (10, "8.", "Autres charges d'exploitation"),
    "charges_non_recurrentes_exploitation": (10, "8.", "Autres charges d'exploitation"),
    "produits_financiers": (11, "11.", "Autres intérêts et autres produits financiers"),
    "charges_financieres": (12, "14.", "Intérêts et autres charges financières"),
    "impots": (13, "15.", "Impôts sur le résultat"),
    "autres_resultat": (14, "17.", "Autres impôts ne figurant pas sous les postes 1. à 16."),
}


def detail_resultat_lu(ca, cb, pays="LU"):
    """Détail du compte de profits et pertes par compte PCN, exercices N et N-1."""
    from .plans_comptables import compte_national

    dn, dn1 = ca.get("detail_resultat") or {}, cb.get("detail_resultat") or {}
    postes = {}
    for c in sorted(set(dn) | set(dn1)):
        x = dn.get(c) or dn1.get(c)
        ordre, code, libelle = PP_RUBRIQUE.get(x["rubrique"], (99, "", x["rubrique"]))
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
            "produit": ordre in (1, 2, 3, 4, 11),
        })
    return groupes


def irc(revenu):
    """Impôt sur le revenu des collectivités (années d'imposition 2025 et 2026), hors fonds pour l'emploi."""
    r = Decimal(revenu or 0)
    if r <= 0:
        return ZERO
    if r <= IRC_SEUIL_BAS:
        impot = r * IRC_TAUX_REDUIT / 100
    elif r <= IRC_SEUIL_HAUT:
        impot = IRC_FORFAIT_TRANCHE + (r - IRC_SEUIL_BAS) * IRC_TAUX_TRANCHE / 100
    else:
        impot = r * IRC_TAUX_NORMAL / 100
    return impot.quantize(Q2)


def icc(benefice, taux_communal=ICC_TAUX_COMMUNAL):
    """Impôt commercial communal : (bénéfice − 17 500 €) × 3 % × taux communal."""
    b = max(Decimal(benefice or 0) - ICC_ABATTEMENT, ZERO)
    return (b * ICC_BASE_ASSIETTE / 100 * Decimal(taux_communal) / 100).quantize(Q2)


def impots_lu(ca, taux_communal=ICC_TAUX_COMMUNAL):
    x = _postes(ca)
    base = max(x["avant_impots"], ZERO)
    impot_irc = irc(base)
    fonds = (impot_irc * FONDS_EMPLOI / 100).quantize(Q2)
    impot_icc = icc(base, taux_communal)
    total = impot_irc + fonds + impot_icc
    return {
        "avant_impots": x["avant_impots"], "irc": impot_irc, "fonds_emploi": fonds, "icc": impot_icc,
        "total": total, "taux_effectif": (total / base * 100).quantize(Q2) if base else ZERO,
        "comptabilise": x["impots_resultat"],
        "taux_reduit": IRC_TAUX_REDUIT, "taux_normal": IRC_TAUX_NORMAL, "seuil_bas": IRC_SEUIL_BAS,
        "seuil_haut": IRC_SEUIL_HAUT, "forfait": IRC_FORFAIT_TRANCHE, "taux_tranche": IRC_TAUX_TRANCHE,
        "taux_fonds": FONDS_EMPLOI, "abattement": ICC_ABATTEMENT, "taux_communal": Decimal(taux_communal),
        "taux_icc": (ICC_BASE_ASSIETTE * Decimal(taux_communal) / 100).quantize(Q2),
    }
