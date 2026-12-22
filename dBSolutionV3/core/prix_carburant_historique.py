"""
Prix historiques des carburants : constantes du passé, par pays et par carburant.

Sert à chiffrer le carburant déjà consommé par un véhicule avant sa création dans l'application
(entre la date d'achat et la date de création de la fiche) : au lieu d'un prix unique, on prend
la moyenne des prix moyens mensuels à la pompe sur toute la période, pour le pays de la société
et le carburant du véhicule.

    from core.prix_carburant_historique import prix_moyen_periode
    prix_moyen_periode("BE", "DSL", date(2019, 3, 15), date(2024, 6, 2))
    -> {"prix": Decimal("1.605"), "mois": 64, "annees": Decimal("5.3"), "par_annee": [...], ...}

Données : core/prix_carburant_data.py (Commission européenne, Bulletin pétrolier hebdomadaire,
prix à la pompe taxes comprises, en euros, depuis 2005, 27 pays de l'Union).
Hors Union (Royaume-Uni, Suisse, États-Unis), électricité, gaz naturel et hydrogène : pas de données,
les fonctions retournent None et l'appelant garde sa méthode habituelle.
Module sans dépendance à Django.
"""
from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_UP

from core.prix_carburant_data import DATE_DERNIER_RELEVE, DERNIER_MOIS, PREMIER_MOIS, PRIX

SOURCE = "Commission européenne – Bulletin pétrolier hebdomadaire (Weekly Oil Bulletin)"
SOURCE_URL = "https://energy.ec.europa.eu/data-and-analysis/weekly-oil-bulletin_en"

MILLIEME = Decimal("0.001")

# Carburant du moteur (voiture_moteur.TypeCarburant) -> série du bulletin
CARBURANTS = {
    "ESS": "ESS", "ESSENCE": "ESS", "E": "ESS",
    "DSL": "DSL", "DIESEL": "DSL", "D": "DSL",
    "LPG": "LPG", "GPL": "LPG",
}

# Codes pays de l'application différents de ceux du bulletin
PAYS_ALIAS = {"EL": "GR"}


def _jour(d):
    """date à partir d'une date ou d'un datetime (None si autre chose)."""
    if isinstance(d, datetime):
        return d.date()
    return d if isinstance(d, date) else None


def serie_carburant(carburant):
    """Code de la série du bulletin (ESS, DSL, LPG) pour un carburant de moteur ; None si non couvert."""
    return CARBURANTS.get(str(carburant or "").strip().upper())


def code_pays(pays):
    code = str(pays or "").strip().upper()
    return PAYS_ALIAS.get(code, code)


def pays_couverts():
    return sorted(PRIX)


def _indice(annee, mois):
    return (annee - PREMIER_MOIS[0]) * 12 + (mois - PREMIER_MOIS[1])


def prix_mois(pays, carburant, annee, mois):
    """Prix moyen du mois en €/L TVAC (Decimal à 3 décimales) ; None sans relevé."""
    serie = PRIX.get(code_pays(pays), {}).get(serie_carburant(carburant) or "")
    if not serie:
        return None
    i = _indice(annee, mois)
    if i < 0 or i >= len(serie) or not serie[i]:
        return None
    return (Decimal(serie[i]) / 1000).quantize(MILLIEME)


def _mois_entre(debut, fin):
    a, m = debut.year, debut.month
    while (a, m) <= (fin.year, fin.month):
        yield a, m
        a, m = (a + 1, 1) if m == 12 else (a, m + 1)


def prix_moyen_periode(pays, carburant, debut, fin):
    """
    Prix moyen du carburant sur la période [debut, fin] : moyenne simple des prix moyens mensuels
    (chaque mois de la période compte pour un, mois d'achat et mois de création compris).

    Retourne None si le pays ou le carburant n'est pas couvert, si les dates manquent ou sont
    inversées, ou si aucun mois de la période n'a de relevé. Sinon un dict :
        prix            Decimal €/L TVAC (3 décimales)
        mois            nombre de mois avec relevé, utilisés dans la moyenne
        mois_periode    nombre de mois de la période demandée
        partiel         True si des mois de la période n'ont pas de relevé (avant 2005, après le dernier relevé)
        debut, fin      premier et dernier mois utilisés (date au 1er du mois)
        annees          durée couverte en années (Decimal, 1 décimale)
        par_annee       [{"annee", "prix", "mois"}] : moyenne de chaque année civile de la période
        mini, maxi      plus bas et plus haut prix mensuels de la période
        pays, carburant codes retenus (pays du bulletin, série ESS / DSL / LPG)
    """
    debut, fin = _jour(debut), _jour(fin)
    serie_code = serie_carburant(carburant)
    code = code_pays(pays)
    serie = PRIX.get(code, {}).get(serie_code or "")
    if not serie or debut is None or fin is None or fin < debut:
        return None

    valeurs, par_annee, demandes = [], {}, 0
    for a, m in _mois_entre(debut, fin):
        demandes += 1
        i = _indice(a, m)
        if 0 <= i < len(serie) and serie[i]:
            valeurs.append(((a, m), serie[i]))
            par_annee.setdefault(a, []).append(serie[i])
    if not valeurs:
        return None

    def moyenne(liste):
        return (Decimal(sum(liste)) / Decimal(len(liste)) / 1000).quantize(MILLIEME, rounding=ROUND_HALF_UP)

    seuls = [v for _mm, v in valeurs]
    (a1, m1), (a2, m2) = valeurs[0][0], valeurs[-1][0]
    return {
        "prix": moyenne(seuls),
        "mois": len(seuls),
        "mois_periode": demandes,
        "partiel": len(seuls) < demandes,
        "debut": date(a1, m1, 1),
        "fin": date(a2, m2, 1),
        "annees": (Decimal(len(seuls)) / 12).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP),
        "par_annee": [{"annee": a, "prix": moyenne(v), "mois": len(v)} for a, v in sorted(par_annee.items())],
        "mini": (Decimal(min(seuls)) / 1000).quantize(MILLIEME),
        "maxi": (Decimal(max(seuls)) / 1000).quantize(MILLIEME),
        "pays": code,
        "carburant": serie_code,
    }


def premier_mois():
    return date(PREMIER_MOIS[0], PREMIER_MOIS[1], 1)


def dernier_mois():
    return date(DERNIER_MOIS[0], DERNIER_MOIS[1], 1)


def date_dernier_releve():
    return date.fromisoformat(DATE_DERNIER_RELEVE)
