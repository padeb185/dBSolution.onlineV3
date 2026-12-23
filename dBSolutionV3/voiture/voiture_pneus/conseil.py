"""
Pneus conseillés pour un véhicule : pneus du référentiel (data/) de la dimension demandée, ceux homologués
par la marque du véhicule en premier (* BMW / Mini, MO Mercedes, AO Audi, N0 Porsche, VOL Volvo, T0 Tesla, PE Peugeot, R Renault…),
avec le prix approximatif (data/prix.py : relevé ou estimation).

Utilisé par dBSolution (ajout d'un pneu) et l'API CarsCosts (trains de pneus).
"""
import re
import unicodedata
from functools import lru_cache

from .data import tous_les_pneus
from .data.prix import SOURCE, prix_indicatif
from .imperial import charge_lbs, dimension_us, vitesse_mph

# Code d'homologation → marques (si la parenthèse du référentiel ne les cite pas)
CODES_HOMOLOGATION = {
    "*": ["bmw", "mini"], "I*": ["bmw"], "MO": ["mercedes"], "MO1": ["mercedes"], "MO1A": ["mercedes"],
    "MOE": ["mercedes"], "MO-S": ["mercedes"], "MO-V": ["mercedes"], "NB0": ["porsche"], "NF0": ["porsche"], "NG0": ["porsche"], "NA6": ["porsche"], "AO": ["audi"], "AO1": ["audi"], "AOE": ["audi"], "RO1": ["audi"],
    "R0": ["audi"], "R02": ["audi"], "RE0": ["audi"], "VOL": ["volvo"], "T0": ["tesla"], "T1": ["tesla"],
    "T2": ["tesla"], "J": ["jaguar"], "LR": ["landrover"], "AR": ["alfaromeo"], "MGT": ["maserati"],
    "MC": ["mclaren"], "PE": ["peugeot"], "R": ["renault"], "TOY": ["toyota"], "LTS": ["lotus"], "HN": ["hyundai"], "FP": ["ford"], "A11": ["alpine"],
    "POLESTAR": ["polestar"], "+": ["seat", "skoda", "volkswagen", "cupra"], "TPC": ["gm"],
}
ALIAS = {"mercedesbenz": "mercedes", "mercedesamg": "mercedes", "amg": "mercedes", "smart": "mercedes",
         "mercedesmaybach": "mercedes", "maybach": "mercedes", "mercedeseq": "mercedes", "vw": "volkswagen", "rangerover": "landrover", "alfa": "alfaromeo", "generalmotors": "gm",
         "chevrolet": "gm", "cadillac": "gm", "buick": "gm", "gmc": "gm", "cupra": "seat", "dsautomobiles": "ds"}


def normaliser_marque(nom):
    s = unicodedata.normalize("NFKD", str(nom or "")).encode("ascii", "ignore").decode().casefold()
    s = re.sub(r"[^a-z0-9]", "", s)
    return ALIAS.get(s, s)


def marques_homologation(homologation):
    """« * (BMW, Mini), MO (Mercedes-Benz) » → {"bmw", "mini", "mercedes"}."""
    marques = set()
    for code, qui in re.findall(r"([^\s,()]+)\s*\(([^)]*)\)", homologation or ""):
        noms = [normaliser_marque(n) for n in re.split(r",|\s{2,}", qui) if n.strip()]
        noms = [n for n in noms if n]
        if not noms:
            noms = CODES_HOMOLOGATION.get(code, [])
        for n in noms:
            n = re.sub(r"(rs|rf)$", "", n) if n.startswith(("audi", "mercedes")) else n
            marques.add(ALIAS.get(n, n))
        marques.update(CODES_HOMOLOGATION.get(code, []))
    return marques


def homologue_pour(homologation, marque_vehicule):
    m = normaliser_marque(marque_vehicule)
    if not m:
        return False
    return any(m == n or m.startswith(n) or n.startswith(m) for n in marques_homologation(homologation))


@lru_cache(maxsize=1)
def _catalogue():
    return tuple(tous_les_pneus())


def suggestions(marque_vehicule, largeur, hauteur, jante, type_pneus=None, limite=80):
    """
    Pneus du référentiel pour la dimension : homologués par la marque du véhicule d'abord, puis la saison
    demandée, puis du moins cher au plus cher. Chaque pneu porte son prix approximatif (relevé ou estimation).
    """
    l, h, j = str(largeur or "").strip(), str(hauteur or "").strip(), str(jante or "").strip()
    res = []
    for d in _catalogue():
        if (d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"]) != (l, h, j):
            continue
        prix = prix_indicatif(d["manufacturier"], d["nom_type"], l, h, j)
        res.append({
            "manufacturier": d["manufacturier"], "gamme": d["nom_type"], "type_pneus": d["type_pneus"],
            "largeur": l, "hauteur": h, "jante": j,
            "indice_charge": d["indice_charge"], "indice_vitesse": d["indice_vitesse"],
            "marquages": d.get("marquages", ""), "numero_oem": d.get("numero_oem", ""),
            "homologation": d.get("homologation", ""), "vehicules": d.get("vehicules", ""),
            "vehicules_dimension": d.get("vehicules_dimension", ""),
            "homologue": homologue_pour(d.get("homologation", ""), marque_vehicule),
            "prix": str(prix["prix"]) if prix else None,
            "prix_mode": prix["mode"] if prix else None,
            "charge_lbs": charge_lbs(d["indice_charge"]),
            "vitesse_mph": vitesse_mph(d["indice_vitesse"]),
        })
    res.sort(key=lambda p: (not p["homologue"], bool(type_pneus) and p["type_pneus"] != type_pneus,
                            p["prix"] is None, float(p["prix"] or 0)))
    return {
        "dimension": f"{l}/{h} R{j}", "marque": marque_vehicule or "",
        "dimension_us": dimension_us(l, h, j),
        "homologues": sum(1 for p in res if p["homologue"]), "total": len(res),
        "pneus": res[:limite], "source_prix": SOURCE,
    }
