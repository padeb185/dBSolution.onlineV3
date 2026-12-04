"""
Plaques nord-américaines hors États-Unis : province / territoire (Canada) et État (Mexique).

Même gabarit que les plaques américaines (format 2:1, nom en haut, numéro, devise en bas) :
    REGIONS[pays][code] = (nom imprimé, fond, texte, bas de plaque)

Canada : plaque standard de chaque province / territoire (couleurs indicatives, devise officielle).
  Sources : Wikipedia « Canadian licence plate designs and serial formats », CTV News (devises).
  Nouveau-Brunswick : pas de devise. Ontario : « Yours to Discover » (plaque de 1997, rééditée en 2020).
Mexique : chaque État émet ses plaques, avec son nom en haut et son propre décor (non reproduit) ;
  format national NOM-001-SCT-2-2016 (AAA-000-A depuis 2016). Bas de plaque : « MÉXICO ».
"""
PAYS_CANADA = "Canada"
PAYS_MEXIQUE = "Mexique"

BLEU, ROUGE, VERT, NOIR, BLANC = "#1B3F8B", "#B22234", "#1E6B3A", "#000000", "#FFFFFF"

CANADA = {
    "AB": ("Alberta", BLANC, ROUGE, "Wild Rose Country"),
    "BC": ("British Columbia", BLANC, BLEU, "Beautiful British Columbia"),
    "MB": ("Manitoba", BLANC, BLEU, "Friendly Manitoba"),
    "NB": ("New Brunswick", BLANC, BLEU, ""),
    "NL": ("Newfoundland and Labrador", BLANC, BLEU, ""),
    "NS": ("Nova Scotia", BLANC, BLEU, "Canada's Ocean Playground"),
    "NT": ("Northwest Territories", BLANC, BLEU, ""),
    "NU": ("Nunavut", BLANC, BLEU, ""),
    "ON": ("Ontario", BLANC, BLEU, "Yours to Discover"),
    "PE": ("Prince Edward Island", BLANC, BLEU, "Birthplace of Confederation"),
    "QC": ("Québec", BLANC, BLEU, "Je me souviens"),
    "SK": ("Saskatchewan", BLANC, VERT, "Land of Living Skies"),
    "YT": ("Yukon", BLANC, BLEU, ""),
}

MEXIQUE = {code: (nom, BLANC, NOIR, "MÉXICO") for code, nom in {
    "AGU": "Aguascalientes", "BCN": "Baja California", "BCS": "Baja California Sur", "CAM": "Campeche",
    "CHP": "Chiapas", "CHH": "Chihuahua", "CMX": "Ciudad de México", "COA": "Coahuila", "COL": "Colima",
    "DUR": "Durango", "GUA": "Guanajuato", "GRO": "Guerrero", "HID": "Hidalgo", "JAL": "Jalisco",
    "MEX": "Estado de México", "MIC": "Michoacán", "MOR": "Morelos", "NAY": "Nayarit", "NLE": "Nuevo León",
    "OAX": "Oaxaca", "PUE": "Puebla", "QUE": "Querétaro", "ROO": "Quintana Roo", "SLP": "San Luis Potosí",
    "SIN": "Sinaloa", "SON": "Sonora", "TAB": "Tabasco", "TAM": "Tamaulipas", "TLA": "Tlaxcala",
    "VER": "Veracruz", "YUC": "Yucatán", "ZAC": "Zacatecas",
}.items()}

REGIONS = {PAYS_CANADA: CANADA, PAYS_MEXIQUE: MEXIQUE}


PAYS_FRANCE = "France"


def regions(pays):
    """[(code, nom)] triés par nom pour un pays (France : départements par numéro), [] sinon."""
    if pays == PAYS_FRANCE:
        from .departements import departements
        return departements()
    return sorted(((c, v[0]) for c, v in REGIONS.get(pays or "", {}).items()), key=lambda x: x[1])


def regions_par_pays():
    """Pays dont la plaque a une subdivision à choisir : Canada, Mexique (obligatoire), France (département)."""
    return {pays: regions(pays) for pays in (*REGIONS, PAYS_FRANCE)}


def style_plaque_region(pays, code):
    """{"code", "nom", "fond", "texte", "bas"} : même structure que style_plaque_usa."""
    defaut = {PAYS_CANADA: ("CANADA", BLANC, BLEU, ""), PAYS_MEXIQUE: ("MÉXICO", BLANC, NOIR, "")}.get(
        pays, ((pays or "").upper(), BLANC, NOIR, ""))
    nom, fond, texte, bas = REGIONS.get(pays or "", {}).get(code or "", defaut)
    return {"code": code or "", "nom": nom, "fond": fond, "texte": texte, "bas": bas}
