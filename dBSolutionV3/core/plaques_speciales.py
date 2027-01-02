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
    rouges ; 03 / 04 : plaque de courte durée, champ jaune à droite (date de fin), sans champ européen ;
    1 à 4 chiffres puis une lettre (HH 1234 A) : exportation (FZV § 45), champ rouge à droite (date de fin).
Pays-Bas – plaques de marchand HA / HF / HH / FH + quatre chiffres : fond vert (couleur des caractères non
    donnée par la source : inchangée).
Royaume-Uni – trade plates : caractères rouges sur fond blanc ; seul le numéro à cinq chiffres est reconnu
    (les formes « A1234 » et « 123 ABC » se confondent avec des plaques ordinaires).
Pologne – plaques d'essai des concessionnaires : lettre de voïvodie + six chiffres, caractères verts sur blanc.
Slovaquie – plaques de marchand : série commençant par M (BA-M 123, BA-MA123), caractères rouges.
Bulgarie – plaques de marchand : nnn B nnn, noir sur blanc, bande rouge à droite.
Finlande – plaques d'essai : lettre + trois chiffres, caractères noirs sur fond jaune.
Roumanie – plaques d'essai : code du département + trois chiffres + PROBE, caractères rouges.
Non traités, faute de format ou de couleur dans les sources lues, ou parce que le numéro se confond avec une plaque
ordinaire : Luxembourg, Autriche, Suède, Espagne, Portugal, Irlande, Italie, Suisse, Norvège, Hongrie, Slovénie,
Estonie, Croatie, Danemark, Grèce, Chypre.
Les teintes sont approchées (aucune référence de couleur officielle n'est publiée dans les sources lues).
"""
import re

BLANC, NOIR = "#FFFFFF", "#000000"
VERT_MOUSSE = "#1F5A3A"       # Belgique, plaques commerciales depuis 2021
VERT_ANCIEN = "#2E8B57"       # Belgique, plaques marchand / essai d'avant 2021
ROSE = "#F4A6C0"              # France, W garage et WW depuis 2026
ROUGE = "#C8102E"             # Allemagne, 05 / 06 / 07
JAUNE = "#FFD500"             # Allemagne, champ de date des plaques de courte durée

VERT_NL = "#2E8B57"           # Pays-Bas, fond des plaques de marchand
VERT_PL = "#00843D"           # Pologne, caractères des plaques d'essai des concessionnaires
JAUNE_FI = "#FFD500"          # Finlande, fond des plaques d'essai

PAYS = {"belgique": "BE", "france": "FR", "allemagne": "DE", "luxembourg": "LU", "pays-bas": "NL",
        "royaume-uni": "GB", "pologne": "PL", "slovaquie": "SK", "bulgarie": "BG", "finlande": "FI",
        "roumanie": "RO"}

# Autres pays : code -> (regex sur le numéro sans séparateur, type, libellé, style)
_AUTRES = {
    "NL": (re.compile(r"^(HA|HF|HH|FH)\d{4}$"), "nl_marchand", "Plaque de marchand (handelaarskenteken)",
           {"fond": VERT_NL, "bordure": NOIR}),
    "GB": (re.compile(r"^\d{5}$"), "gb_trade", "Trade plate", {"texte": ROUGE}),
    "PL": (re.compile(r"^[A-Z]\d{6}$"), "pl_essai", "Plaque d'essai de concessionnaire", {"texte": VERT_PL}),
    "SK": (re.compile(r"^[A-Z]{2}M[A-Z]?\d{3}$"), "sk_marchand", "Plaque de marchand (série M)", {"texte": ROUGE}),
    "BG": (re.compile(r"^\d{3}[BВ]\d{3}$"), "bg_marchand", "Plaque de marchand (B)", {"bande_droite": ROUGE}),
    "FI": (re.compile(r"^[A-Z]\d{3}$"), "fi_essai", "Plaque d'essai (KOE)", {"fond": JAUNE_FI, "bordure": NOIR}),
    "RO": (re.compile(r"^[A-Z]{1,2}\d{3}PROBE$"), "ro_essai", "Plaque d'essai (PROBE)", {"texte": ROUGE}),
}

_BE_NOUVEAU = re.compile(r"^([ZYVU])[A-Z]{3}\d{3}$")
_BE_ANCIEN = re.compile(r"^\d?(Z[A-Z]{2})\d{3}$")
_FR = re.compile(r"^(WW?)\d{3}[A-Z]{2}$")
_DE = re.compile(r"^[A-ZÄÖÜ]{1,3}(0[3-7])\d{2,4}$")

_BE_TYPES = {"Z": ("be_marchand", "Plaque marchand"), "Y": ("be_essai", "Plaque essai"),
             "V": ("be_professionnelle", "Plaque professionnelle"), "U": ("be_nationale", "Plaque nationale")}
_DE_EXPORT = re.compile(r"^[A-ZÄÖÜ]{1,3}[ -][1-9]\d{0,3}[ -]?[A-Z]$")     # sur le numéro avec séparateurs (HAB 123 E ≠ H-AB 123E)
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
        if _DE_EXPORT.match((numero or "").strip().upper()):
            return _style("de_exportation", "Plaque d'exportation", bande_droite=ROUGE, sans_euro=True)
        m = _DE.match(n)
        if m:
            prefixe = m.group(1)
            if prefixe in ("03", "04"):
                return _style("de_courte_duree", "Plaque de courte durée (03 / 04)", bande_droite=JAUNE, sans_euro=True)
            type_, libelle = _DE_TYPES[prefixe]
            return _style(type_, libelle, texte=ROUGE)
    elif code in _AUTRES:
        regex, type_, libelle, style = _AUTRES[code]
        if regex.match(n):
            return _style(type_, libelle, **style)
    return None
