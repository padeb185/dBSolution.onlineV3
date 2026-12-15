"""
Liens de recherche Google (consultation, nouvel onglet) pour voir un véhicule :
marque › modèle › génération / phase › variante. Images d'abord (voir le véhicule), puis recherche web.
La langue de l'interface Google suit celle de l'utilisateur.
"""
from urllib.parse import urlencode

from django.utils.translation import get_language, gettext as _


def requete(marque, modele="", generation="", phase="", variante=""):
    """Texte de recherche sans doublons (« Tesla Model 3 Model 3 » → « Tesla Model 3 »)."""
    mots = []
    for partie in (marque, modele, generation, phase and f"phase {phase}", variante):
        partie = " ".join(str(partie or "").split())
        # on ignore une partie déjà présente mot pour mot dans la requête (ex. génération = nom du modèle)
        if partie and f" {partie.lower()} " not in f" {' '.join(mots).lower()} ":
            mots.append(partie)
    return " ".join(mots)


def liens_google(marque, modele="", generation="", phase="", variante=""):
    """[{"libelle", "url"}] : Google Images puis Google (web)."""
    q = requete(marque, modele, generation, phase, variante)
    hl = (get_language() or "fr").split("-")[0]
    return [
        {"libelle": _("Google Images"), "url": "https://www.google.com/search?" + urlencode({"q": q, "tbm": "isch", "hl": hl})},
        {"libelle": "Google", "url": "https://www.google.com/search?" + urlencode({"q": q, "hl": hl})},
    ]
