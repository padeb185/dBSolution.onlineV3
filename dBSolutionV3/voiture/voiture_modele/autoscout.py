"""
Liens de recherche AutoScout24 (consultation, nouvel onglet) selon le pays du tenant :
- le site AutoScout24 du pays quand il existe (filtré sur les annonces de ce pays) ;
- pour un pays européen, en plus « Europe » (autoscout24.com, les 8 pays du réseau) ;
- hors Europe sans site national : autoscout24.com.
"""
from urllib.parse import urlencode

from django.utils.text import slugify
from django.utils.translation import get_language, gettext as _

# Pays → (domaine, code « cy » d'AutoScout24 pour limiter aux annonces du pays, ou None)
SITES = {
    "BE": ("www.autoscout24.be", "B"), "DE": ("www.autoscout24.de", "D"), "AT": ("www.autoscout24.at", "A"),
    "FR": ("www.autoscout24.fr", "F"), "IT": ("www.autoscout24.it", "I"), "ES": ("www.autoscout24.es", "E"),
    "NL": ("www.autoscout24.nl", "NL"), "LU": ("www.autoscout24.lu", "L"),
    "PL": ("www.autoscout24.pl", None), "RO": ("www.autoscout24.ro", None), "HR": ("www.autoscout24.hr", None),
    "CZ": ("www.autoscout24.cz", None), "BG": ("www.autoscout24.bg", None), "HU": ("www.autoscout24.hu", None),
    "SE": ("www.autoscout24.se", None),
}
PAYS_RESEAU = "D,A,B,E,F,I,L,NL"
EUROPE = {
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IE", "IT", "LV", "LT", "LU",
    "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE",                      # Union européenne
    "GB", "CH", "NO", "IS", "LI", "MC", "AD", "SM", "VA", "RS", "ME", "MK", "AL", "BA", "MD", "UA",
}


def _chemin(marque, modele=""):
    chemin = f"/lst/{slugify(marque)}"
    return f"{chemin}/{slugify(modele)}" if modele and slugify(modele) else chemin


def _url(domaine, chemin, params):
    params = {k: v for k, v in params.items() if v}
    return f"https://{domaine}{chemin}" + (f"?{urlencode(params, safe=',')}" if params else "")


def liens_autoscout(marque, modele="", pays=None, annee_debut=None, annee_fin=None):
    """[{"libelle", "url"}] : site du pays, puis Europe (pays européen) ; autoscout24.com sinon."""
    from core.pays import pays_societe, nom_pays
    pays = (pays or pays_societe() or "").upper()
    chemin = _chemin(marque, modele)
    annees = {"fregfrom": annee_debut, "fregto": annee_fin}
    liens = []
    site = SITES.get(pays)
    if site:
        domaine, cy = site
        if pays == "BE":   # site bilingue : néerlandais ou français selon la langue de l'utilisateur
            chemin_pays = ("/nl" if (get_language() or "").startswith("nl") else "/fr") + chemin
        else:
            chemin_pays = chemin
        liens.append({"libelle": f"AutoScout24 {nom_pays(pays)}", "url": _url(domaine, chemin_pays, {"cy": cy, **annees})})
    if pays in EUROPE:
        liens.append({"libelle": _("AutoScout24 Europe"),
                      "url": _url("www.autoscout24.com", chemin, {"cy": PAYS_RESEAU, **annees})})
    if not liens:
        liens.append({"libelle": "AutoScout24", "url": _url("www.autoscout24.com", chemin, annees)})
    return liens
