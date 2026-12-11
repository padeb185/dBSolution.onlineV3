"""
Décote automatique d'un véhicule (valeur de revente estimée) selon l'âge, l'énergie, le kilométrage et la
marque. Partagé par dBSolution (VoitureExemplaire.valeur_revente) et CarsCosts (Vehicule.valeur_estimee).

Données (consultées en décembre 2026) :
  - Courbe de décote par âge et par énergie (1 à 10 ans) et décote moyenne par marque à 3, 5 et 10 ans :
    étude Caradisiac / La Centrale publiée le 6 juillet 2025 (environ 350 000 annonces de véhicules de 1 à
    10 ans, prix d'annonce comparé au prix neuf hors options de la même version).
  - Kilométrage de référence de la cote : environ 15 000 km/an (essence) et 25 000 km/an (diesel) ;
    correction usuelle d'environ 3 à 5 % de la valeur par tranche de 10 000 km d'écart (repère de marché,
    retenu ici : 4 %).

Méthode :
  1. décote de base = courbe de l'énergie à l'âge du véhicule (interpolée ; au-delà de 10 ans, +2 points
     par an) ;
  2. coefficient de marque = moyenne, sur 3, 5 et 10 ans, de (décote de la marque / décote moyenne de
     toutes les marques) ; 1 si la marque n'est pas dans l'étude ; borné entre 0,2 et 1,6 ;
  3. correction kilométrique = −4 % par 10 000 km au-dessus du kilométrage de référence (+4 % en dessous),
     bornée entre −30 % et +15 % ;
  4. véhicule acheté d'occasion : valeur = prix d'achat × résiduel(âge actuel) / résiduel(âge à l'achat),
     avec la correction kilométrique sur les km parcourus depuis l'achat.
La valeur ne descend pas sous 5 % du prix. ⚠ Estimation indicative : état, options, finition et marché
local ne sont pas pris en compte.
"""
from datetime import date
from decimal import ROUND_HALF_UP, Decimal as D

# Décote moyenne (en %) par âge (années) et par énergie
COURBE = {
    "diesel":     [15.0, 27.8, 36.1, 40.7, 43.2, 46.2, 49.6, 53.4, 58.0, 60.9],
    "essence":    [13.6, 26.9, 29.9, 33.8, 35.9, 38.7, 42.6, 44.9, 46.7, 49.5],
    "hybride":    [13.2, 26.3, 33.0, 40.6, 44.8, 44.7, 48.1, 50.7, 56.0, 59.5],
    "electrique": [13.7, 36.0, 46.8, 52.1, 56.1, 63.1, 67.6, 69.0, 72.0, 72.1],
}

# Décote par marque (en %) à 3, 5 et 10 ans (None : non communiquée)
MARQUES = {
    "MASERATI": (-0.1, 38.7, 51.2), "PORSCHE": (1.9, 9.4, 28.4), "ABARTH": (14.5, 21.9, 36.6),
    "HONDA": (19.8, 31.7, 46.1), "DACIA": (19.9, 16.9, 38.5), "LAND ROVER": (23.4, 43.4, 51.5),
    "TOYOTA": (23.5, 32.4, 48.8), "SUZUKI": (24.2, 26.5, 41.1), "AUDI": (26.6, 36.5, 56.6),
    "MERCEDES": (27.0, 34.4, 57.2), "VOLKSWAGEN": (28.2, 36.6, 54.2), "MINI": (28.8, 35.9, 51.9),
    "BMW": (29.0, 39.7, 60.3), "MAZDA": (29.7, 41.1, 51.8), "SKODA": (31.1, 38.3, 55.5),
    "FORD": (31.4, 36.8, 52.9), "JEEP": (31.7, 37.5, 48.1), "SEAT": (31.7, 39.2, 55.5),
    "LEXUS": (31.8, 43.0, 60.5), "ALFA ROMEO": (32.0, 43.9, 52.0), "CUPRA": (33.8, 30.5, None),
    "JAGUAR": (34.4, 44.8, 55.7), "MITSUBISHI": (35.7, 38.3, 55.4), "KIA": (36.2, 44.0, 57.4),
    "VOLVO": (36.5, 45.4, 63.0), "HYUNDAI": (37.1, 45.2, 58.6), "MG": (38.3, 55.0, None),
    "NISSAN": (38.3, 45.1, 59.2), "RENAULT": (38.4, 45.2, 58.5), "TESLA": (39.2, 51.0, 74.5),
    "CITROEN": (40.5, 44.8, 64.9), "DS": (40.5, 50.2, 64.5), "OPEL": (40.6, 46.8, 60.1),
    "PEUGEOT": (41.9, 47.0, 64.5), "FIAT": (43.8, 37.9, 54.5), "SMART": (46.4, 54.0, 42.5),
}
# Marques du référentiel rattachées à une marque de l'étude
ALIAS = {
    "MERCEDES-BENZ": "MERCEDES", "MERCEDES-AMG": "MERCEDES", "BMW M": "BMW", "BMW ALPINA": "BMW",
    "CITROËN": "CITROEN", "DS AUTOMOBILES": "DS", "VW": "VOLKSWAGEN", "ŠKODA": "SKODA",
    "RANGE ROVER": "LAND ROVER", "LANDROVER": "LAND ROVER", "ALFA": "ALFA ROMEO",
}

KM_REFERENCE = {"diesel": 25000}          # autres énergies : 15 000 km/an
KM_REFERENCE_DEFAUT = 15000
CORRECTION_PAR_10000_KM = D("0.04")
CORRECTION_MIN, CORRECTION_MAX = D("-0.30"), D("0.15")
PLANCHER = D("0.05")


def _r2(x):
    return D(x).quantize(D("0.01"), rounding=ROUND_HALF_UP)


def normaliser_energie(energie):
    """Énergie CarsCosts (essence, diesel, hybride, phev, electrique, gpl, gnc) ou carburant du référentiel
    (ESS, DSL, ELEC, CNG, LPG, HYB_…) → clé de COURBE."""
    e = (energie or "").strip().casefold()
    if e in ("diesel", "dsl", "gazole"):
        return "diesel"
    if e in ("electrique", "électrique", "elec", "electricite", "électricité"):
        return "electrique"
    if e in ("hybride", "phev") or e.startswith("hyb"):
        return "hybride"
    return "essence"


def coefficient_marque(marque):
    """(coefficient, marque de l'étude ou None)."""
    nom = (marque or "").strip().upper()
    nom = ALIAS.get(nom, nom)
    if nom not in MARQUES:
        for cle in MARQUES:                      # « Porsche Cayenne », « Land Rover Defender »…
            if nom.startswith(cle + " "):
                nom = cle
                break
        else:
            return 1.0, None
    moyennes = [sum(v[i] for v in MARQUES.values() if v[i] is not None) /
                len([v for v in MARQUES.values() if v[i] is not None]) for i in range(3)]
    rapports = [max(v, 0) / m for v, m in zip(MARQUES[nom], moyennes) if v is not None]
    return min(max(sum(rapports) / len(rapports), 0.2), 1.6), nom


def decote_base(age, energie):
    """Décote moyenne (fraction) à un âge (années, décimal) pour une énergie."""
    courbe = COURBE[normaliser_energie(energie)]
    if age <= 0:
        return 0.0
    if age < 1:
        return courbe[0] / 100 * age
    if age >= 10:
        return min(courbe[-1] + 2 * (age - 10), 90) / 100
    i = int(age)
    return (courbe[i - 1] + (courbe[i] - courbe[i - 1]) * (age - i)) / 100


def residuel(age, energie, coefficient):
    """Part de la valeur conservée à un âge donné (0,05 minimum)."""
    return max(1 - min(decote_base(age, energie) * coefficient, 0.95), float(PLANCHER))


def correction_km(km_parcourus, annees, energie):
    """Correction (fraction) selon l'écart au kilométrage de référence sur la période."""
    if km_parcourus is None or annees <= 0:
        return D("0")
    reference = KM_REFERENCE.get(normaliser_energie(energie), KM_REFERENCE_DEFAUT) * annees
    corr = -CORRECTION_PAR_10000_KM * (D(km_parcourus) - D(str(reference))) / D(10000)
    return min(max(corr, CORRECTION_MIN), CORRECTION_MAX)


def _annees(debut, fin):
    return max((fin - debut).days / 365.25, 0) if debut and fin else 0


def estimer(prix_achat, marque, energie, date_mise_en_circulation=None, date_achat=None, km_actuel=None,
            km_achat=None, annee_modele=None, aujourdhui=None):
    """
    Valeur de revente estimée. Renvoie None sans prix d'achat ni date, sinon un dict :
    {valeur, decote_pct, coefficient, marque_etude, age, correction_km_pct, km_reference}.
    """
    if not prix_achat:
        return None
    aujourdhui = aujourdhui or date.today()
    mec = date_mise_en_circulation or (date(annee_modele, 7, 1) if annee_modele else None) or date_achat
    if mec is None:
        return None
    achat = date_achat or mec
    age = _annees(mec, aujourdhui)
    age_achat = _annees(mec, achat)
    coef, marque_etude = coefficient_marque(marque)
    rapport = residuel(age, energie, coef) / residuel(age_achat, energie, coef)
    periode = _annees(achat, aujourdhui)
    km = None if km_actuel is None else max(int(km_actuel) - int(km_achat or 0), 0)
    corr = correction_km(km, periode, energie)
    valeur = D(prix_achat) * D(str(rapport)) * (1 + corr)
    valeur = max(valeur, D(prix_achat) * PLANCHER)
    return {
        "valeur": _r2(valeur),
        "decote_pct": _r2((1 - valeur / D(prix_achat)) * 100),
        "coefficient": round(coef, 2),
        "marque_etude": marque_etude,
        "age": round(age, 1),
        "correction_km_pct": _r2(corr * 100),
        "km_reference": KM_REFERENCE.get(normaliser_energie(energie), KM_REFERENCE_DEFAUT),
    }
