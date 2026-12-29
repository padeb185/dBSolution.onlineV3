"""
Consultation d'un compte (extrait du grand livre) : toutes les écritures d'un compte (ex. 400000 Clients)
sur une période, avec report à nouveau, solde progressif, contreparties de chaque pièce et totaux.

- Le compte saisi est cherché tel quel ; un numéro plus court sert de racine (« 40 » → tous les comptes 40…).
- Comptes dans le plan du pays de la société (comme le journal général).
- Report à nouveau : comptes de bilan (classes 1 à 5 PCMN) = solde de toutes les écritures avant la période ;
  comptes de résultat (classes 6 et 7 PCMN) = écritures depuis le 1er janvier de l'année du début de période.
"""
from collections import defaultdict
from datetime import date
from decimal import Decimal

from .journal import SOURCES, balance, ecritures_societe

ZERO = Decimal("0.00")


def _classe_interne(e):
    return str(e.get("compte_pcmn") or e["compte"])[:1]


def ecritures_converties(societe, debut=None, fin=None):
    from core.pays import pays_societe
    from .plans_comptables import convertir_ecritures, plan_du_pays
    pays = pays_societe(societe)
    return convertir_ecritures(ecritures_societe(societe, debut, fin, list(SOURCES.keys())), pays), plan_du_pays(pays)


def comptes_disponibles(ecritures):
    """Comptes mouvementés (numéro, intitulé) pour la liste de choix."""
    return [(b["compte"], b["intitule"]) for b in balance(ecritures)]


def consulter(ecritures, compte, du, au, recherche=""):
    compte = (compte or "").strip()
    if not compte:
        return None
    exact = [e for e in ecritures if e["compte"] == compte]
    choisies = exact or [e for e in ecritures if e["compte"].startswith(compte)]
    racine = not exact

    # Contreparties : autres comptes de la même pièce (même journal, date et pièce)
    par_piece = defaultdict(set)
    for e in ecritures:
        par_piece[(e["journal"], e["date"], e["piece"], e["source"])].add((e["compte"], e["intitule"]))

    report, lignes = ZERO, []
    for e in sorted(choisies, key=lambda x: (x["date"], x["journal"], x["piece"])):
        if e["date"] is None:
            continue
        if e["date"] < du:
            # Comptes de résultat : remis à zéro au début de chaque exercice (année civile)
            if _classe_interne(e) in ("6", "7") and e["date"] < date(du.year, 1, 1):
                continue
            report += e["debit"] - e["credit"]
            continue
        if e["date"] > au:
            continue
        if recherche and recherche.lower() not in f"{e['libelle']} {e['piece']}".lower():
            continue
        lignes.append(e)

    if recherche:
        report = ZERO          # recherche dans les libellés : solde des seules lignes trouvées
    solde = report
    total_debit = total_credit = ZERO
    resultat = []
    for e in lignes:
        solde += e["debit"] - e["credit"]
        total_debit += e["debit"]
        total_credit += e["credit"]
        contre = sorted({c for c in par_piece[(e["journal"], e["date"], e["piece"], e["source"])]
                         if c[0] != e["compte"]})
        resultat.append(dict(e, solde=solde, contreparties=contre, source_libelle=str(SOURCES.get(e["source"], ""))))
    intitule = next((e["intitule"] for e in choisies if e["intitule"]), "")
    return {
        "compte": compte, "intitule": intitule if not racine else "", "racine": racine,
        "comptes": sorted({e["compte"] for e in choisies}), "du": du, "au": au, "recherche": recherche,
        "report": report, "lignes": resultat, "total_debit": total_debit, "total_credit": total_credit,
        "mouvement": total_debit - total_credit, "solde_final": solde,
    }
