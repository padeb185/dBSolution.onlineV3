"""
Simulateur de financement d'un véhicule VTC : achat comptant, crédit, leasing financier, renting.

Sur la durée choisie (en mois), pour chaque mode :
    • décaissement initial (apport, ou prix TVAC pour l'achat comptant, TVA récupérée ensuite) ;
    • mensualité (annuité constante, voiture_exemplaire.financement.mensualite_calculee) ;
    • total payé HTVA + TVA non déductible, valeur de revente en fin de période (pas de revente en renting) ;
    • frais annuels (entretien, assurance, pneus…) ajoutés, sauf en renting quand ils sont compris dans le loyer ;
    • coût net = total payé − revente + frais ; ramené au mois, au jour calendrier, au jour travaillé, au km ;
    • coût après impôt (facultatif) = coût net × (1 − taux d'imposition) : loyers, intérêts, amortissement et
      frais étant des charges déductibles (estimation : réintégrations et limites de déduction non comprises).
Toutes les valeurs sont des hypothèses saisies par l'utilisateur ; rien n'est inventé par le simulateur.
"""
from decimal import Decimal, ROUND_HALF_UP

from django.utils.translation import gettext_lazy as _

ZERO = Decimal("0.00")

MODES = [("achat", _("Achat comptant")), ("credit", _("Crédit")), ("leasing", _("Leasing financier")),
         ("renting", _("Renting / leasing opérationnel"))]


def r2(x):
    return Decimal(x or 0).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _d(x):
    return Decimal(str(x)) if x not in (None, "") else ZERO


def mensualite(capital, taux_annuel, n, residuelle=ZERO):
    from voiture.voiture_exemplaire.financement import mensualite_calculee
    return mensualite_calculee(capital, taux_annuel, n, residuelle)


def simuler(p):
    """
    `p` : dict des hypothèses (Decimal / int) : prix_htva, taux_tva, tva_deductible, duree_mois, km_an,
    jours_travailles_an, valeur_revente, frais_annuels, apport_credit, taux_credit, apport_leasing, taux_leasing,
    valeur_residuelle, loyer_renting, apport_renting, renting_services, taux_impot (facultatif).
    """
    n = int(p["duree_mois"])
    annees = Decimal(n) / 12
    prix = _d(p["prix_htva"])
    tva_taux = _d(p["taux_tva"]) / 100
    ded = _d(p["tva_deductible"]) / 100
    nd = 1 - ded
    revente = _d(p.get("valeur_revente"))
    frais = r2(_d(p.get("frais_annuels")) * annees)
    jours_cal = Decimal(n) * Decimal("365.25") / 12
    jours_trav = annees * _d(p["jours_travailles_an"])
    km = annees * _d(p["km_an"])
    taux_impot = _d(p.get("taux_impot")) / 100 if p.get("taux_impot") not in (None, "") else None
    res = []

    # Achat comptant
    tva_prix = r2(prix * tva_taux)
    res.append({
        "mode": "achat", "initial": r2(prix + tva_prix), "mensualite": ZERO, "interets": ZERO,
        "paye_ht": prix, "tva_nd": r2(tva_prix * nd), "revente": revente, "frais": frais,
    })

    # Crédit : le prêt finance le prix TVAC − apport ; la TVA déductible est récupérée sur la facture d'achat
    apport = _d(p.get("apport_credit"))
    capital = max(r2(prix + tva_prix - apport), ZERO)
    m = mensualite(capital, p.get("taux_credit"), n)
    interets = max(r2(m * n - capital), ZERO)
    res.append({
        "mode": "credit", "initial": apport, "mensualite": m, "interets": interets,
        "paye_ht": r2(prix + interets), "tva_nd": r2(tva_prix * nd), "revente": revente, "frais": frais,
    })

    # Leasing financier : loyers HTVA (+ TVA), option d'achat (valeur résiduelle) levée en fin de contrat
    apport = _d(p.get("apport_leasing"))
    residuelle = _d(p.get("valeur_residuelle"))
    capital = max(r2(prix - apport), ZERO)
    m = mensualite(capital, p.get("taux_leasing"), n, residuelle)
    total_ht = r2(apport + m * n + residuelle)
    res.append({
        "mode": "leasing", "initial": r2(apport * (1 + tva_taux)), "mensualite": m,
        "interets": max(r2(total_ht - prix), ZERO), "paye_ht": total_ht, "tva_nd": r2(total_ht * tva_taux * nd),
        "revente": revente, "frais": frais,
    })

    # Renting : loyers HTVA (+ TVA), pas de revente ; frais compris ou non dans le loyer
    apport = _d(p.get("apport_renting"))
    loyer = _d(p.get("loyer_renting"))
    total_ht = r2(apport + loyer * n)
    res.append({
        "mode": "renting", "initial": r2(apport * (1 + tva_taux)), "mensualite": r2(loyer), "interets": ZERO,
        "paye_ht": total_ht, "tva_nd": r2(total_ht * tva_taux * nd), "revente": ZERO,
        "frais": ZERO if p.get("renting_services") else frais, "renting_sans_loyer": not loyer,
    })

    libelles = dict(MODES)
    for r in res:
        r["libelle"] = libelles[r["mode"]]
        r["cout_net"] = r2(r["paye_ht"] + r["tva_nd"] - r["revente"] + r["frais"])
        r["par_mois"] = r2(r["cout_net"] / n) if n else None
        r["par_jour"] = r2(r["cout_net"] / jours_cal) if jours_cal else None
        r["par_jour_travaille"] = r2(r["cout_net"] / jours_trav) if jours_trav else None
        r["par_km"] = (r["cout_net"] / km).quantize(Decimal("0.001")) if km else None
        r["apres_impot"] = r2(r["cout_net"] * (1 - taux_impot)) if taux_impot is not None else None
    valides = [r for r in res if not r.get("renting_sans_loyer")]
    if valides:
        moins_cher = min(valides, key=lambda r: r["cout_net"])
        for r in res:
            r["meilleur"] = r is moins_cher
            r["ecart"] = r2(r["cout_net"] - moins_cher["cout_net"]) if r in valides else None
    maximum = max((r["cout_net"] for r in valides), default=ZERO)
    for r in res:
        r["barre"] = int(r["cout_net"] / maximum * 100) if maximum > 0 and r in valides else 0
    return {"modes": res, "km_total": r2(km), "jours": r2(jours_cal), "jours_travailles": r2(jours_trav),
            "annees": annees}
