"""
Consommation et coût au kilomètre du carburant, de l'électricité et de l'AdBlue.

Principe (règle « dernier plein non compté ») : l'énergie d'un plein est consommée sur la distance parcourue
jusqu'au plein suivant. Le dernier plein n'a donc pas encore été consommé : il n'entre ni dans la consommation ni
dans le coût au kilomètre ; son kilométrage clôture le dernier tronçon.

Tronçon i → i+1 :  km = km(i+1) − km(i) ;  quantité = quantité du plein i.
Quand le niveau restant est connu aux deux bouts du tronçon, la quantité est corrigée :
    quantité = quantité du plein i + restant avant le plein i − restant avant le plein i+1.
Le restant avant un plein est connu :
  - par le niveau saisi (fin de réserve, réserve, ¼, ½, ¾) × capacité du réservoir / de la batterie ;
  - pour un plein complet : capacité − quantité ajoutée.
Un plein partiel au restant inconnu ne casse pas le calcul : le tronçon suivant dont le restant est connu est
ajusté pour que le total, depuis le dernier niveau connu, soit exact (pleins partiels additionnés).
Sans capacité connue, aucune correction n'est faite (règle simple).

Un tronçon est daté du plein qui le clôture. Indépendant de Django.
"""
from decimal import Decimal

ZERO = Decimal("0")

# Part du réservoir (ou de la batterie) restante pour chaque niveau saisi (codes de recharge.NiveauReservoir)
FRACTIONS_NIVEAU = {
    "fin_reserve": Decimal("0.05"),
    "reserve": Decimal("0.10"),
    "1/4": Decimal("0.25"),
    "1/2": Decimal("0.50"),
    "3/4": Decimal("0.75"),
}


def _d(valeur):
    return Decimal(str(valeur or 0))


def restant_avant(quantite, complet=False, niveau="", capacite=None):
    """Quantité restante avant le plein (Decimal), ou None si elle ne peut pas être calculée."""
    cap = _d(capacite)
    if cap <= 0:
        return None
    fraction = FRACTIONS_NIVEAU.get(niveau or "")
    if fraction is not None:
        return cap * fraction
    if complet:
        reste = cap - _d(quantite)
        return reste if reste > 0 else ZERO
    return None


def _restant(r):
    if r.get("restant") is not None:
        return _d(r["restant"])
    return restant_avant(r.get("quantite"), r.get("complet"), r.get("niveau"), r.get("capacite"))


def troncons(releves, repli=True):
    """
    releves : itérable de dict {km, quantite, cout, date, complet, niveau, capacite, restant}, ordre chronologique
              (complet, niveau, capacite, restant facultatifs).
    → (liste de tronçons {km, quantite, cout, date, date_debut, km_debut, km_fin, nb, exact, ref} — ref = « ref »
       du plein qui clôture le tronçon —,
       méthode « niveaux » (tous les tronçons corrigés par les niveaux restants), « plein_suivant » (aucun),
       « mixte », ou None sans tronçon).
    `repli` est conservé pour compatibilité et n'a plus d'effet.
    """
    lignes = [r for r in releves if r.get("km") is not None]
    res = []
    attente_q, attente_c, attente_nb = ZERO, ZERO, 0   # pleins sans distance (même kilométrage) reportés
    # Dernier niveau connu : niveau juste après un plein dont le restant est connu, quantités ajoutées depuis
    # (pleins partiels au restant inconnu) et quantités déjà attribuées aux tronçons depuis.
    base_niveau, base_ajouts, base_attribue = None, ZERO, ZERO

    def _nouvelle_base(r, restant):
        return (restant + _d(r.get("quantite")) if restant is not None else None), ZERO, ZERO

    depart = None
    for r in lignes:
        r_fin = _restant(r)
        if depart is None:
            depart = r
            base_niveau, base_ajouts, base_attribue = _nouvelle_base(r, r_fin)
            continue
        km = _d(r["km"]) - _d(depart["km"])
        q_depart, c_depart = _d(depart.get("quantite")), _d(depart.get("cout"))
        if km <= 0:
            # Deux pleins au même kilométrage (ou compteur revenu en arrière) : on cumule, sans tronçon
            attente_q += q_depart
            attente_c += c_depart
            attente_nb += 1
            depart = dict(r, km=max(_d(r["km"]), _d(depart["km"])))
            if r_fin is not None:
                base_niveau, base_ajouts, base_attribue = _nouvelle_base(r, r_fin)
            elif base_niveau is not None:
                base_ajouts += _d(r.get("quantite"))
            continue
        quantite, cout, exact = q_depart + attente_q, c_depart + attente_c, False
        if base_niveau is not None and r_fin is not None:
            # Consommé depuis le dernier niveau connu, moins ce qui a déjà été attribué aux tronçons précédents
            corrigee = base_niveau + base_ajouts - r_fin - base_attribue
            if corrigee > 0:
                prix_unitaire = c_depart / q_depart if q_depart > 0 else ZERO
                quantite, cout, exact = corrigee, corrigee * prix_unitaire, True
        if quantite > 0:
            res.append({"km": km, "quantite": quantite, "cout": cout, "date": r.get("date"),
                        "date_debut": depart.get("date"), "km_debut": _d(depart["km"]), "km_fin": _d(r["km"]),
                        "nb": 1 + attente_nb, "exact": exact, "ref": r.get("ref")})
        if r_fin is not None:
            base_niveau, base_ajouts, base_attribue = _nouvelle_base(r, r_fin)
        elif base_niveau is not None:
            base_ajouts += _d(r.get("quantite"))
            base_attribue += quantite
        attente_q, attente_c, attente_nb = ZERO, ZERO, 0
        depart = r
    if not res:
        return [], None
    exacts = sum(1 for t in res if t["exact"])
    methode = "niveaux" if exacts == len(res) else ("plein_suivant" if exacts == 0 else "mixte")
    return res, methode


def bilan(liste_troncons):
    """Totaux d'une liste de tronçons : {km, quantite, cout, conso (pour 100 km), cout_km} (Decimal, 0 sans km)."""
    km = sum((t["km"] for t in liste_troncons), ZERO)
    quantite = sum((t["quantite"] for t in liste_troncons), ZERO)
    cout = sum((t["cout"] for t in liste_troncons), ZERO)
    return {"km": km, "quantite": quantite, "cout": cout,
            "conso": quantite * 100 / km if km > 0 else ZERO,
            "cout_km": cout / km if km > 0 else ZERO}


def _jour(d):
    return d.date() if hasattr(d, "hour") else d


def bilan_periode(liste_troncons, debut=None, fin=None):
    """Bilan des tronçons clôturés entre deux dates incluses (date ou datetime ; None = sans borne)."""
    retenus = []
    for t in liste_troncons:
        j = _jour(t["date"]) if t.get("date") else None
        if j is None and (debut or fin):
            continue
        if debut and j < _jour(debut):
            continue
        if fin and j > _jour(fin):
            continue
        retenus.append(t)
    return bilan(retenus)


def bilan_mois(liste_troncons, annee, mois=None):
    """Bilan des tronçons clôturés dans l'année (et le mois, s'il est donné)."""
    return bilan([t for t in liste_troncons
                  if t.get("date") and t["date"].year == annee and (mois is None or t["date"].month == mois)])


def consommation(releves, repli=True):
    """Consommation moyenne pour 100 km (Decimal) et méthode, ou (None, None) faute de données."""
    tr, methode = troncons(releves)
    b = bilan(tr)
    if b["km"] <= 0:
        return None, None
    return b["conso"], methode
