"""
Consommation moyenne estimée depuis l'achat : quantité totale ajoutée depuis l'achat
÷ kilomètres parcourus depuis l'achat × 100 (L/100 km ou kWh/100 km).

Estimation simple, indépendante des pleins complets : le niveau du réservoir (ou de la batterie)
à l'achat et au dernier relevé n'est pas connu, l'écart se lisse avec les kilomètres.
"""
from decimal import Decimal, ROUND_HALF_UP

from django.db.models import Max, Min, Q, Sum


def estimer(quantite, km, depuis=None):
    """{"conso", "quantite", "km", "depuis"} ou None (pas de km ou pas de quantité)."""
    quantite = Decimal(str(quantite or 0))
    if not km or km <= 0 or quantite <= 0:
        return None
    conso = (quantite * 100 / Decimal(km)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return {"conso": conso, "quantite": quantite.quantize(Decimal("0.01")), "km": km, "depuis": depuis}


def conso_depuis_achat(exemplaire, energie="carburant"):
    """energie : « carburant » (Fuel, litres) ou « electricite » (Electricite, kWh). None si incalculable."""
    if energie == "electricite":
        from recharge.models import Electricite
        qs = Electricite.objects.filter(voiture_exemplaire=exemplaire)
        if exemplaire.date_achat:
            qs = qs.filter(Q(date_recharge__gte=exemplaire.date_achat)
                           | Q(date_recharge__isnull=True, date__gte=exemplaire.date_achat))
        champ_km, champ_q = "kilometrage_electricite", "kW"
    else:
        from fuel.models import Fuel
        qs = Fuel.objects.filter(voiture_exemplaire=exemplaire)
        if exemplaire.date_achat:
            qs = qs.filter(date__date__gte=exemplaire.date_achat)
        champ_km, champ_q = "kilometrage_fuel", "litres"
    agg = qs.aggregate(q=Sum(champ_q), km_min=Min(champ_km), km_max=Max(champ_km))
    if not agg["q"]:
        return None
    # Départ : kilométrage d'achat, sinon le premier relevé ; arrivée : châssis ou dernier relevé
    depart = exemplaire.kilometrage_achat if exemplaire.kilometrage_achat is not None else agg["km_min"]
    if depart is None:
        return None
    actuel = max(exemplaire.kilometres_chassis or 0, agg["km_max"] or 0)
    return estimer(agg["q"], actuel - depart, exemplaire.date_achat)
