# -*- coding: utf-8 -*-
"""
Valeurs constructeur de géométrie (parallélisme) et tolérances, par marque / modèle / génération / variante /
moteur : carrossage, chasse, pincement par roue, angle de poussée, angle de pivot.

Conventions (identiques aux champs de GeometrieVoiture, en degrés décimaux) :
  • carrossage négatif = haut de la roue incliné vers l'intérieur ;
  • pincement positif = roue pincée (toe-in), négatif = ouverture (toe-out), valeur PAR ROUE ;
  • chaque angle est une plage (min, nominal, max) ; une valeur absente du manuel reste None.

Les données ne proviennent que de sources publiées par les constructeurs (manuels d'atelier publics) ou de sources
citées ; une valeur incertaine est marquée « À vérifier » dans ses remarques. Chaque fichier de marque (tesla.py…)
fournit une liste SPECS ; elles sont réunies ici.
"""
import re
from dataclasses import asdict, dataclass, field
from decimal import Decimal

ANGLES = [
    # clé, libellé, champs mesurés de GeometrieVoiture
    ("carrossage_av", "Carrossage avant", ("carrossage_avant_gauche", "carrossage_avant_droit")),
    ("carrossage_ar", "Carrossage arrière", ("carrossage_arriere_gauche", "carrossage_arriere_droit")),
    ("chasse", "Chasse", ("chasse_gauche", "chasse_droite")),
    ("pincement_av", "Pincement avant (par roue)", ("pincement_avant_gauche", "pincement_avant_droit")),
    ("pincement_ar", "Pincement arrière (par roue)", ("pincement_arriere_gauche", "pincement_arriere_droit")),
    ("poussee", "Angle de poussée", ("poussee_arriere",)),
    ("angle_pivot", "Angle de pivot", ("angle_pivot",)),
]
CHAMP_VERS_ANGLE = {c: cle for cle, _l, champs in ANGLES for c in champs}


def pm(nominal, tolerance):
    """nominal ± tolérance → (min, nominal, max)."""
    n, t = Decimal(str(nominal)), Decimal(str(tolerance))
    return (n - t, n, n + t)


def plage(minimum, maximum, nominal=None):
    mi, ma = Decimal(str(minimum)), Decimal(str(maximum))
    return (mi, Decimal(str(nominal)) if nominal is not None else (mi + ma) / 2, ma)


def limites(tolerance):
    """Seulement une tolérance, sans valeur nominale publiée (ex. angle de poussée ± 0,25°)."""
    t = Decimal(str(tolerance))
    return (-t, Decimal("0"), t)


@dataclass
class Spec:
    marque: str
    modele: str
    generation: str
    source: str
    phase: str = ""                   # vide = toutes les phases de la génération
    libelle: str = ""                 # « suspension pneumatique », « avec lest »…
    variantes: str = ""               # expression régulière sur le nom de la variante
    exclure: str = ""
    moteurs: str = ""                 # expression régulière sur les codes moteur liés au modèle
    carrossage_av: tuple = None
    carrossage_ar: tuple = None
    chasse: tuple = None
    pincement_av: tuple = None
    pincement_ar: tuple = None
    poussee: tuple = None
    angle_pivot: tuple = None
    ecart_carrossage_av: Decimal = None   # écart maximal gauche / droite
    ecart_carrossage_ar: Decimal = None
    ecart_chasse: Decimal = None
    ecart_pincement_av: Decimal = None
    ecart_pincement_ar: Decimal = None
    remarques: str = ""
    a_verifier: list = field(default_factory=list)


def _toutes():
    from . import alfa_romeo, audi, bmw, chrysler, cadillac, chevrolet, citroen, daewoo, dodge, ford, ford_usa, gm_usa, honda, hyundai, infiniti, jaguar, jeep, kia, lancia, land_rover, lexus, mazda, mg, mercedes, mini, mitsubishi, nissan, opel, peugeot, plymouth, porsche, rover, saab, skoda, subaru, suzuki, tesla, toyota, volkswagen, volvo
    return [*tesla.SPECS, *kia.SPECS, *hyundai.SPECS, *porsche.SPECS, *infiniti.SPECS, *nissan.SPECS, *mitsubishi.SPECS, *volkswagen.SPECS, *audi.SPECS, *skoda.SPECS, *ford.SPECS, *opel.SPECS, *citroen.SPECS, *peugeot.SPECS, *land_rover.SPECS, *mini.SPECS, *saab.SPECS, *bmw.SPECS, *jaguar.SPECS, *mazda.SPECS, *honda.SPECS, *subaru.SPECS, *jeep.SPECS, *dodge.SPECS, *chrysler.SPECS, *volvo.SPECS, *mercedes.SPECS, *alfa_romeo.SPECS, *lancia.SPECS, *rover.SPECS, *mg.SPECS, *toyota.SPECS, *lexus.SPECS, *suzuki.SPECS, *daewoo.SPECS, *chevrolet.SPECS, *cadillac.SPECS, *ford_usa.SPECS, *gm_usa.SPECS, *plymouth.SPECS]


def _norm(x):
    return re.sub(r"\s+", " ", str(x or "")).strip().casefold()


def _codes_moteurs(modele, exemplaire=None):
    codes = []
    for source in (exemplaire, modele):
        try:
            codes += [m.code_moteur for m in source.moteurs.all()] if source is not None else []
        except Exception:
            pass
    return codes


def correspond(s, modele, exemplaire=None, codes_moteurs=None):
    """La fiche s s'applique-t-elle à ce VoitureModele (marque, modèle, génération, phase, variante, moteur) ?"""
    if modele is None:
        return False
    marque = _norm(getattr(getattr(modele, "voiture_marque", None), "nom_marque", ""))
    if (_norm(s.marque), _norm(s.modele), _norm(s.generation)) != (marque, _norm(modele.nom_modele),
                                                                   _norm(modele.generation)):
        return False
    if s.phase and _norm(s.phase) != _norm(getattr(modele, "phase", "")):
        return False
    variante = modele.nom_variante or ""
    if s.variantes and not re.search(s.variantes, variante, re.I):
        return False
    if s.exclure and re.search(s.exclure, variante, re.I):
        return False
    if s.moteurs:
        codes = codes_moteurs if codes_moteurs is not None else _codes_moteurs(modele, exemplaire)
        if not any(re.search(s.moteurs, c, re.I) for c in codes):
            return False
    return True


def chercher(modele, exemplaire=None):
    """Valeurs constructeur applicables à un VoitureModele (variante et code moteur compris)."""
    if modele is None:
        return []
    return [s for s in _toutes() if correspond(s, modele, exemplaire)]


def en_json(s):
    """Spec → dict sérialisable (Decimal → str), enregistré dans GeometrieVoiture.specs_constructeur."""
    d = asdict(s)
    for k, v in list(d.items()):
        if isinstance(v, tuple):
            d[k] = [str(x) for x in v]
        elif isinstance(v, Decimal):
            d[k] = str(v)
    return d


def _dec(x):
    try:
        return Decimal(str(x))
    except Exception:
        return None


def tableau(geometrie, specs=None):
    """
    Lignes de comparaison mesures / valeurs constructeur :
    {"libelle", "coin", "mesure", "min", "nominal", "max", "ok"} (ok None si pas de valeur constructeur).
    """
    specs = specs if specs is not None else (getattr(geometrie, "specs_constructeur", None) or {})
    if not specs:
        return []
    coins = {"gauche": "G", "droit": "D", "droite": "D"}
    lignes = []
    for cle, libelle, champs in ANGLES:
        p = specs.get(cle)
        bornes = [_dec(x) for x in p] if p else None
        for champ in champs:
            mesure = _dec(getattr(geometrie, champ, None))
            coin = next((v for k, v in coins.items() if champ.endswith(k)), "")
            ok = None
            if bornes and mesure is not None:
                ok = bornes[0] <= mesure <= bornes[2]
            lignes.append({"libelle": libelle, "coin": coin, "champ": champ, "mesure": mesure,
                           "min": bornes[0] if bornes else None, "nominal": bornes[1] if bornes else None,
                           "max": bornes[2] if bornes else None, "ok": ok})
    # Écarts gauche / droite
    for cle, gauche, droite, libelle in (("ecart_carrossage_av", "carrossage_avant_gauche", "carrossage_avant_droit", "Écart de carrossage avant G/D"),
                                         ("ecart_carrossage_ar", "carrossage_arriere_gauche", "carrossage_arriere_droit", "Écart de carrossage arrière G/D"),
                                         ("ecart_chasse", "chasse_gauche", "chasse_droite", "Écart de chasse G/D"),
                                         ("ecart_pincement_av", "pincement_avant_gauche", "pincement_avant_droit", "Écart de pincement avant G/D"),
                                         ("ecart_pincement_ar", "pincement_arriere_gauche", "pincement_arriere_droit", "Écart de pincement arrière G/D")):
        e = _dec(specs.get(cle)) if specs.get(cle) not in (None, "") else None
        g, d = _dec(getattr(geometrie, gauche, None)), _dec(getattr(geometrie, droite, None))
        if e is None or g is None or d is None:
            continue
        ecart = abs(g - d)
        lignes.append({"libelle": libelle, "coin": "", "champ": "", "mesure": ecart, "min": None, "nominal": None,
                       "max": e, "ok": ecart <= e})
    return lignes
