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
