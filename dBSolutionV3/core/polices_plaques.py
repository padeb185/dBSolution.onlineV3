"""Police de caractères des plaques d'immatriculation, par pays.

Polices livrées dans theme/static/plaques/ (licences dans theme/static/plaques/licences/) et déclarées dans
theme/static/styles_suite.css ; leurs tracés (polices_plaques_traces.json) servent aux plaques SVG des PDF.
« fe » est la police officielle allemande ; « din » est la DIN 1451, dont dérivent la plupart des plaques
européennes ; les autres sont des polices libres ressemblantes (les originales sont payantes).
Reconstruction : Claude outputs/backup_polices_plaques/construire_polices.py
"""
import json
import re
from functools import lru_cache
from html import escape
from pathlib import Path

DIN, FE, NORDIQUE, NL, UK, AMERIQUE = "din", "fe", "nordique", "nl", "uk", "amerique"

_PAYS = {
    FE: (("DE", "Allemagne"), ("CY", "Chypre"), ("MT", "Malte")),
    NORDIQUE: (("NO", "Norvège"), ("DK", "Danemark")),
    NL: (("NL", "Pays-Bas"),),
    UK: (("GB", "Royaume-Uni"),),
    AMERIQUE: (("US", "États-Unis"), ("CA", "Canada"), ("MX", "Mexique")),
    DIN: (("BE", "Belgique"), ("LU", "Luxembourg"), ("FR", "France"), ("AT", "Autriche"), ("IE", "Irlande"),
          ("IT", "Italie"), ("ES", "Espagne"), ("PT", "Portugal"), ("GR", "Grèce"), ("SE", "Suède"),
          ("FI", "Finlande"), ("EE", "Estonie"), ("LV", "Lettonie"), ("LT", "Lituanie"), ("PL", "Pologne"),
          ("CZ", "Tchéquie"), ("SK", "Slovaquie"), ("HU", "Hongrie"), ("SI", "Slovénie"), ("HR", "Croatie"),
          ("RO", "Roumanie"), ("BG", "Bulgarie"), ("CH", "Suisse"), ("MC", "Monaco")),
}
POLICES = {cle: police for police, pays in _PAYS.items() for codes in pays for cle in codes}


def police_plaque(pays):
    """Nom de la police pour un pays (code ISO ou nom français) ; "" si le pays est inconnu (Arial)."""
    return POLICES.get(str(pays or "").strip(), "")


# Belgique : sceau en relief de la DIV (« CV » dans un ovale) au-dessus du premier tiret, après l'index
# (1-ABC-234, Z-ABC-123…). Dessin dans un cadre de 24 × 36, de la couleur du numéro.
SCEAU_DIV = ('<g fill="none" stroke="{couleur}" stroke-linecap="round" stroke-linejoin="round">'
             '<ellipse cx="12" cy="18" rx="10.4" ry="16.4" stroke-width="2.6"/>'
             '<path d="M16.6 10.5C14.6 6.4 9.4 6.6 7.4 12.2C5.4 18 6.2 26.6 10.4 28.8C13.4 30.2 16.2 28.2 17.2 24.6" stroke-width="2.2"/>'
             '<path d="M8.6 12.6L12 24.6L16.8 11.6" stroke-width="2.2"/></g>')
_INDEX_BELGE = re.compile(r"^\s*[0-9A-Za-z]-")


def a_sceau_div(pays, numero):
    """Vrai pour une plaque belge dont l'index (un seul caractère) est suivi d'un tiret."""
    return str(pays or "").strip() in ("BE", "Belgique") and bool(_INDEX_BELGE.match(str(numero or "")))


# Allemagne : après le code du district (1 à 3 lettres), la vignette du contrôle technique au-dessus du sceau de
# l'administration. Cadre de 46 × 86 (hauteur des lettres). La couleur réelle de la vignette dépend de l'année
# d'échéance, inconnue ici : orange par défaut. Le blason est neutre (chaque Land a le sien).
_SCEAU_DE = ('<circle cx="23" cy="{y}" r="21" fill="#E5E7EB" stroke="#6B7280" stroke-width="2"/>'
             '<path transform="translate(0 {dy})" d="M15 54H31V65C31 70.5 27.5 74 23 76C18.5 74 15 70.5 15 65Z" fill="#FFFFFF" stroke="#374151" stroke-width="1.6"/>'
             '<path transform="translate(0 {dy})" d="M15.8 62H30.2V65C30.2 70 27 73.3 23 75.1C19 73.3 15.8 70 15.8 65Z" fill="#C8102E"/>')
_VIGNETTE_DE = ('<circle cx="23" cy="19" r="18" fill="#F28C28" stroke="#7C2D12" stroke-width="1.6"/>'
                '<circle cx="23" cy="19" r="9" fill="none" stroke="#1F2937" stroke-width="1.6"/>'
                '<path d="M17 4.5A15.6 15.6 0 0 1 29 4.5" fill="none" stroke="#1F2937" stroke-width="4"/>')
MACARONS_DE = _VIGNETTE_DE + _SCEAU_DE.format(y=63, dy=0)
SCEAU_SEUL_DE = _SCEAU_DE.format(y=43, dy=-20)
LARGEUR_MACARONS = 0.56                          # em, à la place de l'espace ou du tiret
_NUMERO_ALLEMAND = re.compile(r"^\s*([A-ZÄÖÜ]{1,3})(\s*-\s*|\s+)((?:[A-Z]{1,2}[\s-]*)?\d{1,6}\s*[A-Z]?)\s*$", re.I)


def decoupe_allemande(pays, numero):
    """(district, séparateur, suite, macarons SVG) d'une plaque allemande, ou None.

    Les plaques rouges (05 / 06 / 07), de courte durée (03 / 04) et d'exportation (HH 1234 A) n'ont que le sceau."""
    if str(pays or "").strip() not in ("DE", "Allemagne"):
        return None
    m = _NUMERO_ALLEMAND.match(str(numero or ""))
    if not m:
        return None
    return m[1], m[2], m[3], SCEAU_SEUL_DE if re.match(r"0[3-7]|\d+\s*[A-Z]", m[3], re.I) else MACARONS_DE


def police_numero(pays, numero):
    """Police du numéro : en Allemagne, caractères étroits (FE-Engschrift) dès 9 caractères, comme sur les plaques."""
    police = police_plaque(pays)
    if police == FE and decoupe_allemande(pays, numero) and sum(c.isalnum() for c in numero) >= 9:
        return "fe-eng"
    return police


@lru_cache(maxsize=1)
def _traces():
    return json.loads((Path(__file__).parent / "polices_plaques_traces.json").read_text(encoding="utf-8"))


def numero_svg(numero, pays, x, y, taille, couleur, espacement=0.0, largeur_max=None):
    """Numéro dessiné en tracés, centré sur (x, y), ou None (police ou caractère absent : garder le texte Arial).

    Un texte transparent est conservé pour pouvoir chercher et copier le numéro dans le PDF."""
    police = _traces().get(police_numero(pays, numero))
    if not police or not numero or any(c not in police["glyphes"] for c in numero):
        return None
    em, glyphes = police["em"], police["glyphes"]
    pas = espacement * em / taille
    sceau = numero.index("-") if a_sceau_div(pays, numero) else -1
    marge = em * 0.08 if sceau >= 0 else 0            # tiret surmonté du sceau : intervalle élargi
    signes = [(*glyphes[c], "") for c in numero]
    allemande = decoupe_allemande(pays, numero)
    if allemande:
        district, _, suite, macarons = allemande
        signes = ([(*glyphes[c], "") for c in district] + [(em * LARGEUR_MACARONS, "", macarons)]
                  + [(*glyphes[c], "") for c in suite])
    largeur = sum(s[0] for s in signes) + pas * (len(signes) - 1) + 2 * marge
    echelle = taille / em
    if largeur_max and largeur * echelle > largeur_max:
        echelle = largeur_max / largeur
    curseur, traces = x - largeur * echelle / 2, []
    base = y + police["cap"] * echelle / 2
    for i, (avance, trace, macarons) in enumerate(signes):
        if i == sceau:
            curseur += marge * echelle
        if trace:
            traces.append(f'<path transform="matrix({echelle:.5f} 0 0 {-echelle:.5f} {curseur:.2f} {base:.2f})" d="{trace}"/>')
        if macarons:
            k = police["cap"] * echelle / 86
            traces.append(f'<g transform="matrix({k:.5f} 0 0 {k:.5f} {curseur + avance * echelle / 2 - 23 * k:.2f} '
                          f'{base - police["cap"] * echelle:.2f})">{macarons}</g>')
        if i == sceau:
            k = em * echelle * 0.4 / 36               # même taille que dans le gabarit HTML (0,4 em)
            haut = base - police["cap"] * echelle
            traces.append(f'<g transform="matrix({k:.5f} 0 0 {k:.5f} {curseur + avance * echelle / 2 - 12 * k:.2f} {haut:.2f})">'
                          f'{SCEAU_DIV.format(couleur=couleur)}</g>')
            curseur += marge * echelle
        curseur += (avance + pas) * echelle
    return (f'<g fill="{couleur}">{"".join(traces)}</g>'
            f'<text x="{x:.2f}" y="{base:.2f}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" '
            f'font-size="{taille:.2f}" fill="{couleur}" fill-opacity="0">{escape(numero)}</text>')
