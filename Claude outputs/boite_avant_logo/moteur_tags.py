"""
Logo du motoriste (fabricant du moteur) : {% load moteur_tags %} … {{ moteur.motoriste|logo_motoriste }}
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
}


def _sans_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


@lru_cache(maxsize=2048)
def _chemin(nom):
    nom = (nom or "").strip()
    if not nom:
        return ""
    bas = nom.lower()
    noms = [bas, ALIAS.get(bas, "")]
    for n in list(noms):
        if n:
            noms += [n.replace(" ", "-"), n.replace("-", " "), _sans_accents(n), slugify(n)]
    vus = set()
    for dossier in ("moteur", "images/marques"):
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
