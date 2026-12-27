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
    "AL": ("Alabama", BLANC, BLEU_FONCE, "www.Alabama.travel", True),
    "AK": ("Alaska", "#F6C700", BLEU, "The Last Frontier", False),
    "AZ": ("Arizona", "#F6D27A", VERT_FONCE, "Grand Canyon State", False),
    "AR": ("Arkansas", BLANC, NOIR, "The Natural State", False),
    "CA": ("California", BLANC, BLEU_FONCE, "dmv.ca.gov", False),
    "CO": ("Colorado", BLANC, VERT_FONCE, "", False),
    "CT": ("Connecticut", "#DCE9F7", BLEU_FONCE, "Constitution State", False),
    "DE": ("Delaware", BLEU_FONCE, "#F2C200", "The First State", False),
    "DC": ("District of Columbia", BLANC, BLEU, "End Taxation without Representation", False),
    "FL": ("Florida", BLANC, VERT, "Sunshine State", False),
    "GA": ("Georgia", BLANC, NOIR, "Peach State", True),
    "HI": ("Hawaii", BLANC, NOIR, "Aloha State", True),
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
    "OH": ("Ohio", "#FBE3C4", BLEU_FONCE, "Birthplace of Aviation", True),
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
    "AL": {"haut": "Heart of Dixie", "degrade": [("#9CC9EE", 0), ("#FFFFFF", 45), ("#FFFFFF", 70), ("#3E7FC1", 100)]},      # baie et ciel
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


# ======================================================================================================
# COMTÉS SUR LA PLAQUE STANDARD (Wikipedia « United States license plate designs and serial formats » et
# « Vehicle registration plates of <État> », consultés en décembre 2026)
# ======================================================================================================
# Comment le comté apparaît :
#   "nom"   : nom du comté imprimé ou en vignette en bas (le slogan passe alors sous le nom de l'État) ;
#   "coin"  : code du comté dans un coin de la plaque (Indiana en bas à droite, Kansas en haut à gauche) ;
#   "serie" : code du comté en tête du numéro (plaques standard seulement, pas les plaques personnalisées).
AFFICHAGE_COMTE = {
    "GA": "nom", "IA": "nom", "KY": "nom", "MS": "nom", "OH": "nom", "TN": "nom",
    "IN": "coin", "KS": "coin",
    "AL": "serie", "HI": "serie", "ID": "serie", "MT": "serie", "NE": "serie", "SD": "serie", "WY": "serie",
}
POSITION_COIN = {"IN": "bas_droite", "KS": "haut_gauche"}


def _liste(texte):
    """« 1 Jefferson, 2 Mobile, … » → {"jefferson": "1", …}"""
    res = {}
    for morceau in texte.split(","):
        code, nom = morceau.strip().split(" ", 1)
        res[nom.strip()] = code
    return res


CODES_COMTES = {
    # Alabama (depuis 2022) : 1A2345B, 10A123B…
    "AL": _liste("1 Jefferson, 2 Mobile, 3 Montgomery, 4 Autauga, 5 Baldwin, 6 Barbour, 7 Bibb, 8 Blount, 9 Bullock, "
                 "10 Butler, 11 Calhoun, 12 Chambers, 13 Cherokee, 14 Chilton, 15 Choctaw, 16 Clarke, 17 Clay, "
                 "18 Cleburne, 19 Coffee, 20 Colbert, 21 Conecuh, 22 Coosa, 23 Covington, 24 Crenshaw, 25 Cullman, "
                 "26 Dale, 27 Dallas, 28 DeKalb, 29 Elmore, 30 Escambia, 31 Etowah, 32 Fayette, 33 Franklin, "
                 "34 Geneva, 35 Greene, 36 Hale, 37 Henry, 38 Houston, 39 Jackson, 40 Lamar, 41 Lauderdale, "
                 "42 Lawrence, 43 Lee, 44 Limestone, 45 Lowndes, 46 Macon, 47 Madison, 48 Marengo, 49 Marion, "
                 "50 Marshall, 51 Monroe, 52 Morgan, 53 Perry, 54 Pickens, 55 Pike, 56 Randolph, 57 Russell, "
                 "58 Shelby, 59 St. Clair, 60 Sumter, 61 Talladega, 62 Tallapoosa, 63 Tuscaloosa, 64 Walker, "
                 "65 Washington, 66 Wilcox, 67 Winston"),
    # Idaho : code (lettre précédée d'un numéro) en tête, ex. 10B 123U
    "ID": {"Ada": "1A", "Adams": "2A", "Bannock": "1B", "Bear Lake": "2B", "Benewah": "3B", "Bingham": "4B",
           "Blaine": "5B", "Boise": "6B", "Bonner": "7B", "Bonneville": "8B", "Boundary": "9B", "Butte": "10B",
           "Camas": "1C", "Canyon": "2C", "Caribou": "3C", "Cassia": "4C", "Clark": "5C", "Clearwater": "6C",
           "Custer": "7C", "Elmore": "E", "Franklin": "1F", "Fremont": "2F", "Gem": "1G", "Gooding": "2G",
           "Idaho": "I", "Jefferson": "1J", "Jerome": "2J", "Kootenai": "K", "Latah": "1L", "Lemhi": "2L",
           "Lewis": "3L", "Lincoln": "4L", "Madison": "1M", "Minidoka": "2M", "Nez Perce": "N", "Oneida": "1O",
           "Owyhee": "2O", "Payette": "1P", "Power": "2P", "Shoshone": "S", "Teton": "1T", "Twin Falls": "2T",
           "Valley": "V", "Washington": "W"},
    # Indiana : numéro du comté en bas à droite (ordre alphabétique, 01 Adams … 92 Whitley)
    "IN": _liste("01 Adams, 02 Allen, 03 Bartholomew, 04 Benton, 05 Blackford, 06 Boone, 07 Brown, 08 Carroll, "
                 "09 Cass, 10 Clark, 11 Clay, 12 Clinton, 13 Crawford, 14 Daviess, 15 Dearborn, 16 Decatur, "
                 "17 DeKalb, 18 Delaware, 19 Dubois, 20 Elkhart, 21 Fayette, 22 Floyd, 23 Fountain, 24 Franklin, "
                 "25 Fulton, 26 Gibson, 27 Grant, 28 Greene, 29 Hamilton, 30 Hancock, 31 Harrison, 32 Hendricks, "
                 "33 Henry, 34 Howard, 35 Huntington, 36 Jackson, 37 Jasper, 38 Jay, 39 Jefferson, 40 Jennings, "
                 "41 Johnson, 42 Knox, 43 Kosciusko, 44 LaGrange, 45 Lake, 46 LaPorte, 47 Lawrence, 48 Madison, "
                 "49 Marion, 50 Marshall, 51 Martin, 52 Miami, 53 Monroe, 54 Montgomery, 55 Morgan, 56 Newton, "
                 "57 Noble, 58 Ohio, 59 Orange, 60 Owen, 61 Parke, 62 Perry, 63 Pike, 64 Porter, 65 Posey, "
                 "66 Pulaski, 67 Putnam, 68 Randolph, 69 Ripley, 70 Rush, 71 St. Joseph, 72 Scott, 73 Shelby, "
                 "74 Spencer, 75 Starke, 76 Steuben, 77 Sullivan, 78 Switzerland, 79 Tippecanoe, 80 Tipton, "
                 "81 Union, 82 Vanderburgh, 83 Vermillion, 84 Vigo, 85 Wabash, 86 Warren, 87 Warrick, "
                 "88 Washington, 89 Wayne, 90 Wells, 91 White, 92 Whitley"),
    # Kansas : vignette de deux lettres en haut à gauche
    "KS": {"Allen": "AL", "Anderson": "AN", "Atchison": "AT", "Barber": "BA", "Barton": "BT", "Bourbon": "BB",
           "Brown": "BR", "Butler": "BU", "Chase": "CS", "Chautauqua": "CQ", "Cherokee": "CK", "Cheyenne": "CN",
           "Clark": "CA", "Clay": "CY", "Cloud": "CD", "Coffey": "CF", "Comanche": "CM", "Cowley": "CL",
           "Crawford": "CR", "Decatur": "DC", "Dickinson": "DK", "Doniphan": "DP", "Douglas": "DG", "Edwards": "ED",
           "Elk": "EK", "Ellis": "EL", "Ellsworth": "EW", "Finney": "FI", "Ford": "FO", "Franklin": "FR",
           "Geary": "GE", "Gove": "GO", "Graham": "GH", "Grant": "GT", "Gray": "GY", "Greeley": "GL",
           "Greenwood": "GW", "Hamilton": "HM", "Harper": "HP", "Harvey": "HV", "Haskell": "HS", "Hodgeman": "HG",
           "Jackson": "JA", "Jefferson": "JF", "Jewell": "JW", "Johnson": "JO", "Kearny": "KE", "Kingman": "KM",
           "Kiowa": "KW", "Labette": "LB", "Lane": "LE", "Leavenworth": "LV", "Lincoln": "LC", "Linn": "LN",
           "Logan": "LG", "Lyon": "LY", "Marion": "MN", "Marshall": "MS", "McPherson": "MP", "Meade": "ME",
           "Miami": "MI", "Mitchell": "MC", "Montgomery": "MG", "Morris": "MR", "Morton": "MT", "Nemaha": "NM",
           "Neosho": "NO", "Ness": "NS", "Norton": "NT", "Osage": "OS", "Osborne": "OB", "Ottawa": "OT",
           "Pawnee": "PN", "Phillips": "PL", "Pottawatomie": "PT", "Pratt": "PR", "Rawlins": "RA", "Reno": "RN",
           "Republic": "RP", "Rice": "RC", "Riley": "RL", "Rooks": "RO", "Rush": "RH", "Russell": "RS",
           "Saline": "SA", "Scott": "SC", "Sedgwick": "SG", "Seward": "SW", "Shawnee": "SN", "Sheridan": "SD",
           "Sherman": "SH", "Smith": "SM", "Stafford": "SF", "Stanton": "ST", "Stevens": "SV", "Sumner": "SU",
           "Thomas": "TH", "Trego": "TR", "Wabaunsee": "WB", "Wallace": "WA", "Washington": "WS", "Wichita": "WH",
           "Wilson": "WL", "Woodson": "WO", "Wyandotte": "WY"},
    # Montana : 1-12345A, 10-AB123…
    "MT": _liste("1 Silver Bow, 2 Cascade, 3 Yellowstone, 4 Missoula, 5 Lewis and Clark, 6 Gallatin, 7 Flathead, "
                 "8 Fergus, 9 Powder River, 10 Carbon, 11 Phillips, 12 Hill, 13 Ravalli, 14 Custer, 15 Lake, "
                 "16 Dawson, 17 Roosevelt, 18 Beaverhead, 19 Chouteau, 20 Valley, 21 Toole, 22 Big Horn, "
                 "23 Musselshell, 24 Blaine, 25 Madison, 26 Pondera, 27 Richland, 28 Powell, 29 Rosebud, "
                 "30 Deer Lodge, 31 Teton, 32 Stillwater, 33 Treasure, 34 Sheridan, 35 Sanders, 36 Judith Basin, "
                 "37 Daniels, 38 Glacier, 39 Fallon, 40 Sweet Grass, 41 McCone, 42 Carter, 43 Broadwater, "
                 "44 Wheatland, 45 Prairie, 46 Granite, 47 Meagher, 48 Liberty, 49 Park, 50 Garfield, 51 Jefferson, "
                 "52 Wibaux, 53 Golden Valley, 54 Mineral, 55 Petroleum, 56 Lincoln"),
    # Nebraska : 3-A1234… ; Douglas (1), Lancaster (2) et Sarpy (59) : numéros sans code (ABC 123)
    "NE": _liste("3 Gage, 4 Custer, 5 Dodge, 6 Saunders, 7 Madison, 8 Hall, 9 Buffalo, 10 Platte, 11 Otoe, 12 Knox, "
                 "13 Cedar, 14 Adams, 15 Lincoln, 16 Seward, 17 York, 18 Dawson, 19 Richardson, 20 Cass, "
                 "21 Scotts Bluff, 22 Saline, 23 Boone, 24 Cuming, 25 Butler, 26 Antelope, 27 Wayne, 28 Hamilton, "
                 "29 Washington, 30 Clay, 31 Burt, 32 Thayer, 33 Jefferson, 34 Fillmore, 35 Dixon, 36 Holt, "
                 "37 Phelps, 38 Furnas, 39 Cheyenne, 40 Pierce, 41 Polk, 42 Nuckolls, 43 Colfax, 44 Nemaha, "
                 "45 Webster, 46 Merrick, 47 Valley, 48 Red Willow, 49 Howard, 50 Franklin, 51 Harlan, 52 Kearney, "
                 "53 Stanton, 54 Pawnee, 55 Thurston, 56 Sherman, 57 Johnson, 58 Nance, 60 Frontier, 61 Sheridan, "
                 "62 Greeley, 63 Boyd, 64 Morrill, 65 Box Butte, 66 Cherry, 67 Hitchcock, 68 Keith, 69 Dawes, "
                 "70 Dakota, 71 Kimball, 72 Chase, 73 Gosper, 74 Perkins, 75 Brown, 76 Dundy, 77 Garden, "
                 "78 Deuel, 79 Hayes, 80 Sioux, 81 Rock, 82 Keya Paha, 83 Garfield, 84 Wheeler, 85 Banner, "
                 "86 Blaine, 87 Logan, 88 Loup, 89 Thomas, 90 McPherson, 91 Arthur, 92 Grant, 93 Hooker"),
    # Dakota du Sud : 1A1 234, 10A 123…
    "SD": _liste("1 Minnehaha, 2 Pennington, 3 Brown, 4 Beadle, 5 Codington, 6 Brookings, 7 Yankton, 8 Davison, "
                 "9 Lawrence, 10 Aurora, 11 Bennett, 12 Bon Homme, 13 Brule, 14 Buffalo, 15 Butte, 16 Campbell, "
                 "17 Charles Mix, 18 Clark, 19 Clay, 20 Corson, 21 Custer, 22 Day, 23 Deuel, 24 Dewey, 25 Douglas, "
                 "26 Edmunds, 27 Fall River, 28 Faulk, 29 Grant, 30 Gregory, 31 Haakon, 32 Hamlin, 33 Hand, "
                 "34 Hanson, 35 Harding, 36 Hughes, 37 Hutchinson, 38 Hyde, 39 Jackson, 40 Jerauld, 41 Jones, "
                 "42 Kingsbury, 43 Lake, 44 Lincoln, 45 Lyman, 46 McCook, 47 McPherson, 48 Marshall, 49 Meade, "
                 "50 Mellette, 51 Miner, 52 Moody, 53 Perkins, 54 Potter, 55 Roberts, 56 Sanborn, 57 Spink, "
                 "58 Stanley, 59 Sully, 60 Tripp, 61 Turner, 62 Union, 63 Walworth, 64 Ziebach, 65 Oglala Lakota, "
                 "65 Shannon, 67 Todd"),
    # Wyoming (2024) : 1A-123A ; deux chiffres superposés (1/0A) au-delà de 9
    "WY": _liste("1 Natrona, 2 Laramie, 3 Sheridan, 4 Sweetwater, 5 Albany, 6 Carbon, 7 Goshen, 8 Platte, 9 Big Horn, "
                 "10 Fremont, 11 Park, 12 Lincoln, 13 Converse, 14 Niobrara, 15 Hot Springs, 16 Johnson, 17 Campbell, "
                 "18 Crook, 19 Uinta, 20 Washakie, 21 Weston, 22 Teton, 23 Sublette"),
    # Hawaï : première lettre du numéro (ABC 123)
    "HI": {"Honolulu": "ABCDEFGJNPRSTWY", "Hawaii": "HZ", "Maui": "LM", "Kauai": "K"},
}

# Mississippi : numéro attribué par blocs de deux lettres selon le comté (2018 → aujourd'hui) ;
# le nom du comté est aussi imprimé en bas de la plaque.
_BLOCS_MS = (
    "Adams AD; Alcorn AC; Amite AM; Attala AA; Benton BE; Bolivar BL; Calhoun CA; Carroll CR; Chickasaw CH; "
    "Choctaw CT; Claiborne CB; Clarke CE; Clay CY; Coahoma CG; Copiah CF; Covington CV; DeSoto DA-DG; "
    "Forrest FR FS; Franklin FN; George GE; Greene GR; Grenada GA; Hancock KA KB; Harrison HA-HF; Hinds HN-HU; "
    "Holmes HL; Humphreys HM; Issaquena IR; Itawamba IT; Jackson JG-JJ; Jasper JA; Jefferson JE; "
    "Jefferson Davis JC; Jones JN; Kemper KM; Lafayette LX LY; Lamar LL LM; Lauderdale LA LB; Lawrence LW; "
    "Leake LJ; Lee LE-LG; Leflore LR; Lincoln LI; Lowndes LT LU; Madison MA-ME; Marion MM; Marshall MH MQ; "
    "Monroe MI; Montgomery MT; Neshoba NE; Newton NU; Noxubee NX; Oktibbeha KT; Panola PA; Pearl River PR PS; "
    "Perry PE; Pike PJ; Pontotoc PN PP; Prentiss PW; Quitman QT; Rankin RA-RE; Scott SB; Sharkey SH; Simpson SP; "
    "Smith SL; Stone ST; Sunflower SE; Tallahatchie TK; Tate TA; Tippah TP; Tishomingo TS; Tunica TN; Union UN; "
    "Walthall WH; Warren WA WB; Washington WR; Wayne WX; Webster WE; Wilkinson WJ; Winston WN; Yalobusha YL; Yazoo YA"
)


def _blocs_ms():
    res = {}
    for morceau in _BLOCS_MS.split(";"):
        mots = morceau.split()
        codes = [m for m in mots if m.isupper() and (len(m) == 2 or "-" in m)]
        nom = " ".join(m for m in mots if m not in codes)
        liste = []
        for c in codes:
            if "-" in c:
                a, b = c.split("-")
                liste += [a[0] + chr(x) for x in range(ord(a[1]), ord(b[1]) + 1)]
            else:
                liste.append(c)
        res[nom] = liste
    return res


BLOCS_MS = _blocs_ms()

# Fond propre à un comté : (État, comté sans « County ») → clés de DESIGNS (fond, texte, degrade…).
# Aucune plaque STANDARD n'a de fond différent selon le comté dans les sources consultées (déc. 2026) ;
# à compléter seulement avec un cas documenté.
DESIGNS_COMTES = {}


def nom_court(comte):
    """« St. Clair County » → « St. Clair » (aussi Parish, Borough, Census Area, Municipality)."""
    c = (comte or "").strip()
    for suffixe in (" County", " Parish", " Borough", " Census Area", " City and Borough", " Municipality"):
        if c.endswith(suffixe):
            return c[: -len(suffixe)]
    return c


def code_comte(etat, comte):
    """Code du comté sur la plaque standard (« 10 », « 2C », « JO »…), vide s'il n'y en a pas."""
    nom = nom_court(comte)
    if not nom:
        return ""
    if etat == "MS":
        blocs = BLOCS_MS.get(nom)
        return "/".join(blocs) if blocs else ""
    return CODES_COMTES.get(etat or "", {}).get(nom, "")


def _norm_numero(numero):
    return "".join(ch for ch in str(numero or "").upper() if ch.isalnum())


def _prefixe_serie(etat, numero):
    """Code de comté lu en tête d'un numéro standard (None si l'État n'en met pas)."""
    import re
    n = _norm_numero(numero)
    if not n:
        return None
    if etat in ("AL", "MT", "NE", "SD", "WY"):
        # chiffres de tête jusqu'au premier tiret, espace ou lettre (Wyoming : « 1/0A » = 10)
        m = re.match(r"\d+", str(numero).upper().replace("/", "").strip())
        return m.group() if m else ""
    if etat == "ID":
        m = re.match(r"\d{0,2}[A-Z]", n)
        return m.group() if m else ""
    if etat == "HI":
        return n[0] if n[0].isalpha() else ""
    if etat == "MS":
        return n[:2] if n[:2].isalpha() else ""
    return None


def comtes_du_numero(etat, numero):
    """Comtés (noms du référentiel, « … County ») compatibles avec le code en tête d'un numéro standard."""
    prefixe = _prefixe_serie(etat, numero)
    if not prefixe:
        return []
    res = []
    for comte in comtes(etat):
        nom = nom_court(comte)
        if etat == "MS":
            ok = prefixe in BLOCS_MS.get(nom, [])
        elif etat == "HI":
            ok = prefixe in CODES_COMTES["HI"].get(nom, "")
        elif etat == "WY":
            code = CODES_COMTES["WY"].get(nom, "")
            ok = bool(code) and prefixe == code
        else:
            ok = CODES_COMTES.get(etat, {}).get(nom) == prefixe
        if ok:
            res.append(comte)
    return res


def controle_numero_comte(etat, comte, numero):
    """Message d'erreur si le numéro d'une plaque standard ne commence pas par le code du comté, sinon ""."""
    if AFFICHAGE_COMTE.get(etat) != "serie" and etat != "MS":
        return ""
    nom = nom_court(comte)
    if not nom or not numero:
        return ""
    if etat == "NE" and nom in ("Douglas", "Lancaster", "Sarpy"):
        return "" if not _norm_numero(numero)[:1].isdigit() else \
            "Douglas, Lancaster et Sarpy : numéro sans code de comté (ABC 123)."
    code = code_comte(etat, comte)
    if not code:
        return ""
    if comte in comtes_du_numero(etat, numero):
        return ""
    return f"Plaque standard du comté de {nom} : le numéro commence par le code {code}."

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
    "bandeau", "slogan", "coin", "coin_position", "comte_code"} pour dessiner une plaque américaine
    (les 5 premières clés suffisent à un dessin simple).
    Comté : nom imprimé en bas (le slogan passe alors sous le nom de l'État), code dans un coin, ou code en tête
    du numéro (rien à ajouter au dessin) ; fond propre au comté s'il est documenté (DESIGNS_COMTES)."""
    nom, fond, texte, slogan, avec_comte = ETATS.get(etat or "", ("USA", "#FFFFFF", "#1B3F8B", "", False))
    d = dict(DESIGNS.get(etat or "", {}))
    comte = (comte or "").strip()
    affichage = AFFICHAGE_COMTE.get(etat or "") if (comte and avec_comte) else None
    d.update(DESIGNS_COMTES.get((etat or "", nom_court(comte)), {}) if comte else {})
    fond, texte = d.get("fond", fond), d.get("texte", texte)
    haut, bas, coin = d.get("haut", ""), slogan, ""
    if affichage == "nom":
        bas = nom_court(comte).upper() + (" COUNTY" if comte.endswith(" County") else "")
        if slogan:
            haut = f"{haut} · {slogan}" if haut else slogan
    elif affichage == "coin":
        coin = code_comte(etat, comte)
    return {"code": etat or "", "nom": d.get("nom", nom), "fond": fond, "texte": texte, "bas": bas,
            "haut": haut, "couleur_nom": d.get("couleur_nom", texte), "police": d.get("police", ""),
            "degrade": d.get("degrade", []), "degrade_css": degrade_css(d.get("degrade")),
            "bandeau": d.get("bandeau", ""), "couleur_bas": d.get("couleur_bas", ""),
            "slogan": slogan, "coin": coin, "coin_position": POSITION_COIN.get(etat or "", ""),
            "comte_code": code_comte(etat, comte) if comte else ""}
