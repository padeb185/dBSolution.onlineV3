"""
Consommation « plein à plein » (carburant) et « 100 % à 100 % » (électricité).

Principe : entre deux pleins complets (réservoir rempli ou batterie chargée à 100 %), toute l'énergie ajoutée après le
premier plein complet, jusqu'au second inclus, a été consommée sur la distance parcourue entre les deux. Les pleins
partiels intermédiaires s'additionnent au tronçon ; ceux qui précèdent le premier plein complet ne sont pas comptés
(niveau de départ inconnu).
Sans au moins deux pleins complets, on revient à l'ancienne méthode : chaque plein couvre la distance depuis le
précédent (comme si tous étaient complets) — `repli=True`.
Utilisé par dBSolution (fuel, recharge) ; indépendant de Django.
"""
from decimal import Decimal

ZERO = Decimal("0")


def _d(valeur):
    return Decimal(str(valeur or 0))


def troncons(releves, repli=True):
    """
    releves : itérable de dict {km, quantite, complet, cout, date}, dans l'ordre chronologique.
    → (liste de tronçons {km, quantite, cout, date, nb}, méthode « plein_a_plein » / « plein_par_plein » / None).
    Un tronçon est daté du plein qui le clôture.
    """
    lignes = [r for r in releves if r.get("km") is not None]
    complets = [r for r in lignes if r.get("complet")]
    if len(complets) >= 2:
        methode, lignes_calcul = "plein_a_plein", lignes
    elif repli:
        methode, lignes_calcul = "plein_par_plein", [dict(r, complet=True) for r in lignes]
    else:
        return [], None

    res, depart, quantite, cout, nb = [], None, ZERO, ZERO, 0
    for r in lignes_calcul:
        if depart is not None:
            quantite += _d(r.get("quantite"))
            cout += _d(r.get("cout"))
            nb += 1
        if r.get("complet"):
            if depart is not None:
                km = _d(r["km"]) - _d(depart)
                if km > 0 and quantite > 0:
                    res.append({"km": km, "quantite": quantite, "cout": cout, "date": r.get("date"), "nb": nb})
            depart, quantite, cout, nb = r["km"], ZERO, ZERO, 0
    return res, (methode if res else None)


def consommation(releves, repli=True):
    """Consommation moyenne pour 100 km (Decimal) et méthode, ou (None, None) faute de données."""
    tr, methode = troncons(releves, repli=repli)
    km = sum((t["km"] for t in tr), ZERO)
    quantite = sum((t["quantite"] for t in tr), ZERO)
    if km <= 0:
        return None, None
    return quantite * 100 / km, methode
