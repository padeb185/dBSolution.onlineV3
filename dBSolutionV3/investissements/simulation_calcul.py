"""
Simulations d'achat enregistrées : hypothèses à conserver et chiffres clés (fonctions pures).

    parametres = extraire_parametres(request.GET, champs_du_formulaire)   # {"marque": "BMW", "prix": "32000", …}
    requete(parametres)                                                    # "marque=BMW&prix=32000&calculer=1"
    chiffres_cles(sim)                                                     # montants figés pour la liste
"""
from decimal import Decimal, ROUND_HALF_UP
from urllib.parse import urlencode


def _d(x, places="0.01"):
    try:
        return Decimal(str(x if x not in (None, "") else 0)).quantize(Decimal(places), rounding=ROUND_HALF_UP)
    except Exception:
        return Decimal("0").quantize(Decimal(places))


def extraire_parametres(donnees, champs):
    """Valeurs non vides des champs du formulaire, en texte (une case cochée vaut « on »)."""
    res = {}
    for nom in champs:
        valeur = donnees.get(nom)
        if valeur not in (None, ""):
            res[nom] = str(valeur)
    return res


def requete(parametres, simulation=None):
    """Chaîne de requête qui rouvre le simulateur avec les hypothèses (et recalcule)."""
    q = dict(parametres or {})
    q["calculer"] = "1"
    if simulation:
        q["simulation"] = str(simulation)
    return urlencode(q)


def chiffres_cles(sim):
    """Chiffres de synthèse du simulateur (core.simulateur_achat.simuler_achat) à figer dans la simulation."""
    rapport, cout, hyp = sim.get("rapport") or {}, sim.get("cout_km") or {}, sim.get("hypotheses") or {}
    pret = sim.get("pret") or None
    return {
        "prix": _d(hyp.get("prix")),
        "a_payer_achat": _d(rapport.get("a_payer_achat")),
        "mensualite": _d(pret.get("mensualite")) if pret else None,
        "budget_mensuel": _d(rapport.get("budget_mensuel")),
        "valeur_revente": _d((sim.get("devaluation") or {}).get("valeur_retenue")),
        "cout_mois": _d(cout.get("par_mois")),
        "cout_km": _d(cout.get("par_km"), "0.001"),
        "annees": int(_d(hyp.get("annees"), "1")),
        "km_an": int(_d(hyp.get("km_an"), "1")),
    }


def nom_par_defaut(vehicule, chiffres):
    """« BMW Série 3 – 32 000 – 5 ans » quand l'utilisateur ne nomme pas la simulation."""
    prix = f"{int(chiffres['prix']):,}".replace(",", " ")
    return " – ".join(x for x in (vehicule or "", prix, f"{chiffres['annees']} ans") if x)[:150]
