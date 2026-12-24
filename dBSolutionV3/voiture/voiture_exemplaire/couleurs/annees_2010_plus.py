"""Couleurs d'origine des phases commencées après 2010 encore sans couleur.

Sources non officielles acceptées par l'utilisateur, citées et marquées « à vérifier » :
listes par modèle et par année du vendeur de peinture de retouche AutomotiveTouchup (marché US).
"""
from . import Cible, Couleur
from .annees_1980_2000 import _t

COULEURS = []

_VERIF = "teinte et disponibilité par modèle"
_AT_VERIF = "liste de vendeur de retouche (peut inclure des teintes d'autres années / versions)"
_AT = "https://www.automotivetouchup.com/touch-up-paint/{}/{}/{}"


def _at(marque, cibles, an, url, liste, exclure=()):
    vus = set()
    for item in liste.split(";"):
        nom, codes = item.split("|")
        code = codes.split(",")[0].strip()
        n = nom.split(",")[0].strip()
        if code in vus or any(e.lower() in n.lower() for e in exclure):
            continue
        vus.add(code)
        f = ("mate" if ("Matte" in n or "Matt " in n or n.endswith("Matt")) else
             "nacree" if ("Pearl" in n or "Mica" in n) else "metallisee" if "Metallic" in n else "unie")
        COULEURS.append(Couleur(marque, code, n, _t(n) or "autre", f, cibles, url, annees=(an, an),
                                remarques=f"Teinte relevée sur la liste {an} d'un vendeur de peinture de retouche (marché US).",
                                a_verifier=[_VERIF, _AT_VERIF]))


_at("BMW M", [Cible("M2", "F87", "2")], 2019, _AT.format("bmw", 2019, "m2"),
    "Alpine White III|300;Black Sapphire Metallic|475;Jet Black|668;Mineral White Pearl|A96;Titansilber Metallic Matte|B10;"
    "Mineralgrau Metallic|B39;Blau Metallic Matte|B94;Long Beach Blue Metallic|C16;Misano Blau Metallic|C1D;Sunset Orange Metallic|C1F;"
    "Portimao Blue Metallic|C31;Hockenheim Silber Metallic|C33;Toronto Rot Metallic|C3G")
_at("Hyundai N", [Cible("Veloster N", "JS N")], 2020, _AT.format("hyundai", 2020, "veloster"),
    "Phantom Black Pearl|S3B;Dark Gray|GF;Ignite Flame|MFR;Triathlon Gray Metallic|N9S;Cobalt Eclipse Pearl|P4U;Chalk White Metallic|P6W;"
    "Crystal White|PGU;Sleek Silver Metallic|RHM;Ice Storm Metallic|S9T;Performance Blue|SFB;Sonic Silver Pearl|SS7;Ice Pearl|SU2;"
    "Sun Flower|SYY;Shooting Star Metallic Matte|T5R;Tangerine Comet Pearl|TA9;Thunderbolt|TUY;Aqua Breeze Pearl Metallic|U3U;"
    "Blue Ocean Pearl|UU9;Electrolyte Green Metallic|VE9;Space Gray|W4G;Dark Knight Pearl|YG7;Pacific Blue Pearl|ZD6")
_at("Dodge SRT", [Cible("Viper", "VX")], 2015, _AT.format("dodge", 2015, "viper"),
    "Viper Bright White|BWA;Black|DX8;Surf Blue Pearl|FQD;White Knuckle|GW7;Billet Metallic|JSC;GTS-R Blue Pearl|KBU;Header Orange|KL4;"
    "Dozer|KY5;Granite Crystal Metallic|LAU;Competition Blue|LBD;Shadow Blue Pearl|LBY;Gunmetal Pearl|LCC;Stryker Orange Pearl|LKC;"
    "Adrenaline Red|LR7;Stryker Red Pearl|LRK;Stryker Yellow Pearl|LYS;Dark Ceramic Gray|MAG;Anodized Carbon Metallic Matte|MDR;"
    "Stryker Green Pearl|MG7;Bright Silver Metallic|MS2;Stryker Purple Pearl|NHL;Viper Race Yellow|PYR;Jet Black Matte|RXF")
_at("Genesis G70 Sport", [Cible("G70", "IK", "1")], 2020, _AT.format("genesis", 2020, "g70"),
    "Graceful Green Metallic|E5E;Casablanca White Pearl|MW;Himalayan Gray Metallic|N5M;Verviers White Matte Metallic|NA3;"
    "Vik Black Pearl Metallic|PH3;Mallorca Blue Pearl|PS5;Siberian Ice|RGY;Adriatic Blue Pearl|RY5;Sedona Brown Metallic|S1B;"
    "Savile Silver Metallic|SSS;Melbourne Grey Matte Metallic|ST7;Victoria Black Metallic|T5K;Serengeti Brown Metallic|U5B;"
    "Tasman Blue Pearl|URA;Uyuni White Pearl|UYH;Santiago Silver Metallic|YS;Havana Red Pearl|Z5E")
_at("Genesis G70 Sport", [Cible("G70", "IK", "2")], 2023, _AT.format("genesis", 2023, "g70"),
    "Hallasan Green Metallic|MDY;Makalu Gray Matte|MPE;Himalayan Gray Metallic|N5M;Verviers White Matte Metallic|NA3;Makalu Gray|NCM;"
    "Capri Blue Metallic|NRB;Vik Black Pearl Metallic|PH3;Mallorca Blue Pearl|PS5;Siberian Ice|RGY;Cavendish Red Metallic|RLA;"
    "Adriatic Blue Pearl Metallic|RY5;Bond Silver Matte Metallic|SMT;Savile Silver Metallic|SSS;Melbourne Grey Matte Metallic|ST7;"
    "Tasman Blue Pearl|URA;Uyuni White Pearl|UYH;Alabaster White|WHT;Havana Red Pearl|Z5E")
_at("BMW M", [Cible("M2", "G87")], 2024, _AT.format("bmw", 2024, "m2"),
    "Alpine White III|300;Black Sapphire Metallic|475;Jet Black|668;Mineral White Pearl|A96;Mineralgrau Metallic|B39;Misano Blau Metallic|C1D;"
    "Sunset Orange Metallic|C1F;Portimao Blue Metallic|C31;Toronto Rot Metallic|C3G;Sao Paulo Yellow|C4H;Brooklyn Grau Metallic|C4P;"
    "Skyscraper Grau Metallic|C4W;Frozen Pure Grey Metallic|C5A;Vegas Red Metallic|C68;Zandvoort Blau|C6E;Frozen Portimao Blau Metallic Matte|C6R")
_at("Audi S", [Cible("SQ7", "4M", "1")], 2018, _AT.format("audi", 2018, "sq7"),
    "Mythosschwarz Pearl|0E;Temperamentrot|0L;Pure White|0Q;Oryxweiss Perleffekt|0R;Navarra Blue Metallic|2D;Orca Black Metallic|2T;"
    "Gletscherweiss Pearl|2Y;Samurai Gray Metallic|3M;Cobra Beige Metallic|4T;Daytona Gray Pearl|6Y;Florett Silver Metallic|8W;"
    "Graphite Gray Metallic|9Q;Ascari Blue Metallic|9W;Black|A1;Sepangblau Metallic|E9;Caribbean Blue Metallic|F9;Pantherschwarz Pearl|H8;"
    "Karatbeige Metallic|N3;Galaxisblau Metallic|S1;Matador Red Metallic|T7;Argus Brown Metallic|W3")
_at("Dodge", [Cible("Charger", "LB")], 2025, _AT.format("dodge", 2025, "charger"),
    "Destroyer Grey|PDN;Black|DX8;White Knuckle|GW7;Header Orange|KL4;Diamond Black Pearl|KXJ;Mallard Blue Pearl|LPS;Hydro Blue Pearl|PBJ;"
    "Bright Silver Metallic|MS2;Velvet Red Pearl|PRV;Michigan State Police Blue|P79;Ranger Green|P82;Baltic Gray Metallic|PAS;"
    "Frostbite Blue Metallic|PCA;Midnight Sky Pearl|PCQ;Flame Red|PR4;Red Hot Metallic|PR6;Atomic Silver Metallic|PSE")
_at("Kia GT", [Cible("Forte GT", "BD")], 2020, _AT.format("kia", 2020, "forte"),
    "Clear White|UD;Ultra Silver Metallic|4SS;Black Cherry Metallic|9P;Hyper Red|A3R;Aurora Black Pearl|ABP;Platinum Graphite Metallic|ABT;"
    "Deep Sea Blue|B2R;Gravity Blue Pearl|B4U;Fire Orange Pearl|DRG;Ebony Black|EB;Titanium Silver Metallic|IM;Gunmetal Gray Pearl|K3G;"
    "Gravity Gray Metallic|KDG;Steel Gray Metallic|KLG;Mars Orange Metallic|M3R;Milky Beige Metallic|M9Y;Currant Red Pearl|R4R;"
    "Snow White Pearl|SWP;Urban Gray Metallic|U4G")
_at("Audi S", [Cible("SQ7", "4M", "2")], 2020, _AT.format("audi", 2020, "sq7"),
    "Mythosschwarz Pearl|0E;Pure White|0Q;Navarra Blue Metallic|2D;Orca Black Metallic|2T;Gletscherweiss Pearl|2Y;Samurai Gray Metallic|3M;"
    "Cobra Beige Metallic|4T;Daytona Gray Pearl|6Y;Florett Silver Metallic|8W;Ascari Blue Metallic|9W;Black|A1;Pantherschwarz Pearl|H8;"
    "Karatbeige Metallic|N3;Galaxisblau Metallic|S1;Matador Red Metallic|T7;Barrel Brown Metallic|Y8")
_at("Audi S", [Cible("SQ8", "4M")], 2020, _AT.format("audi", 2020, "sq8"),
    "Mythosschwarz Pearl|0E;Pure White|0Q;Navarra Blue Metallic|2D;Orca Black Metallic|2T;Gletscherweiss Pearl|2Y;Plasmablau Metallic|3D;"
    "Samurai Gray Metallic|3M;Black|A1;Vicuna Beige Metallic|5Q;Daytona Gray Pearl|6Y;Siambeige Metallic|7M;Florett Silver Metallic|8W;"
    "Ascari Blue Metallic|9W;Manhattan Gray Metallic|H1;Galaxisblau Metallic|S1;Matador Red Metallic|T7;Drachenorange Metallic|Y4;"
    "Barrel Brown Metallic|Y8;Chronosgrau Pearl Metallic|Z7")
_at("Genesis G70 Sport", [Cible("G70", "IK", "3")], 2025, _AT.format("genesis", 2025, "g70"),
    "Kawah Blue Metallic|BLE;Vanta Grey Metallic|GRY;Hallasan Green Metallic|MDY;Makalu Gray Matt Metallic|MPE;Verviers White Matte Metallic|NA3;"
    "Makalu Gray|NCM;Capri Blue Pearl|NRB;Vik Black Pearl Metallic|PH3;Cavendish Red Metallic|RLA;Savile Silver Metallic|SSS;"
    "Tasman Blue Pearl|URA;Uyuni White Pearl|UYH;Alabaster White|WHT")
_at("BMW M", [Cible("XM", "G09")], 2024, _AT.format("bmw", 2024, "xm"),
    "Petrol Mica|305;Carbon Black Metallic|416;Sepia Metallic|474;Black Sapphire Metallic|475;Urban Green|A04;Mineral White Pearl|A96;"
    "Marina Bay Blau Metallic|C1K;Dravitgrau Metallic|C36;Toronto Rot Metallic|C3G;Isle of Man Gruen Metallic|C4G;Sao Paulo Yellow|C4H;"
    "Cape York Green Metallic|C4L;Brooklyn Grau Metallic|C4P")
# Viper d'avant 2010 restées vides (rattrapage)
_at("Dodge SRT", [Cible("Viper", "SR", "1")], 1994, _AT.format("dodge", 1994, "viper"),
    "Black|DX8;Emerald Green Metallic|GQ;White Knuckle|GW7;Dandelion Yellow|JE;Viper Red|RN;Viper Black|X3")
_at("Dodge SRT", [Cible("Viper", "ZB", "2")], 2009, _AT.format("dodge", 2009, "viper"),
    "Inferno Red Crystal Pearl|ARH;Viper Bright White|BWA;Steel Blue Metallic|DBM;Black|DX8;Venom Red Pearl|ERS;Viper Violet Pearl|FCV;"
    "Surf Blue Pearl|FQD;Viper Bright Blue Pearl|GBC;Snakeskin Green Pearl|GGS;Viper Bright Orange Pearl|GK3;White Knuckle|GW7;"
    "Diamond Black Pearl|GXS;Anaconda Green Pearl|HGR;Bright Silver Metallic|MS2;Graphite Slate Gray Metallic|PDR;Stone White|PW1;"
    "Viper Race Yellow|PYR;Viper Red|RN;Jet Black Matte|RXF")
_at("Dodge SRT", [Cible("Viper", "SR", "2")], 1999, _AT.format("dodge", 1999, "viper"),
    "Black|DX8;White Knuckle|GW7;Bright Silver Metallic|MS2;Viper Silver Metallic|PA9;Shark Blue Pearl|PQH;Stone White|PW1;Viper Red|RN;Viper Black|X3")
_at("Dodge SRT", [Cible("Viper", "ZB", "1")], 2004, _AT.format("dodge", 2004, "viper"),
    "Inferno Red Crystal Pearl|ARH;Midnight Blue Pearl|BB8;Viper Bright White|BWA;Black|DX8;White Knuckle|GW7;Bright Silver Metallic|MS2;"
    "Viper Silver Metallic|PA9;Sapphire Blue Pearl|PBW;Graphite Slate Gray Metallic|PDR;Stone White|PW1;Viper Red|RN;Jet Black Matte|RXF;Viper Black|X3")
# Honda ZR-V (vendu HR-V aux USA) : liste HR-V 2023 filtrée sur les codes récents (la liste du vendeur mêle d'anciennes teintes Honda).
_at("Honda", [Cible("ZR-V", "RZ")], 2023, _AT.format("honda", 2023, "hr-v"),
    "Morpho Blue Pearl|B594P;Nordic Forest Pearl|G553P;Crystal Black Pearl|NH731P;Lunar Silver Metallic|NH830M;Platinum White Pearl|NH883P;"
    "Meteoroid Gray Metallic|NH904M;Urban Gray Pearl|NH912P;Milano Red|R81;Sand Khaki Pearl|YR656P")
_at("Cadillac", [Cible("Escalade IQ", "BT1")], 2025, _AT.format("cadillac", 2025, "escalade-iq"),
    "Black|GBA;Olympic White|GAZ;Zephyr Matte Metallic|GLG;Meteorite Metallic|GNO")
_at("McLaren", [Cible("570S", "P13")], 2018, _AT.format("mclaren", 2018, "570s"),
    "Volcano Yellow Pearl|2414;McLaren Orange|3211;Volcano Orange Metallic|3322;Tarocco Orange Metallic|3634;Ventura Orange Pearl|39621;"
    "Volcano Red Metallic|4322;Zest Metallic|54672;Mantis Green Metallic|5844;Elite Titanium Silver Metallic|8211;Dark Palladium Metallic|8414;Carbon Black|9211")
_at("McLaren", [Cible("MP4-12C", "P11"), Cible("MP4-12C Spider", "P11")], 2013, _AT.format("mclaren", 2013, "mp4-12c"),
    "McLaren Orange|3211;Volcano Red Metallic|4322;Elite Titanium Silver Metallic|8211;Carbon Black|9211")
_at("Polestar", [Cible("Polestar 1", "Polestar 1")], 2020, _AT.format("polestar", 2020, "polestar-1"),
    "Snow Pearl Metallic|707;Osmium Metallic|714;Space Pearl Metallic|717;Midnight Metallic|723;Magnesium Metallic|729;"
    "Snow Metallic Matte|807;Osmium Metallic Matte|814;Space Metallic Matte|817;Midnight Metallic Matte|823;Magnesium Metallic Matte|829")
_at("McLaren", [Cible("650S", "P11", "2"), Cible("650S Spider", "P11", "2")], 2015, _AT.format("mclaren", 2015, "650s"),
    "Ceramic Grey|1433;McLaren Orange|3211;Volcano Red Metallic|4322;Vermillion Red Pearl|43526;Elite Titanium Silver Metallic|8211;"
    "Carbon Black|9211;Onyx Black Metallic|92525")


# --- Listes de noms par modèle et année (agrégateur AutoPadre, marché US) : pas de codes peinture ---
_AP_VERIF = "liste de noms d'un agrégateur (sans code ; teinte déduite du nom, « autre » si le nom ne l'indique pas)"


def _ap(marque, cibles, an, url, liste, rem=""):
    """liste : 'Nom|teinte|finition;...' (teinte/finition peuvent être vides)."""
    for item in liste.split(";"):
        nom, te, fin = (item.split("|") + ["", ""])[:3]
        COULEURS.append(Couleur(marque, "", nom, te or _t(nom) or "autre", fin or "non_precisee", cibles, url,
                                annees=(an, an), remarques=("Liste " + str(an) + " (marché US). " + rem).strip(),
                                a_verifier=[_VERIF, _AP_VERIF]))


_ap("McLaren", [Cible("720S", "P14", "1"), Cible("720S Spider", "P14", "1")], 2019, "https://www.autopadre.com/colors/mclaren-720s",
    "Abyss Black|noir|metallisee;Amethyst Black|noir|metallisee;Argon|marron|metallisee;Aurora Blue|bleu|metallisee;Azores|bleu|metallisee;"
    "Aztec Gold|or|metallisee;Belize Blue|bleu|metallisee;Blade Silver|argent|metallisee;Blue|bleu|;Borealis|noir|;Bourbon|marron|metallisee;"
    "Burton Blue|bleu_fonce|;Ceramic Grey|gris_clair|unie;Cirrus Grey|gris|;Cosmos|noir|;Glacier|blanc|;Helios Orange|orange|;"
    "Lantana Purple|violet|;Ludus Blue|bleu|;Mauvine Blue|violet|;McLaren Orange|orange|unie;Memphis Red|rouge|;Murawai White|blanc|;"
    "Onyx Black|noir|metallisee;Papaya Spark|orange|;Paris Blue|bleu|;Pearl White|blanc_nacre|nacree;Quartz|autre|;Saros|gris|;"
    "Sarthe Grey|gris|;Silica White|blanc|unie;Silver|argent|metallisee;Solis|jaune|;Storm Grey|gris_anthracite|metallisee;"
    "Supernova Silver|argent|metallisee;Volcano Yellow|jaune|;White|blanc|unie",
    rem="Inclut les teintes Elite et MSO Defined.")
_ap("McLaren", [Cible("765LT", "P14", "2"), Cible("765LT Spider", "P14", "2")], 2022, "https://www.autopadre.com/colors/mclaren-765lt",
    "Abyss Black|noir|metallisee;Amaranth Red|rouge|;Ambit Blue|bleu|;Amethyst Black|noir|metallisee;Aurora Blue|bleu|metallisee;"
    "Belize Blue|bleu|metallisee;Borealis|noir|;Burton Blue|bleu_fonce|;Ceramic Gray|gris_clair|unie;Chicane Effect|gris|;Cirrus Gray|gris|;"
    "Cosmos|noir|;Ember Orange|orange|;Flux Green|vert|;Glacier White|blanc|;Helios Orange|orange|;Ice Silver|argent|metallisee;"
    "Lantana Purple|violet|;Lime Green|vert_clair|;Ludus Blue|bleu|;McLaren Orange|orange|unie;Myan Orange|orange|;Nardo Orange|orange|;"
    "Onyx Black|noir|metallisee;Papaya Spark|orange|;Paris Blue|bleu|;Plateaux|gris|;Saros|gris|;Sarthe Gray|gris|;Serpentine|bleu|;"
    "Silica White|blanc|unie;Smoked White|blanc|;Storm Gray|gris_anthracite|metallisee;Supernova Silver|argent|metallisee;"
    "Tokyo Cyan|vert|;Vega Blue|bleu|;Ventura Orange|orange|;Vermillion Red|rouge|;Volcano Blue|bleu|;Volcano Yellow|jaune|",
    rem="Seule année disponible : 2022. Inclut teintes Elite et MSO Defined.")
_ap("Lucid", [Cible("Air", "Air")], 2022, "https://www.autopadre.com/colors/lucid-air",
    "Cosmos Silver|argent|metallisee;Infinite Black|noir|metallisee;Quantum Gray|gris|metallisee;Stellar White|blanc|metallisee;Zenith Red|rouge|metallisee")
_ap("Lucid", [Cible("Air", "Air")], 2023, "https://www.autopadre.com/colors/lucid-air", "Fathom Blue Metallic|bleu_fonce|metallisee",
    rem="Ajoutée en 2023.")
_ap("Ram", [Cible("2500", "DJ", "2")], 2020, "https://www.autopadre.com/colors/ram-2500",
    "Billet Silver Metallic|argent|metallisee;Bright White|blanc|unie;Delmonico Red Pearl|rouge_fonce|nacree;Diamond Black Crystal Pearl|noir|nacree;"
    "Granite Crystal Metallic|gris_anthracite|metallisee;Maximum Steel Metallic|gris|metallisee;Patriot Blue Pearl|bleu_fonce|nacree;Pearl White|blanc_nacre|nacree")
_RAM20 = ("Billet Silver Metallic|argent|metallisee;Bright White|blanc|unie;Delmonico Red Pearl|rouge_fonce|nacree;Diamond Black Crystal Pearl|noir|nacree;"
          "Granite Crystal Metallic|gris_anthracite|metallisee;Maximum Steel Metallic|gris|metallisee;Patriot Blue Pearl|bleu_fonce|nacree;Pearl White|blanc_nacre|nacree")
_ap("Ram", [Cible("3500", "D2", "2")], 2020, "https://www.autopadre.com/colors/ram-3500", _RAM20)
_ap("Ram", [Cible("2500", "DJ", "1")], 2015, "https://www.autopadre.com/colors/ram-2500",
    "Black|noir|unie;Black Forest Green Pearl|vert_bouteille|nacree;Bright Silver Metallic|argent|metallisee;Bright White|blanc|unie;"
    "Brilliant Black Crystal Pearl|noir|nacree;Deep Cherry Red Crystal Pearl|rouge_fonce|nacree;Flame Red|rouge|unie;"
    "Granite Crystal Metallic|gris_anthracite|metallisee;Maximum Steel Metallic|gris|metallisee;Prairie Pearl|beige|nacree;"
    "True Blue Pearl|bleu|nacree;Western Brown|marron|unie")
_ap("Ram", [Cible("1500 Classic", "DS", "2")], 2021, "https://www.autopadre.com/colors/ram-1500-classic",
    "Billet Silver Metallic|argent|metallisee;Black|noir|unie;Bright White|blanc|unie;Delmonico Red Pearl|rouge_fonce|nacree;"
    "Diamond Black Crystal Pearl|noir|nacree;Flame Red|rouge|unie;Granite Crystal Metallic|gris_anthracite|metallisee;"
    "Hydro Blue Pearl|bleu|nacree;Maximum Steel Metallic|gris|metallisee;Patriot Blue Pearl|bleu_fonce|nacree;Olive Green Pearl|vert_olive|nacree;"
    "Walnut Brown Metallic|marron|metallisee;Timberline Green Pearl|vert|nacree;Detonator Yellow|jaune|unie;Midnight Blue Pearl|bleu_fonce|nacree",
    rem="La liste source compte aussi ~16 teintes de flotte / utilitaires (School Bus Yellow, Omaha Orange, Case IH Red…) non reprises.")
_ap("Chevrolet", [Cible("Blazer EV", "BEV3", "B")], 2024, "https://www.autopadre.com/colors/chevrolet-blazer-ev",
    "Black|noir|unie;Galaxy Gray Metallic|gris|metallisee;Iridescent Pearl Tricoat|blanc_nacre|tricouche;Radiant Red Tintcoat|rouge|speciale;"
    "Red Hot|rouge|unie;Riptide Blue Metallic|bleu|metallisee;Sterling Gray Metallic|gris|metallisee;Summit White|blanc|unie")
_ap("Chevrolet", [Cible("Equinox EV", "BEV3", "E")], 2024, "https://www.autopadre.com/colors/chevrolet-equinox-ev",
    "Black|noir|unie;Sterling Gray Metallic|gris|metallisee", rem="Liste de lancement très courte.")
_ap("Chevrolet", [Cible("Silverado EV", "BT1")], 2024, "https://www.autopadre.com/colors/chevrolet-silverado-ev",
    "Black|noir|unie;Summit White|blanc|unie", rem="Liste de lancement très courte.")
_ap("GMC", [Cible("Sierra EV", "BT1", "S")], 2024, "https://www.autopadre.com/colors/gmc-sierra-ev",
    "Thunderstorm Gray|gris|metallisee", rem="Seule teinte listée pour 2024 (édition de lancement).")
_ap("Lucid", [Cible("Gravity", "Gravity")], 2025, "https://www.autopadre.com/colors/lucid-gravity",
    "Abyss Black|noir|metallisee;Aurora Green|vert|metallisee;Lunar Titanium|gris|metallisee;Quantum Gray|gris|metallisee;"
    "Stellar White|blanc|metallisee;Supernova Bronze|bronze|metallisee")
_ap("Ram", [Cible("3500", "D2", "1")], 2014, "https://www.autopadre.com/colors/ram-3500",
    "Black|noir|unie;Bright Silver Metallic|argent|metallisee;Bright White|blanc|unie;Deep Cherry Red Crystal Pearl|rouge_fonce|nacree;"
    "Granite Crystal Metallic|gris_anthracite|metallisee;True Blue Pearl|bleu|nacree")
_ap("GMC", [Cible("Sierra HD", "T1XX", "H")], 2021, "https://www.autopadre.com/colors/gmc-sierra-2500-hd",
    "Carbon Black Metallic|noir|metallisee;Cayenne Red Tintcoat|rouge|speciale;Ebony Twilight Metallic|noir|metallisee;Hunter Metallic|vert_bouteille|metallisee;"
    "Onyx Black|noir|unie;Pacific Blue Metallic|bleu|metallisee;Quicksilver Metallic|argent|metallisee;Summit White|blanc|unie;White Frost Tricoat|blanc_nacre|tricouche",
    rem="Liste du Sierra 2500 HD.")
_ap("McLaren", [Cible("Artura", "P16 Artura", "1")], 2023, "https://www.mclarenpalmbeach.com/2023-mclaren-artura-colors/",
    "Abyss Black|noir|metallisee;Amaranth Red|rouge|;Amethyst Black|noir|metallisee;Aurora Blue|bleu|metallisee;Belize Blue|bleu|metallisee;"
    "Borealis|noir|;Burton Blue|bleu_fonce|;Ceramic Grey|gris_clair|unie;Cirrus Grey|gris|;Cosmos|noir|;Ember Orange|orange|;Flux Green|vert|;"
    "Glacier White|blanc|;Helios Orange|orange|;Ice Silver|argent|metallisee;Lantana Purple|violet|;Ludus Blue|bleu|;McLaren Orange|orange|unie;"
    "Onyx Black|noir|metallisee;Papaya Spark|orange|;Paris Blue|bleu|;Plateaux|gris|;Saros|gris|;Sarthe Grey|gris|;Serpentine|bleu|;"
    "Silica White|blanc|unie;Storm Grey|gris_anthracite|metallisee;Supernova Silver|argent|metallisee;Tokyo Cyan|vert|;Vega Blue|bleu|;"
    "Ventura Orange|orange|;Vermillion Red|rouge|;Volcano Blue|bleu|;Volcano Yellow|jaune|",
    rem="Liste d'un concessionnaire McLaren (Palm Beach), teintes standard, Elite et MSO.")
# --- Listes de noms Autoweb (ex-Autobytel), marché US, sans codes ---
_ap("Mini", [Cible("Convertible", "F57", "1")], 2017, "https://www.autoweb.com/mini/convertible/2017",
    "Midnight Black Metallic|noir|metallisee;Caribbean Aqua Metallic|turquoise|metallisee;Electric Blue Metallic|bleu|metallisee;"
    "Lapisluxury Blue|bleu_fonce|unie;Moonwalk Grey Metallic|gris_clair|metallisee;Thunder Grey Metallic|gris_anthracite|metallisee;"
    "Rebel Green|vert|unie;Volcanic Orange|orange|unie;Chili Red|rouge|unie;Melting Silver Metallic|argent|metallisee;"
    "Pepper White|blanc|unie;White Silver Metallic|argent|metallisee", rem="Source : Autoweb.")
_ap("Mini", [Cible("Roadster", "R59")], 2013, "https://www.autoweb.com/mini/cooper-roadster/2013",
    "Midnight Black Metallic|noir|metallisee;Kite Blue Metallic|bleu_clair|metallisee;Lightning Blue Metallic|bleu|metallisee;"
    "Reef Blue Metallic|bleu|metallisee;Eclipse Gray Metallic|gris|metallisee;Highclass Gray Metallic|gris|metallisee;"
    "British Racing Green II Metallic|vert_bouteille|metallisee;Spice Orange Metallic|orange|metallisee;Chili Red|rouge|unie;"
    "Pepper White|blanc|unie;White Silver Metallic|argent|metallisee", rem="Source : Autoweb.")
_ap("Toyota", [Cible("RAV4", "XA60")], 2026, "https://www.autoweb.com/toyota/rav4/2026",
    "Midnight Black Metallic|noir|metallisee;Blueprint|bleu_fonce|;Storm Cloud|gris|;Ruby Flare Pearl|rouge|nacree;"
    "Meteor Shower|gris|metallisee;Wind Chill Pearl|blanc_nacre|nacree", rem="Source : Autoweb (liste 2026 possiblement partielle).")
_ap("Mazda", [Cible("Mazda CX-5", "KG")], 2026, "https://www.autoweb.com/mazda/cx-5/2026",
    "Jet Black Mica|noir|nacree;Navy Blue Mica|bleu_fonce|nacree;Aero Gray Metallic|gris|metallisee;Machine Gray Metallic|gris|metallisee;"
    "Polymetal Gray Metallic|gris|metallisee;Soul Red Crystal Metallic|rouge|metallisee;Rhodium White Metallic|blanc|metallisee",
    rem="Source : Autoweb.")
_ap("Porsche", [Cible("Macan Electric", "XAB")], 2025, "https://www.autoweb.com/porsche/macan-electric/2025",
    "Black|noir|unie;Jet Black Metallic|noir|metallisee;Frozen Blue Metallic|bleu_clair|metallisee;Gentian Blue Metallic|bleu_fonce|metallisee;"
    "Slate Grey Neo|gris|speciale;Volcano Grey Metallic|gris_anthracite|metallisee;Aventurine Green Metallic|vert|metallisee;"
    "Oak Green Metallic Neo|vert_olive|speciale;Papaya Metallic|orange|metallisee;Provence|violet|unie;Copper Ruby Metallic|rouge_fonce|metallisee;"
    "Dolomite Silver Metallic|argent|metallisee;Ice Grey Metallic|gris_clair|metallisee;White|blanc|unie",
    rem="Source : Autoweb ; « Custom Color » (Paint to Sample) non repris.")
_ap("Volkswagen", [Cible("ID. Buzz", "EB")], 2024, "https://www.autoweb.com/volkswagen/id-buzz/2025",
    "Cabana Blue|bleu_clair|;Mahi Green|vert_clair|;Energetic Orange|orange|;Metro Silver|argent|metallisee;Pomelo Yellow|jaune|",
    rem="Liste US du millésime 2025 (premier millésime américain), rattachée à la phase européenne 2022-2024 ; liste partielle.")
_ap("Jeep", [Cible("Cherokee", "KM")], 2026, "https://www.autoweb.com/jeep/cherokee/2026",
    "Diamond Black Crystal Pearl|noir|nacree;Hydro Blue Pearl|bleu|nacree;Sting-Gray|gris|unie;Red Hot Pearl|rouge|nacree;"
    "Silver Zynith|argent|metallisee;Bright White|blanc|unie", rem="Source : Autoweb (une entrée illisible « '41 » ignorée).")
_ap("Nissan", [Cible("Leaf", "ZE2")], 2026, "https://www.autoweb.com/nissan/leaf/2026",
    "Black Diamond Pearl|noir|nacree;Deep Ocean Blue Pearl|bleu_fonce|nacree;Seabreeze Blue Pearl|bleu_clair|nacree;Boulder Gray Pearl|gris|nacree;"
    "Coulis Red Metallic|rouge|metallisee;Everest White Pearl Tricoat|blanc_nacre|tricouche",
    rem="Source : Autoweb ; plusieurs teintes existent aussi en bicolore à toit noir.")
_ap("Audi", [Cible("Q8 e-tron", "GE", "2")], 2024, "https://www.autoweb.com/audi/q8-e-tron/2024",
    "Mythos Black Metallic|noir|metallisee;Plasma Blue Metallic|bleu|metallisee;Madeira Brown Metallic|marron|metallisee;"
    "Daytona Gray Pearl|gris_anthracite|nacree;Magnet Gray|gris|unie;Glacier White Metallic|blanc|metallisee",
    rem="Source : Autoweb (liste du Q8 e-tron Sportback).")
_ap("Volvo", [Cible("EC40", "CMA")], 2022, "https://www.autoweb.com/volvo/c40-recharge/2022",
    "Black Stone|noir|unie;Fjord Blue Metallic|bleu|metallisee;Silver Dawn Metallic|argent|metallisee;Thunder Gray Metallic|gris|metallisee;"
    "Sage Green Metallic|vert|metallisee;Fusion Red Metallic|rouge|metallisee;Crystal White Metallic|blanc|metallisee",
    rem="Liste du C40 Recharge 2022 (nom de l'EC40 à l'époque), source Autoweb.")
_ap("Holden", [Cible("HSV GTS", "Gen-F"), Cible("HSV Clubsport", "Gen-F")], 2016, "https://www.autoweb.com/chevrolet/ss/2016",
    "Phantom Black Metallic|noir|metallisee;Slipstream Blue Metallic|bleu|metallisee;Jungle Green Metallic|vert|metallisee;"
    "Mystic Green Metallic|vert|metallisee;Regal Peacock Green Metallic|vert|metallisee;Red Hot|rouge|unie;"
    "Some Like It Hot Red Metallic|rouge|metallisee;Silver Ice Metallic|argent|metallisee;Heron White|blanc|unie",
    rem="Teintes de la Chevrolet SS 2016 (Commodore VF vendue aux USA) ; la gamme HSV australienne avait aussi ses propres noms.")
_ap("Hyundai", [Cible("ix35 Fuel Cell", "LM FCEV")], 2015, "https://www.autoweb.com/hyundai/tucson-fuel-cell/2015",
    "Ash Black Mica|noir|nacree;Laguna Blue Mica|bleu|nacree;Kona Bronze Mica|bronze|nacree;Graphite Gray Metallic|gris_anthracite|metallisee;"
    "Shadow Grey Metallic|gris|metallisee;Garnet Red Mica|rouge_fonce|nacree;Diamond Silver Metallic|argent|metallisee;Winter White|blanc|unie",
    rem="Liste du Tucson 2015 (page Tucson Fuel Cell d'Autoweb) : la version à hydrogène n'était proposée qu'en peu de teintes.")
_ap("Ford USA", [Cible("E-Transit", "V363 EV")], 2023, "https://www.autoweb.com/ford/e-transit/2023",
    "Agate Black Metallic|noir|metallisee;Blue Metallic|bleu|metallisee;Blue Mist|bleu_clair|unie;Abyss Gray Metallic|gris_anthracite|metallisee;"
    "Avalanche Gray Metallic|gris|metallisee;Carbonized Gray Metallic|gris_anthracite|metallisee;Race Red|rouge|unie;Ingot Silver|argent|metallisee;"
    "Oxford White|blanc|unie;School Bus Yellow|jaune|unie", rem="Source : Autoweb (inclut teintes de flotte).")
_ap("Porsche", [Cible("Cayenne", "PPE")], 2026, "https://www.autoweb.com/porsche/cayenne-electric/2026",
    "Chromite Black Metallic|noir|metallisee;Algarve Blue Metallic|bleu|metallisee;Arctic Grey|gris_clair|unie;Chalk|gris_clair|unie;"
    "Quartzite Grey Metallic|gris|metallisee;Vanadium Grey Metallic|gris_anthracite|metallisee;Carrara White Metallic|blanc|metallisee;White|blanc|unie",
    rem="Page Autoweb « Cayenne Electric » affichant la liste « 2026 Porsche Cayenne » (thermique et électrique non distingués) ; Paint to Sample non repris.")
_ap("Audi", [Cible("Q4 e-tron", "FZ", "2")], 2026, "https://www.autoweb.com/audi/q4-e-tron/2026",
    "Mythos Black Metallic|noir|metallisee;Navarra Blue Metallic|bleu|metallisee;Pebble Gray|gris|unie;Glacier White Metallic|blanc|metallisee",
    rem="Source : Autoweb ; liste probablement partielle.")
# --- Mahindra (listes CarWale, marché indien, gamme actuelle ; noms sans codes) ---
_CW = "https://www.carwale.com/mahindra-cars/{}/colours/"
_CWR = "Liste CarWale de la gamme indienne actuelle (relevée fin 2026), sans années précises."
_ap("Mahindra", [Cible("Scorpio-N", "Scorpio-N")], 2025, _CW.format("scorpio-n"),
    "Everest White|blanc|;Deep Forest|vert_bouteille|;Stealth Black|noir|;Oceanic|bleu|;Galaxy Grey|gris|metallisee", rem=_CWR)
_ap("Mahindra", [Cible("Thar ROXX", "Thar ROXX")], 2025, _CW.format("thar-roxx"),
    "Tango Red|rouge|;Stealth Black|noir|;Everest White|blanc|;Deep Forest|vert_bouteille|;Nebula Blue|bleu|;Battleship Grey|gris|;"
    "Burnt Sienna|marron|;Citrine Yellow|jaune|", rem=_CWR)
_ap("Mahindra", [Cible("XUV 3XO", "XUV 3XO")], 2025, _CW.format("xuv-3xo"),
    "Citrine Yellow|jaune|;Deep Forest|vert_bouteille|;Dune Beige|beige|;Everest White|blanc|;Galaxy Grey|gris|metallisee;Nebula Blue|bleu|;"
    "Stealth Black|noir|;Tango Red|rouge|;Jeans Blue|bleu|", rem=_CWR + " Existe aussi en bicolore (toit Stealth Black ou Galvano Grey).")
_ap("Mahindra", [Cible("BE6", "BE 6")], 2025, _CW.format("be-6"),
    "Desert Myst|beige|;Everest White|blanc|;Firestorm Orange|orange|;Tango Red|rouge|;Deep Forest|vert_bouteille|;Stealth Black|noir|;"
    "Satin Black|noir|mate;Graphite Storm|gris_anthracite|;Ruby Velvet|rouge_fonce|;Rosso Impulso|rouge|", rem=_CWR)
_ap("Mahindra", [Cible("Bolero Neo", "Bolero Neo")], 2025, _CW.format("bolero-neo"),
    "Stealth Black|noir|;Pearl White|blanc_nacre|nacree;Diamond White|blanc|;Rocky Beige|beige|;Jeans Blue|bleu|",
    rem=_CWR + " Pearl White et Jeans Blue aussi en bicolore toit noir.")
_ap("Mahindra", [Cible("XEV 9S", "XEV 9S")], 2025, _CW.format("xev-9s"),
    "Everest White|blanc|;Desert Myst|beige|;Stealth Black|noir|;Ruby Velvet|rouge_fonce|;Midnight Black|noir|;Nebula Blue|bleu|", rem=_CWR)
_CWT = "https://www.carwale.com/tata-cars/{}/colours/"
_ap("Tata", [Cible("Curvv EV", "Curvv", "EV")], 2025, _CWT.format("curvv-ev"),
    "Virtual Sunrise|orange|;Pure Grey|gris|;Pristine White|blanc|;Nitro Crimson|rouge|;Empowered Oxide|gris|;Carbon Black|noir|", rem=_CWR)
_ap("Tata", [Cible("Harrier EV", "Harrier", "EV")], 2025, _CWT.format("harrier-ev"),
    "Pure Grey|gris|;Pristine White|blanc|;Nainital Nocturne|bleu_fonce|;Empowered Oxide|gris|;Stealth Black|noir|mate;Seaweed Green|vert|",
    rem=_CWR + " Teintes proposées en bicolore (toit noir) sauf le noir mat.")
_ap("Tata", [Cible("Tiago EV", "Tiago", "EV")], 2025, _CWT.format("tiago-ev"),
    "Daytona Grey|gris|;Pristine White|blanc|;Pangong Pulse|bleu|;Sobo Surge|autre|;Dehradun Dew|vert|;Pure Grey|gris|",
    rem=_CWR + " Toutes aussi proposées avec toit noir.")
_ap("Mahindra", [Cible("XUV 7XO", "XUV 7XO")], 2026, _CW.format("xuv-7xo"),
    "Everest White|blanc|;Stealth Black|noir|;Galaxy Grey|gris|metallisee;Desert Myst|beige|;Ruby Velvet|rouge_fonce|;Nebula Blue|bleu|;Midnight Black|noir|",
    rem=_CWR + " Certaines teintes aussi en bicolore toit Stealth Black.")
_CWD = "Liste CarWale du modèle arrêté (palette de fin de commercialisation probable), sans années précises."
_ap("Mahindra", [Cible("TUV300", "TUV300")], 2018, _CW.format("tuv300"),
    "Highway Red|rouge|;Mystic Copper|bronze|metallisee;Bold Black|noir|;Majestic Silver|argent|metallisee;Pearl White|blanc_nacre|nacree", rem=_CWD)
_ap("Tata", [Cible("Hexa", "Hexa")], 2019, _CWT.format("hexa"),
    "Arizona Blue|bleu|;Sky Grey|gris|;Tungsten Silver|argent|metallisee;Pearl White|blanc_nacre|nacree;Urban Bronze|bronze|metallisee", rem=_CWD)
_ap("Tata", [Cible("Zest", "Zest")], 2017, _CWT.format("zest"),
    "Buzz Blue|bleu|;Pristine White|blanc|;Platinum Silver|argent|metallisee;Sky Grey|gris|;Venetian Red|rouge|;Titanium Grey|gris_anthracite|metallisee", rem=_CWD)
_ap("Tata", [Cible("Bolt", "Bolt")], 2017, _CWT.format("bolt"),
    "Venetian Red|rouge|;Pristine White|blanc|;Platinum Silver|argent|metallisee;Sky Grey|gris|;Titanium Grey|gris_anthracite|metallisee", rem=_CWD)
_ap("Tata", [Cible("Tiago", "Tiago", "1")], 2017, "https://www.cardekho.com/tata/tiago-2015-2019/berry-red-color",
    "Berry Red|rouge|;Pearlescent White|blanc_nacre|nacree;Ocean Blue|bleu|;Espresso Brown|marron|;Titanium Grey|gris_anthracite|metallisee;"
    "Canyon Orange|orange|;Platinum Silver|argent|metallisee", rem="Liste CarDekho du Tiago 2016-2019/2020 ; Striker Blue, proposé au début, retiré ensuite.")
_ap("MG", [Cible("MG ZS EV", "ZS EV", "1")], 2020, "https://www.carwale.com/mg-cars/zs-ev/colours/",
    "Glaze Red|rouge|;Aurora Silver|argent|metallisee;Starry Black|noir|;Candy White|blanc|;Green|vert|",
    rem="Liste CarWale « ZS EV [2020-2022] » (marché indien) ; le vert est proposé avec toit noir.")
_ap("VinFast", [Cible("VF 9", "VF 9")], 2024, "https://hbcg.vn/song-bac/vf9.html",
    "Crimson Red|rouge|;Neptune Grey|gris|;VinFast Blue|bleu|;Brahminy White|blanc|;Jet Black|noir|;Desat Silver|argent|metallisee",
    rem="Liste d'une page commerciale vietnamienne ; d'autres marchés proposent aussi Deep Ocean, Sunset Orange, Vintage Blue…")
_ap("Tata", [Cible("Harrier", "Harrier")], 2019, "https://www.tatamotors.com/?p=28546",
    "Calisto Copper|orange|metallisee;Thermisto Gold|marron|metallisee;Ariel Silver|argent|metallisee;Telesto Grey|gris|metallisee;Orcus White|blanc|",
    rem="Communiqué Tata Motors de lancement (23/01/2019) ; bicolores toit noir (Calisto Copper, Orcus White) ajoutés en juillet 2019.")
_ap("MG", [Cible("MG5", "MG5 EV")], 2021, "https://www.electricmotornews.com/gb/?p=149911",
    "Piccadilly Blue|bleu|metallisee;Westminster Silver|argent|metallisee;Dynamic Red|rouge|tricouche;Black Pearl|noir|metallisee;Arctic White|blanc|unie",
    rem="Teintes UK de lancement (2020-2021) selon un communiqué MG UK repris par electricmotornews ; la version restylée de 2022 a reçu deux nouvelles teintes.")
_ap("VinFast", [Cible("Lux A2.0", "Lux A2.0")], 2020, "https://shop.vinfastauto.com/vn_en/o-to-vinfast-lux-a.html",
    "Mystique Red|rouge|metallisee;Neptune Grey|gris|metallisee;Luxury Blue|bleu|metallisee;Silver|argent|metallisee;Jet Black|noir|;Brahminy White|blanc|;Action Orange|orange|",
    rem="Noms relevés sur la boutique officielle VinFast (Vietnam) ; Action Orange (code OR11) d'après la brochure officielle.")
_ap("VinFast", [Cible("Lux SA2.0", "Lux SA2.0")], 2020, "https://shop.vinfastauto.com/vn_en/car-lux-sa.html",
    "Red|rouge|;Gray|gris|;Blue|bleu|;Silver|argent|;Black|noir|;White|blanc|",
    rem="Boutique officielle VinFast (Vietnam) : 6 teintes désignées seulement par leur couleur générique (probablement la palette de la Lux A2.0 : Mystique Red, Neptune Grey, Luxury Blue…).")
_ap("MG", [Cible("MGS5 EV", "S5")], 2025, "https://www.carwow.co.uk/mg/s5-ev/colours",
    "Arctic White|blanc|unie;Black Pearl|noir|metallisee;Camden Grey|gris|metallisee;Cosmic Silver|argent|metallisee;Piccadilly Blue|bleu|metallisee;Dynamic Red|rouge|tricouche",
    rem="Gamme UK relevée sur carwow (fin 2026).")
_ap("NIO", [Cible("ET7", "ET7")], 2024, "https://www.nio.com/et7",
    "Moon Silver|argent|metallisee;Arctic Green|vert|metallisee;Cloud White|blanc|;Deep Black|noir|;Southern Star|autre|;Sunlight Gold|or|metallisee;Sunrise Beige|beige|",
    rem="7 teintes du site officiel NIO (ET7 version 2024) ; la palette de lancement 2022 peut différer.")
_NIO = "Site officiel NIO (version {}) ; la palette de lancement peut différer."
_ap("NIO", [Cible("ET5", "ET5", "1")], 2024, "https://www.nio.com/et5",
    "Twilight Glow|autre|;Sunbathe Yellow|jaune|;First Light Kiss|autre|;Stratosphere Blue|bleu|;Moon Silver|argent|metallisee;Deep Black|noir|;Cloud White|blanc|;Star Gray|gris|",
    rem=_NIO.format("2024 ; 9 teintes annoncées, 8 nommées"))
_ap("NIO", [Cible("ET5 Touring", "ET5", "T")], 2025, "https://www.nio.com/et5-touring",
    "Arctic Black|noir|;Star Gray|gris|;Cloud White|blanc|;Glow|autre|;New Moon Silver|argent|metallisee;Sky Blue|bleu_clair|;Gobi Brown|marron|",
    rem=_NIO.format("récente"))
_ap("NIO", [Cible("EL6", "EL6")], 2024, "https://www.nio.com/el6",
    "Moon Silver|argent|metallisee;Galaxy Shadow|autre|;Sunlight Gold|or|metallisee;Southern Star|autre|;Stratosphere Blue|bleu|;Deep Black|noir|;Cloud White|blanc|;Star Gray|gris|",
    rem=_NIO.format("2024 ; Galaxy Shadow exclusive"))
_ap("NIO", [Cible("EL8", "EL8")], 2025, "https://www.nio.com/el8",
    "Arctic Black|noir|;Stellar Gray|gris|;Cloud White|blanc|;Southern Star|autre|;Sunlight Gold|or|metallisee;M42 Nebula Red|rouge|;New Moon Silver|argent|metallisee",
    rem=_NIO.format("récente, page présentant le modèle sous son nom chinois ES8"))
_ap("MG", [Cible("MG4 Urban", "Urban")], 2026, "https://www.carwow.co.uk/mg/mg4-urban/colours",
    "Arctic White|blanc|unie;Holborn Blue|bleu|unie;Black Pearl|noir|metallisee;Camden Grey|gris|metallisee;Cosmic Silver|argent|metallisee;Stone Green|vert|metallisee;Windsor Violet|violet|metallisee;Dynamic Red|rouge|tricouche",
    rem="Gamme UK relevée sur carwow (fin 2026) ; série Design Edition (2 teintes, toit noir) non détaillée.")
_ap("VinFast", [Cible("VF 5", "VF 5")], 2024, "https://www.autodeal.com.ph/cars/vinfast/vf-5",
    "Infinity Blanc|blanc|;Crimson Red|rouge|;Neptune Grey|gris|;VinFast Blue|bleu|;Jet Black|noir|",
    rem="Teintes du marché philippin (AutoDeal, 2024) ; le Vietnam propose aussi des bicolores et une palette élargie sur la VF 5 Plus.")
_ap("MG", [Cible("MGS6 EV", "S6")], 2026, "https://www.carwow.co.uk/mg/s6-ev/colours",
    "Arctic White|blanc|unie;Black Pearl|noir|metallisee;Camden Grey|gris|metallisee;Cosmic Silver|argent|metallisee;Piccadilly Blue|bleu|metallisee;Dynamic Red|rouge|tricouche;Stratford Gold|or|tricouche",
    rem="Gamme UK relevée sur carwow (fin 2026).")
_ap("MG", [Cible("MG ZS EV", "ZS EV", "2")], 2022, "https://www.carwow.co.uk/mg/zs-ev/colours",
    "Arctic White|blanc|unie;Battersea Blue|bleu|metallisee;Black Pearl|noir|metallisee;Monument Silver|argent|metallisee;Dynamic Red|rouge|tricouche",
    rem="Gamme UK du ZS EV restylé relevée sur carwow (page archivée) ; la disponibilité varie selon la finition.")
_ap("MG", [Cible("MG HS PHEV", "HS")], 2020, "https://xr793.com/wp-content/uploads/2022/12/2020-MG-HS-UK.pdf",
    "Black Pearl|noir|metallisee;White Pearl|blanc|;Farringdon Red|rouge|metallisee;Pimlico Blue|bleu|metallisee",
    rem="Brochure UK MG HS 2020 (copie non officielle) : teintes proposées sur la Plug-in ; Pimlico Blue lancée avec la PHEV (dossier de presse MG UK).")
_ap("MG", [Cible("MG3", "MG3")], 2019, "https://mg.co.uk/media-centre/mg3-press-pack",
    "Hello Yellow|jaune|;Arctic White|blanc|;Black Pearl|noir|metallisee;Southwark Silver|argent|metallisee",
    rem="Dossier de presse MG UK de la MG3 restylée (2018) : 4 teintes ; au lancement de 2013, 10 teintes étaient proposées (non relevées).")
_ap("VinFast", [Cible("Fadil", "Fadil")], 2021, "https://oto.com.vn/phong-thuy-xe/mua-vinfast-fadil-2021-hop-articleid-itky5hz",
    "White|blanc|;Desert Silver|argent|metallisee;Luxury Blue|bleu|metallisee;Mystique Red|rouge|metallisee;Action Orange|orange|;Neptune Grey|gris|metallisee;Aurora Blue|bleu_clair|;Deep Ocean|bleu_fonce|",
    rem="Article oto.com.vn (2021) : 8 teintes au Vietnam ; Aurora Blue et Deep Ocean ajoutées en 2021 (VnExpress).")
_ap("Volkswagen", [Cible("Multivan", "ST7")], 2024, "https://www.carwow.co.uk/volkswagen/multivan/colours",
    "Pure Grey|gris|unie;Candy White|blanc|unie;Copper Bronze|bronze|metallisee;Deep Black Pearl|noir|nacree;Energetic Orange|orange|metallisee;Florida Beach Blue|bleu_clair|metallisee;Fortana Red|rouge|metallisee;Indium Grey|gris_anthracite|metallisee;Mono Silver|argent|metallisee;Reflex Silver|argent|metallisee;Starlight Blue|bleu_fonce|metallisee",
    rem="Gamme UK relevée sur carwow (copie de 2026) ; bicolores (Deep Black/Fortana Red, Mono Silver/Energetic Orange, Candy White/Starlight Blue) non détaillés.")
_ap("Ford", [Cible("Ranger", "T6", "2")], 2019, "https://www.autoweb.com/ford/ranger/2019",
    "Shadow Black|noir|;Lightning Blue|bleu|metallisee;Magnetic|gris_anthracite|metallisee;Saber|bleu_fonce|metallisee;Hot Pepper Red|rouge|metallisee;Ingot Silver|argent|metallisee;Oxford White|blanc|unie;White Platinum|blanc_nacre|tricouche",
    rem="Teintes du Ranger T6 vendu aux États-Unis en 2019 (Autoweb) ; la gamme européenne diffère en partie.")
_ap("Renault", [Cible("Mégane E-Tech", "BCB")], 2024, "https://www.carwow.co.uk/renault/megane-etech-electric/colours",
    "Diamond Black|noir|metallisee;Glacier White|blanc|unie;Shadow Grey|gris_anthracite|metallisee;Flame Red|rouge|metallisee;Midnight Blue|bleu_fonce|metallisee;Satin Shadow Grey|gris_anthracite|mate;Satin Slate Blue|bleu|mate",
    rem="Gamme UK relevée sur carwow ; les deux teintes satinées n'existent qu'avec toit Diamond Black ; Rafale Grey (Australie) non relevée.")
_ap("Citroën", [Cible("Ami", "AMI")], 2022, "https://www.carwow.co.uk/citroen/ami/colours",
    "Ami Grey|gris|;Khaki|vert_olive|;Night Sepia|marron|",
    rem="Teintes des panneaux de carrosserie relevées sur carwow UK (copie de 2026) ; la caisse de base Ami est grise, les autres teintes s'obtiennent par packs.")
_ap("Ford", [Cible("Tourneo Custom", "V710")], 2024, "https://www.ford.co.uk/content/dam/guxeu/uk/documents/brochures/cars/BRO-new_tourneo_custom.pdf",
    "Frozen White|blanc|unie;Blazer Blue|bleu|unie;Race Red|rouge|unie;Agate Black|noir|metallisee;Moondust Silver|argent|metallisee;Chrome Blue|bleu|metallisee;Digital Aqua Blue|turquoise|metallisee;Magnetic|gris_anthracite|metallisee;Artisan Red|rouge_fonce|metallisee;Grey Matter|gris|speciale",
    rem="Brochure officielle Ford UK du nouveau Tourneo Custom ; Blazer Blue et Race Red réservées à la Zetec, Digital Aqua Blue à la Zetec électrique, Artisan Red indisponible en Zetec.")
_ap("DS Automobiles", [Cible("N°4", "D41", "2")], 2025, "https://www.carwow.co.uk/deals/ds/no-4-e-tense",
    "Night Flight|bleu_fonce|metallisee;Pearl White|blanc_nacre|nacree;Perla Nera Black|noir|metallisee;Pearl Crystal|gris_clair|metallisee;Cashmere Grey|gris|unie",
    rem="Teintes relevées sur la page d'offres carwow de la N°4 E-Tense (UK) ; liste possiblement partielle pour les versions thermiques et hybrides.")
_ap("Ford", [Cible("Tourneo Custom", "V362")], 2018, "https://www.ford.ie/content/dam/guxeu/ie/Documents/Brochures/CVs/BRO-ford_new_tourneo_custom.pdf",
    "Frozen White|blanc|unie;Race Red|rouge|unie;Blazer Blue|bleu|unie;Chrome Blue|bleu|metallisee;Orange Glow|orange|metallisee;Magnetic|gris_anthracite|metallisee;Diffused Silver|argent|metallisee;Moondust Silver|argent|metallisee;Shadow Black|noir|nacree",
    rem="Brochure officielle Ford Irlande du Tourneo Custom restylé (2018) ; palette de 2012-2017 non relevée.")
_ap("DS Automobiles", [Cible("N°8", "STLA-M")], 2025, "https://www.carwow.co.uk/deals/ds/no-8",
    "Topaz Blue|bleu|metallisee;Pearl Crystal|gris_clair|metallisee;Perla Nera Black|noir|metallisee",
    rem="Teintes relevées sur la page d'offres carwow UK (liste partielle, une teinte illisible).")
_ap("Volkswagen", [Cible("Amarok", "AMK2")], 2023, "https://www.carexpert.com.au/car-news/2023-volkswagen-amarok-australian-range-detailed",
    "Frozen White|blanc|unie;Agate Black|noir|metallisee;Blue Lightning|bleu|metallisee;Carbonized Grey|gris_anthracite|metallisee;Lucid Red|rouge|metallisee;Moondust Silver|argent|metallisee;Diffused Silver|argent|metallisee;Moroccan Blue|bleu_fonce|metallisee",
    rem="Teintes de lancement en Australie (CarExpert, GoAuto 2022) ; noms Ford partagés avec le Ranger, Moroccan Blue exclusive VW ; en Europe, VW les nomme Clear White, Midnight Black, Bright Blue, etc.")
_ap("DS Automobiles", [Cible("N°7", "STLA-M")], 2026, "https://www.carwow.co.uk/deals/ds/no-7",
    "Palladium Grey|gris|metallisee;Topaz Blue|bleu|metallisee;Silky Green|vert|metallisee;Perla Nera Black|noir|metallisee",
    rem="Teintes relevées sur la page d'offres carwow UK (liste partielle, une teinte illisible).")
_ap("Great Wall", [Cible("Ora 03", "Funky Cat")], 2023, "https://www.carexpert.com.au/car-news/2023-gwm-ora-price-and-specs",
    "Hamilton White|blanc|unie;Sun Black|noir|metallisee;Glacier Blue|bleu_clair|metallisee;Mars Red|rouge|metallisee;Aurora Green|vert_clair|metallisee;Chalk Grey|gris|",
    rem="Teintes australiennes (GWM Ora, 2023 ; CarExpert, TheDriven, CarsGuide), toutes avec toit contrasté ; Chalk Grey réservée à la GT.")
_ap("Maxus", [Cible("T60 Max", "T60")], 2024, "https://www.carsguide.com.au/ldv/t60/colours",
    "Blanc White|blanc|unie;Jewel Blue|bleu|metallisee;Lava Grey|gris|metallisee;Maple Leaf Orange|orange|metallisee;Metal Black|noir|metallisee",
    rem="Teintes du LDV T60 Max australien (CarsGuide).")
_ap("Chery", [Cible("Tiggo 7", "Tiggo 7")], 2025, "https://cherymotor.com.au/sites/default/files/2025-09/139_24_Tiggo_7_ICE_Spec_Sheet_MY26_ver_108.pdf",
    "Mercurial Grey|gris|;Star Silver|argent|metallisee;Lunar White|blanc|;Space Black|noir|",
    rem="Fiche technique officielle Chery Australie (Tiggo 7 MY26) ; teintes autres que Mercurial Grey en option.")
_ap("Chery", [Cible("Tiggo 4", "Tiggo 4")], 2025, "https://cherymotor.com.au/models/tiggo-4",
    "Martian Red|rouge|;Lunar White|blanc|;Lunar Silver|argent|metallisee;Mercurial Grey|gris|;Space Black|noir|",
    rem="Site officiel Chery Australie (copie de fin 2026) ; teintes autres que Martian Red en option.")
_ap("Chery", [Cible("Tiggo 8", "Tiggo 8")], 2025, "https://cherymotor.com.au/models/tiggo-8",
    "Aurora Green|vert|;Lunar White|blanc|;Bamboo Grey|gris|;Space Black|noir|",
    rem="Site officiel Chery Australie ; teintes autres qu'Aurora Green en option.")
_ap("BYD", [Cible("Han", "EV")], 2023, "https://www.byd.com/content/dam/byd-site/eu/product/han/BYD%20HAN%20V5.pdf",
    "Snow White|blanc|;Space Black|noir|;Time Grey|gris|;Emperor Red|rouge|;AI Blue|bleu|;Mountain Green|vert_bouteille|",
    rem="Fiche technique officielle BYD Europe ; Mountain Green réservée à l'Emerald Edition.")
_ap("BYD", [Cible("Seal 6 DM-i", "DM-i 5.0")], 2025, "https://www.byd.com/material/byd-site/byd-uk/specifications/SEAL 6 DM-i TOURING-1225-BPS-UK-V2-web.pdf",
    "Polar White|blanc|;Obsidian Black|noir|;Atlantis Blue|bleu|;Sandstone|beige|",
    rem="Fiche technique officielle BYD UK (Seal 6 DM-i Touring, 12/2025) ; Polar White de série, les trois autres en option.")
_ap("Great Wall", [Cible("Ora 07", "Lightning Cat")], 2024, "https://paultan.org/2024/03/04/2024-ora-07-previewed-in-malaysia/",
    "Crystal Purple|violet|;Amethyst Gray|gris|;Jade White|blanc|",
    rem="Teintes du lancement en Malaisie (Paul Tan, 2024) ; la gamme européenne peut différer.")
_ap("BYD", [Cible("Sealion 5 DM-i", "DM-i 5.0")], 2026, "https://evfleetworld.co.uk/byd-sealion-5-dm-i-opens-for-orders-as-sub-30k-plug-in-hybrid-suv/",
    "Atlantis Blue|bleu|;Obsidian Black|noir|;Time Grey|gris|;Polar White|blanc|",
    rem="Lancement UK (janvier 2026) : Atlantis Blue de série, les trois autres en option.")
_ap("XPeng", [Cible("X9", "X9")], 2025, "https://autobuzz.my/2025/03/05/2025-xpeng-x9-launched-in-malaysia-3-variants-priced-from-rm270k/",
    "Nebula White|blanc|;Crescent Silver|argent|metallisee;Dark Night Black|noir|",
    rem="Lancement en Malaisie (mars 2025) ; en Chine, palette plus large (Starship Gray, New Moon Silver…).")
_ap("XPeng", [Cible("X9", "X9")], 2026, "https://paultan.org/2026/06/09/2026-xpeng-x9-facelift-seven-seater-mpv-launched-in-malaysia-2wd-awd-three-variants-rm281k-rm336k/",
    "Arctic White|blanc|;Midnight Black|noir|;Matte Grey|gris|mate;Lambent Cyan|turquoise|;Polar Violet|violet|",
    rem="X9 restylé, lancement en Malaisie (juin 2026) ; Polar Violet réservée à l'AWD Performance.")
_ap("BYD", [Cible("Dolphin G DM-i", "DM-i 5.0")], 2026, "https://www.cargurus.co.uk/research/articles/2026-byd-dolphin-g-dm-i-price-specs-release-date",
    "Oxford White|blanc|unie;Obsidian Black|noir|metallisee;Ocean Blue|bleu|metallisee;Skiing White|blanc|metallisee;Time Grey|gris|metallisee;Orange Sunset|orange|nacree",
    rem="Teintes européennes de lancement (juin 2026, CarGurus UK, Electric Cars Report).")
_ap("Maxus", [Cible("T90 EV", "T90")], 2023, "https://carexpert.com.au/car-news/2023-ldv-et60-price-and-specs",
    "Blanc White|blanc|unie;Jewel Blue|bleu|metallisee;Lava Grey|gris|metallisee;Metal Black|noir|metallisee",
    rem="Teintes du LDV eT60 australien (CarExpert, GoAuto 2022).")
_ap("XPeng", [Cible("Mona M03", "Mona M03")], 2025, "https://xpeng.com/eg/M03",
    "Midnight Black|noir|;Graphite Grey|gris_anthracite|;Stellar Purple|violet|;Star Green|vert|;Nebula White|blanc|",
    rem="Site officiel XPeng Égypte ; en Chine, d'autres teintes (Bay Blue, Flame Orange fin 2024 ; Roland Purple, Avocado Green en 2026).")
_ap("Maxus", [Cible("eDeliver 9", "EV90")], 2022, "https://carexpert.com.au/car-news/2023-ldv-edeliver-9-price-and-specs",
    "Blanc White|blanc|unie;River Blue|bleu|",
    rem="Teintes du LDV eDeliver 9 australien (lancement fin 2022 ; CarExpert, WhichCar).")
_ap("Maxus", [Cible("eDeliver 7", "eDeliver 7")], 2024, "https://www.carsguide.com.au/ldv/edeliver-7/colours",
    "Blanc White|blanc|unie;Mica Blue|bleu|nacree;Metal Black|noir|metallisee",
    rem="Teintes du LDV eDeliver 7 australien (CarsGuide, Carsales 2024).")
_ap("Maxus", [Cible("Deliver 7", "Deliver 7")], 2025, "https://www.carsguide.com.au/ldv/deliver-7/colours",
    "Blanc White|blanc|unie",
    rem="LDV Deliver 7 australien : une seule teinte (CarsGuide).")
_ap("Maxus", [Cible("Deliver 9", "V90")], 2021, "https://www.carsguide.com.au/ldv/deliver-9/colours",
    "Blanc White|blanc|unie;Pacific Blue|bleu|",
    rem="Teintes du LDV Deliver 9 australien (CarsGuide).")
_ap("Renault", [Cible("Master", "X62", "2")], 2022, "https://www.carsguide.com.au/renault/master/colours",
    "Mineral White|blanc|unie;Urban Grey|gris|unie;Energy Red|rouge|;Agave Blue|bleu|;Tempest Blue|bleu_fonce|metallisee;Star Grey|gris|metallisee;Pearlescent Black|noir|nacree",
    rem="Master de 3e génération vendu en Australie (CarsGuide, millésime 2026) ; la gamme européenne diffère en partie.")
_ap("Maxus", [Cible("eDeliver 3", "EV30")], 2021, "https://www.motuscommercials.co.uk/docstore/maxus-edeliver3-brochure.pdf",
    "Blanc White|blanc|unie;Obsidian Black|noir|metallisee",
    rem="Brochure Maxus UK (copie d'un concessionnaire) ; un concessionnaire mentionne aussi une teinte argent en option.")
_ap("Maxus", [Cible("eDeliver 9", "EV90")], 2021, "https://leasecar.uk/van-leasing/maxus/deliver-9-van/e-deliver-9-lwb-electric-150kw-van-auto-72kwh-2020/",
    "Blanc White|blanc|unie;Aurora Silver|argent|metallisee;Obsidian Black|noir|metallisee;Ocean Blue|bleu|metallisee;Olive Brown|marron|metallisee",
    rem="Options de peinture d'un loueur UK (Maxus eDeliver 9, 2020-2021).")
_ap("Citroën", [Cible("SpaceTourer", "K0", "1")], 2021, "https://www.firstvehicleleasing.co.uk/car-leasing/citroen/space-tourer/mpv/20-bluehdi-180-plus-m-6-seat-5dr-eat8-104709",
    "Ice White|blanc|unie;Platinum Grey|gris|metallisee;Rich Oak|marron|metallisee;Perla Nera Black|noir|metallisee;Cumulus Grey|gris|metallisee;Titanium Grey|gris_anthracite|metallisee;Kapari Green|vert|metallisee;All Terrain Green|vert_olive|metallisee",
    rem="Options de peinture listées par des loueurs UK (Rivervale, First Vehicle Leasing, LeaseCar) selon les millésimes jusqu'en 2023.")
_ap("Morgan", [Cible("Plus Four", "CX", "1")], 2024, "https://morgan-motor.com/wp-content/uploads/Plus-Four-Price-List-2024-001-Web.pdf",
    "Sport Black|noir|unie;Sport Green|vert|unie;Sport Blue|bleu|unie;Sport Ivory|creme|unie;Classic Sport Red|rouge|unie;Classic Dove Grey|gris_clair|unie;Classic Dark Grey|gris_anthracite|unie;Classic Grassland Green|vert|unie;Metallic Black|noir|metallisee;Metallic Silver|argent|metallisee;Metallic Dark Silver|gris|metallisee;Metallic Green|vert_bouteille|metallisee;Metallic Heather Green|vert|metallisee;Metallic Halcyon Gold|or|metallisee;Opie Orange|orange|nacree;Ocean Silver|argent|nacree;Pearl White|blanc_nacre|nacree",
    rem="Tarif officiel Morgan UK 2024 (palette catalogue) ; peinture à la demande possible.")
_ap("Maxus", [Cible("Euniq 6", "Euniq 6")], 2023, "https://ecomento.de/?p=102699",
    "Pure White|blanc|unie;Moondust Silver|argent|metallisee;Coral Red|rouge|metallisee;Obsidian Black|noir|metallisee",
    rem="Lancement en Allemagne (2024, ecomento ; carwow.de).")
_ap("Citroën", [Cible("Jumpy", "K0", "1")], 2021, "https://www.firstvehicleleasing.co.uk/van-leasing/citroen/dispatch/minibus/20-bluehdi-145ps-crew-van-enterprise-58256",
    "Icy White|blanc|unie;Platinum Grey|gris|metallisee;Cumulus Grey|gris|metallisee;Perla Nera Black|noir|metallisee;Titanium Grey|gris_anthracite|metallisee;Passion Red|rouge|speciale;Imperial Blue|bleu_fonce|speciale",
    rem="Options de peinture du Citroën Dispatch (= Jumpy) chez des loueurs UK (Rivervale, First Vehicle Leasing, LeaseCar).")
_ap("Citroën", [Cible("Jumpy", "K0", "2")], 2025, "https://www.gateway2lease.com/vans/citroen/dispatch-van/9150/e-dispatch-m-100-75kwh-enterprise-11kw-auto",
    "Icy White|blanc|unie;Titanium Grey|gris_anthracite|metallisee;Perla Nera Black|noir|metallisee;Cumulus Grey|gris|metallisee;Passion Red|rouge|speciale",
    rem="Options de peinture du Citroën Dispatch restylé (millésimes 2025-2026) chez des loueurs UK.")
_ap("Morgan", [Cible("Plus Six", "CX", "1")], 2022, "https://aston.co.uk/static/clients/1/cars/2406/75616da5-d402-4f54-821e-c8c5faf4f19d.pdf",
    "Sport Black|noir|unie;Sport Ivory|creme|unie;Sport Blue|bleu|unie;Sport Green|vert|unie;Classic Almond Green|vert_clair|unie;Classic Dove Grey|gris_clair|unie;Classic Red|rouge|unie;Classic Safari Yellow|jaune|unie;Classic Blue|bleu|unie;Classic White|blanc|unie;Classic Heron Grey|gris|unie;Classic Dark Grey|gris_anthracite|unie;Classic Meteor Red|rouge|unie;Classic Lagoon Blue|bleu_clair|unie;Metallic Dark Silver|gris|metallisee;Metallic Graphite|gris_anthracite|metallisee;Metallic Ice Blue|bleu_clair|metallisee;Metallic White Gold|or|metallisee;Metallic Black|noir|metallisee;Metallic Alligator Green|vert|metallisee;Metallic Green|vert_bouteille|metallisee;Metallic Silver|argent|metallisee;Metallic Red|rouge|metallisee;Metallic Regal Grey|gris|metallisee",
    rem="Fiche d'équipements Morgan Plus Six (copie d'un concessionnaire UK) ; peinture à la demande possible.")
_ap("Morgan", [Cible("Super 3", "Super 3")], 2024, "https://morgan-motor-usa.com/wp-content/uploads/2026/07/Super-3-Price-List-USA-005.pdf",
    "Sport Black|noir|unie;Dove Grey|gris_clair|unie;Sport Ivory|creme|unie;Sport Green|vert|unie;Sport Blue|bleu|unie;Sport Red|rouge|unie;Meteor Red|rouge|unie;Classic White|blanc|unie;Heron Grey|gris|unie;Dark Grey|gris_anthracite|unie;Classic Blue|bleu|unie;Almond Green|vert_clair|unie;Safari Yellow|jaune|unie;Lagoon Blue|bleu_clair|unie;Desert Glow Silver|argent|metallisee;Rhodium Silver|argent|metallisee;Sun Rose|rose|metallisee;Metallic Black|noir|metallisee;Opie Orange|orange|nacree;Ocean Silver|argent|nacree;Pearl White|blanc_nacre|nacree",
    rem="Tarif officiel Morgan USA (Super 3) ; au lancement : Coral Orange (série), Eden Blue, Jet Green ; peinture à la demande possible.")
_ap("Morgan", [Cible("Supersport", "CXV")], 2025, "https://morgan-motor.com/wp-content/uploads/Supersport-Price-List.pdf",
    "Sport Black|noir|unie;Sport Green|vert|unie;Sport Blue|bleu|unie;Sport Ivory|creme|unie;Classic Sport Red|rouge|unie;Classic Vermiglia Red|rouge|unie;Classic Safari Yellow|jaune|unie;Metallic Black|noir|metallisee;Metallic Silver|argent|metallisee;Metallic Dark Silver|gris|metallisee;Metallic Green|vert_bouteille|metallisee;Metallic Alligator Green|vert|metallisee;Metallic Edelweiss Green|vert|metallisee;Metallic Halcyon Gold|or|metallisee;Metallic White Gold|or|metallisee;Metallic Regal Grey|gris|metallisee",
    rem="Tarif officiel Morgan UK (Supersport, liste partielle) ; peinture à la demande possible.")
_ap("Morgan", [Cible("Plus Four", "CX", "2")], 2026, "https://morgan-motor-usa.com/wp-content/uploads/2026/07/Plus-Four-Price-List-USA-2026-002.pdf",
    "Sport Black|noir|unie;Sport Green|vert|unie;Sport Blue|bleu|unie;Sport Ivory|creme|unie;Belfast Blue|bleu|unie;Vermiglia Red|rouge|unie;Azure Blue|bleu_clair|unie;Grassland Green|vert|unie;Metallic Black|noir|metallisee;Metallic Riviera Blue|bleu|metallisee;Metallic Sea Teal|turquoise|metallisee;Metallic Armeria Lilac|violet|metallisee;Metallic Acer Red|rouge|metallisee;Metallic Furka Rouge|rouge_fonce|metallisee",
    rem="Tarif officiel Morgan USA 2026 (liste partielle, Solitallic non relevés) ; peinture à la demande possible.")
_ap("Citroën", [Cible("Jumper", "250", "2")], 2022, "https://leasecar.uk/van-leasing/citroen/relay-van/relay-35-l2-diesel-22-bluehdi-140-h2-van-enterprise-2023/",
    "Icy White|blanc|unie;Thunder Grey|gris|unie;Expedition Grey|gris_clair|unie;Tiziano Red|rouge|speciale;Black|noir|metallisee;Iron Grey|gris_anthracite|metallisee;Graphito Grey|gris_anthracite|metallisee;Cumulus Grey|gris|metallisee",
    rem="Options de peinture du Citroën Relay (= Jumper) chez des loueurs UK (LeaseCar, Rivervale).")
_ap("Renault", [Cible("Master", "X90")], 2025, "https://leasecar.uk/van-leasing/renault/master-van/master-e-tech-mwb-electric-fwd-ml40-104kw-87kwh-advance-lroof-platform-cab-auto-2025",
    "Mineral White|blanc|unie;Urban Grey|gris|unie;Agave Blue|bleu|metallisee;Energy Red|rouge|metallisee;Pearl Black|noir|metallisee;Star Grey|gris|metallisee;Tempest|bleu_fonce|metallisee",
    rem="Options de peinture du nouveau Master chez des loueurs UK (LeaseCar, First Vehicle Leasing, 2025).")
_ap("Morgan", [Cible("Roadster", "Roadster", "2"), Cible("Plus 4", "Plus 4 (2005)"), Cible("4/4", "Sigma")], 2012, "https://issuu.com/morgan-motor.co.uk/docs/2012_classic_range_pricelist_rhd",
    "Sport Black|noir|unie;Sport Green|vert|unie;Sport Blue|bleu|unie;Sport Teal|turquoise|unie;Sport Grey|gris|unie;Sport White|blanc|unie;Sport Sand|beige|unie;Sport Yellow|jaune|unie;Sport Orange|orange|unie;Sport Red|rouge|unie",
    rem="Tarif officiel Morgan « Classic range » 2012 (UK) : 10 teintes Sport sans supplément ; teintes spéciales et métallisées à la demande.")
_ap("Citroën", [Cible("SpaceTourer", "K0", "2")], 2025, "https://leasecar.uk/car-leasing/citroen/space-tourer-mpv/space-tourer-diesel-estate-22-d-180-max-m-8-seat-5dr-auto-2025",
    "Icy White|blanc|unie;Cumulus Grey|gris|metallisee;Kapari Green|vert|metallisee;Perla Nera Black|noir|metallisee;Titanium Grey|gris_anthracite|metallisee",
    rem="Options de peinture du SpaceTourer restylé (millésime 2025) chez un loueur UK.")
_ap("Renault Trucks", [Cible("Master", "")], 2020, "https://www.firstvehicleleasing.co.uk/van-leasing/renault-trucks-uk/master/panel-van/dci-135-3t5-h2-red-edition-van-48281",
    "Mineral White|blanc|unie;Urban Grey|gris|unie;Volga Blue|bleu|unie;Renault Red|rouge|unie;Star Grey|gris|metallisee;Grey Blue|bleu|metallisee;Black|noir|metallisee;Renault Yellow|jaune|speciale;Dakota Beige|beige|speciale;Renault Grey|gris|speciale",
    rem="Master Red EDITION (2019-2023) : options de peinture chez des loueurs UK ; la Red EDITION Exclusive (2024) n'existe qu'en Mineral White, Star Grey, Blue Grey et Urban Grey.")
_ap("Toyota USA", [Cible("Crown Signia", "Crown Signia")], 2025, "https://www.autoweb.com/toyota/crown-signia/2025",
    "Black|noir|;Storm Cloud|gris|metallisee;Bronze Age|bronze|metallisee;Finish Line Red|rouge|;Oxygen White|blanc|")
_ap("Toyota USA", [Cible("GR Corolla", "GR Corolla", "1")], 2023, "https://www.autoweb.com/toyota/gr-corolla/2023",
    "Smoke|gris|;Wind Chill Pearl|blanc_nacre|nacree",
    rem="Liste Autoweb partielle (2023) ; teintes US connues aussi : Supersonic Red, Black, Heavy Metal.")
_ap("Toyota USA", [Cible("GR Corolla", "GR Corolla", "2")], 2025, "https://www.autoweb.com/toyota/gr-corolla/2025",
    "Black|noir|;Heavy Metal|gris|metallisee;Supersonic Red|rouge|;Ice Cap|blanc|")
_ap("Range Rover", [Cible("Range Rover", "L460")], 2023, "https://www.autoweb.com/land-rover/range-rover/2023",
    "Santorini Black|noir|metallisee;Varesine Blue|bleu_fonce|metallisee;Borasco Grey|gris|metallisee;Carpathian Grey|gris_anthracite|metallisee;Eiger Grey|gris|metallisee;Belgravia Green|vert_bouteille|metallisee;Hakuba Silver|argent|metallisee;Ligurian Black SV|noir|speciale;Constellation Blue SV|bleu_fonce|speciale;Petrolix Blue SV|bleu|speciale;Velocity Blue SV|bleu|speciale;Tourmaline Brown SV|marron|speciale;Sunset Gold SV|or|speciale;Amethyst Grey Purple SV|violet|speciale;British Racing Green SV|vert_bouteille|speciale;Sanguinello Orange SV|orange|speciale;Sunrise Copper SV|orange|speciale;Ethereal Frost Silver SV|argent|speciale;Flux Silver SV|argent|speciale;Ionian Silver SV|argent|speciale;Icy White SV|blanc|speciale",
    rem="Liste US 2023 (Autoweb) ; teintes SV Bespoke Ultra Metallic proposées en brillant ou satiné.")
_ap("Range Rover", [Cible("Range Rover Sport", "L461")], 2023, "https://www.autoweb.com/land-rover/range-rover-sport/2023",
    "Santorini Black|noir|metallisee;Varesine Blue|bleu_fonce|metallisee;Giola Green|vert|metallisee;Firenze Red|rouge|metallisee",
    rem="Liste US 2023 (Autoweb), partielle.")
_ap("Range Rover", [Cible("Range Rover Sport", "L494")], 2017, "https://www.autoweb.com/land-rover/range-rover-sport/2017",
    "Borealis Black|noir|metallisee;Ligurian Black|noir|metallisee;Mescalito Black|noir|metallisee;Narvik Black|noir|unie;Santorini Black|noir|;Balmoral Blue|bleu|metallisee;Estoril Blue|bleu|;Spectral Blue|bleu|speciale;Rio Gold|or|metallisee;Bosphorus Grey|gris|metallisee;Corris Grey|gris|;Flux|argent|metallisee;Scafell Grey|gris|metallisee;Scotia Grey|gris|;Windward Grey|gris|metallisee;British Racing Green|vert_bouteille|metallisee;Spectral British Racing Green|vert_bouteille|speciale;Madagascar Orange|orange|metallisee;Camargue Red|rouge|speciale;Firenze Red|rouge|;Ruffina Red|rouge_fonce|metallisee;Spectral Racing Red|rouge|speciale;Indus Silver|argent|;Verbier Silver|argent|metallisee;Fuji White|blanc|unie;Meribel White|blanc_nacre|nacree;Valloire White|blanc_nacre|nacree;Yulong White|blanc|",
    rem="Liste US 2017 (Autoweb) ; teintes Spectral = ChromaFlair (SVO).")
_ap("Range Rover", [Cible("Range Rover Evoque", "L551")], 2021, "https://www.autoweb.com/land-rover/range-rover-evoque/2021",
    "Santorini Black|noir|metallisee;Portofino Blue|bleu|metallisee;Lantau Bronze|bronze|metallisee;Carpathian Grey|gris_anthracite|metallisee;Eiger Grey|gris|metallisee;Nolita Grey|gris|metallisee;Firenze Red|rouge|metallisee;Seoul Pearl Silver|argent|metallisee;Silicon Silver|argent|metallisee;Fuji White|blanc|unie;Yulong White|blanc|metallisee",
    rem="Liste US 2021 (Autoweb).")
_ap("Range Rover", [Cible("Range Rover Velar", "L560", "2")], 2022, "https://www.autoweb.com/land-rover/range-rover-velar/2022",
    "Santorini Black|noir|metallisee;Byron Blue|bleu|metallisee;Portofino Blue|bleu|metallisee;Lantau Bronze|bronze|metallisee;Carpathian Grey|gris_anthracite|metallisee;Eiger Grey|gris|metallisee;Firenze Red|rouge|metallisee;Hakuba Silver|argent|metallisee;Silicon Silver|argent|metallisee;Fuji White|blanc|unie;Ostuni Pearl White|blanc_nacre|nacree",
    rem="Liste US 2022 (Autoweb).")
_ap("Alpine", [Cible("A290", "AmpR Small")], 2025, "https://www.carwow.co.uk/alpine/a290/colours",
    "Noir Profond|noir|metallisee;Blanc Nival|blanc_nacre|nacree;Gris Tornade|gris|mate;Bleu Alpine Vision|bleu|metallisee",
    rem="Gamme UK relevée sur carwow (2025-2026) ; chaque teinte claire existe aussi avec toit noir.")
_ap("Alpine", [Cible("A110", "AS1", "2")], 2023, "https://www.carwow.co.uk/alpine/a110/colours",
    "Abyss Blue|bleu_fonce|metallisee;Alpine Blue|bleu|metallisee;Deep Black|noir|metallisee;Gris Montebello|gris|metallisee;Pearl White|blanc_nacre|metallisee;Thunder Grey|gris_anthracite|metallisee;Caddy Blue|bleu_clair|unie;Seismic Red|rouge|metallisee;Iridescent White|blanc_nacre|nacree;Glacier White|blanc|unie;Mercury Grey|gris|unie;Sunflower Yellow|jaune|unie;Eclipse|noir|mate;Racing Blue|bleu|mate;Steel Grey|gris|mate;Storm Blue|bleu|mate;Solar Orange|orange|mate;Carbon Black|noir|mate;Acid Green|vert_clair|mate;Fire Orange|orange|metallisee;Mercury Silver|argent|mate",
    rem="Catalogue UK carwow (cumule plusieurs millésimes et séries) ; programme Atelier Alpine (≈ 30 teintes historiques) non détaillé.")
_ap("Mitsubishi", [Cible("Outlander PHEV", "GN", "2")], 2026, "https://www.carwow.co.uk/mitsubishi/outlander/colours",
    "White|blanc|unie;Black Diamond|noir|nacree;Red Diamond|rouge|speciale;White Diamond|blanc_nacre|nacree;Moonstone Grey|gris|speciale",
    rem="Gamme UK relevée sur carwow (millésime 2026).")
_ap("Mazda", [Cible("Mazda 6e", "EZ-6")], 2026, "https://www.carwow.co.uk/mazda/6e/colours",
    "Crystal White Pearl|blanc_nacre|nacree;Aero Grey|gris|metallisee;Deep Crystal Blue|bleu_fonce|metallisee;Jet Black|noir|metallisee;Polymetal Grey|gris|metallisee;Machine Grey|gris|metallisee;Soul Red Crystal|rouge|tricouche",
    rem="Gamme UK relevée sur carwow (millésime 2026).")
_ap("Honda", [Cible("e:Ny1", "RS")], 2024, "https://www.carwow.co.uk/honda/eny1/colours",
    "Crystal Black|noir|nacree;Aqua Topaz|turquoise|metallisee;Obsidian Blue|bleu_fonce|nacree;Platinum White|blanc_nacre|nacree;Urban Gray|gris|metallisee",
    rem="Gamme UK relevée sur carwow.")
_ap("Aston Martin", [Cible("DBX", "DBX", "2")], 2025, "https://www.carwow.co.uk/aston-martin/dbx/colours",
    "Lunar White|blanc|unie;Jet Black|noir|unie;China Grey|gris|unie;Titanium Grey|gris_anthracite|metallisee;Volcano Red|rouge|metallisee;Concours Blue|bleu|metallisee;Arizona Bronze|bronze|metallisee;Divine Red|rouge_fonce|metallisee;Lightning Silver|argent|metallisee;Magnetic Silver|argent|metallisee;Ultramarine Black|noir|metallisee;Minotaur Green|vert_bouteille|metallisee;Onyx Black|noir|metallisee;Zenith White|blanc|metallisee;Xenon Grey|gris|metallisee;Storm Purple|violet|metallisee;Plasma Blue|bleu|metallisee;Malachite Green|vert|metallisee;Magneto Bronze|bronze|metallisee;Liquid Crimson|rouge|metallisee;Hyper Red|rouge|metallisee;Golden Saffron|or|metallisee;Royal Indigo|bleu_fonce|metallisee;Ion Blue|bleu|metallisee;Solar Bronze|bronze|metallisee;Iridescent Emerald|vert|speciale;Aluminite Silver|argent|metallisee",
    rem="Catalogue UK carwow (DBX, peut cumuler les deux phases) : teintes unies, métallisées et Signature ; palettes Q by Aston Martin (Racing, Satin, Heritage…) non détaillées.")
_ap("Alpine", [Cible("A390", "AmpR Medium")], 2026, "https://www.carwow.co.uk/alpine/a390/colours",
    "Topaz White|blanc|metallisee;Abyss Blue|bleu_fonce|metallisee;Deep Black|noir|metallisee;Mercury Silver|argent|metallisee;Alpine Vision Blue|bleu|metallisee;Tornado Grey|gris|mate",
    rem="Gamme UK relevée sur carwow (2026).")
_ap("Toyota", [Cible("Urban Cruiser", "eVitara")], 2026, "https://www.carwow.co.uk/toyota/urban-cruiser/colours",
    "Nimbus Blue|bleu|metallisee;Graphite Grey|gris_anthracite|metallisee;Liquid Silver|argent|metallisee;Pine Green|vert|metallisee;Spirit Red|rouge|metallisee;Dusk Black|noir|nacree;Lunar White|blanc_nacre|nacree",
    rem="Gamme UK relevée sur carwow (2026) ; bicolores toit noir (Graphite Grey, Liquid Silver, Pine Green, Spirit Red, Lunar White).")
_ap("Kia", [Cible("EV2", "SY1")], 2026, "https://www.carwow.co.uk/kia/ev2/colours",
    "Fusion White|blanc|unie;Frost Blue|bleu_clair|metallisee;Phantom Black|noir|metallisee;Wolf Grey|gris|metallisee;Dark Penta Metal|gris_anthracite|metallisee;Magma Red|rouge|metallisee;Moonlight Mint|vert_clair|metallisee;Vanilla Blossom|beige|metallisee",
    rem="Gamme UK relevée sur carwow (2026).")
_ap("McLaren", [Cible("GT", "P16")], 2021, "https://www.carwow.co.uk/mclaren/gt/colours",
    "Silica White|blanc|unie;Onyx Black|noir|unie;McLaren Orange|orange|unie;Anthracite|gris_anthracite|unie;Aurora Blue|bleu|unie;Viridian|vert|metallisee;Ventura Orange|orange|metallisee;Vega Blue|bleu|metallisee;Supernova Silver|argent|metallisee;Serpentine|vert_bouteille|metallisee;Saros|gris|metallisee;Plateaux|gris|metallisee;Namaka Blue|bleu|metallisee;Ice Silver|argent|metallisee;Glacier White|blanc|metallisee;Ember Orange|orange|metallisee;Cosmos|noir|metallisee;Blade Silver|argent|metallisee;Belize Blue|bleu|metallisee;Amaranth Red|rouge_fonce|metallisee;Volcano Yellow|jaune|speciale;Volcano Blue|bleu|speciale;Tokyo Cyan|turquoise|speciale;Sarthe Grey|gris|speciale;Paris Blue|bleu|speciale;Papaya Spark|orange|speciale;Ludus Blue|bleu|speciale;Lantana Purple|violet|speciale;Helios Orange|orange|speciale;Cirrus Grey|gris|speciale;Ceramic Grey|gris_clair|speciale;Burton Blue|bleu_fonce|speciale;Borealis|noir|speciale;Amethyst Black|noir|speciale;Abyss Black|noir|speciale",
    rem="Catalogue UK carwow (McLaren GT) : Solid, Elite et MSO Defined ; teintes du 60e anniversaire non incluses.")
_ap("Toyota", [Cible("C-HR+", "C-HR+")], 2026, "https://www.carwow.co.uk/toyota/c-hr-plus/colours",
    "Cement Grey|gris|metallisee;Galaxy Black|noir|metallisee;Mineral|gris|metallisee;Metal Oxide|gris_anthracite|nacree;Platinum White Pearl|blanc_nacre|nacree",
    rem="Gamme UK relevée sur carwow (2026) ; chaque teinte existe aussi avec toit noir.")
_ap("Mazda", [Cible("Mazda CX-6e", "EZ-60")], 2026, "https://www.carwow.co.uk/mazda/cx-6e/colours",
    "Crystal White Pearl|blanc_nacre|nacree;Aero Grey|gris|metallisee;Airstream Blue|bleu|metallisee;Jet Black|noir|metallisee;Machine Grey|gris|metallisee;Nightfall Violet|violet|metallisee;Soul Red Crystal|rouge|tricouche",
    rem="Gamme UK relevée sur carwow (2026) ; toit noir brillant sauf sur Jet Black.")
_ap("Toyota", [Cible("bZ4X Touring", "XEAM10")], 2026, "https://www.carwow.co.uk/toyota/bz4x-touring/colours",
    "Crystal Black|noir|unie;Brilliant Bronze|bronze|metallisee;Ice Silver|argent|metallisee;Magnetite Grey|gris_anthracite|metallisee;Crystal White|blanc_nacre|nacree;Sapphire Blue|bleu|nacree",
    rem="Gamme UK relevée sur carwow (2026).")
_ap("Toyota USA", [Cible("bZ Woodland", "XEAM10")], 2026, "https://www.autoweb.com/toyota/bz-woodland/2026",
    "Raven|noir|;Trueno Blue|bleu|;Pavement|gris|;Steel|gris|;Stepping Stone|beige|;Halo|blanc|",
    rem="Liste US 2026 (Autoweb).")
_ap("Mazda", [Cible("Mazda2", "XP21")], 2022, "https://www.carwow.co.uk/mazda/2-hybrid/colours",
    "Luna White|blanc|unie;Charcoal Grey|gris_anthracite|metallisee;Fern Green|vert|metallisee;Glass Blue|bleu|metallisee;Opera Black|noir|metallisee;Sky Grey|gris|metallisee;Northern White|blanc_nacre|nacree;Formal Red|rouge|metallisee",
    rem="Gamme UK de la Mazda2 Hybrid (dérivée de la Toyota Yaris) relevée sur carwow (2022).")
_ap("Karma", [Cible("Revero", "Revero", "1")], 2018, "https://www.autoweb.com/karma/revero/2018",
    "Borrego Black|noir|;Balboa Blue|bleu|;Anza Desert|beige|;Moreno|marron|;Mar Pacifico|bleu|;Corona del Sol|orange|;Pacific Fog|gris|;Ocean Veil|bleu_clair|",
    rem="Liste US 2018 (Autoweb).")
_ap("Karma", [Cible("Revero", "Revero", "2")], 2020, "https://www.autoweb.com/karma/revero-gt/2020",
    "Borrego Black|noir|;Balboa Blue|bleu|;Benito Blue|bleu|;Bodega Bay Blue|bleu_clair|;Pacifico Grey|gris|;Horizon Orange|orange|;Napa Red|rouge|;Silver Fog|argent|;Surf White|blanc|",
    rem="Liste US 2020 (Revero GT, Autoweb).")
_ap("Peugeot", [Cible("Partner", "K9", "1")], 2022, "https://leasecar.uk/van-leasing/peugeot/partner-van/partner-long-diesel-950-15-bluehdi-100-professional-van-2023",
    "Ice White|blanc|unie;Cumulus Grey|gris|metallisee;Nera Black|noir|metallisee;Nimbus Grey|gris|metallisee;Kiama Blue|bleu|metallisee;Aluminium|argent|speciale;Ardent Red|rouge|speciale",
    rem="Options de peinture chez des loueurs UK (LeaseCar, Rivervale, 2022-2024).")
_ap("Peugeot", [Cible("Partner", "K9", "2")], 2025, "https://leasecar.uk/van-leasing/peugeot/partner-van/partner-m-diesel-15-bluehdi-100-asphalt-van-2026/",
    "Ice White|blanc|unie;Cumulus Grey|gris|metallisee;Kiama Blue|bleu|metallisee;Nera Black|noir|metallisee;Perla Nera Black|noir|metallisee",
    rem="Options de peinture du Partner restylé chez des loueurs UK (2025-2026).")
_ap("Peugeot", [Cible("Boxer", "250", "2")], 2022, "https://www.firstvehicleleasing.co.uk/van-leasing/peugeot/boxer/panel-van/22-bluehdi-140-h2-van-professional-58091",
    "Ice White|blanc|unie;Thunder Grey|gris|speciale;Expedition Grey|gris_clair|speciale;Iron Grey|gris_anthracite|metallisee;Graphite Grey|gris_anthracite|metallisee;Cumulus Grey|gris|metallisee",
    rem="Options de peinture chez des loueurs UK (Rivervale, First Vehicle Leasing, LeaseCar).")
_ap("Mercedes-Benz", [Cible("EQV", "W447", "2")], 2021, "https://LeaseCar.uk/car-leasing/mercedes-benz/eqv-mpv/eqv-estate-eqv-300-150-kw-sport-90-kwh-5dr-auto-2020/",
    "Jupiter Red|rouge|unie;Pebble Grey|gris|unie;Brilliant Silver|argent|metallisee;Dark Graphite Grey|gris_anthracite|metallisee;Obsidian Black|noir|metallisee;Rock Crystal White|blanc|metallisee;Selenite Grey|gris|metallisee;Hyacinth Red|rouge_fonce|metallisee",
    rem="Options de peinture chez des loueurs UK (LeaseCar, Rivervale) ; Hyacinth Red en designo.")
_ap("Mercedes-Benz", [Cible("EQV", "W447", "3")], 2025, "https://listers.co.uk/new/cars/mercedes-benz/eqv/eqv_300_150_kw_executive_long_90_kwh/105961",
    "Arctic White|blanc|unie;Steel Blue|bleu|unie;Vintage Blue|bleu_fonce|unie;Graphite Grey|gris_anthracite|metallisee;High Tech Silver|argent|metallisee;Hyacinth Red|rouge_fonce|metallisee;Kalahari Gold|or|metallisee;Obsidian Black|noir|metallisee",
    rem="Options de peinture chez un concessionnaire UK (Listers) ; carwow.de ajoute Rock Crystal White (bergkristallweiß).")
_ap("Cupra", [Cible("Ateca", "KH7")], 2021, "https://leasecar.uk/car-leasing/cupra/ateca-estate/ateca-estate-20-tsi-vz2-5dr-dsg-4drive-2021/",
    "Bila White|blanc|unie;Graphite Grey|gris_anthracite|metallisee;Nevada White|blanc|metallisee;Black Magic|noir|nacree;Dark Forest|vert_bouteille|metallisee",
    rem="Options de peinture chez des loueurs UK (LeaseCar, Rivervale) et carwow UK.")
_ap("Mitsubishi", [Cible("Colt", "BF")], 2024, "https://citizen.co.za/motoring/revived-mitsubishi-colt-officially-revealed",
    "Onyx Black|noir|metallisee;Arctic White|blanc|;Volcanic Grey|gris|;Royal Blue|bleu|;Sunrise Red|rouge|",
    rem="Teintes annoncées au lancement européen (juin 2023, presse).")
_ap("Mitsubishi", [Cible("ASX", "HJB", "2")], 2025, "https://www.carwow.de/mitsubishi/asx/farben",
    "Aurora-Rot|rouge|metallisee;Royal-Blau|bleu|metallisee;Anthrazit-Grau|gris_anthracite|metallisee;Himalaya-Weiß|blanc|metallisee;Onyx-Schwarz|noir|metallisee",
    rem="Gamme allemande relevée sur carwow.de (ASX restylé) ; bicolores toit Onyx-Schwarz et Onyx-Schwarz/argent.")
_ap("Mitsubishi", [Cible("Eclipse Cross", "RHN")], 2026, "https://www.carwow.de/mitsubishi/eclipse-cross/farben",
    "Aurora-Rot|rouge|;Achat-Grau|gris|metallisee;Onyx-Schwarz|noir|metallisee;Kosmos-Blau|bleu_fonce|metallisee;Himalaya-Weiß|blanc|nacree",
    rem="Gamme allemande relevée sur carwow.de (2026) ; bicolores toit Onyx-Schwarz.")
_ap("Mitsubishi", [Cible("Grandis", "Symbioz")], 2025, "https://www.carwow.de/mitsubishi/grandis/farben",
    "Royal-Blau|bleu|metallisee;Anthrazit-Grau|gris_anthracite|metallisee;Onyx-Schwarz|noir|metallisee;Aurora-Rot|rouge|metallisee;Himalaya-Weiß|blanc|",
    rem="Gamme allemande relevée sur carwow.de (2025).")
_ap("Mitsubishi", [Cible("Outlander PHEV", "GN", "1")], 2025, "https://www.carwow.de/mitsubishi/outlander/farben",
    "Anden Weiß|blanc|unie;Basalt Grau|gris_anthracite|metallisee;Kristall Schwarz|noir|metallisee;Mondstein Grau|gris|metallisee;Dynamik-Rot|rouge|metallisee;Titan-Weiß|blanc_nacre|metallisee",
    rem="Gamme allemande relevée sur carwow.de (2025) ; bicolores toit Panther Schwarz (ou Sterling Silver sur Kristall Schwarz).")
_ap("Fiat", [Cible("Panda", "319", "2")], 2025, "https://www.carwow.de/fiat/panda/farben",
    "Positano Gelb|jaune|unie;Cinema Schwarz|noir|unie;Gelato Weiß|blanc|unie;Passione Rot|rouge|unie;Foresta Grün|vert|metallisee;Italo Blau|bleu|metallisee",
    rem="Gamme allemande de la Pandina relevée sur carwow.de (2025) ; bicolores toit noir.")
_ap("Hyundai", [Cible("Ioniq 3", "SX3")], 2026, "https://www.carwow.de/hyundai/ioniq-3/farben",
    "Fierce Red|rouge|unie;Atlas White|blanc|unie;Abyss Black|noir|metallisee;Aurora Grey|gris|metallisee;Ice Blue|bleu_clair|metallisee;Lumen Grey|gris|metallisee;Vibrant Blue|bleu|metallisee",
    rem="Gamme allemande relevée sur carwow.de (2026) ; Fierce Red, Ice Blue et Vibrant Blue existent aussi en mat.")
_ap("Alpine", [Cible("A110", "AS1", "1")], 2019, "https://www.carwow.de/alpine/a110/farben",
    "Bleu Alpine|bleu|metallisee;Blanc Solaire|blanc|unie;Noir Profond|noir|metallisee;Gris Tonnerre|gris_anthracite|metallisee;Blanc Glacier|blanc|unie;Bleu Abysse|bleu_fonce|metallisee;Argent Mercure|argent|metallisee;Jaune Tournesol|jaune|unie;Orange Feu|orange|metallisee",
    rem="Palette catalogue de base (carwow.de, page A110 depuis 2018, cumule les millésimes) ; teintes mates et Atelier Alpine non retenues pour cette phase.")
_ap("Kia", [Cible("Seltos", "SP3")], 2026, "https://www.carwow.de/kia/seltos/farben",
    "Tan Beige|beige|unie;Denim Blue|bleu|unie;Schneeweiß|blanc|unie;Auroraschwarz|noir|metallisee;Interstellargrau|gris_anthracite|metallisee;Pale Grey|gris_clair|metallisee;Stahlgrau|gris|metallisee;Volcanic Sand|beige|metallisee;Snow White Pearl|blanc_nacre|nacree",
    rem="Gamme allemande relevée sur carwow.de (millésime 2026).")
_ap("Volkswagen", [Cible("ID. Cross", "MEB+")], 2026, "https://www.carwow.co.uk/volkswagen/id-cross/colours",
    "Ascot Grey|gris|unie;Pure White|blanc|unie;Clear Blue|bleu|metallisee;Nori Green|vert|metallisee;Oyster Silver|argent|metallisee;Deep Black|noir|nacree;Kings Red|rouge|metallisee",
    rem="Gamme UK relevée sur carwow (2026).")
_ap("BMW", [Cible("i3", "NA0")], 2026, "https://www.carwow.co.uk/bmw/i3/colours",
    "Alpine White|blanc|unie;Black Sapphire|noir|metallisee;Brooklyn Grey|gris|metallisee;Eucalyptus Green|vert|metallisee;Fire Red|rouge|metallisee;M Le Castellet Blue|bleu|metallisee;Mineral White|blanc|metallisee;Ocean Wave Blue|bleu|metallisee;Polarized Grey|gris|metallisee;Space Silver|argent|metallisee;Frozen Space Silver|argent|mate",
    rem="Gamme UK relevée sur carwow (i3 2026).")
_ap("Audi", [Cible("A2 e-tron", "MEB+")], 2026, "https://www.carwow.de/audi/a2-e-tron/farben",
    "Arkonaweiß|blanc|unie;Daytonagrau|gris|nacree;Horizontblau|bleu|metallisee;Intensivblau|bleu|unie;Mythosschwarz|noir|metallisee;Pfeilgrau|gris|nacree;Pistaziengrün|vert_clair|metallisee",
    rem="Gamme allemande relevée sur carwow.de (2026).")
_ap("Hyundai N", [Cible("Elantra N", "CN7 N", "1")], 2022, "https://www.autoweb.com/hyundai/elantra-n/2022",
    "Phantom Black|noir|nacree;Intense Blue|bleu|metallisee;Performance Blue|bleu|unie;Cyber Grey|gris|metallisee;Ceramic White|blanc|unie",
    rem="Liste US 2022 (Autoweb).")
_ap("Hyundai N", [Cible("Elantra N", "CN7 N", "2")], 2025, "https://www.autoweb.com/hyundai/elantra-n/2025",
    "Abyss Black|noir|nacree;Intense Blue|bleu|metallisee;Performance Blue|bleu|unie;Cyber Gray|gris|metallisee;Ultimate Red|rouge|metallisee;Atlas White|blanc|unie",
    rem="Liste US 2025 (Autoweb).")
_ap("Cadillac V-Series", [Cible("Escalade-V", "T1XX")], 2024, "https://www.autoweb.com/cadillac/escalade-v/2024",
    "Black Diamond|noir|tricouche;Black Raven|noir|unie;Dark Emerald|vert_bouteille|metallisee;Radiant Red|rouge_fonce|metallisee;Argent Silver|argent|metallisee;Crystal White|blanc_nacre|tricouche",
    rem="Liste US 2024 de l'Escalade (Autoweb) ; disponibilité exacte sur la version V à vérifier.")
_ap("Dodge SRT", [Cible("Ram 1500 TRX", "DT")], 2022, "https://www.autoweb.com/ram/1500-trx/2022",
    "Diamond Black Crystal|noir|nacree;Hydro Blue|bleu|nacree;Granite Crystal|gris_anthracite|metallisee;Ignition Orange|orange|unie;Flame Red|rouge|unie;Billet Silver|argent|metallisee;Bright White|blanc|unie",
    rem="Liste US 2022 du Ram 1500 (Autoweb, page générique) ; teintes proposées sur la TRX à vérifier.")
_ap("Lotus", [Cible("Emeya", "Type 133")], 2025, "https://www.carwow.co.uk/lotus/emeya/colours",
    "Zenith White|blanc|metallisee;Akoya White|blanc_nacre|nacree;Solar Yellow|jaune|nacree;Stellar Black|noir|metallisee;Boreal Grey|gris|nacree;Fireglow Orange|orange|nacree;Kaimu Grey|gris|unie",
    rem="Liste UK (carwow) ; disponibilité selon finition.")
_ap("Buick", [Cible("Cascada", "Delta II")], 2018, "https://www.autoweb.com/buick/cascada/2018",
    "Ebony Twilight|noir|metallisee;Carrageen|bleu_fonce|metallisee;Sport Red|rouge|unie;Summit White|blanc|unie",
    rem="Liste US 2018 (Autoweb).")
_ap("BMW M", [Cible("M4", "G82")], 2022, "https://www.autoweb.com/bmw/m4/2022",
    "Black Sapphire|noir|metallisee;Frozen Portimao Blue|bleu|mate;Portimao Blue|bleu|metallisee;Tanzanite Blue II|bleu_fonce|metallisee;Brooklyn Grey|gris|metallisee;Dravit Grey|gris|metallisee;Skyscraper Grey|gris|metallisee;Isle of Man Green|vert|metallisee;Aventurin Red|rouge_fonce|metallisee;Toronto Red|rouge|metallisee;Alpine White|blanc|unie;Frozen Brilliant White|blanc|mate;Sao Paulo Yellow|jaune|unie",
    rem="Liste US 2022 (Autoweb) ; teintes Individual non listées.")
_ap("BMW M", [Cible("M4", "G82", "2")], 2025, "https://www.autoweb.com/bmw/m4/2025",
    "Black Sapphire|noir|metallisee;Riviera Blue (BMW Individual)|bleu|unie;Brooklyn Grey|gris|metallisee;Frozen Isle of Man Green (BMW Individual)|vert|mate",
    rem="Liste US 2025 partielle (Autoweb, 4 teintes seulement).")
_ap("Lexus", [Cible("ES", "ES (2026)")], 2026, "https://www.autoweb.com/lexus/es/2026",
    "Caviar|noir|metallisee;Cloudburst Gray|gris|metallisee;Wavelength|bleu|metallisee;Copper Crest|bronze|metallisee;Iridium|argent|metallisee;Ultra White|blanc|unie",
    rem="Liste US 2026 (Autoweb) ; la page ne précise pas s'il s'agit de la nouvelle génération.")
_ap("Leapmotor", [Cible("B05", "B05")], 2026, "https://www.carwow.co.uk/leapmotor/b05/colours",
    "Lightning Yellow|jaune|unie;Black|noir|metallisee;Galaxy Silver|argent|metallisee;Starry Night Blue|bleu_fonce|metallisee;Windy Grey|gris|metallisee",
    rem="Liste UK (carwow).")
_ap("Jaecoo", [Cible("8", "J8")], 2026, "https://www.carwow.co.uk/jaecoo/8/colours",
    "Granite White|blanc|unie;Granite White / toit noir|blanc|unie;Iced Slate Grey|gris|mate;Basalt Black|noir|metallisee;Amazonite Blue|bleu|nacree;Anthracite Silver|gris_anthracite|nacree;Amazonite Blue / toit noir|bleu|nacree;Anthracite / toit noir|gris_anthracite|nacree",
    rem="Liste UK (carwow) ; selon finition.")
_ap("Isuzu", [Cible("MU-X", "RJ")], 2026, "https://www.carsguide.com.au/isuzu/mu-x/colours",
    "Basalt Black|noir|nacree;Magnetic Red|rouge|nacree;Mercury Silver|argent|metallisee;Mineral White|blanc|unie;Moonstone White|blanc_nacre|nacree;Neptune Blue|bleu|nacree;Obsidian Grey|gris_anthracite|nacree;Slate Grey|gris|metallisee",
    rem="Liste australienne 2026 (CarsGuide) ; palette du lancement 2021 pouvant différer.")
_ap("Omoda", [Cible("7", "C7")], 2026, "https://www.arnoldclark.com/omoda/7",
    "Selenite White|blanc|unie;Obsidian Black|noir|metallisee;Chromite Silver|argent|metallisee;Larimar Green|vert|metallisee;Iced Moonstone|gris_clair|non_precisee",
    rem="Liste UK (Arnold Clark / Vertu) ; finitions à vérifier.")
_ap("Lancia", [Cible("Ypsilon", "V5")], 2024, "https://www.lautomobile.aci.it/?p=8842",
    "Grigio Granito|gris|non_precisee;Nero Ardesia|noir|non_precisee;Bianco Marmo|blanc|non_precisee;Blu Lancia|bleu|non_precisee;Verde Giada|vert_clair|non_precisee;Oro|or|non_precisee",
    rem="Gamme italienne à l'ouverture des commandes (avril 2024, ACI) ; la série Cassina n'existait qu'en Blu Lancia. Finitions et noms exacts à vérifier.")
_ap("Haval", [Cible("H6", "H6 (3e gén.)")], 2026, "https://www.carsguide.com.au/gwm/haval-h6/wheel-size",
    "Hamilton White|blanc|unie;Ayers Grey|gris|non_precisee;Golden Black|noir|non_precisee;Astral Pearl|blanc_nacre|nacree",
    rem="Liste australienne 2026 (CarsGuide, H6 restylé) ; deux teintes de plus annoncées. Correspondance avec la phase de la base à vérifier.")
_ap("MG", [Cible("MG6", "MG6")], 2012, "https://www.mgownersclub.co.uk/node/148",
    "Burnt Orange|orange|non_precisee;Pitch Black|noir|unie;Regal Red|rouge|unie;Union Blue|bleu|metallisee;Granite Grey|gris|metallisee;Platinum Silver|argent|metallisee;Arctic White|blanc|unie;Champagne Gold (Magnette)|or|metallisee",
    rem="Gamme UK 2011-2016 (MG Owners Club, Parkers) ; Champagne Gold réservé à la Magnette selon le MGCC.")
_ap("Haval", [Cible("Jolion Pro", "Jolion Pro")], 2025, "https://www.gwm.co.za/content/dam/gwm/pages/za/en/models/jolion-pro/gwm_jolion_pro_new2025.pdf",
    "Hamilton White|blanc|unie;Sun Black|noir|non_precisee;Light Ayers Grey|gris|non_precisee;HD Blue|bleu|non_precisee",
    rem="Fiche GWM Afrique du Sud (octobre 2025) ; la liste UK compterait 5 teintes. Finitions à vérifier.")
_ap("Ford", [Cible("Tourneo Courier", "B460")], 2018, "https://www.parkers.co.uk/ford/transit-courier-kombi/mpv-2018/15-tdci-6dr-[6-speed]-6d/specs",
    "Frozen White|blanc|unie;Race Red|rouge|unie;Blazer Blue|bleu|unie;Chrome Blue|bleu|metallisee;Deep Impact Blue|bleu_fonce|metallisee;Diffused Silver|argent|metallisee;Moondust Silver|argent|metallisee;Magnetic|gris_anthracite|metallisee",
    rem="Liste UK du Transit Courier Kombi 2018 (Parkers), jumeau utilitaire ; palette du Tourneo Courier à vérifier.")
_ap("Lotus Exige", [Cible("Exige", "S3", "2")], 2019, "https://www.carwow.co.uk/lotus/exige/colours",
    "Grey|gris|metallisee;Black|noir|metallisee;Orange|orange|metallisee;White|blanc|metallisee;Fire Red|rouge|metallisee;Motorsport Black|noir|metallisee;Signature Orange|orange|speciale;Signature Blue|bleu|speciale;Signature Silver|argent|speciale;Racing Green|vert_bouteille|speciale;Nightfall Blue|bleu_fonce|speciale;Calypso Red|rouge|speciale",
    rem="Liste UK carwow (dernières années) ; nombreuses teintes Exclusive en option non reprises.")
_ap("Morgan", [Cible("Plus 8", "Plus 8 (2012)")], 2012, "https://issuu.com/morgan-motor.co.uk/docs/2012_classic_range_pricelist_rhd",
    "Sport Black|noir|unie;Sport Green|vert|unie;Sport Blue|bleu|unie;Sport Teal|turquoise|unie;Sport Grey|gris|unie;Sport White|blanc|unie;Sport Sand|beige|unie;Sport Yellow|jaune|unie;Sport Orange|orange|unie;Sport Red|rouge|unie",
    rem="Tarif officiel Morgan « Classic range » 2012 (UK), qui inclut la Plus 8 : 10 teintes Sport ; teintes spéciales, métallisées et bicolores en option. Application à la Plus 8 à vérifier.")
_ap("Ford", [Cible("Ranger", "T6", "1")], 2014, "https://paultan.org/research/ford/ranger/t6/xlt-2.2l-4x4-(a)-2014/",
    "Aurora Blue|bleu|metallisee;Black Mica|noir|nacree;Cool White|blanc|metallisee;Gunmetal Blue|bleu_fonce|metallisee;Highlight Silver|argent|metallisee;Metropolitan Grey|gris|metallisee;True Red|rouge|metallisee",
    rem="Liste Malaisie 2014 (paultan.org) ; palette européenne pouvant différer.")
_ap("Lada", [Cible("Granta", "Granta"), Cible("Granta Liftback", "Granta", "L"), Cible("Granta Cross", "Granta", "C")], 2019, "https://www.zr.ru/content/news/961417-lada-granta-poluchila-novyj-tsve/",
    "Aurum (Аурум)|bronze|non_precisee;Serdolik (Сердолик)|rouge|non_precisee;Beloe Oblako (Белое облако)|blanc|non_precisee;Golubaya Planeta (Голубая планета)|bleu_clair|non_precisee;Risling (Рислинг)|beige|non_precisee;Tekhno (Техно)|gris|non_precisee;Bulat (Булат)|gris|non_precisee;Borneo (Борнео)|marron|non_precisee;Pantera (Пантера)|noir|non_precisee;Koriandr (Кориандр)|marron|non_precisee",
    rem="Gamme Granta 2018-2019 citée par Za Rulem ; teintes et finitions déduites des noms, à vérifier. Le Granta Cross n'est apparu qu'en 2019.")
_ap("Mercedes-AMG", [Cible("GT 4 portes", "X290")], 2024, "https://gateway2lease.com/cars/mercedes/amg-gt-4-door-coupe/28719/4.0-63-s-premium-plus-auto-4matic+",
    "High-Tech Silver|argent|metallisee;Graphite Grey|gris_anthracite|metallisee;Obsidian Black|noir|metallisee;Spectral Blue|bleu|metallisee;MANUFAKTUR Olive|vert_olive|metallisee;MANUFAKTUR Vintage Blue|bleu_clair|unie;MANUFAKTUR Rubellite Red|rouge_fonce|metallisee;MANUFAKTUR Yellowstone|jaune|unie;MANUFAKTUR Classic Grey|gris|unie;MANUFAKTUR Patagonia Red|rouge|speciale;MANUFAKTUR Cote d'Azur Light Blue|bleu_clair|metallisee",
    rem="Liste UK 2024 de loueurs (Gateway2Lease) ; teintes MANUFAKTUR et magno en option, palette de lancement 2018 pouvant différer.")
_ap("Mercedes-AMG", [Cible("GT 4 portes", "AMG.EA")], 2026, "https://www.carwow.co.uk/mercedes/amg-gt-four-door-electric/colours",
    "Sheer Blue|bleu|metallisee;Obsidian Black|noir|metallisee;Lavender Silver|argent|metallisee;High-Tech Silver|argent|metallisee;Graphite Grey|gris_anthracite|metallisee;MANUFAKTUR Opalite White Bright|blanc_nacre|speciale;MANUFAKTUR Alpine Grey|gris|unie;MANUFAKTUR Silicon Grey|gris_clair|unie;MANUFAKTUR Olive|vert_olive|metallisee;MANUFAKTUR Orange Flame|orange|metallisee;MANUFAKTUR Rubellite Red|rouge_fonce|metallisee;MANUFAKTUR Solar Beam|jaune|metallisee;MANUFAKTUR Night Black magno|noir|mate;MANUFAKTUR Miami Silver magno|argent|mate;MANUFAKTUR Opalite White magno|blanc|mate;MANUFAKTUR Sunny Lime magno|vert_clair|mate;MANUFAKTUR High-Tech Silver magno|argent|mate;MANUFAKTUR Graphite Grey magno|gris_anthracite|mate;MANUFAKTUR Angel Blue magno|bleu_clair|mate",
    rem="Liste UK carwow (AMG GT Four-door Electric) ; selon finition.")
_ap("Mercedes-AMG", [Cible("GT", "C192")], 2024, "https://www.carwow.co.uk/mercedes/amg-gt-coupe/colours",
    "Sun Yellow|jaune|unie;Spectral Blue|bleu|metallisee;Selenite Grey|gris|metallisee;Polar White|blanc|metallisee;Obsidian Black|noir|metallisee;High-Tech Silver|argent|metallisee;Graphite Grey|gris_anthracite|metallisee;MANUFAKTUR Vintage Blue|bleu_clair|unie;MANUFAKTUR Yellowstone|jaune|unie;MANUFAKTUR Alpine Grey|gris|unie;MANUFAKTUR Patagonia Red Bright|rouge|speciale;MANUFAKTUR Opalite White Bright|blanc_nacre|speciale;MANUFAKTUR Cote d'Azur Light Blue|bleu_clair|metallisee;MANUFAKTUR Olive|vert_olive|metallisee;MANUFAKTUR Rubellite Red|rouge_fonce|metallisee;MANUFAKTUR Spectral Blue magno|bleu|mate;MANUFAKTUR Selenite Grey magno|gris|mate;MANUFAKTUR Kalahari Gold magno|or|mate;MANUFAKTUR Graphite Grey magno|gris_anthracite|mate;MANUFAKTUR Copper Orange magno|orange|mate;MANUFAKTUR Opalite White magno|blanc|mate;MANUFAKTUR Hyper Blue magno|bleu|mate;MANUFAKTUR Green Hell magno|vert|mate",
    rem="Liste UK carwow (AMG GT Coupé, fiche « 2024 ») ; selon finition.")
_ap("Jeep", [Cible("Compass", "J4U")], 2026, "https://www.carwow.co.uk/jeep/compass/colours",
    "Hawaii Green|vert|metallisee;Amazonia Green|vert_bouteille|metallisee;Pacific Blue|bleu|metallisee;Vulcano Black|noir|metallisee;Yosemite Grey|gris|metallisee;Antarctica White|blanc|metallisee",
    rem="Liste UK carwow (fiche « compass-2026 ») ; toit noir en option sur la plupart des teintes. Génération à vérifier.")
_ap("Mercedes-Benz", [Cible("Classe C électrique", "MB.EA")], 2026, "https://www.carwow.co.uk/mercedes/c-class-electric/colours",
    "Polar White|blanc|unie;High-Tech Silver|argent|metallisee;Lavender Silver|argent|metallisee;Obsidian Black|noir|metallisee;Sapphire Blue|bleu|metallisee;Sodalite Blue|bleu_fonce|metallisee;MANUFAKTUR Opalite White Bright|blanc_nacre|metallisee;MANUFAKTUR Patagonia Red Bright|rouge|metallisee;MANUFAKTUR Alpine Grey|gris|unie",
    rem="Liste UK carwow (fiche « c-class-electric-2026 ») ; selon finition.")
_ap("McLaren", [Cible("Artura", "P16 Artura", "2")], 2025, "https://www.carwow.co.uk/mclaren/artura/colours",
    "Silica White|blanc|metallisee;Onyx Black|noir|metallisee;McLaren Orange|orange|metallisee;Aurora Blue|bleu|metallisee;Anthracite|gris_anthracite|metallisee;Viridian|vert|speciale;Ventura Orange|orange|speciale;Vega Blue|bleu|speciale;Tanzanite Blue|bleu_fonce|speciale;Supernova Silver|argent|speciale;Namaka Blue|bleu|speciale;Mantis Green|vert_clair|speciale;Ice White|blanc|speciale;Amaranth Red|rouge_fonce|speciale;Belize Blue|bleu|speciale;Blade Silver|argent|speciale;Flux Green II|vert|speciale;Glacier White|blanc|speciale;Ice Silver|argent|speciale;Cosmos|noir|speciale;Ember Orange|orange|speciale;Plateaux Grey|gris|speciale;Saros|gris|speciale;Serpentine|vert|speciale",
    rem="Liste UK carwow : 5 métallisées de série et teintes Elite ; teintes MSO et Heritage non reprises. La page ne distingue pas les phases.")
_ap("Aston Martin", [Cible("Vantage", "VH5", "2")], 2024, "https://www.carwow.co.uk/aston-martin/vantage/colours",
    "China Grey|gris_clair|unie;Jet Black|noir|unie;Lunar White|blanc|unie;Liquid Crimson|rouge_fonce|metallisee;Lightning Silver|argent|metallisee;Hyper Red|rouge|metallisee;Aluminite Silver|argent|metallisee;Storm Purple|violet|metallisee;Ultramarine Black|noir|metallisee;Xenon Grey|gris|metallisee;Zenith White|blanc|metallisee;Magneto Bronze|bronze|metallisee;Minotaur Green|vert_bouteille|metallisee;Onyx Black|noir|metallisee;Plasma Blue|bleu|metallisee;Magnetic Silver|argent|metallisee;Golden Saffron|jaune|metallisee;Iridescent Emerald|vert|metallisee;Royal Indigo|bleu_fonce|metallisee;Solar Bronze|bronze|metallisee",
    rem="Liste UK carwow (fiche « vantage-2018 », qui mêle les deux phases) : teintes unies et « Signature metallic » seulement ; nombreuses teintes Q non reprises.")
_ap("Maxus", [Cible("eTerron 9", "eTerron 9")], 2025, "https://www.gateway2lease.com/pickups/maxus/eterron-9-pick-up/151/double-cab-325kw-102kwh-premium-auto",
    "Desert Yellow|jaune|metallisee;Metal Black|noir|metallisee;Spruce Green|vert_bouteille|metallisee;Pearl Lustre White|blanc_nacre|nacree;Concrete Grey|gris|metallisee",
    rem="Liste UK de loueurs (Gateway2Lease).")
_ap("Maxus", [Cible("eDeliver 5", "eDeliver 5")], 2025, "https://gateway2lease.com/index.php/vans/maxus/edeliver-5/119/panel-l1h2-120kw-64kwh",
    "White|blanc|unie;Grey|gris|metallisee;Obsidian Black|noir|metallisee",
    rem="Liste UK (Gateway2Lease, What Car?) : blanc uni de série, gris et noir métallisés en option ; nom commercial du blanc non précisé.")
_ap("Alpina", [Cible("B4 Gran Coupé", "G26")], 2022, "https://www.autoevolution.com/pdf/news_attachements/2023-alpina-b4-gran-coupe-debuts-with-more-torque-than-bmw-m4-competition-185238.pdf",
    "ALPINA Blue|bleu|metallisee;ALPINA Green|vert_bouteille|metallisee",
    rem="Communiqué Alpina : les deux teintes exclusives ALPINA ; s'y ajoutent toutes les teintes BMW et BMW Individual de la Série 4 Gran Coupé, non listées ici.")


# --- Hypercars et artisans : peinture à la carte (demande de l'utilisateur, 21/12/2026) ---
_CARTE_SRC = "Programme de personnalisation du constructeur (pas de palette fixe publiée)"


def _carte(marque, modele, generation, phase, an):
    COULEURS.append(Couleur(marque, "", "Peinture à la carte", "autre", "speciale", [Cible(modele, generation, phase)],
                            _CARTE_SRC, annees=(an, an),
                            remarques="Entrée générique : teinte au choix du client, pas de palette de série publiée.",
                            a_verifier=["entrée générique, pas une teinte réelle"]))


def _doc(marque, cibles, an, url, liste, rem):
    for item in liste.split(";"):
        nom, te, fin = item.split("|")
        COULEURS.append(Couleur(marque, "", nom, te, fin, cibles, url, annees=(an, an),
                                remarques="Liste partielle (teintes documentées). " + rem,
                                a_verifier=[_VERIF, "liste partielle"]))


_carte('Apollo', 'EVO', 'EVO', '1', 2026)
_carte('Apollo', 'Intensa Emozione', 'IE', '1', 2018)
_carte('Apollo', 'N', 'N', '1', 2016)
_carte('Aston Martin', 'Valhalla', 'Valhalla', '1', 2025)
_carte('Aston Martin', 'Valkyrie', 'Valkyrie', '1', 2021)
_carte('Bentley', 'Batur', '3S', '4', 2023)
_carte('Brabham', 'BT62', 'BT62', '1', 2018)
_carte('Bugatti', 'Brouillard', 'Chiron', 'Brouillard', 2026)
_carte('Bugatti', 'Centodieci', 'Chiron', 'Centodieci', 2021)
_carte('Bugatti', 'Chiron', 'Chiron', '1', 2016)
_carte('Bugatti', 'Divo', 'Chiron', 'Divo', 2019)
_carte('Bugatti', 'La Voiture Noire', 'Chiron', 'Voiture Noire', 2021)
_carte('Bugatti', 'Tourbillon', 'Tourbillon', '1', 2026)
_carte('Bugatti', 'W16 Mistral', 'Chiron', 'Mistral', 2024)
_carte('Czinger', '21C', '21C', '1', 2023)
_carte('Dallara', 'Stradale', 'Stradale', '1', 2017)
_carte('De Tomaso', 'P72', 'P72', '1', 2024)
_carte('Equus', 'Bass 770', 'Bass 770', '1', 2014)
_carte('Falcon', 'F7', 'F7', '1', 2012)
_carte('Ferrari', 'F80', 'F250', '1', 2025)
_carte('Gemballa', 'Marsien', '992', '1', 2023)
_carte('Gordon Murray Automotive', 'Le Mans GTR', 'Le Mans GTR', '1', 2026)
_carte('Gordon Murray Automotive', 'S1', 'S1', '1', 2026)
_carte('Gordon Murray Automotive', 'S1 LM', 'S1 LM', '1', 2026)
_carte('Gordon Murray Automotive', 'T.33', 'T.33', '1', 2026)
_carte('Gordon Murray Automotive', 'T.33 Spider', 'T.33 Spider', '1', 2026)
_carte('Gordon Murray Automotive', 'T.50', 'T.50', '1', 2023)
_carte('Gumpert', 'Tornante', 'Tornante', '1', 2011)
_carte('Hennessey', 'Venom F5', 'Venom F5', '1', 2021)
_carte('Hennessey', 'Venom F5 Roadster', 'Venom F5', 'R', 2022)
_carte('Hennessey', 'Venom GT', 'Venom GT', '1', 2011)
_carte('Hispano-Suiza', 'Carmen', 'Carmen', '1', 2020)
_carte('Hispano-Suiza', 'Carmen Boulogne', 'Carmen', 'B', 2022)
_carte('Hispano-Suiza', 'Carmen Sagrera', 'Carmen', 'S', 2024)
_carte('Koenigsegg', 'Agera', 'Agera', '1', 2011)
_carte('Koenigsegg', 'Agera R', 'Agera', '1', 2011)
_carte('Koenigsegg', 'Agera RS', 'Agera', '1', 2015)
_carte('Koenigsegg', 'CC850', 'CC850', '1', 2023)
_carte('Koenigsegg', 'Gemera', 'Gemera HV8', '1', 2026)
_carte('Koenigsegg', 'Jesko', 'Jesko', '1', 2021)
_carte('Koenigsegg', 'Jesko Absolut', 'Jesko', '1', 2022)
_carte('Koenigsegg', 'One:1', 'Agera', '1', 2014)
_carte('Koenigsegg', 'Regera', 'Regera', '1', 2016)
_carte('Koenigsegg', "Sadair's Spear", 'Jesko', '1', 2026)
_carte('Lamborghini', 'Centenario', 'LB834', 'C', 2016)
_carte('Lamborghini', 'Fenomeno', 'LB744', '1', 2026)
_carte('Lotus', 'Evija', 'Type 130', '1', 2024)
_carte('McLaren', 'Elva', 'P17', '1', 2020)
_carte('McLaren', 'McLaren Sabre', 'Sabre', '1', 2021)
_carte('McLaren', 'P1', 'P12', '1', 2013)
_carte('McLaren', 'Senna', 'P15', '1', 2018)
_carte('McLaren', 'Speedtail', 'BP23', '1', 2020)
_carte('McLaren', 'W1', 'P18', '1', 2025)
_carte('Mercedes-AMG', 'ONE', 'C298', '1', 2022)
_carte('Noble', 'M500', 'M500', '1', 2023)
_carte('Pagani', 'Huayra', 'Huayra', '1', 2012)
_carte('Pagani', 'Huayra', 'Huayra Roadster', '1', 2017)
_carte('Pagani', 'Utopia', 'Utopia', '1', 2023)
_carte('Panoz', 'Abruzzi', 'Abruzzi', '1', 2011)
_carte('Pininfarina Battista', 'B95', 'Battista', 'B', 2025)
_carte('Pininfarina Battista', 'Battista', 'Battista', '1', 2020)
_carte('Pininfarina Battista', 'Battista Anniversario', 'Battista', 'A', 2020)
_carte('Pininfarina Battista', 'Battista Targamerica', 'Battista', 'T', 2024)
_carte('Rimac', 'Concept One', 'Concept One', '1', 2013)
_carte('Rimac', 'Concept S', 'Concept S', '1', 2016)
_carte('Rimac', 'Nevera', 'Nevera', '1', 2021)
_carte('Rossion', 'Q1', 'Q1', '1R', 2012)
_carte('Ruf', 'CTR', 'CTR Anniversary', '1', 2017)
_carte('Ruf', 'SCR', 'SCR', '1', 2018)
_carte('SSC', 'Tuatara', 'Tuatara', '1', 2020)
_carte('Saleen', '302', 'S550', '1', 2015)
_carte('Saleen', 'S1', 'S1', '1', 2019)

_doc("McLaren", [Cible("P1", "P12")], 2013, "https://amalgamcollection.com/products/mclaren-p1",
     "Volcano Yellow|jaune|tricouche;Volcano Orange|orange|tricouche;Volcano Red|rouge|tricouche",
     "Les trois teintes « Volcano » les plus répandues sur la P1.")
_doc("Lotus", [Cible("Evija", "Type 130", "1")], 2024, "https://carscoops.com/?p=2045393",
     "Solar Flare|orange|speciale;Liquid Gold|or|speciale;Solaris Yellow|jaune|speciale;Lapis Blue|bleu|speciale;Atomic Red|rouge|speciale;Ardent Green|vert|speciale;Mercurial Silver|argent|non_precisee;Arctic White|blanc|non_precisee;Vanadium Grey|gris|non_precisee;Carbon Black|noir|non_precisee",
     "Teintes du configurateur Lotus (Carscoops) ; toute autre teinte sur demande.")
_doc("Pininfarina Battista", [Cible("Battista Anniversario", "Battista", "A")], 2020, "https://www.automobili-pininfarina.com/battista-anniversario",
     "Bianco Sestriere|blanc|non_precisee;Grigio Antonelliano|gris|non_precisee;Iconica Blu|bleu|non_precisee",
     "Les trois teintes de la livrée tricolore peinte à la main (5 exemplaires).")
_doc("Bugatti", [Cible("Divo", "Chiron", "Divo")], 2019, "https://www.autoexpress.co.uk/bugatti/104024/new-5-million-bugatti-divo-hypercar-revealed",
     "Titanium Liquid Silver|argent|non_precisee;Divo Racing Blue|bleu|non_precisee;French Racing Blue Matt|bleu|mate;Divo Titanium Silver Matt|argent|mate;EB 110 LM Blue|bleu_clair|non_precisee",
     "Teintes de présentation et de quelques exemplaires clients (Auto Express, Bugatti Newsroom).")
_doc("Bugatti", [Cible("Centodieci", "Chiron", "Centodieci")], 2022, "https://newsroom.bugatti.com/press-releases/bugatti-delivers-the-tenth-and-final-centodieci-hyper-sports-car",
     "EB110 Blue (Bugatti Blue)|bleu|non_precisee;Quartz White|blanc|non_precisee",
     "Teintes du premier et du dixième exemplaire (Bugatti Newsroom).")
_doc("Bugatti", [Cible("La Voiture Noire", "Chiron", "Voiture Noire")], 2021, "https://newsroom.bugatti.com/api/en/press-releases/pdf/bugatti-celebrates-110th-anniversary-with-two-world-premieres-at-geneva-motor-show",
     "Noir (carbone)|noir|speciale",
     "Exemplaire unique, noir ; nom de teinte officiel non précisé.")
_doc("McLaren", [Cible("W1", "P18", "1")], 2025, "https://www.amalgamcollection.com/products/mclaren-w1",
     "Papaya Spark|orange|speciale",
     "Teinte de la voiture de lancement (octobre 2024).")
_doc("Bugatti", [Cible("W16 Mistral", "Chiron", "Mistral")], 2024, "https://newsroom.bugatti.com/press-releases/the-final-w16-era-milestone",
     "Black Carbon|noir|speciale;White Glacier|blanc|non_precisee",
     "Teintes des deux premiers exemplaires livrés ; la voiture de lancement était noire à reflets bruns avec touches jaunes (nom non précisé).")
_doc("Koenigsegg", [Cible("Jesko", "Jesko", "1")], 2024, "https://eggregistry.com/blog/koenigsegg-fall-2024-update",
     "Crystal White|blanc|non_precisee",
     "Teinte d'un exemplaire client (châssis 7266, bandes Draco Red).")

# --- Modèles de piste : entrée générique (réponse de l'utilisateur, 21/12/2026) ---
_carte("Aston Martin", "Valkyrie AMR Pro", "Valkyrie", "C", 2021)
_carte("Brabham", "BT63", "BT63", "1", 2021)
_carte("Bugatti", "Bolide", "Chiron", "Bolide", 2024)
_carte("Gordon Murray Automotive", "T.50s Niki Lauda", "T.50s", "1", 2025)
_carte("McLaren", "McLaren Solus", "Solus GT", "1", 2023)
_carte("McLaren", "P1 GTR", "P1", "C", 2015)
_carte("McLaren", "Senna GTR", "Senna", "C", 2019)
_carte("Pagani", "Huayra R", "Huayra R", "1", 2021)
_carte("SSC", "Tuatara Aggressor", "Tuatara", "Aggressor", 2024)


# --- Audi de course : couleur de base de la livrée d'usine (réponse de l'utilisateur, 21/12/2026) ---
def _livree(modele, generation, phase, an, nom, teinte, rem):
    COULEURS.append(Couleur("Audi", "", nom, teinte, "non_precisee", [Cible(modele, generation, phase)],
                            "Livrée d'usine Audi Sport (connaissance générale, sans source en ligne vérifiée)", annees=(an, an),
                            remarques="Couleur de base de la livrée d'usine, pas une teinte de catalogue. " + rem,
                            a_verifier=["couleur de livrée de course, non sourcée", "nom de teinte non officiel"]))


_livree("quattro Groupe 4", "quattro", "1", 1981, "Blanc (livrée Audi Sport)", "blanc", "Bandes rouge, grise et noire.")
_livree("quattro A2", "quattro Groupe B", "1", 1983, "Blanc et jaune (livrée HB)", "blanc", "Livrée HB Audi Team jaune et blanche.")
_livree("Sport quattro S1", "S1", "1", 1985, "Blanc et jaune (livrée HB)", "blanc", "Livrée HB Audi Team jaune et blanche.")
_livree("Sport quattro RS 002", "Groupe S", "1", 1986, "Blanc", "blanc", "Prototype Groupe S, exemplaire unique.")
_livree("Sport quattro S1 Pikes Peak", "S1 E2", "1", 1987, "Blanc (livrée Audi Sport)", "blanc", "Voiture de Walter Röhrl à Pikes Peak 1987.")
_livree("200 Trans-Am", "200 quattro", "C", 1988, "Blanc (livrée Audi Sport)", "blanc", "Championnat Trans-Am 1988.")
_livree("90 IMSA GTO", "90 quattro", "C", 1989, "Blanc (livrée Audi Sport)", "blanc", "Championnat IMSA GTO 1989.")
_livree("R8 LMP", "R8 (LMP900)", "1", 2000, "Argent (livrée Audi Sport)", "argent", "Argent avec touches rouges ; livrées différentes pour les équipes clientes.")
_livree("R10 TDI", "R10", "1", 2006, "Argent (livrée Audi Sport)", "argent", "Argent avec touches rouges.")
_livree("R15 TDI", "R15", "1", 2009, "Argent (livrée Audi Sport)", "argent", "Argent, noir et rouge.")
_livree("R18", "R18", "1", 2012, "Argent (livrée Audi Sport)", "argent", "La R18 TDI de 2011 était gris foncé mat ; argent/blanc/rouge ensuite, noir/blanc/rouge en 2016.")
_livree("R26", "F1", "1", 2026, "Titane (livrée Audi F1)", "argent", "Livrée 2026 titane, noir carbone et rouge Audi.")
_livree("RS Q e-tron", "Dakar", "1", 2022, "Gris (livrée Audi Sport)", "gris", "Gris avec rouge et blanc ; livrée modifiée chaque année.")
_ap("Tesla", [Cible("Cybertruck", "Cybertruck")], 2024, "https://www.autoweb.com/tesla/cybertruck/2024",
    "Stainless Steel|argent|speciale",
    rem="Carrosserie en acier inoxydable non peinte : seule finition d'usine.")
_ap("Nissan Nismo", [Cible("GT-R Nismo", "R35")], 2020, "https://www.autoweb.com/nissan/gt-r/2020",
    "Jet Black|noir|nacree;Solid Red|rouge|unie;Super Silver|argent|quadricouche;Pearl White|blanc_nacre|tricouche",
    rem="Liste US 2020 de la GT-R (Autoweb) ; teintes proposées sur la NISMO à vérifier.")
_ap("Toyota GR", [Cible("GR86", "ZN8", "1")], 2022, "https://www.carwow.co.uk/toyota/gr86/colours",
    "Crystal Black|noir|unie;Ice Silver|argent|metallisee;Magnetite Grey|gris_anthracite|metallisee;Electric Blue|bleu|nacree;Ignition Red|rouge|nacree;Pearl White|blanc_nacre|nacree;Sapphire Blue|bleu_fonce|nacree",
    rem="Liste UK (carwow).")
_ap("Skoda", [Cible("Fabia", "NJ", "2")], 2019, "https://www.parkers.co.uk/skoda/fabia/hatchback-2015/s-10-tsi-95ps-(092018-on)-5d/specs/",
    "Energy Blue|bleu|unie;Candy White|blanc|unie;Corrida Red|rouge|unie;Brilliant Silver|argent|metallisee;Cappuccino Beige|beige|metallisee;Denim Blue|bleu|metallisee;Maple Brown|marron|metallisee;Moon White|blanc|metallisee;Petrol Blue|bleu_fonce|metallisee;Quartz Grey|gris|metallisee;Race Blue|bleu|metallisee;Rallye Green|vert|metallisee;Titan Blue|bleu|metallisee;Black Magic|noir|nacree;Crystal Black|noir|metallisee;Velvet Red|rouge_fonce|speciale;Laser White|blanc|unie;Meteor Grey|gris|unie",
    rem="Liste UK Parkers (versions vendues à partir de 09/2018) ; Laser White et Meteor Grey réservées à la Monte Carlo. Toutes les teintes n'ont pas été proposées en même temps.")
_ap("Vauxhall", [Cible("VXR8", "VF")], 2017, "https://www.parkers.co.uk/vauxhall/vxr8/saloon-2011/gtsr-62i-v8-(599ps)-auto-4d/specs/",
    "Heron White|blanc|unie;Sting Red|rouge|unie;Nitrate Silver|argent|metallisee;Perfect Blue|bleu|metallisee;Phantom Black|noir|metallisee;Prussian Steel|gris|metallisee;Regal Peacock|vert_bouteille|metallisee;Some Like It Hot|rouge_fonce|metallisee",
    rem="Liste UK Parkers de la VXR8 GTS-R 2017 (extrait, liste peut-être incomplète) ; palette des GTS 2013-2016 différente.")
_ap("Toyota GR", [Cible("Supra GR", "A90", "1"), Cible("Supra GR Sport", "A90", "1")], 2021, "https://www.carwow.co.uk/toyota/supra/colours",
    "Prominence Red|rouge|unie;Horizon Blue|bleu|metallisee;Black|noir|metallisee;Deep Blue|bleu_fonce|metallisee;Ice Grey|gris_clair|metallisee;Silver|argent|metallisee;White|blanc|metallisee;Dawn Blue|bleu|metallisee;Moareki Grey|gris|metallisee;Matte Storm Grey|gris|mate;Matt Mineral White|blanc|mate",
    rem="Liste UK carwow (toutes années confondues) ; noms tels que publiés, teintes mates en série limitée.")
_ap("Skoda", [Cible("Citigo", "AA", "2")], 2019, "https://www.parkers.co.uk/skoda/citigo/hatchback-2012/se-10-mpi-60ps-greentech-5d/specs/",
    "Candy White|blanc|unie;Kiwi Green|vert_clair|unie;Sunflower Yellow|jaune|unie;Tornado Red|rouge|unie;Deep Black|noir|nacree;Crystal Blue|bleu|metallisee;Tungsten Silver|argent|metallisee;Dark Sapphire Blue|bleu_fonce|metallisee",
    rem="Liste UK Parkers des Citigo vendues en 2018-2019 ; correspondance avec la phase 2019-2020 à vérifier.")
_ap("BMW", [Cible("Série 2", "F45", "2")], 2018, "https://www.parkers.co.uk/bmw/2-series/gran-tourer-2015/218i-luxury-dual-clutch-auto-(042018-on)-5d/specs/",
    "Alpine White|blanc|unie;Jet Black|noir|unie;Black Sapphire|noir|metallisee;Glacier Silver|argent|metallisee;Mineral Grey|gris|metallisee;Mineral White|blanc|metallisee;Atlantic Grey|gris|metallisee;Mediterranean Blue|bleu_fonce|metallisee;Phytonic Blue|bleu|metallisee;Sparkling Brown|marron|metallisee;Sunset Orange|orange|metallisee;Jucaro Beige|beige|metallisee;Estoril Blue|bleu|metallisee",
    rem="Restylage 2018 : 13 teintes selon BMW (2 unies, 11 métallisées) ; noms repris des fiches Parkers du Gran Tourer jumeau, Estoril Blue réservé à M Sport.")
_ap("Mercedes-AMG", [Cible("C 63", "W205", "2")], 2020, "https://www.edmunds.com/mercedes-benz/c-class/2020/amg-c-63-s/features-specs",
    "Polar White|blanc|unie;Iridium Silver|argent|metallisee;Obsidian Black|noir|metallisee;Selenite Grey|gris|metallisee;Brilliant Blue|bleu|metallisee;designo Diamond White|blanc_nacre|metallisee;designo Graphite Grey Magno|gris_anthracite|mate;designo Selenite Grey Magno|gris|mate",
    rem="Liste US 2020 (Edmunds) ; palette européenne plus large.")
_ap("Cadillac V-Series", [Cible("ATS-V", "Alpha", "A")], 2017, "https://www.edmunds.com/cadillac/ats-v/2017/features-specs/",
    "Black Raven|noir|unie;Velocity Red|rouge|unie;Phantom Gray|gris_anthracite|metallisee;Vector Blue|bleu|metallisee;Radiant Silver|argent|metallisee;Red Obsession|rouge_fonce|metallisee;Crystal White|blanc_nacre|tricouche",
    rem="Liste US 2017 (Edmunds).")
_ap("Cadillac V-Series", [Cible("CTS-V", "Alpha", "1")], 2017, "https://www.edmunds.com/cadillac/cts-v/2017/features-specs/",
    "Black Raven|noir|unie;Stellar Black|noir|metallisee;Phantom Gray|gris_anthracite|metallisee;Radiant Silver|argent|metallisee;Red Obsession|rouge_fonce|metallisee;Crystal White|blanc_nacre|tricouche",
    rem="Liste US 2017 (Edmunds).")
_ap("Fisker", [Cible("Karma", "")], 2012, "https://www.edmunds.com/fisker/karma/2012/features-specs/",
    "Inferno|rouge|non_precisee;White Sand|blanc|non_precisee;Eclipse|noir|non_precisee;Shadow Diamond Dust|gris_anthracite|speciale;Laguna|bleu|non_precisee;Deep Ocean Diamond Dust|bleu_fonce|speciale",
    rem="Liste US 2012 (Edmunds) ; teintes déduites des noms.")
_ap("Lexus F", [Cible("LFA", "LFA", "1")], 2012, "https://www.edmunds.com/lexus/lfa/2012/features-specs/",
    "Whitest White|blanc|unie;Pearl White|blanc_nacre|nacree;Metallic Silver|argent|metallisee;Mint Green|vert_clair|non_precisee;Aqua|turquoise|non_precisee;Black|noir|unie;Ivory White Pearl|blanc_nacre|nacree;Gray Pearl|gris|nacree;Brown Pearl|marron|nacree;Red|rouge|unie;Red Pearl|rouge|nacree;Blue Pearl|bleu|nacree;Yellow|jaune|unie;Moss Green|vert_olive|non_precisee;Slate Blue|bleu|non_precisee;Steel Blue|bleu|non_precisee;Sky Blue|bleu_clair|non_precisee;Lime Green|vert_clair|non_precisee;Lavender|violet|non_precisee;Passionate Pink|rose|non_precisee;Sunset Orange|orange|non_precisee;Fresh Green|vert|non_precisee;Orange|orange|unie;Steel Gray|gris|non_precisee;Lapis Lazuli|bleu_fonce|non_precisee;Crystal Gold|or|non_precisee;Brown Stone|marron|non_precisee;Matte Black|noir|mate;Black Amethyst|violet|non_precisee;Starlight Black|noir|metallisee",
    rem="Liste US 2012 (Edmunds) : 30 teintes ; la page donne les noms accolés, découpage à vérifier.")
_ap("Fisker", [Cible("Ocean", "")], 2023, "https://www.edmunds.com/fisker/ocean/2023/features-specs/",
    "Night Drive|noir|unie;Great White|blanc|unie;Red Planet|rouge|unie;Blue Planet|bleu|metallisee;Mariana|bleu_fonce|metallisee;Silver Lining|argent|metallisee;Horizon Gray|gris|metallisee;Black Pearl|noir|metallisee;Sun Soaked|orange|metallisee;Sea Grass|vert|metallisee;Big Sur Blue|bleu|mate;Stealth Green|vert_olive|mate",
    rem="Liste US 2023 (Edmunds) ; teintes déduites des noms.")
_ap("Nissan Nismo", [Cible("370Z Nismo", "Z34", "1")], 2019, "https://www.edmunds.com/nissan/370z/2019/features-specs/",
    "Pearl White|blanc_nacre|nacree;Deep Blue Pearl|bleu_fonce|nacree;Brilliant Silver|argent|metallisee;Magnetic Black|noir|metallisee;Gun Metallic|gris_anthracite|metallisee;Passion Red|rouge|nacree",
    rem="Liste US 2019 de la 370Z (Edmunds), NISMO incluse dans la gamme ; teintes exactes de la NISMO à vérifier.")
_ap("Karma", [Cible("GS-6", "Revero", "3"), Cible("GSe-6", "Revero", "E")], 2021, "https://www.edmunds.com/karma/gs-6/2021/features-specs/",
    "Pacifico Grey|gris|non_precisee;Borrego Black|noir|non_precisee;Balboa Blue|bleu|non_precisee;Imperial Copper|bronze|non_precisee;Saguaro Green|vert|non_precisee;Benito Blue|bleu_fonce|non_precisee;Horizon Orange|orange|non_precisee;Bodega Bay Blue|bleu_clair|non_precisee;Nappa Red|rouge|non_precisee;Silver Fog|argent|non_precisee;Surf White|blanc|non_precisee",
    rem="Liste US 2021 de la GS-6 (Edmunds), appliquée aussi à la GSe-6 électrique (à vérifier) ; teintes déduites des noms.")
_ap("McLaren", [Cible("750S", "P14", "3")], 2024, "https://www.edmunds.com/mclaren/750s/2024/features-specs/",
    "Silica White|blanc|metallisee;Onyx Black|noir|metallisee;McLaren Orange|orange|metallisee;Aurora Blue|bleu|metallisee;Anthracite|gris_anthracite|metallisee;Ice White|blanc|speciale;Ice Silver|argent|speciale;Blade Silver|argent|speciale;Supernova Silver|argent|speciale;Saros|gris|speciale;Cosmos|noir|speciale;Plateaux|gris|speciale;Serpentine|vert|speciale;Viridian|vert|speciale;Mantis Green|vert_clair|speciale;Flux Green II|vert|speciale;Ember Orange|orange|speciale;Ventura Orange|orange|speciale;Amaranth Red|rouge_fonce|speciale;Belize Blue|bleu|speciale;Namaka Blue|bleu|speciale;Tanzanite Blue|bleu_fonce|speciale;Tokyo Cyan|turquoise|speciale;Lantana Purple|violet|speciale;Helios Orange|orange|speciale;Cirrus Grey|gris_clair|speciale;Abyss Black|noir|speciale;Volcano Yellow|jaune|speciale;Ludus Blue|bleu|speciale;Papaya Spark|orange|speciale;Amethyst Black|noir|speciale;Ceramic Grey|gris_clair|speciale;Paris Blue|bleu|speciale;Burton Blue|bleu_fonce|speciale;Volcano Blue|bleu|speciale;Borealis|vert_bouteille|speciale;Lava Grey|gris_anthracite|speciale;Monaco White (60th Anniversary)|blanc|speciale;Le Mans Grey (60th Anniversary)|gris|speciale;Indy Orange (60th Anniversary)|orange|speciale",
    rem="Liste US 2024 (Edmunds) : métallisées de série, Elite et MSO ; noms accolés sur la page, découpage à vérifier.")
_ap("Jeep", [Cible("Recon", "KR", "1")], 2026, "https://www.edmunds.com/jeep/recon/2026/features-specs/",
    "Bright White|blanc|unie;Silver Zynith|argent|metallisee;Diamond Black Crystal|noir|nacree;Fathom Blue|bleu_fonce|nacree;Hydro Blue|bleu|nacree;Red Hot|rouge|nacree;Ceramic Grey|gris_clair|unie;Copper Shino|bronze|metallisee;Joose|orange|unie;'41|vert_olive|unie",
    rem="Liste US 2026 (Edmunds, finition Moab) ; chaque teinte existe aussi avec toit noir. Teintes de Joose et '41 déduites, à vérifier.")
_ap("McLaren", [Cible("Senna", "P15", "1")], 2019, "https://www.edmunds.com/mclaren/senna/2019/features-specs/",
    "Amethyst Black|noir|speciale;Paris Blue|bleu|speciale;Papaya Spark|orange|speciale;Mauvine Blue|violet|speciale;Sarthe Grey|gris|speciale;Polaris Blue|bleu_clair|speciale;Zenith Black|noir|speciale;Lunar White|blanc|speciale;Fistral Blue|bleu|speciale;Laurel Green|vert|speciale;Solar Yellow|jaune|speciale;Trophy Kyanos Blue|bleu|speciale;Stealth Cosmos Black|noir|speciale;Caliber Black|noir|speciale;Vision Pure White|blanc|speciale;Trophy Mira Orange|orange|speciale;Vision Victory Grey|gris|speciale;Ceramic Grey|gris_clair|speciale;Lantana Purple|violet|speciale;Abyss Black|noir|speciale;Muriwai White|blanc|speciale;Burton Blue|bleu_fonce|speciale",
    rem="Liste US 2019 (Edmunds) ; s'ajoute à l'entrée générique « Peinture à la carte ».")
_ap("Mercedes-Benz", [Cible("Viano", "W639", "2")], 2011, "https://www.parkers.co.uk/mercedes-benz/viano/estate-2004/22-cdi-ambiente-(ex-long)-(2010)-5d-tip-auto/specs/",
    "Arctic White|blanc|unie;Aqua Green|vert|unie;Atlantis Blue|bleu|unie;Flame Red|rouge|unie;Hibiscus Red|rouge|unie;Pebble Grey|gris_clair|unie;Velvet Red|rouge_fonce|unie;Brilliant Silver|argent|metallisee;Cubanite Silver|argent|metallisee;Dolomite Brown|marron|metallisee;Flint Grey|gris|metallisee;Jasper Blue|bleu|metallisee;Obsidian Black|noir|metallisee;Rock Crystal White|blanc|metallisee;Sanidine Beige|beige|metallisee",
    rem="Liste UK Parkers des Viano restylés (10/2010-12/2013).")
_ap("DS Automobiles", [Cible("DS4 Crossback", "B75", "2")], 2016, "https://www.parkers.co.uk/ds/4/hatchback-2015/12-puretech-dsign-5d/specs",
    "Polar White|blanc|unie;Arctic Steel|gris_clair|metallisee;Bourrasque Blue|bleu|metallisee;Hickory Brown|marron|metallisee;Perla Nera Black|noir|metallisee;Platinum Grey|gris|metallisee;Ruby Red|rouge_fonce|metallisee;Whisper Purple|violet|metallisee;Cumulus Grey|gris|metallisee;Ultimate Red|rouge|metallisee",
    rem="Liste UK Parkers de la DS 4 2015-2018 (berline) ; disponibilité sur la Crossback et teintes bi-ton à vérifier.")
_ap("Smart", [Cible("#5", "HY11", "1")], 2025, "https://paultan.org/research/smart/-5/hy11/brabus-2026/",
    "Digital White|blanc|metallisee;Meta Black|noir|metallisee;Laser Red|rouge|metallisee;Atom Grey|gris|mate",
    rem="Teintes de la #5 Brabus (paultan.org, loueurs UK) ; la gamme complète compterait 7 teintes, liste partielle.")
_ap("Ford", [Cible("GT", "2017", "1")], 2017, "https://thenewswheel.com/the-2017-ford-gt-configurator-is-probably-the-closest-youre-getting-to-owning-one",
    "Frozen White|blanc|unie;Shadow Black|noir|unie;Ingot Silver|argent|metallisee;Liquid Grey|gris|metallisee;Liquid Blue|bleu|metallisee;Liquid Red|rouge|metallisee;Triple Yellow|jaune|tricouche;Matte Black|noir|mate",
    rem="Les 8 teintes du configurateur Ford GT 2017 ; bandes de course en option, palette étendue les années suivantes.")
_ap("McLaren", [Cible("675LT", "P11", "3"), Cible("675LT Spider", "P11", "3")], 2016, "https://www.cargurus.com/research/2016-McLaren-675LT-c25376",
    "Silica White|blanc|speciale;Chicane Grey|gris|speciale;Napier Green|vert_clair|speciale;Delta Red|rouge|speciale;McLaren Orange|orange|speciale;Storm Grey|gris_anthracite|speciale;Titanium Silver|argent|metallisee;Onyx Black|noir|metallisee",
    rem="5 teintes de série et 3 teintes du pack Club Sport Professional (CarGurus, km77) ; autres teintes McLaren et MSO sur demande.")
_ap("Morgan", [Cible("3 Wheeler", "3 Wheeler", "1")], 2012, "https://issuu.com/morgan-motor.co.uk/docs/2012morgan3wheelerbrochure",
    "Sport Black|noir|unie;Sport Green|vert|unie;Sport Blue|bleu|unie;Sport Teal|turquoise|unie;Sport Grey|gris|unie;Sport White|blanc|unie;Sport Sand|beige|unie;Sport Yellow|jaune|unie;Sport Orange|orange|unie;Sport Red|rouge|unie",
    rem="La brochure 2012 annonce « 10 Sport colours » sans les nommer : noms repris du tarif Morgan Classic 2012, à vérifier ; teintes spéciales en option, gammes Classic et Metallic ajoutées ensuite.")
_ap("Maserati", [Cible("MCPura", "M240", "2"), Cible("MCPura Cielo", "M240", "2")], 2025, "https://www.forbes.com.au/life/cars/maserati-unveils-new-621-hp-mcpura-at-goodwood/",
    "Devil Orange|orange|metallisee;Grigio Incognito|gris_anthracite|non_precisee;Grigio Mistero|gris|metallisee;Nero Essenza|noir|unie;Bianco Audace|blanc|non_precisee;Blu Infinito|bleu|metallisee;Rosso Vincente|rouge|non_precisee;Giallo Genio|jaune|metallisee;Verde Royale|vert_bouteille|metallisee;Night Interaction|bleu_fonce|metallisee;Ai Aqua Rainbow (Fuoriserie)|turquoise|tricouche",
    rem="Palette de série de 10 teintes au lancement (juillet 2025) et teinte de présentation Ai Aqua Rainbow (Fuoriserie, mate sur le coupé) ; plus de 30 teintes Fuoriserie en option.")
_ap("Alfa Romeo", [Cible("33 Stradale", "33S", "1")], 2024, "https://www.carscoops.com/2024/03/alfa-romeo-33-stradale-supercar-shines-in-blu-reale/",
    "Rosso Alfa|rouge|unie;Rosso Villa d'Este|rouge_fonce|speciale;Blu Reale|bleu|non_precisee",
    rem="Les trois teintes d'usine officielles (33 exemplaires) ; livrée blanche et rouge et teintes sur mesure sur demande.")
_ap("Wuling", [Cible("Hongguang Mini EV", "Mini EV", "1")], 2021, "https://www.automotiveworld.com/news-releases/wuling-launches-hong-guang-mini-ev-macaron",
    "Avocado Green|vert_clair|unie;Lemon Yellow|jaune|unie;White Peach Pink|rose|unie",
    rem="Teintes Pantone de la version Macaron (avril 2021) ; liste partielle, teintes de la version de base non reprises.")
_ap("Tata", [Cible("Tigor", "Tigor", "1")], 2018, "https://www.cardekho.com/tata/tigor-2017-2020/colors",
    "Roman Silver|argent|metallisee;Berry Red|rouge|non_precisee;Pearlescent White|blanc_nacre|nacree;Espresso Brown|marron|non_precisee;Egyptian Blue|bleu|non_precisee;Titanium Grey|gris|non_precisee;Platinum Silver|argent|metallisee;Copper Dazzle|bronze|non_precisee;Striker Blue|bleu|non_precisee",
    rem="Liste indienne 2017-2020 (CarDekho) ; Copper Dazzle et Striker Blue retirées en 2018.")
_ap("NIO", [Cible("EL7", "EL7", "1")], 2023, "https://www-cdn.eu.nio.com/officialsite/subscription/20230420/NIO_EL7_Preisliste_DE_2304.pdf",
    "Deep Black|noir|non_precisee;Star Grey|gris|non_precisee;Cloud White|blanc|non_precisee;Airspace Blue|bleu|non_precisee;Southern Star Blue|bleu_fonce|non_precisee;Arctic Green|vert|non_precisee;Luminous Orange|orange|non_precisee",
    rem="Tarif officiel NIO Allemagne (avril 2023) : 3 teintes sans supplément, 4 en option.")
_ap("XPeng", [Cible("P7", "P7", "1")], 2022, "https://www.xpeng.com/p7",
    "Arctic White|blanc|non_precisee;Jet Black|noir|non_precisee;Space Grey|gris|non_precisee;Silver Frost|argent|metallisee;Kaitoke Green|vert_bouteille|non_precisee",
    rem="Teintes du site officiel XPeng (marchés européens) ; palette chinoise différente.")
_ap("XPeng", [Cible("P7+", "P7+", "1")], 2025, "https://www.carwow.es/xpeng/p7-plus/colores",
    "Arctic White|blanc|unie;Graphite Gray|gris_anthracite|metallisee;Midnight Black|noir|metallisee;Silver Frost|argent|metallisee;Stellar Purple|violet|metallisee",
    rem="Liste espagnole (carwow.es) ; palette chinoise différente.")
_ap("Li Auto", [Cible("Li L9", "L9", "1")], 2022, "https://carnewschina.com/2022/06/21/li-auto-l9-erev-suv-launched-in-china-for-68700-usd/",
    "Gold|or|metallisee;Silver|argent|metallisee;Grey|gris|metallisee;Black|noir|metallisee;Green|vert_bouteille|nacree;Tech Blue|bleu_clair|speciale;Purple|violet|nacree",
    rem="Lancement chinois (juin 2022) : 4 métallisées de série, 3 teintes spéciales en option ; noms traduits, appellations officielles chinoises à vérifier.")
_ap("Hongqi", [Cible("EHS7", "EHS7", "1")], 2025, "https://www.motor1.com/reviews/737961/hongqi-ehs7-suv-test-engines-price/",
    "Hyacinth Violet|violet|non_precisee;Enchanted Night|noir|non_precisee;Sculpturesque Grey|gris|non_precisee;Selene Blue|bleu|non_precisee;Nival Line|blanc|non_precisee",
    rem="Les 5 teintes européennes citées par Motor1 ; teintes déduites des noms (Nival = blanc présumé), à vérifier.")
_ap("NIO", [Cible("Firefly", "Firefly", "1")], 2025, "https://www.firefly.world/news/20250423006",
    "Lime|vert_clair|non_precisee;Lavender|violet|non_precisee;Marble|blanc|non_precisee;Graphite|gris_anthracite|non_precisee;Sand|beige|non_precisee;Lava Stone|gris|non_precisee;Plum|violet|non_precisee",
    rem="Communiqué officiel firefly (avril 2025) : 6 teintes mondiales ; Plum annoncée pour la Chine ; édition Haven en Calm Green non reprise. Teintes déduites des noms.")
_ap("Toyota", [Cible("Hilux", "AN220", "1")], 2026, "https://www.whichcar.com.au/news/2026-toyota-hilux-australian-pricing-specifications-revealed",
    "Glacier White|blanc|unie;Frosted White|blanc_nacre|nacree;Stunning Silver|argent|metallisee;Eclipse Black|noir|non_precisee;Feverish Red|rouge|non_precisee;Ash Slate|gris|non_precisee;Sunglow|jaune|non_precisee",
    rem="Marché australien (WhichCar, carsales, CarsGuide) : 7 teintes, Ash Slate et Sunglow nouvelles. Teinte de Sunglow déduite du nom.")
_ap("Rivian", [Cible("R2", "R2", "1")], 2026, "https://rivian.com/stories/r2-color-palette-paint-finishes-2026",
    "Esker Silver|argent|metallisee;Glacier White|blanc|non_precisee;Half Moon Grey|gris|non_precisee;Forest Green|vert_bouteille|metallisee;Midnight|noir|non_precisee;Catalina Cove|bleu|metallisee;Launch Green|vert|non_precisee;Borealis|violet|non_precisee",
    rem="Rivian + Electrek/InsideEVs : 8 teintes ; Launch Green réservée au Launch Package, Borealis réservée à la version Performance (annoncée pour 2027), Forest Green arrivée plus tard en 2026.")
_ap("Dacia", [Cible("Logan", "LJI", "1")], 2021, "https://www.fanatik.ro/culorile-disponibile-pentru-noul-dacia-logan-cat-trebuie-sa-platesti-pentru-varianta-preferata-19747875",
    "Blanc Glacier|blanc|unie;Blue Navy|bleu_fonce|non_precisee;Gris Moonstone|gris|non_precisee;Gris Highland|gris_clair|non_precisee;Gris Comete|gris_anthracite|non_precisee;Brun Vison|marron|non_precisee;Noire Nacre|noir|nacree",
    rem="Marché roumain (Fanatik, septembre 2021) : 7 teintes, seule Blanc Glacier sans supplément. Noms repris tels que cités par la source ; nuances de gris déduites.")
_ap("Ferrari", [Cible("Luce", "F244", "1")], 2026, "https://www.motor1.com/news/796918/ferrari-luce-ev-colors-configurator/",
    "Grigio Scuro|gris_anthracite|metallisee;Rosso Corsa|rouge|unie;Giallo Modena|jaune|unie;Nero|noir|unie;Rosso Scuderia|rouge|unie;Blu Pozzi|bleu_fonce|non_precisee;Bianco Avus|blanc|unie;Rosso Mugello|rouge_fonce|non_precisee;"
    "Blu Scozia|bleu_fonce|non_precisee;Rosso Dino|rouge|non_precisee;Bianco Cervino|blanc|non_precisee;Canna Di Fucile|gris|metallisee;Blu Swaters|bleu_fonce|metallisee;Verde British Racing|vert_bouteille|non_precisee;"
    "Blu Corsa|bleu|metallisee;Blu Roma|bleu_fonce|metallisee;Blu Tour De France|bleu_fonce|metallisee;Argento Nürburgring|argent|metallisee;Grigio Titanio Metall|gris|metallisee;Nero Daytona|noir|metallisee;Grigio Alloy|gris_clair|metallisee;Grigio Silverstone|gris_anthracite|metallisee;Rosso Imola|rouge|non_precisee;Nero Purosangue|noir|non_precisee;Rosso Fiammante|rouge|metallisee;Celeste Trevi|bleu_clair|non_precisee;Bianco Artico|blanc|non_precisee;Verde Toscana|vert|non_precisee;Verde Costiera|vert|non_precisee;Verde Nürburgring|vert|non_precisee;Giallo Ambra|jaune|non_precisee;Grigio Squalo|gris|non_precisee;Rosso Tramonto|rouge|non_precisee;"
    "Azzurro La Plata|bleu_clair|non_precisee;Giallo Luce|jaune|non_precisee",
    rem="Configurateur Ferrari relevé par Motor1 (mai 2026) : 35 teintes en 4 familles (Standard, Historical, Classic, Special). Teintes et finitions déduites des noms.")
_ap("MG", [Cible("MG4 EV", "EH32", "2")], 2026, "https://www.completecar.ie/car-reviews/article/MG/4/4_EV_(2026)/2667/14704/2026-MG-4-EV-(2026)-review.html",
    "Arctic White|blanc|unie;Cosmic Silver|argent|metallisee;Urban Grey|gris|non_precisee;Black Pearl|noir|nacree;Ocean Blue|bleu|non_precisee;Dynamic Red|rouge|non_precisee;Piccadilly Blue|bleu|non_precisee",
    rem="Marché UK/Irlande (CompleteCar, février 2026) : 6 teintes plus un nouveau bleu, identifié comme Piccadilly Blue par un forum (mgevs.com), à confirmer.")
_doc("Ferrari", [Cible("12Cilindri", "F167", "1")], 2025, "https://www.ferrarilakeforest.com/2025-ferrari-12cilindri-exterior/",
     "Bianco Artico|blanc|non_precisee;Grigio Scuro|gris_anthracite|metallisee;Rosso Corsa|rouge|unie;Giallo Modena|jaune|unie;Nero|noir|unie;Rosso Scuderia|rouge|unie;Blu Pozzi|bleu_fonce|non_precisee;Bianco Avus|blanc|unie;Giallo Montecarlo|jaune|non_precisee;Verde Toscana|vert|non_precisee;Argento Nürburgring|argent|metallisee;Blu Corsa|bleu|metallisee;Celeste Trevi|bleu_clair|non_precisee;Rosso Imola|rouge|non_precisee",
     "Teintes standard et spéciales citées par un concessionnaire (Ferrari Lake Forest) et par Autocar India ; la palette complète du configurateur est plus large.")
_doc("Ferrari", [Cible("Amalfi", "F169M", "1")], 2025, "https://www.autocarindia.com/cars/ferrari/amalfi/colours",
     "Grigio Scuro|gris_anthracite|metallisee;Bianco Avus|blanc|unie;Nero|noir|unie;Blu Pozzi|bleu_fonce|non_precisee;Rosso Corsa|rouge|unie;Rosso Scuderia|rouge|unie;Rosso Mugello|rouge_fonce|non_precisee;Rosso Tramonto|rouge|non_precisee;Verde Costiera|vert|non_precisee;Azzurro La Plata|bleu_clair|non_precisee;Blu Elettrico|bleu|non_precisee;Giallo Montecarlo|jaune|non_precisee;Grigio Silverstone|gris_anthracite|metallisee;Verde Nürburgring|vert|non_precisee",
     "Teintes citées par Autocar India et 91wheels (Inde) ; Verde Costiera est la teinte de lancement. La palette du configurateur est plus large.")
_doc("Ferrari", [Cible("849 Testarossa", "F173M", "1")], 2025, "https://www.autocarindia.com/cars/ferrari/849-testarossa/colours",
     "Bianco Avus|blanc|unie;Blu Pozzi|bleu_fonce|non_precisee;Grigio Scuro|gris_anthracite|metallisee;Nero|noir|unie;Rosso Corsa|rouge|unie;Rosso Mugello|rouge_fonce|non_precisee;Rosso Fiammante|rouge|metallisee;Giallo Ambra|jaune|non_precisee;Grigio Titanio|gris|metallisee",
     "Teintes citées par Autocar India et 91wheels (Inde). La palette du configurateur est plus large.")
_doc("Aston Martin", [Cible("Vanquish", "Vanquish III", "1")], 2025, "https://www.cardekho.com/aston-martin/vanquish/colors",
     "Plasma Blue|bleu|non_precisee;Concours Blue|bleu_fonce|metallisee;Elwood Blue|bleu|non_precisee;Satin Ion Blue|bleu|mate;Satin Cetus Blue|bleu|mate;Casino Royale|gris|metallisee;Titanium Grey|gris|metallisee;Satin Titanium Grey|gris|mate;China Grey|gris_clair|non_precisee;Apex Grey|gris|non_precisee;Quantum Silver|argent|metallisee;Jet Black|noir|unie;Onyx Black|noir|metallisee;Satin Onyx Black|noir|mate;Volans Black|noir|non_precisee;Black Pearl|noir|nacree;Buckinghamshire Green|vert|non_precisee;Iridescent Emerald|vert|non_precisee;Lime Essence|vert_clair|non_precisee;Hyper Red|rouge|non_precisee;Liquid Crimson|rouge_fonce|non_precisee;Storm Purple|violet|non_precisee;Synapse Orange|orange|non_precisee",
     "Teintes citées par CarDekho (Inde), qui annonce 35 teintes sans toutes les nommer ; palette Aston Martin complète (Q by Aston Martin) bien plus large.")
_ap("Maserati", [Cible("GT2 Stradale", "M240", "1")], 2025, "https://www.km77.com/coches/maserati/gt2/informacion",
    "Nero Essenza|noir|non_precisee;Blu Infinito|bleu|metallisee;Giallo Genio|jaune|non_precisee;Bianco Audace Matte|blanc|mate;Grigio Lamiera Matte|gris|mate;Digital Mint Matte|vert_clair|mate;Nero Cometa Textured|noir|speciale;Powder Nude Textured|beige|speciale;Blu Corse|bleu|non_precisee;Azzurro Astro Matte|bleu_clair|mate;Military Teal Matte|turquoise|mate",
    rem="km77 et communiqué Maserati UK : 4 teintes de catalogue (Nero Essenza de série) et 7 teintes du programme Fuoriserie (le communiqué UK en annonce 8).")
_ap("Lordstown", [Cible("Endurance", "Endurance", "1")], 2023, "https://topelectricsuv.com/news/lordstown/lordstown-endurance-launch-price/",
    "Electric White|blanc|non_precisee",
    rem="Une seule teinte proposée selon TopElectricSUV (environ 450 exemplaires produits en 2022-2023).")
_doc("McLaren", [Cible("GT", "P16", "2")], 2024, "https://hagerty.co.uk/articles/news-articles/lighter-faster-gts-joins-mclaren-family",
     "Mantis Green|vert|non_precisee;Tanzanite Blue|bleu_fonce|non_precisee;Ice White|blanc|non_precisee;Lava Grey|gris|non_precisee;McLaren Orange|orange|unie;Belize Blue|bleu|non_precisee",
     "McLaren GTS : quatre nouvelles teintes annoncées au lancement (Lava Grey propre au modèle), plus McLaren Orange (brochure) et Belize Blue (Edmunds). Le reste de la palette de la GT (teintes Elite, MSO) n'est pas repris.")
_ap("Shelby", [Cible("GT500", "S550", "2")], 2020, "https://www.edmunds.com/ford/shelby-gt500/2020/features-specs/",
    "Velocity Blue Metallic|bleu|metallisee;Oxford White|blanc|unie;Race Red|rouge|unie;Grabber Lime|vert_clair|unie;Twister Orange Tri-Coat|orange|tricouche;Iconic Silver Metallic|argent|metallisee;Kona Blue Metallic|bleu_fonce|metallisee;Shadow Black|noir|non_precisee;Magnetic Metallic|gris_anthracite|metallisee;Rapid Red Metallic Tinted Clearcoat|rouge_fonce|metallisee;Ford Performance Blue Metallic|bleu|metallisee",
    rem="Ford Mustang Shelby GT500 millésime 2020 (Edmunds).")
_ap("VinFast", [Cible("VF e34", "VF e34", "1")], 2025, "https://vinfastauto.com/vn_en/cau-hoi-thuong-gap/cau-hoi-xe-o-to/san-pham/vf-nerio-green",
    "VinFast Blue|bleu|non_precisee;Deep Ocean|bleu_fonce|non_precisee;Brahminy White|blanc|non_precisee;Desat Silver|argent|non_precisee;Neptune Grey|gris|non_precisee;Crimson Red|rouge|non_precisee;Sunset Orange|orange|non_precisee;Jet Black|noir|non_precisee",
    rem="Marché vietnamien, FAQ officielle VinFast : 8 teintes du VF Nerio Green (nouveau nom du VF e34 depuis janvier 2025) ; la presse annonçait déjà 8 teintes au lancement en 2021.")
_ap("Shelby", [Cible("GT350", "S550", "1")], 2017, "https://www.edmunds.com/ford/shelby-gt350/2017/features-specs/",
    "Oxford White|blanc|unie;Triple Yellow Tri-Coat|jaune|tricouche;Lightning Blue Metallic|bleu|metallisee;Ruby Red Metallic Tinted Clearcoat|rouge_fonce|metallisee;Grabber Blue|bleu|unie;Magnetic Metallic|gris_anthracite|metallisee;Avalanche Gray|gris_clair|unie;Shadow Black|noir|non_precisee;Race Red|rouge|unie",
    rem="Ford Mustang Shelby GT350 millésime 2017 (Edmunds) ; la palette a varié selon les millésimes 2015-2020.")
_ap("Haval", [Cible("H2", "H2", "1")], 2017, "https://www.carsguide.com.au/haval/h2",
    "Blue Sapphire|bleu|non_precisee;Onyx|noir|non_precisee;Pewter|gris|non_precisee;Scarlet|rouge|non_precisee;Sepia|marron|non_precisee;White Silk|blanc|non_precisee",
    rem="Marché australien (CarsGuide) : 6 teintes ; teintes déduites des noms.")
_carte("9ff", "GT9", "997", "CS", 2011)
_carte("9ff", "GT9", "997", "Vmax", 2012)
_carte("9ff", "GTurbo", "997 GT3", "1", 2010)
_carte("BAC Mono", "Mono", "Mono", "1", 2011)
_carte("BAC Mono", "Mono", "Mono II", "1", 2023)
_carte("BAC Mono", "Mono R", "Mono R", "1", 2019)
_carte("Bentley", "Bacalar", "3S", "4", 2021)
_carte("Detroit Electric", "SP:01", "SP:01", "1", 2016)
_carte("Drako", "GTE", "GTE", "1", 2020)
_carte("Gemballa", "Mistrale", "970", "1", 2010)
_carte("Gillet", "Vertigo .5", "Vertigo .5", "2", 2010)
_carte("Ginetta", "Akula", "Akula", "1", 2024)
_carte("Ginetta", "G60", "G60", "1", 2012)
_carte("Mazzanti", "Evantra", "Evantra", "1", 2013)
_carte("Mazzanti", "Evantra 771", "Evantra", "2", 2017)
_carte("Mazzanti", "Evantra 781", "Evantra", "3", 2020)
_carte("Mazzanti", "Evantra Millecavalli", "Millecavalli", "1", 2016)
_carte("Mazzanti", "Evantra Pura", "Pura", "1", 2021)
_carte("Morgan", "Aero SuperSports", "Aero 8", "S", 2010)
_carte("Morgan", "Midsummer", "CX", "1", 2024)
_carte("Morgan Aero", "Aero 8", "Series V", "1", 2015)
_carte("Morgan Aero", "Aero Coupe", "Aero Coupe", "1", 2012)
_carte("Morgan Aero", "Aero GT", "Aero GT", "1", 2018)
_carte("Morgan Aero", "Aero SuperSports", "SuperSports", "1", 2010)
_carte("Noble", "M600", "M600", "1", 2010)
_carte("Rezvani", "Arsenal", "Arsenal", "1", 2024)
_carte("Rezvani", "Beast", "Beast", "1", 2014)
_carte("Rezvani", "Beast", "Beast", "2", 2024)
_carte("Rezvani", "Hercules", "Hercules 6x6", "1", 2020)
_carte("Rezvani", "Tank", "Tank", "1", 2017)
_carte("Rezvani", "Tank", "Tank", "2", 2019)
_carte("Rezvani", "Vengeance", "Vengeance", "1", 2022)
_carte("Ruf", "RGT-8", "997", "2", 2010)
_carte("Saleen", "S302", "S197", "2", 2010)
_carte("Spania GTA", "GTA Spano", "Spano I", "1", 2013)
_carte("Spania GTA", "GTA Spano", "Spano II", "1", 2015)
_carte("Ultima Sports", "Evolution", "Evolution", "1", 2015)
_carte("Ultima Sports", "RS", "RS", "1", 2019)
_carte("Wiesmann", "GT MF4", "MF4", "CS", 2011)
_carte("Wiesmann", "Roadster MF5", "MF5", "1", 2010)
_ap("Saab", [Cible("9-4X", "9-4X", "1")], 2011, "https://www.cars.com/research/saab-9_4x-2011/specs/",
    "Zodiac Black Metallic|noir|metallisee;Silver Metallic|argent|metallisee;Atlantic Blue Metallic|bleu|metallisee;Moorland Bronze Metallic|bronze|metallisee;Ice Pearl Metallic|blanc_nacre|nacree;Midnight Metallic|bleu_fonce|metallisee;Diamond Silver Metallic|argent|metallisee;Birch White|blanc|unie;Black|noir|unie",
    rem="Millésime 2011 (cars.com) ; teintes de Midnight et Ice Pearl déduites des noms.")
_doc("Holden", [Cible("Caprice", "WN", "1"), Cible("Statesman", "WN", "1")], 2013, "https://australiancar.reviews/_pdfs/Holden_Caprice_WN_Brochure_201306.pdf",
     "Heron White|blanc|unie;Nitrate|argent|metallisee;Prussian Steel|gris_anthracite|metallisee;Phantom Black|noir|metallisee",
     "Teintes nommées dans la brochure Holden Caprice WN (juin 2013) et par un propriétaire (Shannons Club) ; la palette complète n'est pas listée.")
_ap("Aixam", [Cible("Crossover", "Crossover", "1")], 2026, "https://www.aixam.com/en/licence-free-car-crossover/premium",
    "Black|noir|non_precisee;Mallard Blue|bleu_fonce|non_precisee;Pearly White|blanc_nacre|nacree;Red|rouge|non_precisee;Sapphire Blue|bleu|non_precisee;Silver Grey|argent|non_precisee;Titanium Grey|gris|metallisee",
    rem="Site officiel Aixam (version anglaise), Crossover Premium : 7 coloris du catalogue actuel ; les coloris des millésimes antérieurs (depuis 2015) ont pu différer.")
_doc("Lada", [Cible("Vesta", "Vesta", "1"), Cible("Vesta Cross", "Vesta", "C"), Cible("Vesta SW", "Vesta", "S")], 2017, "https://www.kolesa.ru/news/palitra-cvetov-dlja-lada-stanet-bogache-na-chetyre-varianta-2016-04-29",
     "Лайм (Lime)|vert_clair|metallisee;Плутон (Pluton)|gris|metallisee;Сердолик (Serdolik)|rouge|metallisee;Карфаген (Carthage)|beige|metallisee",
     "Noms d'usine AvtoVAZ cités par Kolesa.ru (2016) et Za Rulem (Карфаген, gris-beige métallisé, retiré depuis) ; la palette complète (blanc, noir, argent, bleu…) n'est pas reprise.")
_ap("Ligier", [Cible("JS50", "JS50", "1"), Cible("JS50L", "JS50", "1")], 2020, "https://www.ligier.fr/fileadmin/ligier/2020/FICHIERS_PDF_LOA/LIGIER_JS50_CHIC.pdf",
    "Blanc Glacier|blanc|unie;Blanc Nacré|blanc_nacre|nacree;Gris Graphite|gris_anthracite|metallisee;Noir Intense|noir|unie;Rouge Tolédo|rouge|metallisee;Bleu Reef|bleu|metallisee;Gris Asphalt|gris|non_precisee",
    rem="Fiche d'équipement officielle Ligier JS50 / JS50L (2020) : teintes selon finition, toit Noir Intense en option (Colorline). Palette de 2020, les millésimes antérieurs ont pu différer.")
_ap("Ligier", [Cible("Myli", "Myli", "1")], 2024, "https://www.ligier.fr/wp-content/uploads/2024/04/FICHE_ÉQUIP.LIGIER_MYLI_L7_P2-2024.pdf",
    "Blanc Glacier|blanc|unie;Blanc Nacré Métal|blanc_nacre|nacree;Bleu Reef Métal|bleu|metallisee;Gris Graphite Métal|gris_anthracite|metallisee;Gris Asphalt Métal|gris|metallisee;Noir Intense|noir|unie;Rouge Toledo Métal|rouge|metallisee;Vert Velvet Métal|vert|metallisee",
    rem="Fiches d'équipement officielles Ligier Myli (2023-2024) : teintes selon finition, toit Noir Intense en option (Colorline).")
_doc("Ligier", [Cible("JS50", "JS50 (2024)", "1")], 2025, "https://bg-automobiles.ligier.fr/wp-content/uploads/sites/96/2025/02/FICHE-EQUIP.-JS50-P1-2025.pdf",
     "Blanc Glacier|blanc|unie;Blanc Nacré|blanc_nacre|nacree;Bleu Reef|bleu|metallisee",
     "Extrait de la fiche d'équipement Nouvelle JS50 (février 2025) ; les autres teintes de la fiche n'ont pas pu être lues.")
_ap("Aixam", [Cible("Minauto", "Minauto", "1")], 2026, "https://aixam.com/en/minauto/access",
    "White|blanc|unie;Titanium Grey|gris|metallisee;Jade|vert|non_precisee",
    rem="Site officiel Aixam, Minauto Access : 3 coloris du catalogue actuel (blanc de série) ; les millésimes antérieurs ont pu différer.")
_ap("Aixam", [Cible("Coupé", "Coupé", "1")], 2026, "https://www.aixam.com/en/licence-free-car-coupe/gti",
    "Black|noir|non_precisee;Mallard Blue|bleu_fonce|non_precisee;Pearly White|blanc_nacre|nacree;Red|rouge|non_precisee;Sapphire Blue|bleu|non_precisee;Satin Grey|gris|mate;Satin Steel|gris_clair|mate;Titanium Grey|gris|metallisee",
    rem="Site officiel Aixam, Coupé GTI et Coupé Sport : coloris du catalogue actuel (Black et Satin Steel sur GTI seulement, Titanium Grey sur Sport seulement) ; les millésimes antérieurs (depuis 2014) ont pu différer.")
_ap("Aptera", [Cible("Aptera", "Launch Edition", "1")], 2026, "https://aptera.us/?p=2158",
    "Luna|argent|speciale;Sol|blanc|speciale;Noir|noir|speciale",
    rem="Configurateur officiel Aptera : 3 teintes (Luna argent, Sol blanc, Noir) ; il s'agit d'un film de covering sur la carrosserie composite et non d'une peinture ; la Launch Edition est annoncée en Luna.")
_doc("Jaguar", [Cible("Type 01", "Type 01", "1")], 2026, "https://www.creativeboom.com/news/jaguar-type-01-is-here-and-this-coventry-kid-is-rooting-for-it/",
     "Visionary Silver Satin|argent|mate;Modernist Blue|bleu|mate;Mesmerising Copper|bronze|mate",
     "Trois teintes satinées nommées à la révélation (octobre 2026) : Visionary Silver Satin (version Design Vision, selon Select Car Leasing), Modernist Blue et Mesmerising Copper ; la palette comprend aussi des argents, gris, noir et bleu brillants non nommés.")

_FLOTTE_SRC = "Véhicule utilitaire ou industriel livré dans la teinte demandée par le client (pas de palette fixe publiée)"
def _flotte(marque, modele, generation, phase, an):
    COULEURS.append(Couleur(marque, "", "Couleur de flotte à la demande", "autre", "speciale", [Cible(modele, generation, phase)],
                            _FLOTTE_SRC, annees=(an, an),
                            remarques="Entrée générique : camions, bus et utilitaires sont peints à la teinte de flotte du client ; les teintes de catalogue, quand elles existent, sont ajoutées séparément.",
                            a_verifier=["entrée générique, pas une teinte réelle"]))
_flotte("Bollinger", "B4", "B4", "1", 2024)
_flotte("Dangel", "Partner 4x4", "K9", "1", 2018)
_flotte("Freightliner", "eCascadia", "eCascadia", "1", 2022)
_flotte("GAZ", "GAZelle Next", "Next", "1", 2013)
_flotte("GEM", "e6", "e6", "1", 2012)
_flotte("Gruau", "Electron", "Electron", "1", 2011)
_flotte("Heuliez", "GX 337", "GX 337", "1", 2013)
_flotte("International", "LT Series", "LT", "1", 2017)
_flotte("Kenworth", "T680", "T680", "1", 2012)
_flotte("Kenworth", "T880", "T880", "1", 2013)
_flotte("MAN", "TGE", "", "", 2017)
_flotte("Mack", "Anthem", "Anthem", "1", 2018)
_flotte("Mack", "LR", "LR", "1", 2015)
_flotte("Multicar", "Tremo", "Tremo", "1", 2010)
_flotte("Nikola", "Tre BEV", "", "", 2022)
_flotte("Nikola", "Tre FCEV", "", "", 2023)
_flotte("Oshkosh", "L-ATV", "JLTV", "1", 2015)
_flotte("Oshkosh", "NGDV", "NGDV", "1", 2024)
_flotte("Peterbilt", "520", "520", "1", 2014)
_flotte("Peterbilt", "567", "567", "1", 2013)
_flotte("Peterbilt", "579", "579", "1", 2012)
_flotte("Renault Trucks", "C", "", "", 2013)
_flotte("Renault Trucks", "D", "", "", 2013)
_flotte("Renault Trucks", "E-Tech D", "", "", 2020)
_flotte("Renault Trucks", "K", "", "", 2013)
_flotte("Renault Trucks", "T", "", "", 2013)
_flotte("Rivian", "EDV", "EDV", "1", 2021)
_flotte("Scania", "Série R", "NTG", "1", 2016)
_flotte("Scania", "Série S", "NTG", "1", 2016)
_flotte("Setra", "S 515 HD", "Série 500", "1", 2012)
_flotte("StreetScooter", "Work", "Work", "1", 2014)
_flotte("StreetScooter", "Work L", "Work L", "1", 2016)
_flotte("StreetScooter", "Work XL", "Work XL", "1", 2018)
_flotte("Tatra", "Tatra Phoenix", "Phoenix", "1", 2011)
_flotte("UAZ", "UAZ Profi", "Profi", "1", 2017)
_flotte("Unimog", "U 423", "UGE", "1", 2013)
_flotte("Unimog", "U 5023", "UHE", "1", 2013)
_flotte("Van Hool", "CX", "CX", "1", 2014)
_flotte("Van Hool", "Exqui.City", "Exqui.City", "1", 2011)
_flotte("Western Star", "47X", "47X", "1", 2021)
_flotte("Western Star", "49X", "49X", "1", 2020)
_flotte("Western Star", "5700XE", "5700XE", "1", 2014)
_flotte("Western Star", "57X", "57X", "1", 2022)
_flotte("Workhorse", "C1000", "C1000", "1", 2019)
_flotte("Workhorse", "W4 CC", "W4 CC", "1", 2023)
_flotte("Workhorse", "W56", "W56", "1", 2024)
_flotte("Workhorse", "W750", "W750", "1", 2024)
_flotte("e.GO Mobile", "e.GO Mover", "", "", 2019)
_carte("Cadillac", "Celestiq", "BEV3", "C", 2025)
_ap("UAZ", [Cible("UAZ Profi", "Profi", "1")], 2024, "https://iz.ru/1756742/2024-09-10/uaz-rasshiril-tcvetovuiu-gammu-svoikh-modelei",
    "Белый (blanc)|blanc|unie;Светло-серый (gris clair)|gris_clair|non_precisee;Тёмно-серый (gris foncé)|gris_anthracite|non_precisee",
    rem="Marché russe, gamme d'usine UAZ annoncée en septembre 2024 (Izvestia, 1prime) : 3 teintes pour le Profi, désignées par leur couleur et non par un nom commercial.")
_ap("MAN", [Cible("TGE", "")], 2024, "https://www.man.eu/ntg_media/media/content_medien/doc/bw_denmark/van_4/Kundeprisliste_april_2024.pdf",
    "Candy White|blanc|unie;Bright Orange|orange|unie;Ontario Green|vert|unie;Deep Ocean Blue|bleu_fonce|unie;Cherry Red|rouge|unie;Reflex Silver|argent|metallisee;Indium Gray|gris_anthracite|metallisee;Deep Black|noir|nacree;Starlight Blue|bleu_fonce|metallisee",
    rem="Liste de prix MAN Danemark (avril 2024) : 9 teintes standard (5 sans supplément, 4 avec supplément) ; plus de 70 teintes spéciales RAL / flotte en option, non reprises. Finitions déduites (teintes communes au VW Crafter).")
_ap("GEM", [Cible("e6", "e6", "1")], 2021, "https://www.polaris.com/en-us/news/product/polaris-launches-new-gems-with-premium-style/",
    "White|blanc|unie;Black|noir|unie;Sunset Red|rouge|non_precisee;Navy Blue|bleu_fonce|non_precisee;Titanium Metallic Gray|gris|metallisee;Bronson Rock|gris|non_precisee;Orange Rust|orange|non_precisee;Radiant Green|vert|non_precisee",
    rem="Communiqué Polaris (avril 2021) : blanc et noir, plus 6 teintes proposées en brillant ou en mat (Radiant Green en brillant seulement) ; avant 2021 : rouge, blanc, bleu ou noir (fiche 2018).")
_doc("e.GO Mobile", [Cible("e.GO Life", "")], 2021, "https://www.elektroauto-news.net/news/e-go-life-next-ab-16990-euro-auslieferung-juli",
     "Bordeauxrot Metallic|rouge_fonce|metallisee;Atlasgrau Metallic|gris|metallisee",
     "Teintes de l'édition e.GO Life Next (2021) ; la gamme comptait quatre teintes selon la presse, les deux autres ne sont pas nommées.")
_ap("Caterham", [Cible("Seven", "S3", "5")], 2023, "https://caribbean.caterhamcars.com/assets/Documents/Price-Lists/UK/S-Range-UK-Retail-V1-6-Oct-23.pdf",
    "Gravity Black|noir|unie;Exocet Red|rouge|unie;Vintage Green|vert_bouteille|unie;Firecracker Yellow|jaune|unie;"
    "Gulf Blue|bleu_clair|non_precisee;Hyper Green|vert_clair|non_precisee;Black Grey|gris_anthracite|non_precisee;Polar White|blanc|non_precisee;Ultraviolet|violet|non_precisee;Ballistic Orange|orange|non_precisee;Peppermint Green|vert_clair|non_precisee;"
    "Viper Blue|bleu|non_precisee;Dark Silver|argent|metallisee;Riviera Blue|bleu|non_precisee;Volcano Red|rouge_fonce|non_precisee;Arancio Argos|orange|non_precisee;Detonator Yellow|jaune|non_precisee;Crystaline White|blanc_nacre|non_precisee;Nardo Grey|gris|unie;Acid Green|vert_clair|non_precisee",
    rem="Tarif officiel Caterham UK (octobre 2023), gammes S et R : 4 teintes standard, 7 Premium, 9 Exclusive ; carrosserie aluminium nu ou peinture sur mesure (tout code constructeur) aussi proposées. En 2026, Poppy Red et Blacksmith remplacent Exocet Red et Gravity Black.")
_doc("Lada", [Cible("Largus", "Largus", "1")], 2025, "https://www1.ru/news/2025/03/27/avtovaz-nacal-vypusk-neobycnyx-lada-largus.html",
     "Ледниковый (Lednikovy)|blanc|unie;Кориандр (Koriandr)|marron|metallisee;Борнео (Borneo)|gris_anthracite|metallisee;Капитан (Kapitan)|bleu|metallisee;Платина (Platina)|argent|metallisee",
     "Noms d'usine AvtoVAZ : quatre teintes métallisées ajoutées au Largus en mars 2025 (www1.ru), plus le blanc Ледниковый vu chez un concessionnaire (AvtoGermes) ; palette de 2025, non valable pour les premières années.")
_doc("Moskvitch", [Cible("Moskvitch 3", "3", "1"), Cible("Moskvitch 3e", "3", "E")], 2025, "https://www.avtogermes.ru/sale/new/moskvich/seryj/",
     "Белый металлик (blanc)|blanc|metallisee;Балтийский серый (gris Baltique)|gris|non_precisee;Уральский серый (gris Oural)|gris_anthracite|non_precisee;Голубой металлик (bleu clair)|bleu_clair|metallisee;Красный (rouge)|rouge|non_precisee",
     "Désignations relevées chez un concessionnaire russe (AvtoGermes) et dans le communiqué de l'usine de septembre 2024 (blanc, gris, rouge, bleu, toit noir en option bicolore).")
_ap("Dangel", [Cible("Partner 4x4", "K9", "1")], 2025, "https://www.peugeot.fr/content/dam/peugeot/france/brochure/ct-partner.pdf",
    "Blanc Icy|blanc|unie;Gris Acier|gris|non_precisee;Bleu Libeccio|bleu|non_precisee;Noir Perla Nera|noir|non_precisee;Gris Aluminium|argent|non_precisee;Rouge Ardent|rouge|non_precisee;Bleu Impérial|bleu_fonce|non_precisee",
    rem="Tarif Peugeot Partner (septembre 2025), base du Dangel : Blanc Icy de série ; teintes de flotte (Bleu EDF, rouges RAL/pompier/poste) et teintes spéciales en plus, non reprises. Finitions non précisées (catégories du tarif mal lisibles).")
_doc("Moskvitch", [Cible("Moskvitch 6", "6", "1")], 2025, "https://www.avtogermes.ru/sale/moskvich/moskvich-6/",
     "Белый металлик (blanc)|blanc|metallisee;Серый металлик (gris)|gris|metallisee",
     "Deux désignations relevées chez un concessionnaire russe (AvtoGermes) ; palette complète non trouvée.")
_doc("Lada", [Cible("X-Ray", "X-Ray", "1"), Cible("X-Ray Cross", "X-Ray", "C")], 2019, "https://www.kolesa.ru/news/lada-xray-poluchit-originalnyj-cvet-puma-2015-11-07",
     "Пума (Puma)|gris|metallisee;Ледниковый (Lednikovy)|blanc|unie",
     "Пума : teinte d'usine présentée comme exclusive au XRAY (Kolesa.ru, 2015), couleur exacte à vérifier ; Ледниковый : blanc vu chez un concessionnaire (AvtoGermes) pour le XRAY Cross. La gamme comptait sept teintes au lancement, les autres ne sont pas nommées.")
_carte("Brabus", "800", "Mercedes-AMG 4.0 V8", "1", 2017)
_carte("Brabus", "800", "W465 G 63", "1", 2024)
_carte("Brabus", "900", "Bentley Continental GT Speed", "1", 2025)
_carte("Brabus", "900", "Lamborghini Urus SE", "1", 2026)
_carte("Brabus", "900 Rocket Edition", "W465 G 63", "1", 2026)
_carte("Brabus", "930", "AMG E Performance", "1", 2023)
_carte("Brabus", "Rocket 1000", "X290 AMG GT 63 S E Performance", "1", 2023)
_carte("Brabus", "Rocket 900", "X290 AMG GT 63 S", "1", 2021)
_carte("Shelby", "Super Snake", "S550 / S650", "1", 2017)
_ap("Opel", [Cible("Ampera-e", "Ampera-e", "1")], 2017, "https://www.edmunds.com/chevrolet/bolt-ev/2017/features-specs/",
    "Summit White|blanc|unie;Silver Ice Metallic|argent|metallisee;Nightfall Gray Metallic|gris_anthracite|metallisee;Mosaic Black Metallic|noir|metallisee;Kinetic Blue Metallic|bleu|metallisee;Arctic Blue Metallic|bleu_clair|metallisee;Cajun Red Tintcoat|rouge_fonce|tricouche;Orange Burst Metallic|orange|metallisee",
    rem="ATTENTION : teintes et noms de la Chevrolet Bolt EV 2017 (Edmunds), jumelle de l'Ampera-e produite dans la même usine ; les noms commerciaux Opel et la disponibilité de chaque teinte en Europe ne sont pas confirmés.")


# --- Revue des phases sans couleur (24/12/2026), lot 1 : communiqués constructeurs et tarifs de presse ---
_doc("Nissan Nismo", [Cible("Juke Nismo", "F15", "1")], 2013, "https://uk.nissannews.com/en-GB/releases/accessible-performance-juke-nismo-from-19-995",
     "Storm White|blanc|non_precisee;Pearl Black|noir|nacree;Blade Silver|argent|non_precisee",
     "Communiqué Nissan UK : la Juke Nismo est proposée en trois teintes (noms du marché britannique). Aux États-Unis, les mêmes trois teintes s'appellent Pearl White, Sapphire Black et Brilliant Silver (dossier de presse Nissan USA 2013).")
_doc("Nissan Nismo", [Cible("Juke Nismo", "F15", "2")], 2015, "https://europe.nissannews.com/releases/release-124829",
     "White Pearl|blanc_nacre|nacree;Black Metallic|noir|metallisee;Silver Grey|argent|non_precisee",
     "Communiqué Nissan Europe : la Juke Nismo RS est proposée en trois teintes extérieures.")
_doc("Lancia HF", [Cible("Ypsilon HF", "V5", "1")], 2025, "https://www.automoto.it/elettrico/lancia-ypsilon-hf-arriva-in-estate-280-cv-ma-l-elefantino-e-elettrico.html",
     "Bianco Quarzo|blanc|non_precisee;Arancio Lava|orange|metallisee;Nero Ardesia|noir|non_precisee",
     "Trois teintes annoncées pour les Ypsilon HF / HF Line (Automoto.it, mai 2025), toit noir en option ; Arancio Lava figure comme vernis métallisé au tarif de la HF (alVolante).")
_doc("Aiways", [Cible("U5", "MAS", "1")], 2020, "https://startupsmagazine.co.uk/?p=30238",
     "Glacier White|blanc|non_precisee;Aubergine|violet|non_precisee;Electric Blue|bleu|non_precisee",
     "Ouverture des commandes en Allemagne (2020) : Glacier White et Aubergine sur la version de base, Electric Blue en plus sur la Premium ; toit noir en option.")
_doc("Volkswagen", [Cible("XL1", "XL1", "1")], 2014, "https://carscoops.com/?p=120775",
     "Oryxweiß Perleffekt|blanc_nacre|nacree",
     "Teinte du premier XL1 livré (juin 2014). Le tarif britannique annonçait quatre teintes extérieures (What Car?), les trois autres ne sont pas nommées.")


# --- Revue des phases sans couleur (24/12/2026), lot 2 : presse et agrégateurs (noms de marché, à vérifier) ---
_doc("Isuzu", [Cible("MU-X", "RF10", "1")], 2017, "https://www.carsguide.com.au/car-reviews/isuzu-mu-x-54835",
     "Cosmic Black mica|noir|nacree;Obsidian Grey mica|gris_anthracite|nacree;Havana Brown mica|marron|nacree;Silky White pearl|blanc_nacre|nacree;Splash White|blanc|unie;Titanium Silver|argent|non_precisee",
     "Palette australienne de l'année-modèle 2017 (essai CarsGuide) : six teintes ; Havana Brown est une nouveauté 2017 (Carsales). Les autres années et marchés (Thaïlande, Inde) ont des palettes différentes.")
_doc("Li Auto", [Cible("Li L7", "L7", "1")], 2024, "https://www.zigwheels.ae/new-cars/li-auto/l7/colors",
     "Silver Metallic|argent|metallisee;Gray Metallic|gris|metallisee;Black Metallic|noir|metallisee;Panda White - Pearl|blanc_nacre|nacree;Baby Blue|bleu_clair|non_precisee;Green Special Edition|vert|speciale",
     "Liste d'un agrégateur (ZigWheels, Émirats) : six teintes. Au lancement chinois (2023), la presse cite quatre teintes de série (blanc, argent, gris, noir) et des teintes en édition spéciale.")
_doc("Li Auto", [Cible("Li L6", "L6", "1")], 2024, "https://test01cnc.carnewschina.com/?p=182462",
     "Gray|gris|non_precisee;Silver|argent|non_precisee;White|blanc|non_precisee;Black|noir|non_precisee;Green (special edition)|vert|speciale;Baby Elephant Gray (special edition)|gris_clair|speciale",
     "Désignations de presse au lancement (CarNewsChina, avril 2024) : quatre teintes de série et deux en édition spéciale ; les noms commerciaux officiels ne sont pas donnés.")
_doc("Li Auto", [Cible("Li MEGA", "MEGA", "1")], 2026, "https://carnewschina.com/?p=265528",
     "Panda White|blanc|non_precisee;Grey|gris|non_precisee;Silver|argent|non_precisee;Amethyst Grey|gris|non_precisee;Elephant Grey|gris_clair|non_precisee",
     "Palette du MEGA mis à jour (MEGA Home, septembre 2026, CarNewsChina) : cinq teintes, Amethyst Grey et Elephant Grey étant des ajouts (Gasgoo). La palette du lancement 2024 n'a pas été trouvée.")
_doc("XPeng", [Cible("G3", "G3", "1")], 2022, "https://www.xpeng.com/news/01811e505fc2811cec352c9e28ca0016",
     "Coral Green|vert|non_precisee",
     "Une seule teinte nommée : Coral Green, nouveauté du G3i restylé (communiqué XPeng, lancement en Norvège, mai 2022), avec toit blanc possible. Palette complète non trouvée.")
_doc("Great Wall", [Cible("Wey 05", "Coffee 01", "1")], 2023, "https://autoscout24.com/offers/wey-coffee-01-05-premium-electric-gasoline-grey-cd1b946a-24d7-476c-891f-75dc04c80e69",
     "Snow White Metallic|blanc|metallisee",
     "Une seule teinte relevée, sur une annonce de véhicule neuf en Allemagne (« Werks-Serienfarbe Snow White Metallic ») ; palette complète non trouvée.")


# --- Revue des phases sans couleur (24/12/2026), lot 3 : dossiers de presse constructeurs, presse et agrégateurs ---
_GAMMA_2026 = ("Bianco Quarzo|blanc|metallisee;Grigio Granito|gris|metallisee;Blu Lancia|bleu_fonce|metallisee;Nero Ardesia|noir|metallisee;"
               "Grigio Ametista|gris|metallisee;Verde Agata|vert|metallisee")
_doc("Lancia", [Cible("Gamma", "STLA M", "1")], 2026, "https://www.media.stellantis.com/uploads/it/news/nuovalanciagammaita-6ac7a8f3e7e12.pdf", _GAMMA_2026,
     "Dossier de presse Stellantis de la Nouvelle Lancia Gamma (2026) : six teintes métallisées ; toit noir (bicolore) possible avec toutes sauf Nero Ardesia.")
_doc("Lancia HF", [Cible("Gamma HF Integrale", "STLA M", "1")], 2026, "https://www.media.stellantis.com/uploads/it/news/nuovalanciagammaita-6ac7a8f3e7e12.pdf", _GAMMA_2026,
     "Dossier de presse Stellantis de la Nouvelle Lancia Gamma (2026) : six teintes métallisées, sans restriction de version indiquée ; disponibilité sur la HF Integrale à confirmer au tarif.")
_doc("Nissan Nismo", [Cible("Ariya Nismo", "FE0", "1")], 2025, "https://www.automotiveworld.com/news/ariya-nismo-a-new-reference-for-zero-emission-thrill-goes-on-sale/",
     "Gun Grey|gris_anthracite|non_precisee;Pearl Black|noir|nacree;White Pearl|blanc_nacre|nacree;NISMO Stealth Grey|gris|non_precisee",
     "Communiqué Nissan Europe (mise en vente) : quatre teintes ; White Pearl et Stealth Grey sont bicolores (toit noir). Au Japon, six teintes sont proposées (communiqué Nissan), non nommées dans les sources lues.")
_doc("Leapmotor", [Cible("B03X", "B03X", "1")], 2026, "https://paultan.org/2026/04/25/leapmotor-a10-is-the-next-new-model-for-malaysia-b-segment-ev-suv-is-called-b03x-outside-of-china/",
     "Seaweed Green|vert|non_precisee;Acorn Brown|marron|non_precisee;Berry Blue|bleu|non_precisee;Tundra Gray|gris|non_precisee;Galaxy Silver|argent|non_precisee;Morgan Pink|rose|non_precisee",
     "Noms du marché chinois (Leapmotor A10, PaulTan, avril 2026). Le B03X d'exportation est annoncé en six teintes (Stellantis), dont les noms européens ne sont pas donnés par les sources lues.")
_doc("Dacia", [Cible("Striker", "CMF-B", "1")], 2026, "https://www.automobile-propre.com/voitures/dacia-striker/",
     "Frost Green|vert|non_precisee;Cosmic Blue|bleu|non_precisee;Diamond Black|noir|non_precisee",
     "Sept teintes annoncées dès la finition Expression, dont deux inédites (Frost Green, Cosmic Blue) ; Diamond Black et un gris Schiste cités par MotorsActu. Les trois autres teintes ne sont pas nommées par les sources lues.")
_doc("Li Auto", [Cible("Li L8", "L8", "1")], 2024, "https://www.zigwheels.ae/new-cars/li-auto/l8/colors",
     "Gray Metallic|gris|metallisee;Black Metallic|noir|metallisee;Green Special Edition|vert|speciale",
     "Liste d'un agrégateur (ZigWheels, Émirats) : trois teintes seulement ; palette chinoise complète non trouvée.")
_doc("Li Auto", [Cible("Li i8", "i8", "1")], 2026, "https://english.news18a.com/news/english_283230.html",
     "Black Metallic|noir|metallisee;Silver Metallic|argent|metallisee;White Pearl|blanc_nacre|nacree;Xiao Xiang Gray (special edition)|gris|speciale;Elephant Grey (special edition)|gris_clair|speciale;Sky Blue (special edition)|bleu_clair|speciale",
     "Quatre premières teintes : annonce de la version propulsion grande autonomie (août 2026). Elephant Grey et Sky Blue : éditions spéciales en option sur la fiche de configuration du lancement (2025).")


# --- Revue des phases sans couleur (24/12/2026), lot 4 : presse (lancements) ; utilitaire léger en entrée générique ---
_doc("Li Auto", [Cible("Li ONE", "ONE", "1")], 2021, "https://pandaily.com/?p=51698",
     "Black|noir|non_precisee;White|blanc|non_precisee;Silver|argent|non_precisee;Grey|gris|non_precisee;Baby Blue (special edition)|bleu_clair|speciale;Deep Green (special edition)|vert_bouteille|speciale;Tech Blue (special edition)|bleu|speciale",
     "Li ONE 2021 (lancement du 25 mai 2021) : sept teintes ; noir, blanc, argent et gris de série (désignations génériques de presse), Baby Blue, Deep Green et Tech Blue en éditions spéciales payantes (Gasgoo). Palette des millésimes 2019-2020 non trouvée.")
_doc("Dacia", [Cible("Logan", "LJI", "2")], 2026, "https://www.actu-automobile.com/?p=139691",
     "Amber Yellow|jaune|non_precisee;Sandstone|beige|non_precisee",
     "Deux nouvelles teintes de la Logan restylée 2026 (Actu-Automobile ; « Jaune Ambre » et Sandstone chez MotorsActu). Le reste de la palette n'est pas nommé par les sources lues.")
_flotte("Ligier", "Pulse 4", "Pulse", "1", 2012)


# --- Revue des phases sans couleur (24/12/2026), lot 5 (2000-2009) : vendeur de retouche (codes), presse, communiqués ---
_at("Shelby", [Cible("GT500", "S197", "1")], 2007, _AT.format("ford", 2007, "shelby-gt500"),
    "Ebony|12;Silver Metallic|9Z;Colorado Red|C0;Redfire Metallic|G2;Alloy Pearl Metallic|G5;Vista Blue Metallic|G9;Hi Performance White|HP;"
    "Sangria Red Metallic|JV;Windveil Blue Metallic|P3;Tungsten Gray Metallic|T8;Satin Silver Metallic|TL;Valencia|U3;Vapor Silver Metallic|ZY")
_at("Lincoln", [Cible("Blackwood", "Blackwood", "1")], 2002, _AT.format("lincoln", 2002, "blackwood"),
    "Arizona Beige Metallic|AQ;Dark Shadow Gray Metallic|CX;Vermilion Red|E4;Toreador Red Metallic|FL;True Blue Metallic|L2;Highland Green Metallic|PX;"
    "Estate Green Metallic|ST;Ebony|UA;Blackout|YGY;Silver Metallic|YN;Oxford White|YZ")
_at("Lotus Exige", [Cible("Exige", "S2", "1")], 2007, _AT.format("lotus", 2007, "exige"),
    "Magnetic Blue Metallic|B100;Nightfall Blue Metallic|B105;Graphite Grey Mica|B108;Aspen White Mica|B113;Solar Yellow Pearl|B114;Arctic Silver Metallic|B115;"
    "Canyon Red Pearl|B117;Storm Titanium Metallic|B121;Phantom Black|B123;Chrome Orange Pearl|B25;Racing Green Metallic|B86;Starlight Black Metallic|B93;Ardent Red|B94")
_at("Cadillac", [Cible("BLS", "Epsilon", "1")], 2006, "https://automotivetouchup.com/touch-up-paint/cadillac/2006/bls",
    "Black|170;Silver Metallic|268;Titan Grey Metallic|279;Nocturne Blue Metallic|290;Amethyst Mica|302")
_doc("Tata", [Cible("Nano", "Nano", "1")], 2009, "https://www.cartrade.com/news/the-nano-attractions-110924.html",
     "Racing Red|rouge|non_precisee;Ivory White|blanc|non_precisee;Summer Blue|bleu|non_precisee;Sunshine Yellow|jaune|non_precisee;Champagne Gold|or|non_precisee;Lunar Silver|argent|non_precisee",
     "Palette de lancement (2009, CarTrade) : six teintes ; version de base en Racing Red, Ivory White et Summer Blue seulement, LX en Sunshine Yellow, Champagne Gold et Lunar Silver.")
_doc("Tata", [Cible("Nano", "Nano", "1")], 2012, "https://carblogindia.com/?p=8991",
     "Pearl White|blanc_nacre|nacree;Rouge Red|rouge|non_precisee;Aqua Blue|bleu_clair|non_precisee;Neon Rush|autre|non_precisee;Serene White|blanc|non_precisee;Meteor Silver|argent|non_precisee;Mojito Green|vert_clair|non_precisee;Papaya Orange|orange|non_precisee",
     "Nano 2012 : dix teintes dont huit nouvelles (CarBlogIndia, CarWale) ; Sunshine Yellow et Champagne Gold sont reconduites. Teinte de « Neon Rush » non déduite du nom.")
_doc("Honda Type R", [Cible("Civic Type R", "EP3", "1")], 2005, "https://www.evo.co.uk/honda/civic-type-r/6254/honda-civic-type-r-ep3-review-history-and-specs",
     "Milano Red|rouge|non_precisee;Nighthawk Black|noir|non_precisee;Cosmic Grey|gris|non_precisee;Satin Silver|argent|non_precisee",
     "Teintes de la Premier Edition britannique de 2005 (evo). Le Championship White n'était proposé que sur la version japonaise. Palette année par année non trouvée.")
_doc("Honda Type R", [Cible("Civic Type R", "FN2", "1")], 2009, "https://global.honda/en/newsroom/news/2009/4091105eng-civic/image_download.html",
     "Milano Red|rouge|non_precisee;Alabaster Silver Metallic|argent|metallisee;Championship White|blanc|non_precisee",
     "Trois teintes nommées dans les légendes des photos officielles Honda de la Civic Type R Euro (2009, version importée au Japon) ; palette européenne complète non trouvée.")


# --- Revue des phases sans couleur (24/12/2026), lot 6 : vendeur de retouche (codes) et site HSV (pages « classics ») ---
_at("Mazda Speed", [Cible("Mazda6 MPS", "GG", "1")], 2006, _AT.format("mazda", 2006, "mazdaspeed6"),
    "Black Mica|16W;Whitewater Pearl|25D;Velocity Red Mica|27A;Black Cherry Mica|28W;Titanium Gray II Metallic|29Y;Liquid Platinum Metallic|30S")
_at("Mercedes-Benz", [Cible("Viano", "W639", "1")], 2005, _AT.format("mercedes-benz", 2005, "viano"),
    "Obsidian Black Metallic|002;Arktikweiss|147;Carbon Black Metallic|154;Jasper Blue Metallic|345;Flint Gray Metallic|368;Atlantisblau|373;Dunkelviolett|513;"
    "Blau|5329;Feuerrot|534;Amber Red Metallic|548;Velvetrot|583;Magma Red|586;Mars Red|590;Calipsorot|634;Pebble Gray|701;Cubanitsilber Metallic|723;"
    "Luganograu Metallic|735;Brillantsilber Metallic|744;Aquagruen|830")
_doc("Holden", [Cible("HSV Clubsport", "VT - VY", "1")], 2003, "https://www.hsv.com.au/classics/see/VY2/Clubsport",
     "Heron White|blanc|non_precisee;Phantom|noir|non_precisee;Quicksilver|argent|non_precisee;Sting Red|rouge|non_precisee;Vesper Blue|bleu|non_precisee;HSV Racing Green|vert_bouteille|speciale;HSV Ultra Violet|violet|speciale",
     "Site HSV, fiche de la ClubSport VY Série 2 (2003) : cinq teintes de série et deux teintes propres à HSV. Palette de la seule série VY 2 ; les séries VT, VX et VY 1 ne sont pas couvertes.")
_doc("Holden", [Cible("HSV GTS", "VT - VY", "1")], 2003, "https://www.hsv.com.au/classics/see/VY2/GTS",
     "Phantom Black|noir|non_precisee;Sting Red|rouge|non_precisee;HSV Racing Green|vert_bouteille|speciale;HSV Ultra Violet|violet|speciale",
     "Site HSV, fiche de la GTS VY Série 2 (2003) : deux teintes de série et deux teintes propres à HSV. Les séries VT, VX et VY 1 ne sont pas couvertes.")
_doc("Holden", [Cible("HSV GTS", "VP - VS", "1")], 1994, "https://www.hsv.com.au/classics/see/VR/GTS",
     "Sherbrooke Green|vert|non_precisee;Diablo Red|rouge|non_precisee;Alaskan White|blanc|non_precisee",
     "Site HSV, fiche de la GTS VR (1994) : trois teintes de carrosserie. Les séries VP et VS ne sont pas couvertes.")


# --- Revue des phases sans couleur (24/12/2026), lot 7 : site HSV (pages « classics ») et vendeur de retouche (codes) ---
_doc("Holden", [Cible("HSV Clubsport", "VZ", "1")], 2005, "https://www.hsv.com.au/classics/see/vz/clubsport/",
     "Heron White|blanc|non_precisee;Sting Red|rouge|non_precisee;Devil Yellow|jaune|non_precisee;Phantom|noir|non_precisee;Fusion|autre|non_precisee;Glaze|autre|non_precisee;Impulse|autre|non_precisee;Odyssey|autre|non_precisee;Turismo|autre|non_precisee;Quicksilver|argent|non_precisee",
     "Site HSV, fiche de la ClubSport VZ : dix teintes (unies, métallisées ou mica, sans précision par teinte). Teinte de Fusion, Glaze, Impulse, Odyssey et Turismo non déduite du nom.")
_doc("Holden", [Cible("HSV Clubsport", "VN - VS", "1")], 1996, "https://hsv.com.au/classics/?Model=Clubsport&Series=VS",
     "Cherry Black|noir|non_precisee;Silver Mink|argent|non_precisee",
     "Site HSV, fiche de la ClubSport VS : deux teintes introduites avec la série VS ; le reste de la palette n'est pas nommé (la VN reprenait toutes les teintes Holden après un premier lot en Asteroid Silver).")
_at("Mercedes-AMG", [Cible("CLS 55", "C219", "1")], 2006, _AT.format("mercedes-benz", 2006, "cls-class"),
    "Obsidian Black Metallic|002;Mystic White Pearl|038;Designo Mauritiusblau Metallic|039;Chablis Metallic|043;Designo Platinum Black Metallic|046;Black Opal Metallic|189;"
    "Designo Black Metallic|25;Designo Silber Metallic|29;Jade Green Metallic|300;Designo Chromaflair Metallic|31;Mystic Blue Pearl|32;Designo Mocha Black Metallic|33;"
    "Varicolor III Metallic|34;Capri Blue Metallic|359;Cashmere Metallic|36;Flint Gray Metallic|368;Designo Mystic Red Metallic|37;Deep Black|40;Designo Graphite Green Metallic|41;"
    "Designo Bronze Metallic|42;Storm Red Metallic|541;Barolo Red Metallic|544;Bordeaux Red Metallic|567;Jupiterrot|589;Mars Red|590;Arctic White|650;Desert Silver Metallic|693;"
    "Cubanitsilber Metallic|723;Brilliant Silver Metallic|744;Granite Gray Metallic|747;Steel Gray Metallic|755;Iridium Silver Metallic|775;Alabaster White|780;"
    "Manganitgrau Metallic Matte|795;Andraditgruen Metallic|816;Indiumgrau Metallic|963;Alaska White|9780")


# --- Revue des phases sans couleur (24/12/2026), lot 8 : 1980-1999 (vendeur de retouche avec codes, Nissan Heritage, presse) ---
_at("Oldsmobile", [Cible("98", "C-body (1991)", "1")], 1992, _AT.format("oldsmobile", 1992, "98-regency"),
    "Bright White|16;Dark Green Gray Metallic|18;Light Sapphire Metallic|22;Black Sapphire Metallic|28;White|40;Black|41;"
    "Light Beige Metallic|57;Medium Garnet Red Metallic|72;Dark Garnet Metallic|76;Rootbeer Metallic|9799")
# Golf Mk1 phase 3 (1983-1993) = Cabriolet : page « 1990 Volkswagen Cabriolet » du vendeur (marché US).
_at("Volkswagen", [Cible("Golf", "Mk1", "3")], 1990, _AT.format("volkswagen", 1990, "cabriolet"),
    "Schwarz|A1;Green Pearl|C6V;Nuggetgelb|K1B;Inca Blue Metallic|K5T;Mangrovengruen Metallic|K6P")
_doc("Nissan", [Cible("Figaro", "FK10", "1")], 1991, "https://www.nissan-global.com/EN/HERITAGE_COLLECTION/483_figaro.html",
     "Emerald Green|vert|non_precisee;Pale Aqua|bleu_clair|non_precisee;Lapis Grey|gris|non_precisee;Topaz Mist|beige|non_precisee",
     "Nissan Heritage Collection : quatre teintes de carrosserie, toit blanc. Noms complets d'après le Figaro Owners Club.")
_doc("Jaguar", [Cible("XJ220", "XJ220", "1")], 1993, "https://supercarnostalgia.com/blog/jaguar-xj220",
     "Spa Silver|argent|non_precisee;Le Mans Blue|bleu_fonce|non_precisee;Silverstone Green|vert|non_precisee;Monza Red|rouge|non_precisee;Daytona Black|noir|non_precisee",
     "Presse spécialisée : cinq teintes extérieures proposées sur la XJ220 de série.")


# --- Revue des phases sans couleur (24/12/2026), lot 9 : 1980-1999 (vendeurs de retouche, importateur spécialisé, agrégateur) ---
# Feroza F300 = « Daihatsu Rocky » sur le marché US (page 1990 du vendeur).
_at("Daihatsu", [Cible("Feroza", "F300", "1")], 1990, _AT.format("daihatsu", 1990, "rocky"),
    "White|045;Gray Metallic|168;Black|202;Red|3E7;Red Mica|3H1;Black Metallic|6A5;Dark Blue Metallic|8G4;Green|G05")
# Santana B2 = « Volkswagen Quantum » sur le marché US (liste 1984 de PaintScratch, codes en remarque).
_doc("Volkswagen", [Cible("Santana", "B2", "1")], 1984, "https://www.paintscratch.com/touch_up_paint/Volkswagen/Quantum.html",
     "Gambia Red|rouge|non_precisee;Stratos Blue Metallic|bleu|metallisee;Bronze Gray Metallic|gris|metallisee;Nevada Beige|beige|non_precisee;"
     "Umbra Brown Metallic|marron|metallisee;Port Rose Metallic|rose|metallisee;Oceanic Blue Metallic|bleu|metallisee;"
     "Zermatt Silver Metallic|argent|metallisee;Meteor Metallic|autre|metallisee",
     "Vendeur de retouche, Volkswagen Quantum 1984 (nom américain de la Santana, marché US). Codes : LA3B, LA5Z, LA8Y, LA1N, LB8V, LY4Y, LY6V, LY7Y, LY7Z.")
_doc("Honda", [Cible("Beat", "PP1", "1")], 1992, "https://www.pakwheels.com/new-cars/honda/beat/pp1",
     "Festival Red|rouge|non_precisee;Crete White|blanc|non_precisee;Carnival Yellow|jaune|non_precisee;Blade Silver Metallic|argent|metallisee;"
     "Aztec Green Pearl|vert|nacree;Captiva Blue Pearl|bleu|nacree;Everglade Green Metallic|vert|metallisee",
     "Agrégateur : quatre teintes de base. Aztec Green Pearl (Version F, 1992), Captiva Blue Pearl (Version C, 1992) et Everglade Green Metallic (Version Z, 1993) : séries limitées, d'après Wikipédia.")
# Skyline : palettes documentées pour la seule GT-R.
_doc("Nissan", [Cible("Skyline", "R32", "1", variantes="GT-R")], 1992,
     "https://www.importavehicle.com/blog/colors-paint-codes-what-paint-colors-were-original-on-nissan-skyline-gt-r-r32",
     "Gun Grey Metallic|gris_anthracite|metallisee;Jet Silver Metallic|argent|metallisee;Spark Silver Metallic|argent|metallisee;Dark Blue Pearl|bleu_fonce|nacree;"
     "Crystal White|blanc|non_precisee;Red Pearl Metallic|rouge|nacree;Black Pearl Metallic|noir|nacree;Greyish Blue Pearl|bleu|nacree",
     "Importateur spécialisé, Skyline GT-R R32 : huit teintes. Codes : KH2, KG1, KL0, TH1, 326, AH3, 732, BL0 (Greyish Blue Pearl sur commande spéciale).")
_doc("Nissan", [Cible("Skyline", "R34", "1", variantes="GT-R")], 2000,
     "https://www.importavehicle.com/blog/nissan-skyline-gt-r-r34-buyers-guide-1999-2002",
     "Bayside Blue|bleu|non_precisee;White|blanc|non_precisee;Sonic Silver|argent|non_precisee;Athlete Silver|argent|non_precisee;Black Pearl|noir|nacree;"
     "Active Red|rouge|non_precisee;Lightning Yellow|jaune|non_precisee;Midnight Purple II|violet|non_precisee;Midnight Purple III|violet|non_precisee",
     "Importateur spécialisé, Skyline GT-R R34. Codes : TV2, QM1, KR4, KV2, GV1, AR2, EV1, LV4, LX0. Midnight Purple II et III : séries limitées.")


# --- Revue des phases sans couleur (24/12/2026), lot 10 : 1980-1999 (vendeurs de retouche, modèles vendus sous un autre nom aux USA) ---
_at("Daihatsu", [Cible("Charade", "G11", "1")], 1986, _AT.format("daihatsu", 1986, "charade"),
    "Beige Metallic|5T03;White|5W05;Dark Blue Metallic|8B4;Daihatsu Red|R06;Gun Metallic|S04")
# Page « Mazda Xedos » 1994 du vendeur : gamme Xedos sans distinction 6 / 9.
_at("Mazda", [Cible("Xedos 6", "CA", "1")], 1994, _AT.format("mazda", 1994, "xedos"),
    "Silver Stone Metallic|11V;Brilliant Black|24S;Champagne Silver Mica|30V;Caribbean Blue Metallic|4Y;Coral Silver Mica|F6")
# Space Runner N10 = « Mitsubishi Expo LRV » aux USA ; la page « Expo » 1992 couvre Expo et Expo LRV.
_at("Mitsubishi", [Cible("Space Runner", "N10", "1")], 1992, _AT.format("mitsubishi", 1992, "expo"),
    "Barbados Blue Metallic|B42;Somerset Blue Metallic|B45;Acapulco Green|B60;Light Sierra Silver Metallic|BV;Summit White|CZ;Norfolk Green|G49;"
    "Ascot Silver Metallic|H84;Mojave Brown Metallic|NG;Baja Red|PT;Morocco Red Mica|QW;Nairobi Beige Metallic|S22;Albany Black Mica|X02;Lamp Black|X63;Sable Black|X94")
_doc("Nissan", [Cible("Bluebird", "T12", "1")], 1987, "https://www.paintscratch.com/touch_up_paint/Nissan/1987-Nissan-Stanza.html",
     "Blue Mist Metallic|bleu_clair|metallisee;Light Pewter Metallic|gris_clair|metallisee;Beige Metallic|beige|metallisee;Dark Blue Metallic|bleu_fonce|metallisee;"
     "Super White|blanc|non_precisee;Dark Red Metallic|rouge_fonce|metallisee;Dark Pewter Metallic|gris|metallisee;Mauve Brown Metallic|marron|metallisee;"
     "Dark Green Metallic|vert_bouteille|metallisee;Blue Sage Metallic|bleu|metallisee;Sienna Brown Metallic|marron|metallisee",
     "Vendeur de retouche, Nissan Stanza 1987 (nom américain supposé de la Bluebird T12, marché US). Codes : 106, 210, 225, 232, 326, 329, 418, 420, 423, 514, 733.")
_doc("Suzuki", [Cible("Swift", "SA", "1")], 1986, "https://www.paintscratch.com/touch_up_paint/Chevrolet/1986-Chevrolet-Sprint.html",
     "Red|rouge|non_precisee;White|blanc|non_precisee;Crystal Silver Metallic|argent|metallisee;Light Brown Metallic|marron|metallisee;Medium Royal Blue Metallic|bleu|metallisee",
     "Vendeur de retouche, Chevrolet Sprint 1986 (nom américain supposé de la Swift SA, marché US). Codes : 16V, 17A, 18J, 19R, 39Z.")


# --- Revue des phases sans couleur (24/12/2026), lot 11 : 1980-1999 (vendeurs de retouche, pages des modèles) ---
_at("Mazda", [Cible("Mazda 121", "DB", "1")], 1993, _AT.format("mazda", 1993, "121"),
    "Hunter Green Mica|5S;Aege Blue|GW;Blaze Red|SQ;Clear White|UF;Canarian Blue Metallic|Z2")
_at("Mazda", [Cible("Mazda 121", "JASM", "1")], 1998, _AT.format("mazda", 1998, "121"),
    "Pepper Red Mica|1;Tourmallard Green Metallic|17U;Wistaria Purple Mica|1V;Pacific Green Metallic|2;Innocent Blue Mica|20P;Melina Blue Metallic|21Y;"
    "Maya Green Metallic|4S;Hunter Green Mica|5S;Diamond White|A2C;Radiant Red|A2D;Thistle Metallic|EW;State Blue Metallic|F;Light Nordic Green Metallic|IW;"
    "Laser Red Metallic|NX;Grace Green Mica|P6;Bright Blue|QS;Nouveau Red Metallic|XS")
_doc("Mazda", [Cible("Premacy", "CP", "1")], 2000, "https://www.paintscratch.com/touch_up_paint/Mazda/2000-Mazda-Premacy.html",
     "Classic Red|rouge|non_precisee;Chaste White|blanc|non_precisee;Black Pearl|noir|nacree;Highlight Silver Metallic|argent|metallisee;Grace Green Pearl|vert|nacree;"
     "Champagne Silver Pearl|argent|nacree;Seychelles Metallic|autre|metallisee;Black|noir|non_precisee",
     "Vendeur de retouche, Mazda Premacy 2000 : 8 des 10 teintes annoncées lues. Codes : SU, PT, 16W, 18G, 18J, 4F, 20Q, 20Y.")
# Page « Charade » 1998 du vendeur : liste très large (catalogue Daihatsu), un nom par code.
_at("Daihatsu", [Cible("Charade", "G200", "1")], 1998, _AT.format("daihatsu", 1998, "charade"),
    "Black|202;Yellow|5Y03;Black Metallic|6A5;Grayish Green Metallic|6M3;Dark Blue Metallic|8B4;Light Blue Metallic|B16;Dark Blue|B17;Light Blue Metallic|B20;"
    "Turquoise Metallic|B21;Blue Mica|B23;Peacock Blue Metallic|B30;Deep Turquoise Metallic|B36;Purplish Blue Mica|B38;Dark Blue Mica Metallic|B40;Dark Blue Metallic|B42;"
    "Sea Sapphire Blue Mica Metallic|B44;Green|G07;Green Metallic|G08;Light Turquoise Metallic|G16;Bright Jade Metallic|G23;Jade Green Metallic|G31;Black Mica|N05;"
    "Silver Metallic|NK2;Maple Red Metallic|NK6;Daihatsu Red|R06;Pure Red|R19;Maple Red Mica Metallic|R27;Gun Metallic|S04;Grey Graphite Mica|S11;Silver Metallic|S12;"
    "Greenish Gray Mica|S14;Purplish Silver Metallic|S18;Beige Metallic|T03;Gold Metallic|T09;Charade White|W05;White|W09;White Pearl|W16;Yellow|Y04")
_at("Nissan", [Cible("Patrol", "Y60", "1")], 1992, _AT.format("nissan", 1992, "patrol"),
    "Mint White|002;Super White|326;Dark Gray Metallic|463;Vail White|531;Silver Frost Metallic|549;Champagne Pearl|656;Aztec Red|AG2;Cherry Red Pearl|AH3;"
    "Light Brown Metallic|CK0;Safari Green Metallic|DH6;Black Emerald Metallic|DJ2;Dark Green Metallic|DK1;Blue Green|DK6;Grayish Green Pearl|DL0;Black|G05;"
    "Blue Silver Metallic|KG1;Charcoal Pearl|KH2;Black Obsidian|KH3;Beige Pearl|KJ1;Dark Sapphire Blue Pearl|TH1;Black Metallic|Z11")


# --- Revue des phases sans couleur (24/12/2026), lot 12 : 1980-1999 (vendeur de retouche, pages des modèles) ---
_at("Nissan", [Cible("Patrol", "160", "1")], 1985, _AT.format("nissan", 1985, "patrol"),
    "Mint White|002;Light Pewter Metallic|210;Super White|326;Thunder Black|505;Vail White|531")
_at("Nissan", [Cible("Almera", "N15", "1")], 1998, _AT.format("nissan", 1998, "almera"),
    "Black Pearl Metallic|21A;Super White|326;Orange|419;Active Red|AJ4;Classic Red|AR2;Red Metallic|AT4;Dark Blue|BN6;Blue Metallic|BP0;Ocean Blue Pearl Metallic II|BS2;"
    "Harbor Blue Metallic|BS3;Blue Pearl Metallic|BS7;Blue Metallic|BT3;Intense Blue Metallic|BV4;Green Metallic|DP1;Green Iron Oxide Pearl|DS2;Medium Yellow|ES3;"
    "Beige Metallic|EV0;Yellow Green|JP1;Yellowish Green Metallic|JT3;Blue Silver Metallic|KG1;Black Obsidian|KH3;Anthracite Gray Metallic|KK0;Platinum Metallic|KL0;"
    "Gray Metallic|KR2;Dark Gray Metallic|KT4;Cloud White|QM1;Aspen White Pearl|WK0;Black Metallic|Z11")
_at("Mitsubishi", [Cible("Space Wagon", "D00", "1")], 1988, _AT.format("mitsubishi", 1988, "space-wagon"),
    "Dark Blue|AC10757;Light Blue|AC10826;Fargo Brown Metallic|CJ;Sophia White|CZ;Arctic Blue Metallic|FS;Ascot Silver Metallic|H84")
_at("Mitsubishi", [Cible("Lancer", "CB/CD", "1")], 1994, _AT.format("mitsubishi", 1994, "lancer"),
    "Dark Blue|AC10757;Sant-Amor Green Metallic|AR;Monaco Red|BA;Emerald Green Pearl|BL;Marble White|CS;Sophia White|CZ;Baltic Blue Metallic|FJ;Arctic Blue Metallic|FS;"
    "Brisbane Green Mica|GC;Springs Silver Metallic|H81;Ascot Silver Metallic|H84;Sandstone Gray Metallic|H89;Palermo Gray Metallic|L83;Astoria Green Metallic|LA;"
    "Coronado Silver Metallic|ME;Ivory Coast Orange|O81;Aruba Red Mica|PMC;Baja Red|PT;Kalapana Black|PX8;Bordeaux Red Metallic|PY;Morocco Red Metallic|QW;Pamir Red|R42;"
    "Cosmos Black Pearl|SM;Balboa Blue Mica|T88;Lamp Black|X63;Cairo Yellow Mica|Y96")


# --- Revue des phases sans couleur (24/12/2026), lot 13 : marques européennes 1980-1999 (vendeur de retouche) ---
_at("Fiat", [Cible("Punto", "176", "1")], 1996, _AT.format("fiat", 1996, "punto"),
    "Rosso Bright Metallic|132;Bordeaux Metallic|139;Rosso Alpino|178;Bianco Freddo|210;Giallo Exploit Metallic|237;Bianco Banchisa|249;Giallo Ginestra|258;"
    "Verde Stelvio|312B;Verde Champion Metallic|329A;Green Valley Metallic|350;Verde Leonardo Metallic|384A;Blue Midnight Metallic|426A;Blue Capri|451A;Blue Sprint|462A;"
    "Black Metallic|5DP;Preto Etna|601;Grigio Trend Metallic|645;Grigio Steel Metallic|647;Grigio Carbon Metallic|653;Nero Seta Metallic|803A")


# --- Revue des phases sans couleur (24/12/2026), lot 15 : reste de 2000-2009 (constructeur, presse) ---
_doc("Koenigsegg", [Cible("CCXR Trevita", "CCX", "1")], 2010, "https://www.koenigsegg.com/model/ccxr-trevita",
     "Koenigsegg Proprietary Diamond Weave|blanc|speciale",
     "Site Koenigsegg : carrosserie en carbone apparent blanc argenté (fibres enrobées), finition unique de la Trevita.")
_doc("Lotus", [Cible("2-Eleven", "2-Eleven", "1")], 2007, "https://www.autocar.co.uk/car-news/motor-shows/lotus-track-day-car-here-last",
     "Launch Edition|autre|speciale",
     "Presse : au lancement, seule la livrée Launch Edition tricolore Lotus Sport (noir, jaune, argent d'après une annonce) ; palette Lotus complète proposée ensuite, non détaillée ici.")
_doc("Holden", [Cible("Caprice", "WM", "1")], 2011, "https://www.goauto.com.au/research-cars-by-brand/holden/caprice/range.html",
     "Alto Grey|gris|non_precisee;Mirage Glow|beige|non_precisee;Sizzle|rouge|metallisee",
     "GoAuto : trois teintes nouvelles de la WM Series II (2010) sur sept au total ; les quatre autres ne sont pas nommées.")
_LADA_2011 = ("Белое облако|blanc|non_precisee;Кварц|gris|non_precisee;Снежная королева|argent|non_precisee;"
              "Сочи|turquoise|non_precisee;Портвейн|rouge_fonce|non_precisee")
for _m, _g in (("Priora", "Priora"), ("Kalina", "Kalina")):
    _doc("Lada", [Cible(_m, _g, "1")], 2011, "https://www.e1.ru/text/auto/2011/07/11/53808121/", _LADA_2011,
         "Presse russe (juillet 2011) : teintes appliquées à tous les modèles Lada, liste lue incomplète ; nouvelles teintes métallisées non nommées ici.")


# --- Revue des phases sans couleur (24/12/2026), lot 16 : Lotus 340R, Holden HZ (presse) ---
_doc("Lotus", [Cible("340R", "340R", "1")], 2000, "https://www.topspeed.com//cars/lotus/2000-lotus-340r-ar173326.html",
     "Silver and Black|argent|metallisee",
     "Presse : les 340 exemplaires sont sortis dans la même livrée bicolore argent et noir (seule option de teinte).")
_doc("Holden", [Cible("Kingswood", "HZ", "1")], 1978, "https://carsguide.com.au/holden/hz",
     "Ashley Grey|gris|non_precisee;Atlantis Blue|bleu|non_precisee;Aztec Silver|argent|non_precisee",
     "CarsGuide, teintes de la Holden HZ : début de liste seulement (trois noms lus).")


# --- Revue des phases sans couleur (24/12/2026), lot 17 : Jensen (Jensen Museum), Dacia Solenza (partiel) ---
_JENSEN_URL = "https://www.jensenmuseum.org/jensen-paint-codes-1967-1976/"
_JENSEN_AV73 = (
    "Beluga|autre|non_precisee;Berkley Brown|marron|non_precisee;Black|noir|non_precisee;Brazilia|autre|non_precisee;"
    "California Sage|vert|non_precisee;Cassis|violet|non_precisee;Cerise|rouge|non_precisee;Charcoal|gris_anthracite|non_precisee;"
    "Claret|rouge_fonce|non_precisee;Colorado Yellow|jaune|non_precisee;Conifer Green|vert|non_precisee;Crimson|rouge|non_precisee;"
    "Crystal Blue|bleu|non_precisee;Fawn|beige|non_precisee;Flag Red|rouge|non_precisee;Frisco Blue|bleu|non_precisee;"
    "Garnet|rouge_fonce|non_precisee;Mango|orange|non_precisee;Metallic Fawn|beige|metallisee;Metallic Peat|marron|metallisee;"
    "Metallic Quartz|autre|metallisee;Mist Grey|gris|non_precisee;Moorland Peat|marron|non_precisee;Mustard|jaune|non_precisee;"
    "Nugget Gold|or|non_precisee;Oakland Green|vert|non_precisee;Pimpernel|autre|non_precisee;Pistachio|vert_clair|non_precisee;"
    "Positano Yellow|jaune|non_precisee;Quartz|autre|non_precisee;Reef Blue|bleu|non_precisee;Regal Red|rouge|non_precisee;"
    "Royal Blue|bleu|non_precisee;Royal Flag Blue|bleu|non_precisee;Seychelles Blue|bleu|non_precisee;Silver Grey|argent|non_precisee;"
    "Spring Gold|or|non_precisee;Stratosphere Blue|bleu|non_precisee;Tangerine|orange|non_precisee;Thunder Grey|gris|non_precisee;"
    "White|blanc|non_precisee;Yellow|jaune|non_precisee;Yellow Gold|or|non_precisee")
_JENSEN_AP73 = (
    "Aruba Red|rouge|non_precisee;Black|noir|non_precisee;Blue Pacific|bleu|non_precisee;Brienz Blue|bleu|non_precisee;"
    "Buttercup Yellow|jaune|non_precisee;Cerise|rouge|non_precisee;Cheviot Brown|marron|non_precisee;Copper|bronze|non_precisee;"
    "Cricket White|blanc|non_precisee;Havana|marron|non_precisee;Malaga Blue|bleu|non_precisee;Moss Green|vert|non_precisee;"
    "Mustard|jaune|non_precisee;Nevis Blue|bleu|non_precisee;Oakland Green|vert|non_precisee;Oatmeal|beige|non_precisee;"
    "Old English White|blanc|non_precisee;Pacific Blue|bleu|non_precisee;Pine Green|vert|non_precisee;Red (Carmine)|rouge|non_precisee;"
    "Royal Blue|bleu|non_precisee;Saba Blue|bleu|non_precisee;Saturn Gold|or|non_precisee;Sebring Silver|argent|non_precisee;"
    "Silver Grey|argent|non_precisee;Tangerine|orange|non_precisee;White|blanc|non_precisee;Yellow|jaune|non_precisee")
_JENSEN_REM = "Jensen Museum, teintes standard Jensen Motors 1967-1976 (tableau commun FF / Interceptor / Healey, {}) ; codes I.C.I. / Carrs sur la page."
_doc("Jensen", [Cible("Interceptor", "Interceptor", "1"), Cible("FF", "FF", "1")], 1970, _JENSEN_URL, _JENSEN_AV73, _JENSEN_REM.format("avant 1973"))
_doc("Jensen", [Cible("Interceptor", "Interceptor", "1")], 1974, _JENSEN_URL, _JENSEN_AP73, _JENSEN_REM.format("après 1973"))
_doc("Jensen", [Cible("Jensen-Healey", "Jensen-Healey", "1")], 1972, _JENSEN_URL, _JENSEN_AV73, _JENSEN_REM.format("avant 1973"))
_doc("Jensen", [Cible("Jensen-Healey", "Jensen-Healey", "1")], 1974, _JENSEN_URL, _JENSEN_AP73, _JENSEN_REM.format("après 1973"))
_doc("Dacia", [Cible("Solenza", "SupeRNova", "1", variantes="Solenza")], 2004, "https://touchuppaintfactory.co.uk/pages/dacia-solenza",
     "Alb Artika White|blanc|non_precisee;Rosu Toreador Pearl|rouge|nacree;Bleu Marine|bleu_fonce|non_precisee;Verde Ceylan Met|vert|metallisee",
     "Vendeur de retouche (page Dacia Solenza) : quatre premières teintes seulement, la suite n'était pas affichée.")
