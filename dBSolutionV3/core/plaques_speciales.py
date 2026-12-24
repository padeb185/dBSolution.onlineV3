"""
Plaques d'immatriculation spéciales des professionnels (marchand, essai, garage, provisoire) : reconnaissance par
le numéro, pour changer la couleur de la plaque en gardant son format. Indépendant de Django.

    plaque_speciale("Belgique", "Z-ABC-123")  ->  {"type": "be_marchand", "libelle": "Plaque marchand", ...}
    plaque_speciale("BE", "1-ABC-123")        ->  None (plaque ordinaire)

Pays : nom français de l'exemplaire (« Belgique ») ou code ISO (« BE »).

Belgique – plaques commerciales, caractères vert mousse sur fond blanc (depuis le 01/01/2021) :
    Z marchand, Y essai, V professionnelle, U nationale ; lettre, puis trois lettres et trois chiffres.
    Avant 2021 : groupe de lettres commençant par Z (marchand) ou ZZ (essai), avec ou sans chiffre d'index.
France – W garage et WW provisoire : caractères noirs sur fond rose (depuis le 01/01/2026), sans identifiant
    territorial à droite (remplacé par la date de fin de validité).
Allemagne – numéro tout en chiffres après le code du district :
    05 (contrôle), 06 (professionnels : constructeurs, marchands, ateliers), 07 (collection) : caractères et bord
    rouges ; 03 / 04 : plaque de courte durée, champ jaune à droite (date de fin), sans champ européen.
Luxembourg – « plaques rouges » des professionnels : aspect non documenté par la SNCA, non traité.
Les teintes sont approchées (aucune référence de couleur officielle n'est publiée dans les sources lues).
"""
import re

BLANC, NOIR = "#FFFFFF", "#000000"
VERT_MOUSSE = "#1F5A3A"       # Belgique, plaques commerciales depuis 2021
VERT_ANCIEN = "#2E8B57"       # Belgique, plaques marchand / essai d'avant 2021
ROSE = "#F4A6C0"              # France, W garage et WW depuis 2026
ROUGE = "#C8102E"             # Allemagne, 05 / 06 / 07
JAUNE = "#FFD500"             # Allemagne, champ de date des plaques de courte durée

PAYS = {"belgique": "BE", "france": "FR", "allemagne": "DE", "luxembourg": "LU"}

_BE_NOUVEAU = re.compile(r"^([ZYVU])[A-Z]{3}\d{3}$")
_BE_ANCIEN = re.compile(r"^\d?(Z[A-Z]{2})\d{3}$")
_FR = re.compile(r"^(WW?)\d{3}[A-Z]{2}$")
_DE = re.compile(r"^[A-ZÄÖÜ]{1,3}(0[3-7])\d{2,4}$")

_BE_TYPES = {"Z": ("be_marchand", "Plaque marchand"), "Y": ("be_essai", "Plaque essai"),
             "V": ("be_professionnelle", "Plaque professionnelle"), "U": ("be_nationale", "Plaque nationale")}
_DE_TYPES = {"05": ("de_controle", "Plaque rouge de contrôle (05)"),
             "06": ("de_professionnel", "Plaque rouge de professionnel (06)"),
             "07": ("de_collection", "Plaque rouge de collection (07)")}


def _compact(numero):
    return re.sub(r"[\s.\-·_]", "", (numero or "").upper())


def _code_pays(pays):
    p = (pays or "").strip()
    return PAYS.get(p.lower(), p.upper())


def _style(type_, libelle, texte=NOIR, fond=BLANC, bordure=None, bande_droite="", sans_euro=False):
    return {"type": type_, "libelle": libelle, "texte": texte, "fond": fond, "bordure": bordure or texte,
            "bande_droite": bande_droite, "sans_euro": sans_euro}


def plaque_speciale(pays, numero):
    """Style d'une plaque spéciale ({type, libelle, texte, fond, bordure, bande_droite, sans_euro}) ou None."""
    code, n = _code_pays(pays), _compact(numero)
    if not n:
        return None
    if code == "BE":
        m = _BE_NOUVEAU.match(n)
        if m:
            type_, libelle = _BE_TYPES[m.group(1)]
            return _style(type_, libelle, texte=VERT_MOUSSE)
        m = _BE_ANCIEN.match(n)
        if m:
            essai = m.group(1).startswith("ZZ")
            return _style("be_essai" if essai else "be_marchand",
                          "Plaque essai (avant 2021)" if essai else "Plaque marchand (avant 2021)", texte=VERT_ANCIEN)
    elif code == "FR":
        m = _FR.match(n)
        if m:
            ww = m.group(1) == "WW"
            return _style("fr_ww" if ww else "fr_w_garage", "Immatriculation provisoire WW" if ww else "W garage",
                          fond=ROSE, bordure=NOIR, bande_droite="aucune")
    elif code == "DE":
        m = _DE.match(n)
        if m:
            prefixe = m.group(1)
            if prefixe in ("03", "04"):
                return _style("de_courte_duree", "Plaque de courte durée (03 / 04)", bande_droite=JAUNE, sans_euro=True)
            type_, libelle = _DE_TYPES[prefixe]
            return _style(type_, libelle, texte=ROUGE)
    return None
