"""
Plaques des États-Unis : État → comté → mise en forme de la plaque.

ETATS : code postal → (nom, fond, texte, slogan, comté_sur_plaque)
  • fond / texte : couleurs indicatives de la plaque standard actuelle (à affiner) ;
  • slogan : devise imprimée sur la plaque standard (vide si aucune ou si le comté la remplace) ;
  • comté_sur_plaque : l'État imprime (ou colle) le comté sur la plaque standard ; on l'affiche
    alors en bas de la plaque à la place du slogan.
Comtés : data/comtes_usa.json (US Census Bureau, découpage 2020 – « parishes » en Louisiane,
« boroughs » en Alaska).
"""
import json
from functools import lru_cache
from pathlib import Path

PAYS_USA = "États-Unis"

ETATS = {
    "AL": ("Alabama", "#FFFFFF", "#1B3F8B", "Sweet Home Alabama", True),
    "AK": ("Alaska", "#F6C700", "#1B3F8B", "The Last Frontier", False),
    "AZ": ("Arizona", "#FFFFFF", "#7A1F1F", "Grand Canyon State", False),
    "AR": ("Arkansas", "#FFFFFF", "#1B3F8B", "The Natural State", False),
    "CA": ("California", "#FFFFFF", "#1B3F8B", "", False),
    "CO": ("Colorado", "#FFFFFF", "#1E5631", "", False),
    "CT": ("Connecticut", "#FFFFFF", "#1B3F8B", "Constitution State", False),
    "DE": ("Delaware", "#0A2A66", "#F2C200", "The First State", False),
    "DC": ("District of Columbia", "#FFFFFF", "#C8102E", "End Taxation Without Representation", False),
    "FL": ("Florida", "#FFFFFF", "#00703C", "Sunshine State", True),
    "GA": ("Georgia", "#FFFFFF", "#000000", "", True),
    "HI": ("Hawaii", "#FFFFFF", "#000000", "Aloha State", False),
    "ID": ("Idaho", "#FFFFFF", "#1B3F8B", "Famous Potatoes", True),
    "IL": ("Illinois", "#FFFFFF", "#1B3F8B", "Land of Lincoln", False),
    "IN": ("Indiana", "#FFFFFF", "#1B3F8B", "Crossroads of America", True),
    "IA": ("Iowa", "#FFFFFF", "#1B3F8B", "", True),
    "KS": ("Kansas", "#FFFFFF", "#1B3F8B", "", True),
    "KY": ("Kentucky", "#FFFFFF", "#1B3F8B", "Unbridled Spirit", True),
    "LA": ("Louisiana", "#FFFFFF", "#C8102E", "Sportsman's Paradise", False),
    "ME": ("Maine", "#FFFFFF", "#000000", "Vacationland", False),
    "MD": ("Maryland", "#FFFFFF", "#000000", "", False),
    "MA": ("Massachusetts", "#FFFFFF", "#C8102E", "The Spirit of America", False),
    "MI": ("Michigan", "#FFFFFF", "#1B3F8B", "Great Lakes", False),
    "MN": ("Minnesota", "#FFFFFF", "#1B3F8B", "10,000 Lakes", False),
    "MS": ("Mississippi", "#FFFFFF", "#1B3F8B", "", True),
    "MO": ("Missouri", "#FFFFFF", "#1B3F8B", "Show-Me State", False),
    "MT": ("Montana", "#FFFFFF", "#1B3F8B", "Treasure State", True),
    "NE": ("Nebraska", "#FFFFFF", "#1B3F8B", "", True),
    "NV": ("Nevada", "#E6E8EA", "#1B3F8B", "The Silver State", False),
    "NH": ("New Hampshire", "#FFFFFF", "#006747", "Live Free or Die", False),
    "NJ": ("New Jersey", "#F5DE9E", "#000000", "Garden State", False),
    "NM": ("New Mexico", "#FFD100", "#C8102E", "Land of Enchantment", False),
    "NY": ("New York", "#F2C14E", "#0A2A66", "Excelsior", False),
    "NC": ("North Carolina", "#FFFFFF", "#C8102E", "First in Flight", False),
    "ND": ("North Dakota", "#FFFFFF", "#1B3F8B", "Legendary", False),
    "OH": ("Ohio", "#FFFFFF", "#1B3F8B", "Birthplace of Aviation", False),
    "OK": ("Oklahoma", "#FFFFFF", "#1B3F8B", "Native America", False),
    "OR": ("Oregon", "#FFFFFF", "#1E5631", "", False),
    "PA": ("Pennsylvania", "#FFFFFF", "#0A2A66", "visitPA.com", False),
    "RI": ("Rhode Island", "#FFFFFF", "#1B3F8B", "Ocean State", False),
    "SC": ("South Carolina", "#FFFFFF", "#1B3F8B", "While I Breathe, I Hope", False),
    "SD": ("South Dakota", "#FFFFFF", "#1B3F8B", "Great Faces. Great Places.", True),
    "TN": ("Tennessee", "#FFFFFF", "#1E5631", "", True),
    "TX": ("Texas", "#FFFFFF", "#000000", "The Lone Star State", False),
    "UT": ("Utah", "#FFFFFF", "#000000", "Life Elevated", False),
    "VT": ("Vermont", "#00573F", "#FFFFFF", "Green Mountain State", False),
    "VA": ("Virginia", "#FFFFFF", "#1B3F8B", "", False),
    "WA": ("Washington", "#FFFFFF", "#1B3F8B", "Evergreen State", False),
    "WV": ("West Virginia", "#FFFFFF", "#1B3F8B", "Wild, Wonderful", False),
    "WI": ("Wisconsin", "#FFFFFF", "#000000", "America's Dairyland", False),
    "WY": ("Wyoming", "#FFFFFF", "#1B3F8B", "", True),
    "PR": ("Puerto Rico", "#FFFFFF", "#1B3F8B", "Isla del Encanto", False),
}

ETATS_CHOICES = [(code, v[0]) for code, v in sorted(ETATS.items(), key=lambda kv: kv[1][0])]


@lru_cache(maxsize=1)
def comtes_par_etat():
    """{code État: [noms des comtés]} (fichier data/comtes_usa.json)."""
    chemin = Path(__file__).resolve().parent / "data" / "comtes_usa.json"
    with chemin.open(encoding="utf-8") as f:
        data = json.load(f)
    return {k: v for k, v in data.items() if k in ETATS}


def comtes(etat):
    return comtes_par_etat().get(etat or "", [])


def style_plaque_usa(etat, comte=""):
    """{"code", "nom", "fond", "texte", "bas"} pour dessiner une plaque américaine."""
    nom, fond, texte, slogan, avec_comte = ETATS.get(etat or "", ("USA", "#FFFFFF", "#1B3F8B", "", False))
    comte = (comte or "").strip()
    if comte and avec_comte:
        bas = comte.replace(" County", "").replace(" Parish", "").upper() + " COUNTY" \
            if comte.endswith(" County") else comte.upper()
    else:
        bas = slogan
    return {"code": etat or "", "nom": nom, "fond": fond, "texte": texte, "bas": bas}
