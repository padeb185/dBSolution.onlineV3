"""
Statistiques des ventes de véhicules (factures ÉMISES uniquement : brouillons et ventes annulées exclus).

    from voiture.voiture_vente.stats import statistiques
    s = statistiques(ventes, annee=2026, avec_bilan=True)

Chiffre d'affaires (HTVA, TVA, TVAC), prix moyen, frais de vente, ventes à encaisser, répartition par mois
(année choisie) ou par année, par marque, par régime de TVA et par type d'acheteur ; avec le bilan
(calculs.bilan) : plus-value sur la valeur nette comptable, écart avec la valeur de revente estimée, durée
de détention et résultat du véhicule (locations + vente − coût total − frais).
"""
from collections import OrderedDict
from decimal import Decimal

from django.utils.translation import gettext as _, gettext_lazy

ZERO = Decimal("0.00")
# Libellés traduits à l'affichage (gettext_lazy : la langue de la requête, pas celle du démarrage)
MOIS = (gettext_lazy("janv."), gettext_lazy("févr."), gettext_lazy("mars"), gettext_lazy("avr."), gettext_lazy("mai"), gettext_lazy("juin"), gettext_lazy("juil."), gettext_lazy("août"), gettext_lazy("sept."), gettext_lazy("oct."), gettext_lazy("nov."), gettext_lazy("déc."))


def _d(x):
    return Decimal(str(x)) if x is not None else ZERO


def _groupe():
    return {"nb": 0, "htva": ZERO, "tvac": ZERO}


def _ajouter(g, v):
    g["nb"] += 1
    g["htva"] += _d(v.prix_htva)
    g["tvac"] += _d(v.prix_tvac)


def _moyennes(groupes):
    for g in groupes.values():
        g["moyenne"] = (g["htva"] / g["nb"]).quantize(Decimal("0.01")) if g["nb"] else ZERO
    return groupes


def statistiques(ventes, annee=None, avec_bilan=True, bilan=None):
    """
    ventes : ventes émises (itérable de VenteVehicule) ; annee : int ou None (toutes les années).
    bilan : fonction vente → dict (calculs.bilan par défaut) ; avec_bilan=False : pas de calcul de rentabilité.
    """
    if avec_bilan and bilan is None:
        from .calculs import bilan as bilan_vente
        bilan = bilan_vente
    ventes = [v for v in ventes if v.date_vente and (annee is None or v.date_vente.year == annee)]
    ventes.sort(key=lambda v: (v.date_vente, v.numero or ""))

    t = {"nb": 0, "htva": ZERO, "tva": ZERO, "tvac": ZERO, "frais": ZERO,
         "a_encaisser_nb": 0, "a_encaisser": ZERO,
         "plus_value": ZERO, "nb_plus_value": 0, "ecart": ZERO, "nb_ecart": 0,
         "resultat": ZERO, "mois_total": 0, "nb_mois": 0, "km_total": 0}
    if annee is not None:
        periodes = OrderedDict((m, {**_groupe(), "libelle": str(MOIS[m - 1])}) for m in range(1, 13))
    else:
        periodes = OrderedDict()
    marques, regimes, acheteurs = {}, {}, {}
    lignes = []

    for v in ventes:
        t["nb"] += 1
        t["htva"] += _d(v.prix_htva)
        t["tva"] += _d(v.montant_tva)
        t["tvac"] += _d(v.prix_tvac)
        t["frais"] += _d(v.frais_vente_htva)
        if not v.date_paiement:
            t["a_encaisser_nb"] += 1
            t["a_encaisser"] += _d(v.prix_tvac)

        cle = v.date_vente.month if annee is not None else v.date_vente.year
        if cle not in periodes:
            periodes[cle] = {**_groupe(), "libelle": str(cle)}
        _ajouter(periodes[cle], v)

        ex = v.exemplaire
        marque = str(getattr(ex, "voiture_marque", "") or _("Marque inconnue"))
        _ajouter(marques.setdefault(marque, {**_groupe(), "libelle": marque}), v)
        _ajouter(regimes.setdefault(v.regime_tva, {**_groupe(), "libelle": v.get_regime_tva_display()}), v)
        _ajouter(acheteurs.setdefault(v.type_acheteur, {**_groupe(), "libelle": v.get_type_acheteur_display()}), v)

        b = bilan(v) if avec_bilan else {}
        if b.get("plus_value") is not None:
            t["plus_value"] += b["plus_value"]
            t["nb_plus_value"] += 1
        if b.get("ecart_estimation") is not None:
            t["ecart"] += b["ecart_estimation"]
            t["nb_ecart"] += 1
        if b.get("resultat") is not None:
            t["resultat"] += b["resultat"]
        if b.get("mois"):
            t["mois_total"] += b["mois"]
            t["nb_mois"] += 1
        if b.get("km"):
            t["km_total"] += int(b["km"])
        lignes.append({"vente": v, "bilan": b})

    t["prix_moyen"] = (t["htva"] / t["nb"]).quantize(Decimal("0.01")) if t["nb"] else ZERO
    t["duree_moyenne"] = round(t["mois_total"] / t["nb_mois"], 1) if t["nb_mois"] else None
    for cle in ("htva", "tva", "tvac", "frais", "a_encaisser", "plus_value", "ecart", "resultat"):
        t[cle] = t[cle].quantize(Decimal("0.01"))

    def trie(groupes):
        return sorted(_moyennes(groupes).values(), key=lambda g: (-g["htva"], g["libelle"]))

    return {
        "totaux": t,
        "periodes": list(_moyennes(periodes).values()),
        "par_marque": trie(marques),
        "par_regime": trie(regimes),
        "par_acheteur": trie(acheteurs),
        "lignes": lignes,
        "avec_bilan": avec_bilan,
    }
