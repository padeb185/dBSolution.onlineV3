# -*- coding: utf-8 -*-
"""
Boîtes de vitesses déduites des véhicules du référentiel (voiture_modele/data/modeles.py),
sur le même principe que les moteurs : chaque ligne modèle › génération › phase › variante
reçoit une ou plusieurs boîtes, et le catalogue correspondant est généré.

    BOITES_AUTO   = {"Fabricant": [boîtes au format BOITES]}   (fusionné dans create_boite_vitesse)
    boites_de(marque, ligne) -> [(fabricant, nom_du_type), ...]  (utilisé par populate_voitures)

Priorité :
  1. clé explicite "boites" dans la ligne de données : [("Fabricant", "Nom"), ...]
     (la boîte doit alors exister dans BOITES ou BOITES_AUTO) ;
  2. règles par motorisation (électrique → réducteur, hybride Toyota/Honda → e-CVT, …),
     par catégorie (monoplace, rallye, course, poids lourd), par marque et par époque.

Le fabricant est la marque du véhicule (comme le motoriste des moteurs) ; les noms reprennent
ceux de data/boites.py quand ils existent (ex. Porsche « 915 », « G50 », « PDK Gen2 »).
Les attributions et caractéristiques (huile, quantité, intervalle) sont INDICATIVES :
à corriger dans l'application pour un véhicule précis.
"""
import re
from functools import lru_cache

from voiture.voiture_modele.data.modeles import MODELES
from voiture.voiture_moteur.data.moteurs import MOTEURS
from voiture.voiture_boite.data.references import REFERENCES, raffiner

# ---------------------------------------------------------------------------
# Familles de marques
# ---------------------------------------------------------------------------
VAG = {"Volkswagen", "Audi", "Audi RS", "Audi S", "SEAT", "Cupra", "Skoda"}
PSA = {"Peugeot", "Peugeot Sport", "Citroën", "Citroën Sport", "DS Automobiles"}
RENAULT = {"Renault", "Renault RS", "Dacia", "Alpine"}
FIAT = {"Fiat", "Abarth", "Alfa Romeo", "Lancia", "Lancia HF"}
MERCEDES = {"Mercedes-Benz", "Mercedes-AMG", "AMG", "Brabus", "Maybach"}
BMW = {"BMW", "BMW M", "Alpina", "Mini"}
TOYOTA = {"Toyota", "Toyota GR", "Toyota USA", "Lexus", "Lexus F", "Daihatsu"}
HONDA = {"Honda", "Honda S2000", "Honda Type R", "Acura"}
HYUNDAI = {"Hyundai", "Hyundai N", "Kia", "Kia GT", "Genesis", "Genesis G70 Sport"}
FORD = {"Ford", "Ford USA", "Mercury", "Lincoln", "Shelby"}
AUTO_SEULE = {"Rolls-Royce", "Bentley", "Maybach", "Cadillac", "Cadillac V-Series", "Lincoln", "Imperial",
              "Packard", "Range Rover", "Genesis", "Hongqi"}
US = {"AMC", "AM General", "Allstate", "Auburn", "Avanti", "Buick", "Cadillac", "Cadillac V-Series", "Checker",
      "Chevrolet", "Chevrolet Camaro ZL1", "Chevrolet Corvette", "Chrysler", "Cord", "DeSoto", "Dodge",
      "Dodge SRT", "Eagle", "Edsel", "Ford USA", "GMC", "Geo", "Hudson", "Hummer", "Imperial", "Jeep", "Kaiser",
      "LaSalle", "Lincoln", "Mercury", "Nash", "Oldsmobile", "Packard", "Plymouth", "Pontiac", "Ram", "Rambler",
      "Saturn", "Studebaker", "Toyota USA", "Willys", "Frazer", "Henry J", "Metropolitan", "Terraplane",
      "Graham", "Graham-Paige", "Hupmobile", "Pierce-Arrow", "Duesenberg", "Tucker", "Scout Motors"}
SPORT_US = re.compile(r"mustang|corvette|camaro|viper|challenger|firebird|trans am|gto|charger|cobra|shelby|"
                      r"\bss\b|hellcat|demon|barracuda|cuda|road runner|super bee|chevelle|nova|z28|grand national|"
                      r"wrangler|bronco|\bcj", re.I)
MANUELLE_US = re.compile(r"skylark|skyhawk|gran sport|\bgsx?\b|wildcat|cimarron", re.I)
UTIL_US = re.compile(r"pick-?up|\bC/K\b|\b3100\b|blazer|suburban|\bK5\b|jimmy|el camino|ranchero|"
                     r"\bF-?(100|150|250)\b|\bD-?(100|150)\b|power wagon|scout|sierra|silverado|\bS-10\b", re.I)
CAMIONS = {"Scania", "MAN", "Kenworth", "Mack", "Peterbilt", "Freightliner", "Renault Trucks", "Western Star",
           "Navistar", "International", "Diamond T", "Autocar", "Oshkosh", "Faun", "Krupp", "Büssing", "Henschel",
           "Magirus-Deutz", "Berliet", "Saviem", "Unic", "Willème", "Sterling", "Federal", "Kässbohrer", "Setra",
           "Neoplan", "Van Hool", "Jonckheere", "Nikola", "Mega"}
SUPERCARS_DCT7 = {"McLaren", "Koenigsegg", "Bugatti", "Rimac", "Gordon Murray Automotive", "Czinger"}

# ---------------------------------------------------------------------------
# Détection de catégorie (textes modèle / variante / remarques)
# ---------------------------------------------------------------------------
RE_MONOPLACE = re.compile(r"monoplace|\bformule\b|\bformula\b|\bF1\b|\bF2\b|\bF3\b|F3000|"
                          r"voiturette de course", re.I)
RE_RALLYE = re.compile(r"rallye|\brally\b|rally2|groupe b|kit car|\bWRC\b|\bS1600\b|super 1600", re.I)
RE_COURSE = re.compile(r"non homologu|voiture de course|\bcourse\b|le mans|hypercar|\bGT3\b|\bGT1\b|\bGTE\b|"
                       r"\bDTM\b|\bLMP|endurance|prototype de course|groupe c|\bIMSA\b|\bcup\b", re.I)
RE_ROBOT = re.compile(r"dualogic|selespeed|easytronic|\bSMG\b|sensodrive|\b2-?tronic\b|\bEGS\b|\bETG\b", re.I)


# ---------------------------------------------------------------------------
# Catalogue : caractéristiques déduites du nom générique
# ---------------------------------------------------------------------------
def _atf(marque, n):
    if marque in MERCEDES:
        return "ATF_MBV236"
    if marque in TOYOTA:
        return "ATF_WS"
    if marque in HONDA:
        return "ATF_HONDA"
    if marque in {"Nissan", "Nissan Nismo", "Infiniti"}:
        return "ATF_NISSAN"
    if marque == "Volvo":
        return "ATF_VOLVO"
    if marque in FORD:
        return "ATF_MERCON_LV" if n >= 6 else "ATF_MERCON_V" if n >= 4 else "ATF_MERCON"
    if marque in {"Chrysler", "Dodge", "Dodge SRT", "Jeep", "Ram", "Plymouth", "DeSoto", "Imperial"}:
        return "ATF_MOPAR"
    if marque in VAG and n >= 6:
        return "VAG_TIPTRONIC"
    if marque == "Porsche":
        return "PORSCHE_TIPTRONIC"
    if marque == "Ferrari":
        return "FERRARI_ATF"
    if n >= 8:
        return "ATF_ZF_LIFEGUARD"
    if n >= 6:
        return "ATF_DEXRON_VI"
    if n >= 4:
        return "ATF_DEXRON_III"
    return "ATF_DEXRON_II"


def _dct_huile(marque, nom):
    if marque in VAG:
        return "VAG_S_TRONIC" if marque.startswith("Audi") else (
            "VAG_DSG_DQ200" if "DQ200" in nom else "VAG_DSG_DQ381" if "DQ381" in nom else "VAG_DSG_DQ250")
    if marque == "Porsche":
        return "PORSCHE_PDK"
    if marque == "Ferrari":
        return "FERRARI_DCT"
    if marque in FORD:
        return "FORD_POWERSHIFT"
    if marque in FIAT:
        return "ALFA_TCT"
    return "ATF_DCT"


def specs(marque, nom):
    """Caractéristiques indicatives d'une boîte générique à partir de son nom."""
    n = int(m.group(1)) if (m := re.search(r"(\d+)\s*(?:rapports?\b|$|\))", nom)) else None
    bas = nom.casefold()
    if bas.startswith("transmission directe"):
        return dict(type_de_boite="MANUELLE", nombre_rapport=1, qualite_huile="AUTRE", quantite_huile_l=None,
                    intervalle_entretien_km=5000,
                    remarques="Machine à vapeur en prise directe (pas de boîte), graissage des chaînes et "
                              "du différentiel ; données indicatives")
    if bas.startswith("transmission électrique"):
        return dict(type_de_boite="ELECTRIQUE", nombre_rapport=1, qualite_huile="AUTRE", quantite_huile_l=None,
                    intervalle_entretien_km=10000,
                    remarques="Moteur thermique entraînant une génératrice, roues mues par moteurs électriques "
                              "(système pétroléo-électrique / mixte) ; données indicatives")
    if bas.startswith(("courroies", "friction")):
        return dict(type_de_boite="MANUELLE", nombre_rapport=n or 0, qualite_huile="AUTRE", quantite_huile_l=None,
                    intervalle_entretien_km=3000,
                    remarques=("Transmission par courroies plates et poulies fixe/folle" if bas.startswith("courroies")
                               else "Transmission par disque de friction à rapport variable") +
                              ", chaînes secondaires ; données indicatives")
    if bas.startswith("planétaire"):
        return dict(type_de_boite="MANUELLE", nombre_rapport=n, qualite_huile="AUTRE", quantite_huile_l=None,
                    intervalle_entretien_km=5000,
                    remarques="Boîte à trains épicycloïdaux commandée par pédales (lubrifiée par l'huile moteur) ; "
                              "données indicatives")
    if bas.startswith(("présélective", "cotal")):
        return dict(type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=n, qualite_huile="80W90",
                    quantite_huile_l=3.0, intervalle_entretien_km=20000,
                    remarques=("Boîte présélective Wilson à trains épicycloïdaux" if bas.startswith("présélective")
                               else "Boîte Cotal électromagnétique à trains épicycloïdaux") + " ; données indicatives")
    if bas.startswith(("hydraulique", "fluid drive", "self-shifter", "automatic stickshift", "saxomat")):
        return dict(type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=n, qualite_huile="80W90",
                    quantite_huile_l=2.5, intervalle_entretien_km=40000,
                    remarques="Boîte à commande semi-automatique (embrayage automatique) ; données indicatives")
    if bas.startswith("variomatic"):
        return dict(type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="CONSTRUCTEUR",
                    quantite_huile_l=1.0, intervalle_entretien_km=40000,
                    remarques="Variation continue DAF à courroies et poulies centrifuges ; données indicatives")
    if bas.startswith(("hydra-matic", "powerglide", "dynaflow", "powerflite", "torqueflite", "ultramatic",
                       "ford-o-matic")):
        n = n or 3
        return dict(type_de_boite="AUTOMATIQUE", nombre_rapport=n,
                    qualite_huile="ATF_MOPAR" if bas.startswith(("powerflite", "torqueflite")) else
                    "ATF_MERCON" if bas.startswith("ford") else "ATF_DEXRON_II",
                    quantite_huile_l=9.0, intervalle_entretien_km=40000,
                    remarques="Boîte automatique historique (coupleur ou convertisseur hydraulique) ; données indicatives")
    if bas.startswith("réducteur"):
        return dict(type_de_boite="ELECTRIQUE", nombre_rapport=n or 1, qualite_huile="CONSTRUCTEUR",
                    quantite_huile_l=1.0, intervalle_entretien_km=160000,
                    remarques="Réducteur de machine électrique, lubrifié « à vie » selon constructeur ; données indicatives")
    if "e-cvt" in bas or "e:hev" in bas:
        return dict(type_de_boite="AUTOMATIQUE", nombre_rapport=0, qualite_huile="ATF_WS" if marque in TOYOTA
                    else "ATF_HONDA" if marque in HONDA else "ATF_CVT",
                    quantite_huile_l=3.5, intervalle_entretien_km=100000,
                    remarques="Transmission hybride à train épicycloïdal (e-CVT) ; données indicatives")
    if "e-tech" in bas:
        return dict(type_de_boite="AUTOMATIQUE", nombre_rapport=4, qualite_huile="CONSTRUCTEUR",
                    quantite_huile_l=2.5, intervalle_entretien_km=120000,
                    remarques="Boîte multimode à crabots (4 rapports thermiques + 2 électriques) ; données indicatives")
    if bas.startswith("cvt"):
        return dict(type_de_boite="AUTOMATIQUE", nombre_rapport=0,
                    qualite_huile="VAG_MULTITRONIC" if marque.startswith("Audi") else
                    "FORD_CVT" if marque in FORD else "ATF_CVT",
                    quantite_huile_l=5.0, intervalle_entretien_km=60000,
                    remarques="Variation continue ; données indicatives")
    if bas.startswith("séquentielle"):
        semi = "semi" in bas
        return dict(type_de_boite="SEMI-AUTOMATIQUE" if semi else "MANUELLE", nombre_rapport=n,
                    qualite_huile="75W90", quantite_huile_l=2.5, intervalle_entretien_km=5000,
                    remarques="Boîte de compétition à crabots : révision selon kilométrage course ; données indicatives")
    if bas.startswith(("dct", "dsg", "s tronic", "pdk", "edc", "powershift", "tct", "7g-dct", "8g-dct", "m dct",
                       "dkg", "ldf", "ssg", "e-dcs")):
        sec = "DQ200" in nom
        return dict(type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=n, qualite_huile=_dct_huile(marque, nom),
                    quantite_huile_l=1.7 if sec else 7.0, intervalle_entretien_km=60000,
                    remarques=("Double embrayage à sec" if sec else "Double embrayage") + " ; données indicatives")
    if bas.startswith(("robotisée", "f1 ", "isr", "e-gear", "smg", "sportomatic")):
        sporto = bas.startswith("sportomatic")
        return dict(type_de_boite="SEMI-AUTOMATIQUE", nombre_rapport=n,
                    qualite_huile="FERRARI_F1" if marque == "Ferrari" else "75W90",
                    quantite_huile_l=3.0, intervalle_entretien_km=60000 if sporto else 80000,
                    remarques=("Convertisseur + embrayage automatique" if sporto else
                               "Boîte manuelle à commande robotisée (simple embrayage)") + " ; données indicatives")
    if bas.startswith(("bva", "tiptronic", "steptronic", "geartronic", "eat", "al4", "zf", "7g-tronic",
                       "9g-tronic", "5g-tronic", "aisin", "e-eat")):
        n = n or 5
        return dict(type_de_boite="AUTOMATIQUE", nombre_rapport=n, qualite_huile=_atf(marque, n),
                    quantite_huile_l=6.0 if n <= 4 else 7.0 if n <= 6 else 8.5,
                    intervalle_entretien_km=60000, remarques="Boîte automatique à convertisseur ; données indicatives")
    # Manuelle (BVM n, noms historiques)
    n = n or 5
    camion = n >= 8
    return dict(type_de_boite="MANUELLE", nombre_rapport=n,
                qualite_huile="80W90" if n <= 4 or camion else "75W90",
                quantite_huile_l=12.0 if camion else 1.6 if n <= 4 else 2.0 if n == 5 else 2.3,
                intervalle_entretien_km=60000 if n <= 4 else 120000,
                remarques="Boîte manuelle" + (" poids lourd" if camion else "") + " ; données indicatives")


# Noms déjà présents dans data/boites.py (repris tels quels, specs du fichier d'origine)
NOMS_CONNUS = {("Porsche", "915"), ("Porsche", "G50"), ("Porsche", "PDK Gen1"), ("Porsche", "PDK Gen2"),
               ("Porsche", "Tiptronic S")}


# ---------------------------------------------------------------------------
# Règles d'attribution
# ---------------------------------------------------------------------------
@lru_cache(maxsize=None)
def _index_moteurs():
    return {(m.casefold(), d["code_moteur"].casefold()): d for m, L in MOTEURS.items() for d in L}


def _bvm(annee, ch, sport=False):
    if annee < 1930:
        return 3
    if annee < 1960:
        return 4
    if annee < 1980:
        return 5 if (sport or ch >= 150) else 4
    if annee < 2003:
        return 6 if ch >= 280 else 5
    if annee < 2012:
        return 6 if ch >= 110 else 5
    return 5 if ch < 90 else 6


def _bva(annee, marque):
    if annee < 1955:
        return 2
    if annee < 1980:
        return 3
    if annee < 1992:
        return 4
    if annee < 2002:
        return 5
    if marque in MERCEDES and annee >= 2013:
        return 9
    if marque in MERCEDES and 1961 <= annee < 1996:
        return 4
    if marque in MERCEDES and annee >= 2004:
        return 7
    if marque in US and annee >= 2017:
        return 10
    if annee < 2009:
        return 6
    if annee < 2014:
        return 8 if (marque in BMW or marque.startswith("Audi") or marque in {"Jaguar", "Land Rover",
                                                                               "Range Rover"}) else 6
    # 8 rapports dès 2014 pour le haut de gamme et les marques FCA / US ; les généralistes restent
    # majoritairement en 6 rapports jusqu'en 2019
    if annee < 2020 and not (marque in BMW or marque.startswith("Audi") or marque in BVA8_PRECOCE or marque in US):
        return 6
    return 8


def _regles(marque, d, eng):
    """Retourne la liste des noms de boîtes (fabricant = marque)."""
    annee = d.get("annee_debut") or (d.get("annee_fin") - 4 if d.get("annee_fin") else 2010)
    texte = " ".join(str(d.get(k) or "") for k in ("modele", "generation", "variante", "remarques"))
    modele = f"{d.get('modele') or ''} {d.get('generation') or ''}"
    ch = max((e.get("puissance_ch") or 0 for e in eng), default=0)
    types = {e.get("type_moteur") for e in eng}

    # 0) Véhicules anciens à transmission particulière (vapeur, courroies, friction, planétaire, présélective…)
    ancien = _anciens(marque, d, annee, texte, modele, ch, types)
    if ancien:
        return ancien

    # 1) Électrique pur
    if types and types <= {"ELEC"}:
        if re.search(r"taycan|e-tron gt", modele, re.I):
            return ["Réducteur 2 rapports"]
        return ["Réducteur 1 rapport"]

    # 2) Compétition
    if RE_MONOPLACE.search(texte) and re.search(r"monoplace|formule|formula|\bF[123]\b|F3000", texte, re.I):
        if annee < 1950:
            return ["BVM 4 rapports (course)"]
        if annee < 1989:
            return ["BVM 5 rapports (course)"]
        return [f"Séquentielle semi-auto {8 if annee >= 2014 else 7 if annee >= 2004 else 6} rapports"]
    if RE_RALLYE.search(texte):
        if annee < 1990:
            return ["BVM 5 rapports (course)"]
        return ["Séquentielle 6 rapports" if annee < 2017 else "Séquentielle 5 rapports"]
    if RE_COURSE.search(texte) and "non homologu" in texte.casefold():
        return [f"Séquentielle {'semi-auto ' if annee >= 1995 else ''}6 rapports" if annee >= 1985
                else "BVM 5 rapports (course)"]

    # 3) Poids lourds / autocars
    if marque in CAMIONS:
        if annee < 1930:
            return ["BVM 4 rapports"]
        if annee < 1950:
            return ["BVM 5 rapports"]
        if annee < 1975:
            return ["BVM 8 rapports"]
        if annee < 2005:
            return ["BVM 16 rapports"]
        return ["Robotisée 12 rapports"]

    # 4) Hybrides (thermique + électrique)
    if eng:
        hybride = bool(types & {"HYB_E", "HYB_TE"})
    else:
        hybride = bool(re.search(r"hybrid|hybride|phev|plug-in", f"{d.get('variante') or ''}", re.I))
    if marque == "Porsche":
        hybride = False   # règles Porsche ci-dessous (PDK / Tiptronic, sans manuelle pour les hybrides)
    phev = re.search(r"phev|plug-in|rechargeable|e-hybrid|full hybrid|e:hev|e-tech|synergy", texte, re.I)
    if hybride and not phev and (re.search(r"mhev|mild|48 ?v", texte, re.I) or
                                 marque in FIAT | {"Suzuki"} and annee >= 2020 and ch < 150):
        hybride = False   # micro/mild hybride : boîte du thermique
    if hybride:
        if marque in TOYOTA or marque == "Suzuki" and re.search(r"swace|across", modele, re.I) \
                or marque == "Mazda" and annee >= 2020:
            return ["e-CVT"]
        if marque in HONDA:
            return ["e-CVT (e:HEV)"]
        if marque in RENAULT and annee >= 2020:
            return ["E-Tech multimode"]
        if marque in PSA or marque in {"Opel", "Opel OPC", "Vauxhall"} and annee >= 2019:
            return ["e-EAT8 8 rapports" if annee < 2024 else "e-DCS 6 rapports"]
        if marque in VAG:
            return ["DSG 6 rapports (DQ400E)"]
        if marque in HYUNDAI:
            return ["BVA 6 rapports"]
        # Volvo CMA (XC40 / C40) : hybrides rechargeables T4 / T5 Recharge et B3 à double embrayage 7 rapports
        # (manuel Volvo « XC40 Recharge plug-in hybrid », Auto Express XC40 B3)
        if marque == "Volvo" and re.search(r"\bCMA\b", modele) and annee >= 2019 \
                and re.search(r"recharge|twin engine|plug-in|\bB3\b", texte, re.I):
            return ["DCT 7 rapports"]
        return [f"BVA {_bva(annee, marque)} rapports"]

    res = []

    # 5) Règles par marque
    if marque == "Porsche":
        if re.search(r"cayenne", modele, re.I):
            return ["Tiptronic S 6 rapports" if annee < 2017 else "Tiptronic S 8 rapports"]
        if re.search(r"panamera", modele, re.I):
            return ["PDK Gen1" if annee < 2016 else "PDK Gen2"]
        if re.search(r"macan", modele, re.I):
            return ["PDK Gen1"]
        if re.search(r"918|carrera gt", modele, re.I):
            return ["PDK Gen1" if "918" in modele else "BVM 6 rapports"]
        if annee < 1965:
            return ["BVM 4 rapports"]
        if annee < 1987:
            res = ["915" if annee >= 1972 else "BVM 5 rapports"]
            if 1968 <= annee <= 1980 and "911" in modele:
                res.append("Sportomatic 4 rapports")
            return res
        if annee < 2008:
            res = ["G50" if annee < 1994 else "BVM 6 rapports"]
            if annee >= 1990 and not re.search(r"\bGT[23]\b|RS", str(d.get("variante") or "")):
                res.append("Tiptronic S")
            return res
        res = [] if (re.search(r"turbo|hybrid|\bRS\b", str(d.get("variante") or ""), re.I) or types & {"HYB_E", "HYB_TE"}) \
            and annee >= 2014 else [
            "BVM 7 rapports" if 2012 <= annee < 2019 and "911" in modele else "BVM 6 rapports"]
        if not re.search(r"\bR\b|Touring|Speedster|Sport Classic|S/T", str(d.get("variante") or "")):
            res.append("PDK Gen1" if annee < 2019 else "PDK Gen2")
        return res or ["PDK Gen2"]

    if marque == "Ferrari":
        if annee < 1997:
            return [f"BVM {5 if annee >= 1960 else 4} rapports"]
        if annee < 2009:
            return ["BVM 6 rapports", "F1 6 rapports"] if annee < 2007 else ["F1 6 rapports"]
        return ["DCT 7 rapports" if annee < 2019 else "DCT 8 rapports"]

    if marque == "Lamborghini":
        if re.search(r"urus", modele, re.I):
            return ["BVA 8 rapports"]
        if re.search(r"revuelto|temerario", modele, re.I):
            return ["DCT 8 rapports"]
        if re.search(r"aventador|si[aá]n|countach lpi", modele, re.I):
            return ["ISR 7 rapports"]
        if re.search(r"hurac", modele, re.I):
            return ["LDF 7 rapports"]
        if annee >= 2003:
            return ["BVM 6 rapports", "e-gear 6 rapports"]
        return ["BVM 5 rapports"]

    if marque in SUPERCARS_DCT7 and annee >= 2010:
        return ["DCT 7 rapports" if not re.search(r"artura|750|w1", texte, re.I) else "DCT 8 rapports"]

    if marque == "Volkswagen" and re.search(r"coccinelle|käfer|\btype 1\b", modele, re.I) and annee < 2004:
        return ["BVM 4 rapports"]
    if marque in VAG:
        res = [] if (ch >= 400 and annee >= 2010 or ch >= 300 and annee >= 2020) else [
            f"BVM {_bvm(annee, ch)} rapports"]
        if marque.startswith("Audi") and annee >= 1995:
            gros = re.search(r"\bA[678]\b|\bQ[578]\b|\bS[678]\b|\bRS ?[67]\b|\bRS ?Q8\b", modele)
            if gros or annee < 2008:
                res.append(f"Tiptronic {5 if annee < 2004 else 6 if annee < 2010 else 8} rapports")
            if annee >= 2008 and not gros:
                res.append("S tronic 7 rapports")
            if annee >= 2000 and annee < 2016 and re.search(r"\bA[4-6]\b", modele) and ch < 280:
                res.append("CVT Multitronic")
        elif annee >= 2003:
            if re.search(r"touareg|amarok|kodiaq|tiguan allspace|arteon", modele, re.I) and \
                    re.search(r"touareg", modele, re.I):
                res.append("Tiptronic 6 rapports" if annee < 2010 else "Tiptronic 8 rapports")
            elif ch < 85 and not types & {"TURBO"}:
                pass   # petits moteurs atmosphériques (MPI 60-75 ch) : pas de DSG
            elif ch <= 160 and annee >= 2008:
                res.append("DSG 7 rapports (DQ200)")
            else:
                res.append("DSG 6 rapports (DQ250)" if annee < 2016 else "DSG 7 rapports (DQ381)")
        elif marque.startswith("Audi") and annee >= 1968 or marque != "Audi" and annee >= 1976 and ch >= 60:
            res.append(f"BVA {3 if annee < 1990 else 4} rapports")
        return res

    if marque in BMW:
        res = [] if (ch >= 500 and annee >= 2015 or RE_BMW_AUTO_SEULE.search(modele)) else [
            f"BVM {_bvm(annee, ch, True)} rapports"]
        m_sport = marque == "BMW M" or re.search(r"\bM[2-8]\b", modele)
        if m_sport and 2000 <= annee < 2008:
            res.append("SMG 6 rapports")
        elif m_sport and 2008 <= annee < 2018:
            res.append("M DCT 7 rapports")
        elif annee >= 1970:
            res.append(f"Steptronic {_bva(annee, marque)} rapports" if annee >= 1996 else
                       f"BVA {_bva(annee, marque)} rapports")
        return res

    if marque in MERCEDES:
        res = []
        compacte = re.search(r"classe [AB]\b|\bCLA\b|\bGLA\b", modele, re.I) or (
            ch < 220 and re.search(r"classe c\b.*\b(W204|W205|S204|S205|C204|C205)\b|classe e\b.*\b(W212|S212)\b|"
                                   r"\bSLK\b.*\bR172\b", modele, re.I) and annee < 2019)
        if (annee < 2010 and ch < (400 if annee < 2000 else 300) and not RE_MB_AUTO_SEULE.search(modele)) \
                or compacte:
            res.append(f"BVM {_bvm(annee, ch)} rapports")
        if re.search(r"classe [AB]\b|\bCLA\b|\bGLA\b|\bGLB\b", modele, re.I) and annee >= 2012:
            res.append("7G-DCT 7 rapports" if annee < 2019 else "8G-DCT 8 rapports")
        elif annee >= 1960:
            n = _bva(annee, marque)
            res.append({7: "7G-Tronic 7 rapports", 9: "9G-Tronic 9 rapports",
                        5: "5G-Tronic 5 rapports"}.get(n, f"BVA {n} rapports"))
        return res or ["BVA 4 rapports"]

    if marque in PSA or (marque in {"Opel", "Opel OPC", "Vauxhall"} and annee >= 2018):
        res = [f"BVM {_bvm(annee, ch)} rapports"]
        if annee >= 2017:
            res.append("EAT8 8 rapports")
        elif annee >= 2013:
            res.append("EAT6 6 rapports")
        elif annee >= 1998:
            res.append("AL4 4 rapports")
        elif annee >= 1970 and ch >= 90:
            res.append(f"BVA {_bva(annee, marque)} rapports")
        if RE_ROBOT.search(texte):
            res.append("Robotisée 6 rapports")
        return res

    if marque in RENAULT:
        res = [f"BVM {_bvm(annee, ch)} rapports"]
        if marque == "Alpine" and annee >= 2017:
            return ["DCT 7 rapports"]
        if annee >= 2010 and marque != "Dacia" or annee >= 2017:
            if ch >= 90:   # pas d'EDC sur les SCe / dCi de moins de 90 ch
                res.append("EDC 6 rapports" if annee < 2016 else "EDC 7 rapports")
        elif annee >= 1975 and marque == "Renault" and not re.search(r"trafic|master|express|estafette|goélette|rodeo", modele, re.I):
            res.append("BVA 4 rapports" if annee >= 1990 else "BVA 3 rapports")
        return res

    if marque in FIAT:
        res = [f"BVM {_bvm(annee, ch)} rapports"]
        if RE_ROBOT.search(texte) or 2004 <= annee < 2015 and re.search(r"\b500\b|panda|punto|mito|ypsilon",
                                                                        modele, re.I):
            res.append("Robotisée 5 rapports")
        if annee >= 2010 and re.search(r"giulietta|mito|500x|500l|tipo|tonale", modele, re.I):
            res.append("TCT 6 rapports")
        if annee >= 2015 and re.search(r"giulia|stelvio", modele, re.I):
            res.append("BVA 8 rapports")
        return res

    if marque in FORD and marque not in US:
        res = [f"BVM {_bvm(annee, ch)} rapports"]
        if 2010 <= annee < 2019:
            res.append("Powershift 6 rapports")
        elif annee >= 2019 and ch >= 120:
            res.append("BVA 8 rapports")
        elif annee >= 1960 and ch >= 100:
            res.append(f"BVA {_bva(annee, marque)} rapports")
        return res

    if marque in TOYOTA or marque in HONDA or marque in {"Nissan", "Subaru", "Subaru STI", "Mitsubishi",
                                                         "Mitsubishi Evo", "Suzuki", "Mazda", "Mazda Speed"}:
        res = [f"BVM {_bvm(annee, ch)} rapports"]
        diesel = bool(eng) and all(e.get("carburant") == "DSL" for e in eng)
        # pas de CVT sur les diesels, les tout-terrain / pick-up à châssis séparé et les sportives
        sans_cvt = diesel or RE_JAPON_TT.search(modele) or RE_JAPON_SPORT.search(modele)
        if annee >= 2000 and ch < 200 and marque not in {"Mazda", "Mazda Speed"} and not sans_cvt:
            res.append("CVT")
        elif annee >= 1965 and not (marque in HONDA and diesel):   # diesels Honda i-CTDi / i-DTEC : manuelle
            res.append(f"BVA {_bva(annee, marque)} rapports")
        return res

    if marque in HYUNDAI:
        res = [f"BVM {_bvm(annee, ch)} rapports"]
        turbo = "TURBO" in types
        res.append("DCT 7 rapports" if annee >= 2015 and ch < 250 and turbo else f"BVA {_bva(annee, marque)} rapports")
        return res

    if marque == "Volvo":
        res = [] if annee >= 2019 else [f"BVM {_bvm(annee, ch)} rapports"]
        if annee >= 1960:
            res.append(f"Geartronic {_bva(annee, marque)} rapports" if annee >= 1998
                       else f"BVA {_bva(annee, marque)} rapports")
        return res

    # Land Rover / Range Rover récents : automatique seule (sauf Defender « Puma » et diesels Freelander 2 /
    # Evoque / Discovery Sport, qui gardent la règle générale)
    if marque in {"Land Rover", "Range Rover"} and annee >= 2009 and (
            RE_LR_AUTO.search(texte) or ch >= 240 or not any(e.get("carburant") == "DSL" for e in eng)):
        return [f"BVA {_bva(annee, marque)} rapports"]

    # 6) Règles générales
    if marque == "Cadillac" and re.search(r"\bcimarron\b", modele, re.I):
        return [f"BVM {_bvm(annee, ch)} rapports", f"BVA {_bva(annee, marque)} rapports"]
    if marque in AUTO_SEULE and annee >= 1965:
        return [f"BVA {_bva(annee, marque)} rapports"]
    if marque in AUTO_SEULE and marque not in US:
        res = [f"BVM {_bvm(annee, ch)} rapports"]
        if marque in GM_HYDRAMATIC and annee >= GM_HYDRAMATIC[marque]:
            res = ["Hydra-Matic 4 rapports"] if annee >= 1956 else res + ["Hydra-Matic 4 rapports"]
        return res
    if marque in US:
        res = []
        if annee < 1960 or SPORT_US.search(texte) or UTIL_US.search(modele) or MANUELLE_US.search(modele):
            # boîtes manuelles américaines : 3 ou 4 rapports jusqu'au début des années 1980 (5 rapports Borg-Warner T-5 dès 1983)
            nb = _bvm(annee, ch, True) if annee >= 1960 else 3
            res.append(f"BVM {min(nb, 4) if annee < 1983 else nb} rapports")
        auto = _auto_us(marque, annee, modele)
        if auto:
            res.append(auto)
        return res or ["BVM 3 rapports"]

    res = [] if (annee >= 2018 and ch >= 600) else [f"BVM {_bvm(annee, ch, ch >= 200)} rapports"]
    if annee >= 1960 and (ch >= 130 or annee >= 2008):
        res.append("DCT 7 rapports" if annee >= 2010 and ch >= 450 else f"BVA {_bva(annee, marque)} rapports")
    return res or ["BVM 5 rapports"]


# grands modèles vendus uniquement en automatique
BVA8_PRECOCE = {"Jaguar", "Jaguar R", "Land Rover", "Range Rover", "Volvo", "Lexus", "Lexus F", "Maserati",
                "Porsche", "Bentley", "Rolls-Royce", "Alfa Romeo", "Genesis", "Infiniti", "Cadillac",
                "Cadillac V-Series", "Chrysler", "Dodge", "Jeep", "Ram", "Lancia", "Fiat", "Aston Martin"}
RE_BMW_AUTO_SEULE = re.compile(r"\bX5\b.*\b(E70|F15|G05|G65)\b|\bX6\b|\bX7\b|\bX4\b|\bX3\b.*\b(G01|G45)\b|"
                               r"s[ée]rie 7.*\b(E65|E66|F01|F02|G11|G12|G70)\b|s[ée]rie 8.*\bG1[456]\b|"
                               r"s[ée]rie 6.*\bG32\b|s[ée]rie 5.*\bG60\b|\bi8\b", re.I)
RE_MB_AUTO_SEULE = re.compile(r"classe s\b.*\b(W220|W221|W222|W223)\b|\bCL\b|\bCLS\b|classe gl|\bGLS\b|"
                              r"classe m\b.*\b(W164|W166)\b|classe r\b|\bSL\b.*\b(R230|R231)\b|"
                              r"classe g\b.*\bW463\b", re.I)
RE_JAPON_TT = re.compile(r"hilux|land cruiser|4runner|fj cruiser|tacoma|tundra|sequoia|hiace|pajero|\bl200\b|"
                         r"triton|navara|patrol|terrano|x-terra|jimny|samurai|\bd-max\b", re.I)
RE_JAPON_SPORT = re.compile(r"gt86|\bgr86\b|supra|\bmr2\b|celica|s2000|\bnsx\b|\b[34]70z\b|\b350z\b|gt-r|\bbrz\b|"
                            r"\brx-?[78]\b|mx-5|lancer evo|\bsti\b|type[ -]r", re.I)
RE_LR_AUTO = re.compile(r"\b(L663|L462|L494|L405|L460|L461|L322|L320|L319|L560|L551)\b|velar", re.I)


GM_HYDRAMATIC = {"Oldsmobile": 1940, "Cadillac": 1941, "Cadillac V-Series": 1941, "Pontiac": 1948, "GMC": 1950,
                 "Hudson": 1951, "Nash": 1950, "Lincoln": 1949, "Kaiser": 1951, "Frazer": 1951,
                 "Rolls-Royce": 1952, "Bentley": 1952, "Holden": 1961}
CHRYSLER = {"Chrysler", "DeSoto", "Dodge", "Plymouth", "Imperial"}


def _auto_us(marque, annee, modele):
    """Boîte automatique d'une américaine ancienne, None si aucune n'était proposée."""
    if annee >= 1965:
        return f"BVA {_bva(annee, marque)} rapports"
    if marque in GM_HYDRAMATIC and annee >= GM_HYDRAMATIC[marque]:
        return "Hydra-Matic 4 rapports"
    if marque in {"Chevrolet", "Chevrolet Corvette"} and annee >= 1950:
        return "Powerglide 2 rapports"
    if marque == "Buick" and annee >= 1948:
        return "Dynaflow 2 rapports"
    if marque in {"Ford USA", "Mercury", "Edsel"} and annee >= 1951 or marque == "Lincoln" and annee >= 1955:
        return "Ford-O-Matic 3 rapports"
    if marque in CHRYSLER:
        if annee >= 1956:
            return "TorqueFlite 3 rapports"
        if annee >= 1954:
            return "PowerFlite 2 rapports"
        if annee >= 1941:
            return "Fluid Drive semi-automatique 4 rapports"
        return None
    if marque == "Packard" and annee >= 1949:
        return "Ultramatic 2 rapports"
    if marque in {"Studebaker", "AMC", "Rambler"} and annee >= 1950:
        return "BVA 3 rapports"
    if annee >= 1955 and marque in US:
        return "BVA 3 rapports"
    return None


def _anciens(marque, d, annee, texte, modele, ch, types):
    t = texte.casefold()
    if "vapeur" in t or "steam" in t or marque in {"Stanley", "Doble"}:
        return ["Transmission directe (vapeur)"]
    if (re.search(r"auto-mixte|pétroléo|owen magnetic|lohner", t) or "mixte" in t and annee < 1930 or
            marque in {"Auto-Mixte", "Owen Magnetic"}) and types != {"ELEC"}:
        return ["Transmission électrique (mixte)"]
    if annee >= 1975:
        return None
    if "friction" in t or marque == "Cartercar":
        return ["Friction (rapport variable)"]
    if "courroie" in t and annee < 1905 or (marque == "Benz" and annee < 1902):
        return ["Courroies 1 rapport" if annee < 1893 else "Courroies 2 rapports"]
    if annee < 1891:
        return ["Courroies 1 rapport"]
    if marque in {"Ford", "Ford USA"} and re.search(r"model [tnskr]\b|model a \(1903\)|^t\b", modele.strip(), re.I):
        return ["Planétaire 2 rapports"]
    if "transmission planétaire" in t and annee < 1915:
        return ["Planétaire 2 rapports"]
    if "variomatic" in t or marque == "Volvo" and re.search(r"\b(66|340|343|345|360)\b", modele) and annee < 1992:
        return ["Variomatic", f"BVM {4 if annee < 1979 else 5} rapports"] if "manuelle" in t or annee >= 1979 \
            else ["Variomatic"]
    if "self-shifter" in t:
        return ["Self-Shifter semi-automatique 4 rapports"]
    if "hydramatic" in t or "hydra-matic" in t:
        return [f"BVM {_bvm(annee, ch)} rapports", "Hydra-Matic 4 rapports"]
    if marque in {"Talbot-Lago", "ERA", "Armstrong Siddeley", "Daimler"} and 1930 <= annee < 1960 or \
            "présélect" in t or "wilson" in t:
        return ["Présélective Wilson 4 rapports"]
    if marque in {"Delahaye", "Delage", "Salmson"} and 1930 <= annee < 1955:
        return ["BVM 4 rapports", "Cotal 4 rapports"]
    if marque in {"Citroën", "Citroën Sport"}:
        if re.search(r"\bDS\b|\bID\b", modele) and 1955 <= annee < 1976:
            return ["BVM 4 rapports", "Hydraulique 4 rapports"]
        if re.search(r"traction|11 ?cv|15 ?six|7 ?cv|rosalie", modele, re.I):
            return ["BVM 3 rapports"]
    if marque == "NSU" and re.search(r"ro ?80", modele, re.I):
        return ["Saxomat semi-automatique 3 rapports"]
    if marque == "Volkswagen" and re.search(r"coccinelle|käfer|beetle|\b130[023]\b|\btype 1\b", modele, re.I) \
            and 1967 <= annee < 1977:
        return ["BVM 4 rapports", "Automatic Stickshift 3 rapports"]
    return None


def _boites_detaillees(marque, d):
    """[((fabricant, nom) final, nom générique d'origine), ...] pour une ligne de MODELES (sans clé « boites »)."""
    idx = _index_moteurs()
    eng = [idx[k] for m, c in d.get("moteurs", []) if (k := (m.casefold(), c.casefold())) in idx]
    annee = d.get("annee_debut") or (d.get("annee_fin") - 4 if d.get("annee_fin") else 2010)
    vus, res = set(), []
    for nom in _regles(marque, d, eng):
        cible = raffiner(marque, d, eng, nom, annee) or (marque, nom)   # référence réelle si documentée
        if cible not in vus:
            vus.add(cible)
            res.append((cible, nom))
    return res


def boites_de(marque, d):
    """[(fabricant, nom_du_type), ...] pour une ligne de MODELES."""
    if d.get("boites"):
        return [tuple(x) for x in d["boites"]]
    return [cible for cible, _ in _boites_detaillees(marque, d)]


def boites_generiques_de(marque, d):
    """Boîtes génériques (avant remplacement par les références réelles) d'une ligne de MODELES."""
    if d.get("boites"):
        return []
    idx = _index_moteurs()
    eng = [idx[k] for m, c in d.get("moteurs", []) if (k := (m.casefold(), c.casefold())) in idx]
    return [(marque, nom) for nom in dict.fromkeys(_regles(marque, d, eng))]


@lru_cache(maxsize=1)
def noms_referentiel():
    """{(fabricant, nom) en minuscules} de toutes les boîtes produites par le référentiel (génériques d'origine
    + références réelles + catalogue saisi) : seuls les liens vers CES boîtes sont recalculés par populate_voitures."""
    from voiture.voiture_boite.data.boites import BOITES
    noms = {(f.casefold(), b["nom_du_type"].casefold()) for f, L in BOITES.items() for b in L}
    for marque, L in MODELES.items():
        for d in L:
            for f, n in boites_generiques_de(marque, d) + boites_de(marque, d):
                noms.add((f.casefold(), n.casefold()))
    return frozenset(noms)


def _construire():
    cat = {}
    for marque, L in MODELES.items():
        for d in L:
            if d.get("boites"):   # boîtes imposées par la ligne : les créer si le catalogue ne les a pas
                for fab, nom in d["boites"]:
                    if (fab, nom) not in NOMS_CONNUS:
                        cat.setdefault(fab, {}).setdefault(nom, {"nom_du_type": nom, **specs(fab, nom)})
                continue
            for (fab, nom), generique in _boites_detaillees(marque, d):
                if (fab, nom) in NOMS_CONNUS:
                    continue
                if (fab, nom) in REFERENCES:   # référence réelle : base = boîte générique remplacée, complétée
                    ref = REFERENCES[(fab, nom)]
                    rem = ref["remarques"] + ("" if "quantite_huile_l" in ref else
                                              " ; quantité d'huile et intervalle indicatifs")
                    cat.setdefault(fab, {}).setdefault(nom, {**specs(marque, generique), **ref, "remarques": rem,
                                                             "nom_du_type": nom})
                else:
                    cat.setdefault(fab, {}).setdefault(nom, {"nom_du_type": nom, **specs(fab, nom)})
    return {f: sorted(v.values(), key=lambda b: b["nom_du_type"].casefold()) for f, v in sorted(cat.items())}


BOITES_AUTO = _construire()
