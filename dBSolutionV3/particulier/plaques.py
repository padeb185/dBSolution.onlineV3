"""
Plaques d'immatriculation des véhicules de particuliers, comme dans dBSolution :
  • États-Unis : État + comté (voiture/voiture_exemplaire/plaques_usa.py, comtés du US Census Bureau) ;
  • Canada : province / territoire ; Mexique : État (voiture/voiture_exemplaire/plaques_regions.py) ;
  • France : département sur la bande bleue de droite (voiture/voiture_exemplaire/departements.py) ;
  • formats officiels par pays (voiture/voiture_exemplaire/immatriculation.py) : aide à la saisie et mise
    en forme du numéro (1ABC123 → 1-ABC-123) ; un numéro hors format reste accepté tel quel.
Les pays sont des codes ISO (comme l'application) ; dBSolution les nomme en français (particulier/pays.py).
"""
import re

from django.utils.translation import gettext as _

from voiture.voiture_exemplaire import departements, immatriculation, plaques_regions, plaques_usa

from .pays import PAYS

NOMS = dict(PAYS)                                # ISO → nom français (clés de dBSolution)
REGIONS_ISO = {"US": plaques_usa.ETATS, "CA": plaques_regions.CANADA, "MX": plaques_regions.MEXIQUE,
               "FR": departements.DEPARTEMENTS}


def regions(pays):
    """[(code, nom)] des États / provinces (US, CA, MX, triés par nom) ou des départements (FR, par numéro)."""
    pays = (pays or "").upper()
    if pays == "FR":
        return departements.departements()
    table = REGIONS_ISO.get(pays, {})
    return sorted(((code, v[0]) for code, v in table.items()), key=lambda x: x[1])


def region_valide(pays, region):
    return (region or "") in REGIONS_ISO.get((pays or "").upper(), {})


def comtes(etat):
    return plaques_usa.comtes((etat or "").upper())


def comte_sur_plaque(etat):
    v = plaques_usa.ETATS.get((etat or "").upper())
    return bool(v and v[4])


# Plaque personnalisée (tous les pays) : 1 à 8 caractères, lettres A-Z et chiffres
PERSO_MIN, PERSO_MAX = 1, 8
REGEX_PERSO = r"^[A-Z0-9]{%d,%d}$" % (PERSO_MIN, PERSO_MAX)


def formats():
    """{ISO: [{"libelle", "regex"}]} : formats officiels du pays (regex sur la saisie normalisée : majuscules,
    séparateurs ramenés à un espace), dans la langue de la requête."""
    res = {}
    for iso, nom in NOMS.items():
        liste = immatriculation.FORMATS.get(nom)
        if liste:
            res[iso] = [{"libelle": str(libelle), "regex": regex.pattern} for libelle, regex, _gabarit in liste]
    return res


def format_personnalise():
    return {"libelle": _("Personnalisée (%(min)d à %(max)d caractères : A-Z, 0-9)") % {"min": PERSO_MIN, "max": PERSO_MAX},
            "regex": REGEX_PERSO}


def plaque_personnalisee(numero):
    """Numéro personnalisé sans séparateurs (« papa 1 » → « PAPA1 ») ou None s'il ne respecte pas 1-8 × A-Z/0-9."""
    texte = re.sub(r"[\s\-‐-―._·/]+", "", (numero or "").upper())
    return texte if re.match(REGEX_PERSO, texte) else None


def mettre_en_forme(numero, pays):
    """Numéro au format officiel du pays s'il correspond à un format connu, sinon la saisie nettoyée."""
    numero = (numero or "").strip()
    if not numero:
        return ""
    nom = NOMS.get((pays or "").upper())
    try:
        return immatriculation.valider_immatriculation(numero, nom)
    except Exception:
        return immatriculation.normaliser_saisie(numero)[:20]


def style_amerique(pays, region, comte=""):
    """{"nom", "fond", "texte", "bas"} d'une plaque US / CA / MX (PDF)."""
    pays = (pays or "").upper()
    if pays == "US":
        return plaques_usa.style_plaque_usa(region, comte)
    return plaques_regions.style_plaque_region(
        {"CA": plaques_regions.PAYS_CANADA, "MX": plaques_regions.PAYS_MEXIQUE}.get(pays), region)
