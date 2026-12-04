"""
Stations-service et réseaux de recharge pour l'application (mêmes listes et logos que dBSolution :
fuel/stations.py, theme/static/fuel/<slug>.png et theme/static/recharge/<slug>.png), et lecture assistée
d'un ticket photographié (fuel/lecture_ticket.py : API Claude vision) avec les codes de carburant de l'application.
"""
from functools import lru_cache

from django.contrib.staticfiles import finders
from django.templatetags.static import static
from django.utils.text import slugify

from fuel.stations import BORNES_RECHARGE, STATIONS_CARBURANT

# Codes de dBSolution (fuel.TypeCarburant) → codes de l'application (particulier.Carburant)
CARBURANT_APPLI = {
    "ESSENCE95": "sp95", "ESSENCE98": "sp98", "DIESEL": "diesel", "DIESELPLUS": "diesel_premium",
    "LPG": "gpl", "CNG": "gnc", "ETHANOL": "e85",
}


@lru_cache(maxsize=None)
def chemin_logo(nom, recharge=False):
    """Chemin statique du logo (fuel/shell.png, recharge/ionity.png) ou "" s'il n'existe pas."""
    slug = slugify(nom or "")
    if not slug:
        return ""
    for dossier in (("recharge", "fuel") if recharge else ("fuel",)):
        chemin = f"{dossier}/{slug}.png"
        if finders.find(chemin):
            return chemin
    return ""


def liste(recharge, request=None):
    """[{nom, zone, logo}] triée par nom ; logo : URL absolue ou ""."""
    source = BORNES_RECHARGE if recharge else STATIONS_CARBURANT
    lignes = []
    for nom, zone in sorted(source, key=lambda x: x[0].lower()):
        chemin = chemin_logo(nom, recharge)
        url = static(chemin) if chemin else ""
        if url and request is not None:
            url = request.build_absolute_uri(url)
        lignes.append({"nom": nom, "zone": zone, "logo": url})
    return lignes


def lire_ticket(image, type_media, recharge):
    """Lecture d'une photo de ticket / de pompe / de borne : {date, quantite, montant, prix_unitaire,
    carburant (code de l'application), station}. Lève RuntimeError si la lecture automatique n'est pas configurée."""
    from fuel.lecture_ticket import claude_disponible, lire_avec_claude
    if not claude_disponible():
        raise RuntimeError("lecture indisponible")
    res = lire_avec_claude(image, type_media, "recharge" if recharge else "fuel")
    return {
        "date": res.get("date") or "",
        "quantite": res.get("quantite"),
        "montant": res.get("prix_total"),
        "prix_unitaire": res.get("prix_unitaire"),
        "carburant": "electricite" if recharge else CARBURANT_APPLI.get(res.get("carburant") or "", ""),
        "station": res.get("station") or "",
    }
