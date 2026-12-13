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
110 562,42 € ; rien au-delà. Minimum 890,42 € et maximum 5 103,05 € par trimestre, hors frais de gestion.
    • provisoires : revenu de l'année N-3 × 676,50 / 630,85 ; débutant (année incomplète du début et 3 premières
      années civiles complètes) : revenu minimum ou revenu estimé choisi ;
    • définitives : revenu de l'année N, puis régularisation (définitives − provisoires) ;
    • frais de gestion de la caisse : 3,05 % à 4,25 % des cotisations selon la caisse.
Les cotisations payées dans l'année (provisoires et régularisations, frais compris) sont des frais professionnels.

PLCI 2026 (circulaire 2026/C/93) : déductible jusqu'à 8,50 % (9,78 % PLCI sociale) du revenu des cotisations
provisoires, plafond 4 251,39 € (4 891,60 €).

IPP (revenus 2026, exercice d'imposition 2027, loi du 15 juillet 2026) : barème 25 / 40 / 45 / 50 % (16 720,
29 510, 51 070 €) ; quotité exemptée 11 550 € et suppléments (1 enfant 2 130 €, 2 enfants 5 130 €, 3 enfants
11 440 €, 4 enfants 18 510 €, + 7 070 € par enfant au-delà, isolé avec enfant 1 980 €), réduction calculée selon
l'art. 134 (25 % jusqu'à 11 750 €, 30 % jusqu'à 16 720 €, 40 % jusqu'à 27 860 €, 45 % jusqu'à 51 070 €, 50 %) ;
quotient conjugal 30 %, plafond 11 780 € (12 790 € si les deux conjoints ont 66 ans) ; taxe additionnelle
communale au taux de la commune ; versements anticipés : plus de majoration pour les bénéfices, bonification de
3 / 2,5 / 2 / 1,5 / 1 % (VA1 à VA5) dans la limite de 106 % de l'impôt.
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
# Réduction d'impôt sur la quotité exemptée (art. 134 CIR 92), exercice 2027
QUOTITE_TRANCHES = [(Decimal("11750"), Decimal("25")), (Decimal("16720"), Decimal("30")),
                    (Decimal("27860"), Decimal("40")), (Decimal("51070"), Decimal("45")), (None, Decimal("50"))]
# Suppléments de quotité exemptée (art. 132 et 133 CIR 92), exercice 2027 – loi du 15 juillet 2026,
# indexation gelée au niveau de l'exercice 2026 (4 enfants et au-delà, isolé avec enfant)
SUPPLEMENT_ENFANTS = {1: Decimal("2130"), 2: Decimal("5130"), 3: Decimal("11440"), 4: Decimal("18510")}
SUPPLEMENT_ENFANT_AU_DELA = Decimal("7070")
SUPPLEMENT_ISOLE_ENFANT = Decimal("1980")
CREDIT_ENFANT_MAX = Decimal("550")            # crédit d'impôt remboursable, gelé (loi du 18 décembre 2025)
# Quotient conjugal (art. 87 et 88 CIR 92), exercice 2027 – loi du 15 juillet 2026
QUOTIENT_CONJUGAL_TAUX = Decimal("30")
QUOTIENT_CONJUGAL = Decimal("11780")
QUOTIENT_CONJUGAL_66 = Decimal("12790")      # deux conjoints de 66 ans au 1er janvier 2027
# Versements anticipés, revenus 2026 : bonification VA1 à VA5 (pas de majoration pour les bénéfices et profits)
TAUX_BONIFICATION_VA = [Decimal("3"), Decimal("2.5"), Decimal("2"), Decimal("1.5"), Decimal("1")]
DATES_VA = {2026: ["10/04/2026", "10/07/2026", "12/10/2026", "21/12/2026", "22/02/2027"]}


def dates_va(annee):
    return DATES_VA.get(annee, [None] * 5)

# Cotisations provisoires 2026 : revenu de 2023 × 676,50 / 630,85 (coefficient de réévaluation)
COEFFICIENT_REEVALUATION = Decimal("676.50") / Decimal("630.85")
# Frais de gestion : de 3,05 % à 4,25 % selon la caisse ; taux le plus élevé de cette fourchette à défaut de saisie
FRAIS_GESTION_DEFAUT = Decimal("4.25")
# PLCI 2026 (circulaire 2026/C/93) : % du revenu des cotisations provisoires, plafond
PLCI_ORDINAIRE = (Decimal("8.50"), Decimal("4251.39"))
PLCI_SOCIALE = (Decimal("9.78"), Decimal("4891.60"))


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
    """Cotisations annuelles sur le revenu R (indépendant à titre principal, 2026), hors frais de gestion."""
    r = max(_d(revenu), COT_REVENU_MINIMUM)
    c = min(r, COT_PLAFOND_1) * COT_TAUX_1 / 100
    if r > COT_PLAFOND_1:
        c += (min(r, COT_PLAFOND_2) - COT_PLAFOND_1) * COT_TAUX_2 / 100
    trimestre = min(max((c / 4).quantize(Q2), COT_MIN_TRIMESTRE), COT_MAX_TRIMESTRE)   # montants trimestriels
    return trimestre * 4


def cotisations_sur_benefice(benefice):
    """Cotisations et revenu R quand les cotisations de l'année sont déduites du bénéfice : R = bénéfice − cotisations."""
    b = _d(benefice)
    c = cotisations_sociales(b)
    for _i in range(50):
        nouveau = cotisations_sociales(b - c)
        if abs(nouveau - c) < Q2:
            c = nouveau
            break
        c = nouveau
    return c, (b - c).quantize(Q2)


def _bareme(montant, tranches):
    r = max(_d(montant), ZERO)
    impot, bas = ZERO, ZERO
    for plafond, taux in tranches:
        haut = r if plafond is None else min(r, plafond)
        if haut > bas:
            impot += (haut - bas) * taux / 100
        if plafond is None or r <= plafond:
            break
        bas = plafond
    return impot.quantize(Q2)


def ipp(revenu_imposable, quotite=IPP_QUOTITE_EXEMPTEE):
    """IPP (barème des revenus 2026) moins la réduction pour la quotité exemptée (art. 134 CIR 92)."""
    r = max(_d(revenu_imposable), ZERO)
    impot = _bareme(r, IPP_TRANCHES)
    reduction = _bareme(min(_d(quotite), r), QUOTITE_TRANCHES)
    return max(impot - reduction, ZERO).quantize(Q2), impot, reduction


# ------------------------------------------------------------------ Paramètres de l'estimation
class _Defaut:
    debut_activite = None
    revenu_reference = None
    base_provisoire_volontaire = None
    cotisations_payees = None
    frais_gestion = None
    plci = ZERO
    plci_sociale = False
    taux_communal = None
    va1 = va2 = va3 = va4 = va5 = ZERO
    situation = "isole"
    conjoint_revenus = ZERO
    conjoints_66_ans = False
    enfants = 0
    autres_revenus = ZERO


def debutant(debut, annee):
    """Début d'activité : l'année incomplète du début et les 3 premières années civiles complètes."""
    if not debut:
        return False
    premiere_complete = debut.year if (debut.month, debut.day) == (1, 1) else debut.year + 1
    return debut.year <= annee <= premiere_complete + 2


def supplement_enfants(n):
    n = int(n or 0)
    if n <= 0:
        return ZERO
    if n <= 4:
        return SUPPLEMENT_ENFANTS[n]
    return SUPPLEMENT_ENFANTS[4] + SUPPLEMENT_ENFANT_AU_DELA * (n - 4)


def bonification_va(versements, impot_reference):
    """Bonification des versements anticipés (taux 3 / 2,5 / 2 / 1,5 / 1 %), dans la limite de 106 % de l'impôt."""
    reste = max(_d(impot_reference), ZERO) * Decimal("1.06")
    total, lignes = ZERO, []
    for i, (montant, taux) in enumerate(zip(versements, TAUX_BONIFICATION_VA), start=1):
        utile = min(max(_d(montant), ZERO), reste)
        reste -= utile
        b = (utile * taux / 100).quantize(Q2)
        total += b
        lignes.append({"numero": i, "montant": _d(montant), "utile": utile, "taux": taux, "bonification": b})
    return total, lignes


def estimations(ca, parametres=None, annee=2026, benefice_n3=None):
    """
    Estimation complète : cotisations provisoires (N-3 réévalué ou début d'activité) et définitives (revenu de N),
    frais de gestion, PLCI, IPP du ménage (quotient conjugal, enfants à charge), additionnels communaux et
    bonification des versements anticipés.
    """
    p = parametres or _Defaut()
    res = resultat_independant(ca)
    benefice = res["benefice"]
    frais_taux = _d(p.frais_gestion) if p.frais_gestion is not None else FRAIS_GESTION_DEFAUT
    frais_saisis = p.frais_gestion is not None

    # Cotisations provisoires de l'année
    est_debutant = debutant(p.debut_activite, annee)
    reference_source = None
    if est_debutant:
        base_prov = max(_d(p.base_provisoire_volontaire), COT_REVENU_MINIMUM)
        reference = None
    else:
        reference = p.revenu_reference
        reference_source = "saisi"
        if reference is None and benefice_n3 is not None:
            reference, reference_source = benefice_n3, "application"
        if reference is None:
            reference_source = None
        base_prov = (max(_d(reference), ZERO) * COEFFICIENT_REEVALUATION).quantize(Q2) if reference is not None else None
    if base_prov is not None:
        prov = cotisations_sociales(base_prov)
    else:
        prov = None
    prov_frais = (prov * frais_taux / 100).quantize(Q2) if prov is not None else None

    # Cotisations déduites dans l'année : montants payés (saisis) ou provisoires estimées
    if p.cotisations_payees is not None:
        payees, payees_source = _d(p.cotisations_payees), "saisi"
    elif prov is not None:
        payees, payees_source = prov + prov_frais, "provisoires"
    else:
        payees, payees_source = None, "definitives"

    # PLCI déductible : % du revenu des cotisations provisoires, plafonné
    base_plci = base_prov if base_prov is not None else COT_REVENU_MINIMUM
    taux_plci, plafond_plci = (PLCI_SOCIALE if p.plci_sociale else PLCI_ORDINAIRE)
    plci_max = min((base_plci * taux_plci / 100).quantize(Q2), plafond_plci)
    plci_ded = min(max(_d(p.plci), ZERO), plci_max)

    if payees is None:
        # Pas de référence connue : cotisations de l'année calculées sur le revenu de l'année même (point fixe)
        k = 1 + frais_taux / 100
        b = max(benefice - plci_ded, ZERO)
        c = cotisations_sociales(b)
        for _i in range(50):
            nouveau = cotisations_sociales(b - c * k)
            if abs(nouveau - c) < Q2:
                c = nouveau
                break
            c = nouveau
        payees = (c * k).quantize(Q2)
    revenu_net = (benefice - plci_ded - payees).quantize(Q2)

    # Cotisations définitives de l'année (revenu de N) et régularisation
    definitives = cotisations_sociales(max(revenu_net, ZERO))
    def_frais = (definitives * frais_taux / 100).quantize(Q2)
    regularisation = (definitives + def_frais - prov - prov_frais) if prov is not None else None

    # IPP du ménage
    couple = p.situation == "couple"
    pro_c = max(revenu_net, ZERO) + _d(p.autres_revenus)
    pro_p = max(_d(p.conjoint_revenus), ZERO) if couple else ZERO
    quotient = ZERO
    if couple:
        plafond_q = QUOTIENT_CONJUGAL_66 if p.conjoints_66_ans else QUOTIENT_CONJUGAL
        attribuable = (pro_c + pro_p) * QUOTIENT_CONJUGAL_TAUX / 100 - pro_p
        if attribuable > 0 and pro_c > pro_p:
            quotient = min(attribuable, plafond_q).quantize(Q2)
    imposable_c, imposable_p = (pro_c - quotient).quantize(Q2), (pro_p + quotient).quantize(Q2)
    supp = supplement_enfants(p.enfants)
    if not couple and int(p.enfants or 0) > 0:
        supp += SUPPLEMENT_ISOLE_ENFANT
    supp_au_contribuable = (not couple) or imposable_c >= imposable_p
    quotite_c = IPP_QUOTITE_EXEMPTEE + (supp if supp_au_contribuable else ZERO)
    quotite_p = IPP_QUOTITE_EXEMPTEE + (ZERO if supp_au_contribuable else supp)

    def personne(imposable, quotite, avec_enfants):
        impot, bareme, reduction = ipp(imposable, quotite)
        credit = ZERO
        if avec_enfants and quotite > imposable and int(p.enfants or 0) > 0:
            inutilisee = _bareme(quotite, QUOTITE_TRANCHES) - reduction
            credit = min(inutilisee, CREDIT_ENFANT_MAX * int(p.enfants)).quantize(Q2)
        return {"imposable": imposable, "quotite": quotite, "bareme": bareme, "reduction": reduction,
                "impot": impot, "credit": credit}

    contribuable = personne(imposable_c, quotite_c, supp_au_contribuable)
    conjoint = personne(imposable_p, quotite_p, not supp_au_contribuable) if couple else None
    taux_com = _d(p.taux_communal) if p.taux_communal is not None else ZERO
    for x in (contribuable, conjoint):
        if x:
            x["communal"] = (x["impot"] * taux_com / 100).quantize(Q2)
    impot_etat = contribuable["impot"] + (conjoint["impot"] if conjoint else ZERO)
    communal = contribuable["communal"] + (conjoint["communal"] if conjoint else ZERO)
    credits = contribuable["credit"] + (conjoint["credit"] if conjoint else ZERO)
    versements = [p.va1, p.va2, p.va3, p.va4, p.va5]
    bonification, lignes_va = bonification_va(versements, contribuable["impot"])
    total_va = sum((_d(v) for v in versements), ZERO)
    impot_total = (impot_etat + communal - credits - bonification).quantize(Q2)
    solde = (impot_total - total_va).quantize(Q2)
    net = (revenu_net - (contribuable["impot"] + contribuable["communal"] - contribuable["credit"] - bonification)).quantize(Q2)

    return dict(res,
                # cotisations
                debutant=est_debutant, reference=reference, reference_source=reference_source,
                coefficient=COEFFICIENT_REEVALUATION, base_provisoire=base_prov,
                provisoires=prov, provisoires_frais=prov_frais,
                provisoires_total=(prov + prov_frais) if prov is not None else None,
                provisoires_trimestre=((prov + prov_frais) / 4).quantize(Q2) if prov is not None else None,
                frais_taux=frais_taux, frais_saisis=frais_saisis,
                cotisations=payees, cotisations_source=payees_source,
                cotisations_trimestre=(payees / 4).quantize(Q2),
                definitives=definitives, definitives_frais=def_frais, definitives_total=definitives + def_frais,
                regularisation=regularisation,
                plci=_d(p.plci), plci_deductible=plci_ded, plci_max=plci_max,
                revenu_net=revenu_net,
                # IPP
                couple=couple, quotient=quotient, contribuable=contribuable, conjoint=conjoint,
                supplement=supp, enfants=int(p.enfants or 0), autres_revenus=_d(p.autres_revenus),
                taux_communal=p.taux_communal, communal=communal, impot_etat=impot_etat, credits=credits,
                lignes_va=lignes_va, bonification=bonification, total_va=total_va,
                impot_total=impot_total, solde=solde, impot_brut=impot_etat + communal, conjoint_revenus=pro_p,
                ipp=contribuable["impot"], ipp_bareme=contribuable["bareme"],
                reduction_quotite=contribuable["reduction"],
                net_apres_impots=net,
                taux_moyen=((impot_total / (pro_c + pro_p)) * 100).quantize(Q2) if (pro_c + pro_p) > 0 else ZERO,
                quotite=IPP_QUOTITE_EXEMPTEE, seuil=SEUIL_COMPTABILITE_SIMPLIFIEE)
