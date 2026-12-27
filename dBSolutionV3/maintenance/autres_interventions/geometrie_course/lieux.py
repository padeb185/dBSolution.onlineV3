# -*- coding: utf-8 -*-
"""
Lieux d'utilisation d'un réglage course : circuits (par continent puis pays) et rallyes (par pays puis nom).

Les codes des circuits européens reprennent ceux de la location circuit (voiture_location.CircuitEuropeen)
pour rester compatibles. Les rallyes sont ceux des championnats du monde (WRC), d'Europe (ERC) et des
principaux championnats nationaux ; un lieu absent se saisit dans « Autre ».
"""
from django.utils.translation import gettext_lazy as _

CONTINENTS = [
    ("EU", _("Europe")),
    ("AN", _("Amérique du Nord")),
    ("AS", _("Amérique du Sud")),
    ("ASI", _("Asie")),
    ("MO", _("Moyen-Orient")),
    ("OC", _("Océanie")),
    ("AF", _("Afrique")),
]

# Pays : (nom, continent)
PAYS = {
    "AE": (_("Émirats arabes unis"), "MO"), "AR": (_("Argentine"), "AS"), "AT": (_("Autriche"), "EU"),
    "AU": (_("Australie"), "OC"), "AZ": (_("Azerbaïdjan"), "MO"), "BE": (_("Belgique"), "EU"),
    "BH": (_("Bahreïn"), "MO"), "BR": (_("Brésil"), "AS"), "CA": (_("Canada"), "AN"), "CH": (_("Suisse"), "EU"),
    "CL": (_("Chili"), "AS"), "CN": (_("Chine"), "ASI"), "CZ": (_("Tchéquie"), "EU"), "DE": (_("Allemagne"), "EU"),
    "DK": (_("Danemark"), "EU"), "EE": (_("Estonie"), "EU"), "ES": (_("Espagne"), "EU"), "FI": (_("Finlande"), "EU"),
    "FR": (_("France"), "EU"), "GB": (_("Royaume-Uni"), "EU"), "GR": (_("Grèce"), "EU"), "HR": (_("Croatie"), "EU"),
    "HU": (_("Hongrie"), "EU"), "ID": (_("Indonésie"), "ASI"), "IE": (_("Irlande"), "EU"), "IN": (_("Inde"), "ASI"),
    "IT": (_("Italie"), "EU"), "JP": (_("Japon"), "ASI"), "KE": (_("Kenya"), "AF"), "KR": (_("Corée du Sud"), "ASI"),
    "LU": (_("Luxembourg"), "EU"), "LV": (_("Lettonie"), "EU"), "MA": (_("Maroc"), "AF"), "MC": (_("Monaco"), "EU"),
    "MX": (_("Mexique"), "AN"), "MY": (_("Malaisie"), "ASI"), "NL": (_("Pays-Bas"), "EU"), "NO": (_("Norvège"), "EU"),
    "NZ": (_("Nouvelle-Zélande"), "OC"), "PL": (_("Pologne"), "EU"), "PT": (_("Portugal"), "EU"),
    "PY": (_("Paraguay"), "AS"), "QA": (_("Qatar"), "MO"), "SA": (_("Arabie saoudite"), "MO"),
    "SE": (_("Suède"), "EU"), "SG": (_("Singapour"), "ASI"), "SK": (_("Slovaquie"), "EU"),
    "TH": (_("Thaïlande"), "ASI"), "TR": (_("Turquie"), "EU"), "US": (_("États-Unis"), "AN"),
    "ZA": (_("Afrique du Sud"), "AF"),
}

# Circuits : (code, nom, pays)
CIRCUITS = [
    # --- Belgique / Pays-Bas / Luxembourg ---
    ("spa_francorchamps", "Spa-Francorchamps", "BE"), ("zolder", "Circuit Zolder", "BE"),
    ("mettet", "Circuit Jules Tacheny Mettet", "BE"),
    ("zandvoort", "Circuit Zandvoort", "NL"), ("assen", "TT Circuit Assen", "NL"),
    # --- France / Monaco ---
    ("paul_ricard", "Circuit Paul Ricard – Le Castellet", "FR"), ("magny_cours", "Circuit de Nevers Magny-Cours", "FR"),
    ("le_mans_24h", "Circuit des 24 Heures du Mans", "FR"), ("le_mans_bugatti", "Circuit Bugatti – Le Mans", "FR"),
    ("dijon_prenois", "Circuit Dijon-Prenois", "FR"), ("nogaro", "Circuit Paul Armagnac – Nogaro", "FR"),
    ("pau_arnos", "Circuit de Pau-Arnos", "FR"), ("pau_ville", "Circuit de Pau-Ville", "FR"),
    ("charade", "Circuit de Charade", "FR"), ("ledenon", "Circuit de Lédenon", "FR"), ("albi", "Circuit d'Albi", "FR"),
    ("croix_en_ternois", "Circuit de Croix-en-Ternois", "FR"), ("mortefontaine", "Circuit de Mortefontaine", "FR"),
    ("monaco", "Circuit de Monaco", "MC"),
    # --- Allemagne ---
    ("nurburgring_nordschleife", "Nürburgring Nordschleife", "DE"), ("nurburgring_gp", "Nürburgring GP-Strecke", "DE"),
    ("nurburgring_24h", "Nürburgring 24h (GP + Nordschleife)", "DE"),
    ("hockenheimring", "Hockenheimring", "DE"), ("sachsenring", "Sachsenring", "DE"),
    ("lausitzring", "DEKRA Lausitzring", "DE"), ("oschersleben", "Motorsport Arena Oschersleben", "DE"),
    ("bilster_berg", "Bilster Berg", "DE"), ("norisring", "Norisring", "DE"),
    # --- Autriche / Suisse ---
    ("red_bull_ring", "Red Bull Ring", "AT"), ("salzburgring", "Salzburgring", "AT"),
    # --- Italie ---
    ("monza", "Autodromo Nazionale Monza", "IT"), ("imola", "Autodromo Enzo e Dino Ferrari – Imola", "IT"),
    ("mugello", "Autodromo del Mugello", "IT"), ("misano", "Misano World Circuit", "IT"),
    ("vallelunga", "Autodromo di Vallelunga", "IT"), ("varano", "Autodromo Riccardo Paletti – Varano", "IT"),
    # --- Espagne / Portugal ---
    ("barcelona_catalunya", "Circuit de Barcelona-Catalunya", "ES"), ("jerez", "Circuito de Jerez – Ángel Nieto", "ES"),
    ("valencia_ricardo_tormo", "Circuit Ricardo Tormo – Valencia", "ES"), ("motorland_aragon", "MotorLand Aragón", "ES"),
    ("jarama", "Circuito del Jarama", "ES"), ("navarra", "Circuito de Navarra", "ES"), ("ascari", "Ascari Race Resort", "ES"),
    ("portimao", "Autódromo Internacional do Algarve – Portimão", "PT"), ("estoril", "Circuito do Estoril", "PT"),
    ("braga", "Circuito Vasco Sameiro – Braga", "PT"),
    # --- Royaume-Uni ---
    ("silverstone", "Silverstone", "GB"), ("brands_hatch", "Brands Hatch", "GB"), ("donington", "Donington Park", "GB"),
    ("oulton_park", "Oulton Park", "GB"), ("snetterton", "Snetterton", "GB"), ("thruxton", "Thruxton", "GB"),
    ("goodwood", "Goodwood Motor Circuit", "GB"), ("croft", "Croft", "GB"), ("knockhill", "Knockhill", "GB"),
    ("cadwell_park", "Cadwell Park", "GB"),
    # --- Europe centrale, de l'Est et du Sud-Est ---
    ("hungaroring", "Hungaroring", "HU"), ("balaton_park", "Balaton Park", "HU"),
    ("brno", "Automotodrom Brno", "CZ"), ("most", "Autodrom Most", "CZ"), ("slovakia_ring", "Slovakia Ring", "SK"),
    ("poznan", "Tor Poznań", "PL"), ("grobnik", "Automotodrom Grobnik", "HR"), ("istanbul_park", "Istanbul Park", "TR"),
    ("serres", "Circuit de Serres", "GR"),
    # --- Europe du Nord ---
    ("anderstorp", "Anderstorp Raceway", "SE"), ("mantorp", "Mantorp Park", "SE"), ("kymiring", "KymiRing", "FI"),
    ("ahvenisto", "Ahvenisto", "FI"), ("jyllandsringen", "Jyllandsringen", "DK"), ("rudskogen", "Rudskogen", "NO"),
    # --- Amérique du Nord ---
    ("cota", "Circuit of the Americas", "US"), ("daytona", "Daytona International Speedway", "US"),
    ("sebring", "Sebring International Raceway", "US"), ("road_atlanta", "Michelin Raceway Road Atlanta", "US"),
    ("watkins_glen", "Watkins Glen International", "US"), ("laguna_seca", "WeatherTech Raceway Laguna Seca", "US"),
    ("road_america", "Road America", "US"), ("lime_rock", "Lime Rock Park", "US"), ("vir", "Virginia International Raceway", "US"),
    ("indianapolis", "Indianapolis Motor Speedway", "US"), ("long_beach", "Long Beach (circuit urbain)", "US"),
    ("miami", "Miami International Autodrome", "US"), ("las_vegas", "Las Vegas Strip Circuit", "US"),
    ("mid_ohio", "Mid-Ohio Sports Car Course", "US"), ("sonoma", "Sonoma Raceway", "US"),
    ("barber", "Barber Motorsports Park", "US"), ("detroit", "Detroit (circuit urbain)", "US"),
    # Ajouts (sources : Wikipedia « List of GT World Challenge America circuits », « List of IMSA GT Championship circuits »)
    ("portland", "Portland International Raceway", "US"), ("utah_motorsports", "Utah Motorsports Campus", "US"),
    ("nola", "NOLA Motorsports Park", "US"), ("njmp", "New Jersey Motorsports Park", "US"),
    ("brainerd", "Brainerd International Raceway", "US"), ("summit_point", "Summit Point Raceway", "US"),
    ("autobahn_cc", "Autobahn Country Club", "US"), ("st_petersburg", "St. Petersburg (circuit urbain)", "US"),
    ("charlotte_roval", "Charlotte Motor Speedway (Roval)", "US"),
    ("montreal", "Circuit Gilles-Villeneuve", "CA"), ("mosport", "Canadian Tire Motorsport Park (Mosport)", "CA"),
    ("trois_rivieres", "Circuit Trois-Rivières", "CA"),
    ("mexico", "Autódromo Hermanos Rodríguez", "MX"),
    # --- Amérique du Sud ---
    ("interlagos", "Autódromo José Carlos Pace – Interlagos", "BR"),
    ("buenos_aires", "Autódromo Oscar y Juan Gálvez – Buenos Aires", "AR"),
    ("termas_rio_hondo", "Autódromo Termas de Río Hondo", "AR"),
    # --- Asie ---
    ("suzuka", "Suzuka Circuit", "JP"), ("fuji", "Fuji Speedway", "JP"), ("motegi", "Mobility Resort Motegi", "JP"),
    ("okayama", "Okayama International Circuit", "JP"), ("autopolis", "Autopolis", "JP"), ("sugo", "Sportsland SUGO", "JP"),
    ("shanghai", "Shanghai International Circuit", "CN"), ("zhuhai", "Zhuhai International Circuit", "CN"),
    ("macao", "Circuit de Guia – Macao", "CN"),
    ("sepang", "Sepang International Circuit", "MY"), ("marina_bay", "Marina Bay Street Circuit", "SG"),
    ("buriram", "Chang International Circuit – Buriram", "TH"), ("mandalika", "Pertamina Mandalika Circuit", "ID"),
    ("inje", "Inje Speedium", "KR"), ("buddh", "Buddh International Circuit", "IN"),
    # --- Moyen-Orient ---
    ("yas_marina", "Yas Marina Circuit", "AE"), ("dubai_autodrome", "Dubai Autodrome", "AE"),
    ("bahrain", "Bahrain International Circuit", "BH"), ("losail", "Lusail International Circuit", "QA"),
    ("jeddah", "Jeddah Corniche Circuit", "SA"), ("baku", "Baku City Circuit", "AZ"),
    # --- Océanie ---
    ("bathurst", "Mount Panorama – Bathurst", "AU"), ("phillip_island", "Phillip Island", "AU"),
    ("albert_park", "Albert Park – Melbourne", "AU"), ("sandown", "Sandown Raceway", "AU"),
    ("sydney_motorsport_park", "Sydney Motorsport Park", "AU"), ("the_bend", "The Bend Motorsport Park", "AU"),
    ("hampton_downs", "Hampton Downs", "NZ"), ("highlands", "Highlands Motorsport Park", "NZ"),
    ("taupo", "Taupo International Motorsport Park", "NZ"),
    # --- Afrique ---
    ("kyalami", "Kyalami", "ZA"), ("marrakech", "Circuit Moulay El Hassan – Marrakech", "MA"),
]

# État (États-Unis) ou province (Canada) des circuits, d'après les mêmes sources ; absent : non renseigné
ETAT_CIRCUIT = {
    "cota": "TX", "daytona": "FL", "sebring": "FL", "road_atlanta": "GA", "watkins_glen": "NY",
    "laguna_seca": "CA", "road_america": "WI", "lime_rock": "CT", "vir": "VA", "indianapolis": "IN",
    "long_beach": "CA", "miami": "FL", "mid_ohio": "OH", "sonoma": "CA", "barber": "AL",
    "portland": "OR", "utah_motorsports": "UT", "nola": "LA", "njmp": "NJ", "brainerd": "MN", "summit_point": "WV",
    "autobahn_cc": "IL", "st_petersburg": "FL", "charlotte_roval": "NC",
    "mosport": "ON", "trois_rivieres": "QC",
}


def nom_etat(pays, etat):
    """Nom de l'État (États-Unis) ou de la province (Canada)."""
    if not etat:
        return ""
    if pays == "US":
        from voiture.voiture_exemplaire.plaques_usa import ETATS
        return ETATS.get(etat, (etat,))[0]
    if pays == "CA":
        from voiture.voiture_exemplaire.plaques_regions import CANADA
        return CANADA.get(etat, (etat,))[0]
    return etat


def donnees_cascade_circuits():
    """Pour les listes Continent → Pays / État → Circuit : {continents, pays, etats, circuits: {code: [c, p, e]}}."""
    circuits, pays_vus, etats = {}, set(), {}
    for code, _nom, pays in CIRCUITS:
        etat = ETAT_CIRCUIT.get(code, "")
        circuits[code] = [continent_de(pays), pays, etat]
        pays_vus.add(pays)
        if etat:
            etats[f"{pays}-{etat}"] = str(nom_etat(pays, etat))
    return {
        "continents": [[c, str(n)] for c, n in CONTINENTS if any(continent_de(p) == c for p in pays_vus)],
        "pays": [[p, str(nom_pays(p)), continent_de(p)] for p in sorted(pays_vus, key=_tri_pays)],
        "etats": etats,
        "circuits": circuits,
    }


# Rallyes : (code, nom, pays)
RALLYES = [
    ("boucles_bastogne", "Legend Boucles @ Bastogne", "BE"), ("spa_rally", "Spa Rally", "BE"),
    ("east_belgian", "East Belgian Rally", "BE"), ("ypres", "Ypres Rally", "BE"),
    ("condroz", "Rallye du Condroz-Huy", "BE"), ("wallonie", "Rallye de Wallonie", "BE"),
    ("tac_rally", "TAC Rally", "BE"), ("sezoens", "Sezoens Rally", "BE"), ("kempenrally", "Kempenrally", "BE"),
    ("haspengouw", "Rally van Haspengouw", "BE"),
    ("monte_carlo", "Rallye Automobile Monte-Carlo", "MC"),
    ("tour_de_corse", "Tour de Corse", "FR"), ("le_touquet", "Rallye Le Touquet Pas-de-Calais", "FR"),
    ("lyon_charbonnieres", "Rallye Lyon-Charbonnières", "FR"), ("antibes", "Rallye d'Antibes Côte d'Azur", "FR"),
    ("rouergue", "Rallye du Rouergue", "FR"), ("mont_blanc", "Rallye du Mont-Blanc", "FR"),
    ("coeur_de_france", "Rallye Cœur de France", "FR"), ("cevennes", "Critérium des Cévennes", "FR"),
    ("var", "Rallye du Var", "FR"), ("alsace", "Rallye d'Alsace", "FR"), ("vosges", "Rallye Vosges Grand-Est", "FR"),
    ("lozere", "Rallye Terre de Lozère", "FR"), ("cardabelles", "Rallye Terre des Cardabelles", "FR"),
    ("deutschland", "ADAC Rallye Deutschland", "DE"), ("central_european", "Central European Rally", "DE"),
    ("hellendoorn", "Hellendoorn Rally", "NL"), ("ele_rally", "ELE Rally", "NL"),
    ("valais", "Rallye International du Valais", "CH"), ("criterium_jurassien", "Critérium Jurassien", "CH"),
    ("janner", "Jänner Rallye", "AT"),
    ("sardegna", "Rally Italia Sardegna", "IT"), ("sanremo", "Rallye Sanremo", "IT"), ("targa_florio", "Targa Florio", "IT"),
    ("roma_capitale", "Rally di Roma Capitale", "IT"), ("ciocco", "Rally Il Ciocco", "IT"),
    ("islas_canarias", "Rally Islas Canarias", "ES"), ("catalunya", "RallyRACC Catalunya – Costa Daurada", "ES"),
    ("portugal", "Rally de Portugal", "PT"), ("fafe", "Rally Serras de Fafe", "PT"), ("azores", "Azores Rallye", "PT"),
    ("wales", "Wales Rally GB", "GB"), ("ceredigion", "Rali Ceredigion", "GB"), ("ulster", "Ulster Rally", "GB"),
    ("donegal", "Donegal International Rally", "IE"),
    ("barum", "Barum Czech Rally Zlín", "CZ"), ("poland", "Rally Poland", "PL"), ("rzeszowski", "Rajd Rzeszowski", "PL"),
    ("hungary", "Rally Hungary", "HU"), ("croatia", "Croatia Rally", "HR"), ("acropolis", "Acropolis Rally", "GR"),
    ("turkey", "Rally Turkey", "TR"), ("estonia", "Rally Estonia", "EE"), ("latvia", "Rally Latvia", "LV"),
    ("finland", "Rally Finland", "FI"), ("sweden", "Rally Sweden", "SE"), ("norway", "Rally Norway", "NO"),
    ("safari", "Safari Rally Kenya", "KE"), ("japan", "Rally Japan", "JP"), ("saudi", "Rally Saudi Arabia", "SA"),
    ("dakar", "Rallye Dakar", "SA"), ("mexico", "Rally Mexico", "MX"), ("argentina", "Rally Argentina", "AR"),
    ("chile", "Rally Chile", "CL"), ("paraguay", "Rally Paraguay", "PY"), ("new_zealand", "Rally New Zealand", "NZ"),
    ("australia", "Rally Australia", "AU"),
]

AUTRE = "autre"
_NOMS_CONTINENTS = dict(CONTINENTS)
_ORDRE_CONTINENTS = {c: i for i, (c, _n) in enumerate(CONTINENTS)}


def nom_pays(code):
    return PAYS[code][0] if code in PAYS else code


def continent_de(code_pays):
    return PAYS[code_pays][1] if code_pays in PAYS else ""


def _tri_pays(code):
    import unicodedata
    return unicodedata.normalize("NFKD", str(nom_pays(code))).encode("ascii", "ignore").decode().casefold()


def choix_circuits():
    """Choix groupés « Continent – Pays », triés par continent, pays puis circuit."""
    groupes = {}
    for code, nom, pays in CIRCUITS:
        groupes.setdefault(pays, []).append((code, nom))
    res = []
    for pays in sorted(groupes, key=lambda p: (_ORDRE_CONTINENTS.get(continent_de(p), 99), _tri_pays(p))):
        libelle = f"{_NOMS_CONTINENTS[continent_de(pays)]} – {nom_pays(pays)}"
        res.append((libelle, sorted(groupes[pays], key=lambda c: c[1])))
    res.append((_("Autre"), [(AUTRE, _("Autre circuit"))]))
    return res


def choix_rallyes():
    """Choix groupés par pays, triés par pays puis par rallye."""
    groupes = {}
    for code, nom, pays in RALLYES:
        groupes.setdefault(pays, []).append((code, nom))
    res = [(nom_pays(p), sorted(groupes[p], key=lambda c: c[1])) for p in sorted(groupes, key=_tri_pays)]
    res.append((_("Autre"), [(AUTRE, _("Autre rallye"))]))
    return res


def choix_pays_rallyes():
    return [(p, nom_pays(p)) for p in sorted({p for _c, _n, p in RALLYES} | {"LU"}, key=_tri_pays)]


def choix_pays_circuits():
    return [(p, nom_pays(p)) for p in sorted({p for _c, _n, p in CIRCUITS}, key=_tri_pays)]


CIRCUIT_PAYS = {code: pays for code, _n, pays in CIRCUITS}
RALLYE_PAYS = {code: pays for code, _n, pays in RALLYES}
CIRCUIT_NOM = {code: nom for code, nom, _p in CIRCUITS}
RALLYE_NOM = {code: nom for code, nom, _p in RALLYES}
