"""
Plaques des États-Unis : État → comté → mise en forme de la plaque.

ETATS : code postal → (nom, fond, texte, slogan du bas, comté_sur_plaque)
  • fond / texte : couleur dominante du fond et couleur des caractères de la plaque standard ACTUELLE ;
  • slogan du bas : légende imprimée en bas de la plaque standard (site web pour la Californie) ;
  • comté_sur_plaque : l'État imprime (ou colle) le comté sur la plaque standard ; on l'affiche
    alors en bas de la plaque à la place du slogan.
DESIGNS : code → détails du dessin : légende du haut, couleur et police du nom de l'État, nom imprimé
  (« Washington, DC »), dégradé du fond (approximation du décor : désert, montagnes, vagues…).

Source des légendes, couleurs et décors : Wikipedia « United States license plate designs and serial
formats », tableau des plaques standard en circulation (consulté en décembre 2026). Les dégradés ne
reproduisent pas les illustrations : ils en donnent les couleurs dominantes.
Comtés : data/comtes_usa.json (US Census Bureau, découpage 2020 – « parishes » en Louisiane,
« boroughs » en Alaska).
"""
import json
from functools import lru_cache
from pathlib import Path

PAYS_USA = "États-Unis"

BLANC, NOIR = "#FFFFFF", "#000000"
BLEU, BLEU_FONCE, MARINE = "#1B3F8B", "#0A2A66", "#14213D"
ROUGE, VERT, VERT_FONCE = "#C8102E", "#00703C", "#1E5631"

ETATS = {
    "AL": ("Alabama", BLANC, BLEU_FONCE, "Heart of Dixie", True),
    "AK": ("Alaska", "#F6C700", BLEU, "The Last Frontier", False),
    "AZ": ("Arizona", "#F6D27A", VERT_FONCE, "Grand Canyon State", False),
    "AR": ("Arkansas", BLANC, NOIR, "The Natural State", False),
    "CA": ("California", BLANC, BLEU_FONCE, "dmv.ca.gov", False),
    "CO": ("Colorado", BLANC, VERT_FONCE, "", False),
    "CT": ("Connecticut", "#DCE9F7", BLEU_FONCE, "Constitution State", False),
    "DE": ("Delaware", BLEU_FONCE, "#F2C200", "The First State", False),
    "DC": ("District of Columbia", BLANC, BLEU, "End Taxation without Representation", False),
    "FL": ("Florida", BLANC, VERT, "Sunshine State", True),
    "GA": ("Georgia", BLANC, NOIR, "Peach State", True),
    "HI": ("Hawaii", BLANC, NOIR, "Aloha State", False),
    "ID": ("Idaho", BLANC, NOIR, "Famous Potatoes", True),
    "IL": ("Illinois", "#E3EEF9", NOIR, "Land of Lincoln", False),
    "IN": ("Indiana", BLANC, BLEU_FONCE, "", True),
    "IA": ("Iowa", "#DCEBF7", NOIR, "", True),
    "KS": ("Kansas", "#E4F0F8", NOIR, "To The Stars", True),
    "KY": ("Kentucky", "#E3EFF9", BLEU_FONCE, "", True),
    "LA": ("Louisiana", BLANC, BLEU, "Sportsman's Paradise", False),
    "ME": ("Maine", BLANC, BLEU, "Vacationland", False),
    "MD": ("Maryland", BLANC, NOIR, "Maryland Proud", False),
    "MA": ("Massachusetts", BLANC, ROUGE, "The Spirit of America", False),
    "MI": ("Michigan", BLANC, BLEU, "michigan.org", False),
    "MN": ("Minnesota", BLANC, NOIR, "10,000 Lakes", False),
    "MS": ("Mississippi", BLANC, BLEU_FONCE, "", True),
    "MO": ("Missouri", BLANC, BLEU_FONCE, "Show Me State", False),
    "MT": ("Montana", BLEU, BLANC, "Treasure State", True),
    "NE": ("Nebraska", BLANC, BLEU_FONCE, "", True),
    "NV": ("Nevada", "#BFE0F5", NOIR, "Home Means Nevada", False),
    "NH": ("New Hampshire", BLANC, VERT_FONCE, "Live Free or Die", False),
    "NJ": ("New Jersey", "#F5DE9E", NOIR, "Garden State", False),
    "NM": ("New Mexico", "#FFD100", ROUGE, "Land of Enchantment", False),
    "NY": ("New York", BLANC, BLEU_FONCE, "Excelsior", False),
    "NC": ("North Carolina", BLANC, BLEU, "First in Flight", False),
    "ND": ("North Dakota", "#CFE6F5", NOIR, "Peace Garden State", False),
    "OH": ("Ohio", "#FBE3C4", BLEU_FONCE, "Birthplace of Aviation", False),
    "OK": ("Oklahoma", ROUGE, BLANC, "Imagine That", False),
    "OR": ("Oregon", BLANC, BLEU_FONCE, "", False),
    "PA": ("Pennsylvania", BLANC, BLEU, "Let Freedom Ring", False),
    "RI": ("Rhode Island", "#CFE5F5", MARINE, "Ocean State", False),
    "SC": ("South Carolina", BLANC, NOIR, "Where The Revolutionary War Was Won", False),
    "SD": ("South Dakota", BLANC, BLEU, "Great Faces. Great Places.", True),
    "TN": ("Tennessee", BLEU_FONCE, BLANC, "The Volunteer State", True),
    "TX": ("Texas", BLANC, NOIR, "The Lone Star State", False),
    "UT": ("Utah", BLANC, BLEU_FONCE, "Greatest Snow on Earth", False),
    "VT": ("Vermont", "#00573F", BLANC, "Green Mountain State", False),
    "VA": ("Virginia", BLANC, BLEU, "Virginia is for Lovers", False),
    "WA": ("Washington", BLANC, BLEU_FONCE, "Evergreen State", False),
    "WV": ("West Virginia", BLANC, BLEU, "Wild, Wonderful", False),
    "WI": ("Wisconsin", BLANC, NOIR, "America's Dairyland", False),
    "WY": ("Wyoming", MARINE, BLANC, "That's WY", True),
    # Territoires
    "PR": ("Puerto Rico", BLANC, NOIR, "Isla del Encanto", False),
    "GU": ("Guam", BLANC, NOIR, "Tano Y Chamorro", False),
    "VI": ("U.S. Virgin Islands", BLANC, NOIR, "175th Emancipation", False),
    "AS": ("American Samoa", BLANC, NOIR, "Motu O Fiafiaga", False),
    "MP": ("Northern Mariana Islands", BLANC, BLEU_FONCE, "Hafa Adai", False),
}

# Détails du dessin. Clés : haut (légende au-dessus du numéro), nom (texte imprimé si différent),
# couleur_nom, couleur_bas, police ("script" manuscrite, "serif", sinon bâton), degrade [(couleur, %)] de haut en
# bas, bandeau (fond de la ligne du nom).
DESIGNS = {
    "AL": {"degrade": [("#9CC9EE", 0), ("#FFFFFF", 45), ("#FFFFFF", 70), ("#3E7FC1", 100)]},      # baie et ciel
    "AK": {"couleur_nom": BLEU},
    "AZ": {"couleur_nom": VERT_FONCE,                                                             # désert au couchant
           "degrade": [("#F9E7A6", 0), ("#F6C46B", 45), ("#E98D47", 75), ("#8E5A8C", 100)]},
    "AR": {"degrade": [("#FFFFFF", 0), ("#D9E8F6", 50), ("#FFFFFF", 100)], "couleur_nom": ROUGE},  # losange
    "CA": {"couleur_nom": ROUGE, "police": "script"},                                             # nom rouge manuscrit
    "CO": {"couleur_nom": VERT_FONCE,                                                             # Rocheuses
           "degrade": [("#FFFFFF", 0), ("#FFFFFF", 55), ("#B8C9B9", 80), ("#7F9B84", 100)]},
    "CT": {"degrade": [("#FFFFFF", 0), ("#A9C9EC", 100)]},
    "DE": {"couleur_nom": "#F2C200"},
    "DC": {"nom": "Washington, DC", "couleur_nom": ROUGE},
    "FL": {"couleur_nom": VERT, "degrade": [("#FFFFFF", 0), ("#FFE3B3", 50), ("#FFFFFF", 100)]},  # orange au centre
    "GA": {"degrade": [("#FFFFFF", 0), ("#FFE1CC", 50), ("#FFFFFF", 100)]},                       # pêche
    "HI": {"degrade": [("#FFFFFF", 0), ("#FCE6E6", 30), ("#FFF6D6", 50), ("#E3F4E3", 70), ("#FFFFFF", 100)]},
    "ID": {"haut": "Scenic Idaho", "couleur_nom": ROUGE,
           "degrade": [("#F4C9C4", 0), ("#FFFFFF", 40), ("#FFFFFF", 75), ("#B9C7D9", 100)]},
    "IL": {"couleur_nom": NOIR, "degrade": [("#7FA9DA", 0), ("#FFFFFF", 70), ("#FFFFFF", 100)]},
    "IN": {"degrade": [("#FFFFFF", 0), ("#FFFFFF", 60), ("#D8E2C8", 100)]},                       # pont couvert
    "IA": {"couleur_nom": BLANC, "degrade": [("#4A86C8", 0), ("#BFD9F0", 35), ("#FFFFFF", 70), ("#C9DDB0", 100)]},
    "KS": {"degrade": [("#BFDDF2", 0), ("#FFFFFF", 55), ("#F2D88C", 100)]},
    "KY": {"degrade": [("#FFFFFF", 0), ("#B9D7F0", 100)]},
    "ME": {"degrade": [("#FFFFFF", 0), ("#FFFFFF", 100)]},
    "MD": {"degrade": [("#FFFFFF", 0), ("#FFFFFF", 70), ("#F2E3B6", 100)]},
    "MA": {"couleur_nom": BLEU, "couleur_bas": BLEU},             # nom et devise en bleu
    "MI": {"haut": "Pure Michigan", "degrade": [("#FFFFFF", 0), ("#FFFFFF", 65), ("#4E86C6", 100)]},  # vague bleue
    "MN": {"haut": "Explore Minnesota.com", "degrade": [("#FFFFFF", 0), ("#FFFFFF", 55), ("#BCD6EE", 100)]},
    "MS": {"degrade": [("#FFFFFF", 0), ("#DCE8F6", 50), ("#FFFFFF", 100)]},
    "MO": {"degrade": [("#FFFFFF", 0), ("#FFFFFF", 70), ("#E7B8BE", 85), ("#7D95C4", 100)]},     # vagues rouge et bleu
    "MT": {"couleur_nom": BLANC},
    "NE": {"degrade": [("#FFFFFF", 0), ("#EAF0F6", 100)]},
    "NV": {"police": "serif", "couleur_nom": NOIR,
           "degrade": [("#9FD0F0", 0), ("#D9EEF9", 60), ("#8E9FB5", 100)]},                       # ciel et montagnes
    "NH": {"degrade": [("#FFFFFF", 0), ("#FFFFFF", 60), ("#C9D8C6", 100)]},
    "NJ": {"degrade": [("#FBEFC8", 0), ("#F2CF6E", 100)]},
    "NM": {"couleur_nom": ROUGE},
    # Excelsior (2020) : blanc, lettrage bleu, monuments en bas en bleu et jaune (DMV de New York ;
    # l'ancienne « Empire Gold » 2010, fond jaune moutarde, circule encore)
    "NY": {"degrade": [("#FFFFFF", 0), ("#FFFFFF", 62), ("#F5D36B", 80), ("#7FA0CF", 100)]},
    "NC": {"degrade": [("#FFFFFF", 0), ("#E9F0F8", 100)]},
    "ND": {"haut": "Legendary", "degrade": [("#B9DCF2", 0), ("#F9E2B6", 65), ("#E6C78F", 100)]},  # aube sur la prairie
    "OH": {"degrade": [("#F8C98A", 0), ("#FCE9CF", 55), ("#C7D7EC", 100)]},                       # lever de soleil
    "OK": {"couleur_nom": BLANC, "degrade": [("#C8102E", 0), ("#C8102E", 75), ("#2B4C8C", 100)]},
    "OR": {"degrade": [("#FFFFFF", 0), ("#E6EEF7", 55), ("#9DB89A", 100)]},                       # sapin et montagne
    "PA": {"degrade": [("#FFFFFF", 0), ("#EEF2F8", 50), ("#FFFFFF", 100)]},
    "RI": {"couleur_nom": MARINE, "degrade": [("#E3F0FA", 0), ("#A9CCEB", 100)]},                # vagues
    "SC": {"degrade": [("#FFFFFF", 0), ("#FFFFFF", 100)]},
    "SD": {"degrade": [("#C9DFF2", 0), ("#FFFFFF", 50), ("#D9D2C3", 100)]},                       # mont Rushmore
    "TN": {"couleur_nom": BLANC},
    "TX": {},
    "UT": {"haut": "Life Elevated", "degrade": [("#C9E2F4", 0), ("#FFFFFF", 55), ("#E9EEF4", 100)]},
    "VT": {"couleur_nom": BLANC},
    "WA": {"degrade": [("#FFFFFF", 0), ("#D6E6F6", 60), ("#FFFFFF", 100)]},                       # mont Rainier
    "WV": {"couleur_nom": BLANC, "bandeau": BLEU_FONCE},                                          # bandeau du nom
    "WI": {"degrade": [("#FFFFFF", 0), ("#FFFFFF", 60), ("#CFE0C7", 100)]},
    "WY": {"couleur_nom": MARINE, "bandeau": BLANC,
           "degrade": [("#14213D", 0), ("#14213D", 60), ("#6B7280", 100)]},
    "VI": {"degrade": [("#2BB3A8", 0), ("#2BB3A8", 14), ("#FFFFFF", 15), ("#FFFFFF", 85), ("#F28C28", 86), ("#F28C28", 100)]},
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


def degrade_css(stops):
    """[(couleur, %)] → « linear-gradient(180deg, …) » (vide sans dégradé)."""
    if not stops:
        return ""
    return "linear-gradient(180deg, " + ", ".join(f"{c} {p}%" for c, p in stops) + ")"


def style_plaque_usa(etat, comte=""):
    """{"code", "nom", "fond", "texte", "bas", "haut", "couleur_nom", "police", "degrade", "degrade_css",
    "bandeau"} pour dessiner une plaque américaine (les 5 premières clés suffisent à un dessin simple)."""
    nom, fond, texte, slogan, avec_comte = ETATS.get(etat or "", ("USA", "#FFFFFF", "#1B3F8B", "", False))
    d = DESIGNS.get(etat or "", {})
    comte = (comte or "").strip()
    if comte and avec_comte:
        bas = comte.replace(" County", "").replace(" Parish", "").upper() + " COUNTY" \
            if comte.endswith(" County") else comte.upper()
    else:
        bas = slogan
    return {"code": etat or "", "nom": d.get("nom", nom), "fond": fond, "texte": texte, "bas": bas,
            "haut": d.get("haut", ""), "couleur_nom": d.get("couleur_nom", texte), "police": d.get("police", ""),
            "degrade": d.get("degrade", []), "degrade_css": degrade_css(d.get("degrade")),
            "bandeau": d.get("bandeau", ""), "couleur_bas": d.get("couleur_bas", "")}
