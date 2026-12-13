"""
Indépendant (personne physique, Belgique) : comptabilité simplifiée et estimations fiscales et sociales.

Comptabilité simplifiée (art. III.85, § 1er du Code de droit économique et AR d'exécution) : permise si le chiffre
d'affaires du dernier exercice, hors TVA, ne dépasse pas 500 000 €. Elle comprend le journal des achats, le journal
des ventes, le journal financier (banque et caisse) et l'inventaire annuel. Les livres sont tirés des mêmes écritures
que le journal général de l'application (compta.journal.ecritures_societe) :
    • ventes  : journal VEN, une ligne par pièce (HTVA = classe 7, TVA = 451, TVAC = 400) ;
    • achats  : journal ACH, une ligne par pièce (HTVA = classes 2, 3, 6, TVA déductible = 411, total) ;
    • financier : mouvements des comptes 55 (banques) et 57 (caisse), recettes, dépenses et solde ;
    • inventaire : actif et passif au 31/12 (schéma abrégé), immobilisations.

Résultat de l'indépendant : produits (classe 7) − charges professionnelles (classe 6 hors impôts sur le résultat),
amortissements compris.

Cotisations sociales 2026, indépendant à titre principal (SPF Sécurité sociale, « Note de cotisations 2026 ») :
20,50 % du revenu R jusqu'à 75 024,54 €, sur un R minimum de 17 374,08 € ; 14,16 % de 75 024,54 € à
110 562,42 € ; rien au-delà. Minimum 890,42 € et maximum 5 103,05 € par trimestre. Estimation sur le revenu de
l'année même (régularisation ultérieure), sans frais de gestion de la caisse d'assurances sociales.
R = bénéfice − cotisations (les cotisations sont des frais professionnels).

IPP (revenus 2026, exercice d'imposition 2027, art. 130 et 131 CIR 92) : 25 % jusqu'à 16 720 €, 40 % jusqu'à
29 510 €, 45 % jusqu'à 51 070 €, 50 % au-delà ; quotité exemptée de base 11 550 € (loi du 15 juillet 2026 portant
réforme de l'IPP). La réduction pour la quotité exemptée est estimée à 25 % de celle-ci (le barème distinct de la
quotité n'est pas appliqué). Isolé sans enfant, sans autres revenus, sans additionnels communaux (variables selon
la commune), sans versements anticipés ni majoration.
"""
from decimal import Decimal

from django.utils.translation import gettext_lazy as _

ZERO = Decimal("0.00")
Q2 = Decimal("0.01")

SEUIL_COMPTABILITE_SIMPLIFIEE = Decimal("500000")

# Cotisations sociales 2026 – indépendant à titre principal
COT_TAUX_1 = Decimal("20.50")
COT_TAUX_2 = Decimal("14.16")
COT_PLAFOND_1 = Decimal("75024.54")
COT_PLAFOND_2 = Decimal("110562.42")
COT_REVENU_MINIMUM = Decimal("17374.08")
COT_MIN_TRIMESTRE = Decimal("890.42")
COT_MAX_TRIMESTRE = Decimal("5103.05")

# IPP – revenus 2026 (exercice d'imposition 2027)
IPP_TRANCHES = [(Decimal("16720"), Decimal("25")), (Decimal("29510"), Decimal("40")),
                (Decimal("51070"), Decimal("45")), (None, Decimal("50"))]
IPP_QUOTITE_EXEMPTEE = Decimal("11550")


def _d(x):
    return Decimal(x or 0)


# ------------------------------------------------------------------ Livres
def journal_ventes(ecritures):
    pieces = {}
    for e in ecritures:
        if e["journal"] != "VEN":
            continue
        cle = (e["date"], str(e.get("piece") or ""))
        p = pieces.setdefault(cle, {"date": e["date"], "piece": cle[1], "libelle": e.get("libelle") or "",
                                    "htva": ZERO, "tva": ZERO, "tvac": ZERO})
        if not p["libelle"] and e.get("libelle"):
            p["libelle"] = e["libelle"]
        c = str(e.get("compte_pcmn") or e["compte"])
        if c.startswith("7"):
            p["htva"] += _d(e["credit"]) - _d(e["debit"])
        elif c.startswith("451"):
            p["tva"] += _d(e["credit"]) - _d(e["debit"])
        elif c.startswith("40"):
            p["tvac"] += _d(e["debit"]) - _d(e["credit"])
    return [pieces[k] for k in sorted(pieces)]


def journal_achats(ecritures):
    pieces = {}
    for e in ecritures:
        if e["journal"] != "ACH":
            continue
        cle = (e["date"], str(e.get("piece") or ""))
        p = pieces.setdefault(cle, {"date": e["date"], "piece": cle[1], "libelle": e.get("libelle") or "",
                                    "htva": ZERO, "tva": ZERO, "total": ZERO})
        if not p["libelle"] and e.get("libelle"):
            p["libelle"] = e["libelle"]
        c = str(e.get("compte_pcmn") or e["compte"])
        if c[:1] in ("2", "3", "6"):
            p["htva"] += _d(e["debit"]) - _d(e["credit"])
        elif c.startswith("411"):
            p["tva"] += _d(e["debit"]) - _d(e["credit"])
        elif c.startswith("44") or c.startswith("55") or c.startswith("57"):
            p["total"] += _d(e["credit"]) - _d(e["debit"])
    for p in pieces.values():
        if not p["total"]:
            p["total"] = p["htva"] + p["tva"]
    return [pieces[k] for k in sorted(pieces)]


def journal_financier(ecritures, soldes_ouverture=None):
    """Mouvements des comptes 55 (banques) et 57 (caisse) : recette (débit), dépense (crédit), solde par compte."""
    soldes = {k: _d(v) for k, v in (soldes_ouverture or {}).items()}
    lignes = []
    for e in sorted(ecritures, key=lambda e: (e["date"], str(e.get("piece") or ""))):
        c = str(e.get("compte_pcmn") or e["compte"])
        if not (c.startswith("55") or c.startswith("57")):
            continue
        recette, depense = _d(e["debit"]), _d(e["credit"])
        if not recette and not depense:
            continue
        soldes[c] = soldes.get(c, ZERO) + recette - depense
        lignes.append({"date": e["date"], "piece": str(e.get("piece") or ""), "compte": e["compte"],
                       "intitule": e.get("intitule") or "", "libelle": e.get("libelle") or "",
                       "caisse": c.startswith("57"), "recette": recette, "depense": depense, "solde": soldes[c]})
    return lignes


def totaux(lignes, *cles):
    return {k: sum((l[k] for l in lignes), ZERO) for k in cles}


# ------------------------------------------------------------------ Résultat
POSTES_RESULTAT = [
    ("produits", _("Recettes professionnelles (chiffre d'affaires et autres produits)"),
     ("chiffre_affaires", "variation_en_cours", "production_immobilisee", "autres_produits_exploitation",
      "produits_non_recurrents_exploitation", "produits_financiers")),
    ("marchandises", _("Achats de marchandises et approvisionnements"), ("approvisionnements",)),
    ("services", _("Services et biens divers (loyers, énergie, véhicules, honoraires…)"), ("services",)),
    ("personnel", _("Rémunérations du personnel"), ("remunerations",)),
    ("amortissements", _("Amortissements"), ("amortissements",)),
    ("autres", _("Autres charges professionnelles (taxes, réductions de valeur, provisions…)"),
     ("reductions_valeur", "provisions_rc", "autres_charges_exploitation", "charges_non_recurrentes_exploitation")),
    ("financieres", _("Charges financières (intérêts)"), ("charges_financieres",)),
]


def resultat_independant(ca):
    R = ca["resultat"]
    postes = {k: sum((_d(R.get(r)) for r in rubriques), ZERO) for k, _lib, rubriques in POSTES_RESULTAT}
    charges = sum((v for k, v in postes.items() if k != "produits"), ZERO)
    return {"postes": [(k, lib, postes[k]) for k, lib, _r in POSTES_RESULTAT], "produits": postes["produits"],
            "charges": charges, "benefice": postes["produits"] - charges}


def cotisations_sociales(revenu):
    """Cotisations annuelles sur le revenu R (indépendant à titre principal, 2026)."""
    r = max(_d(revenu), COT_REVENU_MINIMUM)
    c = min(r, COT_PLAFOND_1) * COT_TAUX_1 / 100
    if r > COT_PLAFOND_1:
        c += (min(r, COT_PLAFOND_2) - COT_PLAFOND_1) * COT_TAUX_2 / 100
    trimestre = min(max((c / 4).quantize(Q2), COT_MIN_TRIMESTRE), COT_MAX_TRIMESTRE)   # montants trimestriels
    return trimestre * 4


def cotisations_sur_benefice(benefice):
    """Cotisations et revenu R quand les cotisations sont déduites du bénéfice : R = bénéfice − cotisations."""
    b = _d(benefice)
    c = cotisations_sociales(b)
    for _i in range(50):
        r = b - c
        nouveau = cotisations_sociales(r)
        if abs(nouveau - c) < Q2:
            c = nouveau
            break
        c = nouveau
    return c, (b - c).quantize(Q2)


def ipp(revenu_imposable):
    """IPP estimé (barème des revenus 2026) moins la réduction pour la quotité exemptée (25 %)."""
    r = max(_d(revenu_imposable), ZERO)
    impot, bas = ZERO, ZERO
    for plafond, taux in IPP_TRANCHES:
        haut = r if plafond is None else min(r, plafond)
        if haut > bas:
            impot += (haut - bas) * taux / 100
        if plafond is None or r <= plafond:
            break
        bas = plafond
    reduction = min(IPP_QUOTITE_EXEMPTEE, r) * Decimal("25") / 100
    return max(impot - reduction, ZERO).quantize(Q2), impot.quantize(Q2), reduction.quantize(Q2)


def estimations(ca):
    res = resultat_independant(ca)
    benefice = res["benefice"]
    cotisations, revenu_net = cotisations_sur_benefice(max(benefice, ZERO))
    impot, impot_bareme, reduction = ipp(revenu_net)
    return dict(res, cotisations=cotisations, cotisations_trimestre=(cotisations / 4).quantize(Q2),
                revenu_net=revenu_net, ipp=impot, ipp_bareme=impot_bareme, reduction_quotite=reduction,
                net_apres_impots=(revenu_net - impot).quantize(Q2),
                taux_moyen=(impot / revenu_net * 100).quantize(Q2) if revenu_net > 0 else ZERO,
                quotite=IPP_QUOTITE_EXEMPTEE, seuil=SEUIL_COMPTABILITE_SIMPLIFIEE)
