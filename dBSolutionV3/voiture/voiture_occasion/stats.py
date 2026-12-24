"""
Statistiques du module occasion : stock, ventes, vendeurs, marques, périodes et garanties.

    from voiture.voiture_occasion.stats import statistiques
    s = statistiques(lignes, annee=2026, vendeur_id=None)

lignes : [{"fiche": VehiculeOccasion, "s": calculs.synthese(...), "vente": vente émise ou None,
           "marque": "BMW", "vendeur": "Prénom Nom" ou "", "vendeur_id": pk ou None}]
Les ventes sont filtrées par année (date de la vente) ; le stock est celui d'aujourd'hui (non filtré par année).
"""
from collections import OrderedDict
from decimal import Decimal, ROUND_HALF_UP

ZERO = Decimal("0.00")
CENT = Decimal("100")
SANS_VENDEUR = ""


def _r2(x):
    return Decimal(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _groupe(libelle, cle=None):
    return {"libelle": libelle, "cle": cle, "nb": 0, "ca": ZERO, "cout": ZERO, "profit": ZERO, "garantie": ZERO,
            "jours": 0, "nb_jours": 0, "stock_nb": 0, "stock_cout": ZERO, "stock_profit": ZERO}


def _vente(g, s):
    r = s["reel"]
    g["nb"] += 1
    g["ca"] += r["prix_htva"]
    g["cout"] += s["cout_revient"]
    g["profit"] += r["profit"]
    g["garantie"] += r["garantie"]
    if s["jours_stock"] is not None:
        g["jours"] += s["jours_stock"]
        g["nb_jours"] += 1


def _stock(g, s):
    g["stock_nb"] += 1
    g["stock_cout"] += s["cout_revient"]
    if s["prevu"]:
        g["stock_profit"] += s["prevu"]["profit"]


def _finir(g):
    g["profit_moyen"] = _r2(g["profit"] / g["nb"]) if g["nb"] else None
    g["marge_pct"] = (g["profit"] * CENT / g["ca"]).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP) if g["ca"] else None
    g["jours_moyens"] = round(g["jours"] / g["nb_jours"]) if g["nb_jours"] else None
    for cle in ("ca", "cout", "profit", "garantie", "stock_cout", "stock_profit"):
        g[cle] = _r2(g[cle])
    return g


def statistiques(lignes, annee=None, vendeur_id=None, mois=None):
    if vendeur_id is not None:
        lignes = [l for l in lignes if str(l.get("vendeur_id") or "") == str(vendeur_id)]
    total = _groupe("Total")
    stock = {"nb": 0, "cout": ZERO, "prix_affiche": ZERO, "profit_prevu": ZERO, "sans_prix": 0,
             "jours": 0, "nb_jours": 0, "retires": 0}
    garanties = {"en_cours": 0, "expirees": 0, "sans": 0, "cout": ZERO, "liste": []}
    vendeurs, marques, periodes = {}, {}, OrderedDict()
    if annee is not None:
        for m in range(1, 13):
            periodes[m] = _groupe(str(mois[m - 1]) if mois else str(m), m)
    ventes, en_stock = [], []

    for l in lignes:
        s, fiche = l["s"], l["fiche"]
        gv = vendeurs.setdefault(l.get("vendeur_id"), _groupe(l.get("vendeur") or SANS_VENDEUR, l.get("vendeur_id")))
        gm = marques.setdefault(l.get("marque") or "", _groupe(l.get("marque") or "", l.get("marque")))
        if s["vendu"]:
            if annee is not None and s["date_vente"].year != annee:
                continue
            cle = s["date_vente"].month if annee is not None else s["date_vente"].year
            gp = periodes.setdefault(cle, _groupe(str(cle), cle))
            for g in (total, gv, gm, gp):
                _vente(g, s)
            ventes.append(l)
            etat = s["garantie"]["etat"]
            if etat == "en_cours":
                garanties["en_cours"] += 1
                garanties["liste"].append(l)
            elif etat == "expiree":
                garanties["expirees"] += 1
            else:
                garanties["sans"] += 1
            garanties["cout"] += s["reel"]["garantie"]
        elif getattr(fiche, "statut", "") == "RETIRE":
            stock["retires"] += 1
        else:
            stock["nb"] += 1
            stock["cout"] += s["cout_revient"]
            if s["prevu"]:
                stock["prix_affiche"] += s["prevu"]["prix_tvac"]
                stock["profit_prevu"] += s["prevu"]["profit"]
            else:
                stock["sans_prix"] += 1
            if s["jours_stock"] is not None:
                stock["jours"] += s["jours_stock"]
                stock["nb_jours"] += 1
            for g in (gv, gm):
                _stock(g, s)
            en_stock.append(l)

    stock["jours_moyens"] = round(stock["jours"] / stock["nb_jours"]) if stock["nb_jours"] else None
    for cle in ("cout", "prix_affiche", "profit_prevu"):
        stock[cle] = _r2(stock[cle])
    garanties["cout"] = _r2(garanties["cout"])
    garanties["liste"].sort(key=lambda l: l["s"]["garantie"]["fin"])
    ventes.sort(key=lambda l: l["s"]["date_vente"], reverse=True)
    en_stock.sort(key=lambda l: -(l["s"]["jours_stock"] or 0))

    def trie(groupes):
        return sorted((_finir(g) for g in groupes.values() if g["nb"] or g["stock_nb"]),
                      key=lambda g: (-g["profit"], -g["nb"], str(g["libelle"])))

    return {"totaux": _finir(total), "stock": stock, "garanties": garanties,
            "par_vendeur": trie(vendeurs), "par_marque": trie(marques),
            "periodes": [_finir(g) for g in periodes.values()],
            "ventes": ventes, "en_stock": en_stock}
