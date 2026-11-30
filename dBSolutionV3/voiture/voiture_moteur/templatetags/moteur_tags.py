"""
Logo du motoriste (fabricant du moteur) : {% load moteur_tags %} … {{ moteur.motoriste|logo_motoriste }}
Logo du fabricant d'une boîte de vitesses : {{ boite.fabricant|logo_fabricant_boite }}
Cherche, dans l'ordre, static/moteur/<nom>.png puis static/images/marques/<nom>.png (nom en minuscules,
avec ou sans accents, avec espaces ou tirets), avec quelques alias (PSA → psa, VW → volkswagen…).
Retourne le chemin statique, ou une chaîne vide si aucun logo n'existe (afficher alors le nom seul).
"""
import unicodedata
from functools import lru_cache

from django import template
from django.contrib.staticfiles import finders
from django.templatetags.static import static
from django.utils.text import slugify

register = template.Library()

ALIAS = {
    "vw": "volkswagen", "vag": "volkswagen", "gm": "general motors", "chev": "chevrolet", "olds": "oldsmobile",
    "pont": "pontiac", "toy": "toyota", "cit": "citroën", "mitsu": "mitsubishi", "mercedes": "mercedes-benz",
    "lambo": "lamborghini", "alfa": "alfa-romeo", "alfa romeo": "alfa-romeo", "stellantis": "psa", "prv": "psa",
    "standard": "triumph", "bmc": "austin", "rr": "rolls-royce", "ih": "international harvester",
    "aston martin": "aston-martin", "land rover": "land rover", "detroit diesel": "detroit",
    "renault-nissan": "renault", "jlr": "jaguar", "saic motor": "saic", "sgmw": "wuling",
    # Fabricants des boîtes de vitesses (référentiel voiture_boite/data/boites.py)
    "alpha romeo": "alfa-romeo", "koenigsegg gemera": "koenigsegg", "koenigsegg jesko": "koenigsegg",
    "mazdaspeed": "mazda speed", "zf friedrichshafen": "zf",
}


def _sans_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


@lru_cache(maxsize=4096)
def _chemin(nom, dossiers=("moteur", "images/marques")):
    nom = (nom or "").strip()
    if not nom:
        return ""
    bas = nom.lower()
    noms = [bas, ALIAS.get(bas, "")]
    for n in list(noms):
        if n:
            noms += [n.replace(" ", "-"), n.replace("-", " "), _sans_accents(n), slugify(n)]
    vus = set()
    for dossier in dossiers:
        for n in noms:
            if not n or (dossier, n) in vus:
                continue
            vus.add((dossier, n))
            for ext in (".png", ".svg", ".jpg"):
                if finders.find(f"{dossier}/{n}{ext}"):
                    return f"{dossier}/{n}{ext}"
    return ""


@register.filter
def logo_motoriste(nom):
    chemin = _chemin(nom)
    return static(chemin) if chemin else ""


@register.filter
def logo_fabricant_boite(nom):
    """Logo du fabricant d'une boîte de vitesses : static/boite/, puis static/moteur/, puis les logos de marques."""
    chemin = _chemin(nom, ("boite", "moteur", "images/marques"))
    return static(chemin) if chemin else ""


@register.filter
def logo_marque(nom):
    """Logo d'une marque de véhicule : vignette static/images/marques/mini/ (listes), sinon logo complet."""
    chemin = _chemin(str(nom or ""), ("images/marques/mini", "images/marques"))
    return static(chemin) if chemin else ""


@register.filter
def logo_station(nom, dossier="fuel"):
    """URL du logo d'une station-service / d'un réseau de recharge (static/<dossier>/<nom|slugify>.png), sinon ""."""
    from django.contrib.staticfiles import finders
    from django.templatetags.static import static as _static
    from django.utils.text import slugify
    slug = slugify(nom or "")
    if not slug:
        return ""
    chemin = f"{dossier}/{slug}.png"
    return _static(chemin) if finders.find(chemin) else ""
