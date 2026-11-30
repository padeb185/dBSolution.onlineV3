"""
Enseignes de stations-service et réseaux de bornes de recharge (marché européen d'abord, puis US).

Le nom choisi est enregistré tel quel dans « nom_station » (Fuel / Electricite) ;
le logo est cherché dans  static/fuel/<nom|slugify>.png  (carburant)
                       ou static/recharge/<nom|slugify>.png  (recharge électrique).

Remarques (novembre 2026) :
- Cepsa devient Moeve (rebranding progressif des stations en Espagne / Portugal depuis fin 2024) ;
- Eni : stations à la marque Enilive ;
- Pays-Bas : une partie des stations BP passent à la marque OK.
"""
from django.utils.text import slugify

# (nom affiché, pays / zone)
STATIONS_CARBURANT = [
    # --- Majors / réseaux européens
    ("TotalEnergies", "FR"), ("Shell", "EU"), ("Esso", "EU"), ("BP", "EU"), ("Aral", "DE"),
    ("Q8", "BE/NL/IT"), ("Texaco", "BE/NL/UK"), ("Mobil", "EU/US"), ("Lukoil", "BE/NL/EU"), ("Gulf", "EU"),
    ("Avia", "EU"), ("Repsol", "ES"), ("Moeve", "ES/PT"), ("Cepsa", "ES/PT"), ("Galp", "PT/ES"),
    ("Enilive", "IT"), ("Agip", "IT"), ("IP", "IT"), ("Tamoil", "IT/CH/NL"), ("OMV", "AT/EU"),
    ("Jet", "DE/UK"), ("Agrola", "CH"), ("Migrol", "CH"), ("Circle K", "EU"), ("Orlen", "PL/DE/CZ"),
    ("Star", "DE"), ("MOL", "HU/EU"), ("Petrom", "RO"), ("Neste", "FI"), ("St1", "FI/SE"),
    ("Preem", "SE"), ("OK", "DK/NL"), ("Socar", "EU"), ("Rompetrol", "RO"), ("INA", "HR"),
    ("Petrol", "SI"), ("EKO", "GR"), ("Avin", "GR"), ("Aegean", "GR"), ("HEM", "DE"), ("Westfalen", "DE"),
    # --- Benelux
    ("Tinq", "NL"), ("Argos", "NL/BE"), ("Tango", "NL"), ("DATS 24", "BE"), ("Maes", "BE"),
    ("Gabriëls", "BE"), ("Power", "BE"), ("Octa+", "BE"),
    # --- Grande distribution / low-cost
    ("Carrefour", "FR/BE/ES"), ("E.Leclerc", "FR"), ("Intermarché", "FR"), ("Auchan", "FR"),
    ("Système U", "FR"), ("Costco", "EU/US"), ("Ballenoil", "ES"), ("Plenoil", "ES"),
    # --- Royaume-Uni / Irlande
    ("Applegreen", "IE/UK"), ("Sainsbury's", "UK"), ("Tesco", "UK"), ("Asda", "UK"),
    ("Morrisons", "UK"), ("Murco", "UK"),
    # --- États-Unis
    ("Exxon", "US"), ("Chevron", "US"), ("Valero", "US"), ("Sunoco", "US"), ("Marathon", "US"),
    ("Phillips 66", "US"), ("Citgo", "US"), ("Speedway", "US"), ("Wawa", "US"), ("Sheetz", "US"),
]

BORNES_RECHARGE = [
    ("Tesla Supercharger", "EU/US"), ("Ionity", "EU"), ("Fastned", "EU"), ("Allego", "EU"),
    ("Electra", "EU"), ("Atlante", "EU"), ("EnBW", "DE"), ("Shell Recharge", "EU"),
    ("TotalEnergies", "EU"), ("BP Pulse", "EU"), ("Aral pulse", "DE"), ("Circle K", "EU"),
    ("Lidl", "EU"), ("Aldi", "EU"), ("Izivia", "FR"), ("Engie Vianeo", "FR/BE"), ("Powerdot", "PT/PL/FR"),
    ("Zunder", "ES"), ("Iberdrola", "ES"), ("Endesa X", "ES"), ("Enel X", "IT"), ("Free2Move", "EU"),
    ("Mer", "EU"), ("Vattenfall InCharge", "NL/DE/SE"), ("E.ON Drive", "DE"), ("Eneco", "NL/BE"),
    ("Luminus", "BE"), ("Be Charge", "IT"), ("Plenitude", "IT"), ("Ewiva", "IT"), ("EVBox", "EU"),
    ("Pod Point", "UK"), ("InstaVolt", "UK"), ("Gridserve", "UK"), ("Osprey", "UK"), ("Ubitricity", "UK/DE"),
    ("Blink", "US/EU"), ("ChargePoint", "US/EU"), ("EVgo", "US"), ("Electrify America", "US"),
    ("Domicile", ""), ("Lieu de travail", ""),
]


def _choix(liste):
    return [(nom, nom) for nom, _zone in sorted(liste, key=lambda x: x[0].lower())]


CHOIX_STATIONS_CARBURANT = _choix(STATIONS_CARBURANT)
CHOIX_BORNES_RECHARGE = _choix(BORNES_RECHARGE)


def choix_avec_valeur(choix, valeur):
    """Liste de choix + la valeur déjà enregistrée si elle n'y figure pas (saisies anciennes)."""
    choix = [("", "---------")] + list(choix)
    if valeur and valeur not in {c[0] for c in choix}:
        choix.append((valeur, valeur))
    return choix


def slug_station(nom):
    return slugify(nom or "")
