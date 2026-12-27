"""
Options matériel louées avec une location sur circuit : caméra embarquée, Video VBOX, boîtier chrono,
casque avec radio. Suggestions de modèles et conseil « chrono » par circuit.

Sources (vérifiées en décembre 2026) :
- MYLAPS : le transpondeur TR2 fonctionne sur tout circuit équipé d'un système MYLAPS (boucles au sol) ;
  temps au tour GPS « X2 RaceLink Club » sur une sélection de circuits (Zolder, Zandvoort, Assen, Hockenheim,
  Oschersleben, Bilster Berg…).
- Boîtiers GPS (AiM Solo 2…) : base de plus de 4 000 circuits, reconnaissance automatique de la ligne.
- Racelogic VBOX Video HD2 : 1 ou 2 caméras 1080p, données GPS et CAN synchronisées avec la vidéo.
- Nürburgring (Touristenfahrten) : filmer et chronométrer sont interdits ; en trackday, règles de l'organisateur.
"""
from django.db import models
from django.utils.translation import gettext, gettext_lazy as _


class TypeOption(models.TextChoices):
    CAMERA = "camera", _("Caméra embarquée")
    VIDEO_VBOX = "video_vbox", _("Video VBOX (vidéo + données)")
    CHRONO = "chrono", _("Boîtier chrono")
    CASQUE_RADIO = "casque_radio", _("Casque avec radio")
    AUTRE = "autre", _("Autre option")


# Modèles proposés (liste de suggestions, saisie libre possible)
MODELES = {
    TypeOption.CAMERA: ["GoPro HERO", "Insta360", "DJI Osmo Action", "AiM SmartyCam 3"],
    TypeOption.VIDEO_VBOX: ["Racelogic VBOX Video HD2 – 1 caméra", "Racelogic VBOX Video HD2 – 2 caméras",
                            "Racelogic VBOX HD Lite"],
    TypeOption.CHRONO: ["AiM Solo 2", "AiM Solo 2 DL", "Racelogic VBOX Laptimer", "Garmin Catalyst",
                        "RaceBox Mini S", "Transpondeur MYLAPS TR2", "Transpondeur MYLAPS X2"],
    TypeOption.CASQUE_RADIO: ["Intercom ZeroNoise Fury (pilote ↔ instructeur)", "Intercom Stilo DG-20",
                              "Kit radio Stilo (voiture ↔ stand)", "Sena Mesh"],
    TypeOption.AUTRE: [],
}

# Circuits avec temps au tour GPS MYLAPS X2 RaceLink Club (en plus des boucles MYLAPS)
CIRCUITS_MYLAPS_GPS = {"zolder", "zandvoort", "assen", "hockenheimring", "oschersleben", "bilster_berg"}
# Circuits où filmer et chronométrer sont interdits pendant les sessions publiques
CIRCUITS_SANS_FILM_NI_CHRONO = {"nurburgring_nordschleife"}


def conseil_chrono(circuit):
    """
    Conseil pour le boîtier chrono et la caméra selon le circuit :
    {"systeme", "conseil", "modele", "alerte"} (textes traduits ; alerte vide si rien à signaler).
    """
    alerte = ""
    if circuit in CIRCUITS_SANS_FILM_NI_CHRONO:
        alerte = gettext("Nürburgring, sessions publiques (Touristenfahrten) : filmer et chronométrer sont "
                         "interdits. En trackday privé, suivez le règlement de l'organisateur.")
    if circuit in CIRCUITS_MYLAPS_GPS:
        return {
            "systeme": gettext("MYLAPS (boucles) + temps au tour GPS MYLAPS X2 RaceLink"),
            "conseil": gettext("Boîtier GPS (AiM Solo 2, VBOX) pour le client ; transpondeur MYLAPS TR2 ou X2 "
                               "pour apparaître dans le chronométrage officiel quand il est actif."),
            "modele": "AiM Solo 2",
            "alerte": alerte,
        }
    return {
        "systeme": gettext("Boîtier GPS (circuit dans la base des boîtiers)"),
        "conseil": gettext("Boîtier GPS (AiM Solo 2, VBOX Laptimer, Garmin Catalyst) : ligne de départ reconnue "
                           "automatiquement. Transpondeur MYLAPS TR2 seulement si le circuit ou l'organisateur "
                           "chronomètre avec des boucles MYLAPS (souvent pas en trackday)."),
        "modele": "AiM Solo 2",
        "alerte": alerte,
    }


def donnees_formulaire():
    """Données pour le formulaire : modèles par type et conseil par circuit (JSON)."""
    from maintenance.autres_interventions.geometrie_course.lieux import CIRCUITS
    return {
        "modeles": {str(k): v for k, v in MODELES.items()},
        "circuits": {c: conseil_chrono(c) for c, _n, _p in CIRCUITS},
        "types_film": [TypeOption.CAMERA, TypeOption.VIDEO_VBOX, TypeOption.CHRONO],
    }
