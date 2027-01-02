"""
Plaque d'immatriculation en SVG pour les PDF (récapitulatif, certificat de cession, contrat de location) :
même dessin que l'application (carscosts_app/lib/widgets/plaque.dart) et dBSolution : bande bleue UE (étoiles
+ code pays) ou écusson suisse, Union Jack (Royaume-Uni), bande droite (Italie), fond, couleur du texte et
bordure propres au pays, largeur fixe de 9 caractères ; Monaco et plaques 2:1 des États-Unis, du Canada
et du Mexique (État / province en haut, devise ou comté en bas).
"""
import math
from html import escape

from core.polices_plaques import numero_svg

BLANC, NOIR, ROUGE = "#FFFFFF", "#000000", "#C8102E"
# pays : (code sur la bande, fond, texte, bordure, étoiles UE)
STYLES = {
    "BE": ("B", BLANC, "#8B0000", "#8B0000", True), "LU": ("L", "#FFEB3B", NOIR, NOIR, True),
    "NL": ("NL", "#F7C600", NOIR, NOIR, True), "FR": ("F", BLANC, NOIR, NOIR, True),
    "DE": ("D", BLANC, NOIR, NOIR, True), "AT": ("A", BLANC, NOIR, ROUGE, True),
    "IE": ("IRL", BLANC, NOIR, NOIR, True), "IT": ("I", BLANC, NOIR, NOIR, True),
    "ES": ("E", BLANC, NOIR, NOIR, True), "PT": ("P", BLANC, NOIR, NOIR, True),
    "GR": ("GR", BLANC, NOIR, NOIR, True), "CY": ("CY", BLANC, NOIR, NOIR, True),
    "MT": ("M", BLANC, NOIR, NOIR, True), "DK": ("DK", BLANC, NOIR, ROUGE, True),
    "SE": ("S", BLANC, NOIR, NOIR, True), "FI": ("FIN", BLANC, NOIR, NOIR, True),
    "EE": ("EST", BLANC, NOIR, NOIR, True), "LV": ("LV", BLANC, NOIR, NOIR, True),
    "LT": ("LT", BLANC, NOIR, NOIR, True), "PL": ("PL", BLANC, NOIR, NOIR, True),
    "CZ": ("CZ", BLANC, NOIR, NOIR, True), "SK": ("SK", BLANC, NOIR, NOIR, True),
    "HU": ("H", BLANC, NOIR, NOIR, True), "SI": ("SLO", BLANC, NOIR, "#00843D", True),
    "HR": ("HR", BLANC, NOIR, NOIR, True), "RO": ("RO", BLANC, NOIR, NOIR, True),
    "BG": ("BG", BLANC, NOIR, NOIR, True), "GB": ("UK", BLANC, NOIR, NOIR, False),
    "NO": ("N", BLANC, NOIR, NOIR, False), "CH": ("CH", BLANC, NOIR, NOIR, False),
}
BLEU_UE, JAUNE_UE, GRIS_BANDE = "#003399", "#FFDD00", "#374151"
BLEU_FRANCE = "#4A84C5"                          # bandes de la plaque française (voiture_exemplaire/departements.py)
CARACTERES = 9


def plaque_svg(numero, pays, hauteur=34, region="", comte=""):
    numero = (numero or "").upper().strip()
    if not numero:
        return ""
    code_pays = (pays or "").upper()
    if code_pays == "MC":
        return _monaco(numero, hauteur)
    if code_pays in ("US", "CA", "MX"):
        return _amerique(numero, code_pays, region, comte, hauteur)
    code, fond, texte, bordure, etoiles = STYLES.get(code_pays, (code_pays, BLANC, NOIR, NOIR, False))
    defaut = code_pays not in STYLES
    # Plaque de professionnel (marchand, essai, W garage, plaque rouge…) : la couleur change, le format reste
    from core.plaques_speciales import plaque_speciale
    speciale = plaque_speciale(code_pays, numero)
    if speciale:
        fond, texte, bordure = speciale["fond"], speciale["texte"], speciale["bordure"]
        if speciale["sans_euro"]:
            code = ""
    h = float(hauteur)
    taille = h * 0.58
    largeur_car = taille * 0.68                       # Arial gras, majuscules et chiffres
    zone = max(CARACTERES, len(numero)) * largeur_car + 2 * h * 0.2
    # France : bandes bleues 15 % plus étroites (0,62 × 0,85 de la hauteur)
    bande = (h * 0.527 if code_pays == "FR" else h * 0.62) if code else 0
    # Italie : bande bleue à droite ; France : bande bleue à droite avec le numéro du département
    droite = h * 0.32 if code_pays == "IT" else (h * 0.527 if code_pays == "FR" else 0)
    bleu = BLEU_FRANCE if code_pays == "FR" else BLEU_UE
    couleur_droite = bleu
    if speciale and speciale["bande_droite"] == "aucune":
        droite = 0                                    # France, W garage / WW : pas d'identifiant territorial
    elif speciale and speciale["bande_droite"]:
        droite, couleur_droite = h * 0.5, speciale["bande_droite"]   # Allemagne, courte durée : champ jaune
    l = bande + zone + droite
    e = max(1.0, h * 0.06)
    r = h * 0.12
    parties = [f'<rect x="{e / 2:.2f}" y="{e / 2:.2f}" width="{l - e:.2f}" height="{h - e:.2f}" rx="{r:.2f}" '
               f'fill="{fond}" stroke="{bordure}" stroke-width="{e:.2f}"/>']
    if code == "CH":
        # Écusson suisse
        sx, sy, ox, oy = h * 0.45 / 32, h * 0.53 / 38, (bande - h * 0.45) / 2, (h - h * 0.53) / 2
        p = lambda x, y: f"{ox + x * sx:.2f},{oy + y * sy:.2f}"  # noqa: E731
        parties.append(f'<path d="M{p(2, 2)} L{p(30, 2)} L{p(30, 17)} C{p(30, 27)} {p(23, 33)} {p(16, 36)} '
                       f'C{p(9, 33)} {p(2, 27)} {p(2, 17)} Z" fill="#DA291C"/>')
        parties.append(f'<rect x="{ox + 13.25 * sx:.2f}" y="{oy + 8 * sy:.2f}" width="{5.5 * sx:.2f}" height="{18 * sy:.2f}" fill="#fff"/>')
        parties.append(f'<rect x="{ox + 7 * sx:.2f}" y="{oy + 14.25 * sy:.2f}" width="{18 * sx:.2f}" height="{5.5 * sy:.2f}" fill="#fff"/>')
    elif code_pays == "GB":
        # Union Jack au-dessus de « UK » sur bande blanche (depuis 2021)
        lw, lh = h * 0.46, h * 0.28
        ox, oy = (bande - lw) / 2, h * 0.2
        sx, sy = lw / 30, lh / 18
        L = lambda x1, y1, x2, y2, c, w: (f'<line x1="{ox + x1 * sx:.2f}" y1="{oy + y1 * sy:.2f}" x2="{ox + x2 * sx:.2f}" '  # noqa: E731
                                          f'y2="{oy + y2 * sy:.2f}" stroke="{c}" stroke-width="{w * sy:.2f}"/>')
        parties.append(f'<line x1="{bande:.2f}" y1="{e:.2f}" x2="{bande:.2f}" y2="{h - e:.2f}" stroke="#D1D5DB" stroke-width="0.6"/>')
        parties.append(f'<rect x="{ox:.2f}" y="{oy:.2f}" width="{lw:.2f}" height="{lh:.2f}" fill="#012169"/>')
        for c, w in (("#FFFFFF", 3.6), (ROUGE, 1.2)):
            parties += [L(0, 0, 30, 18, c, w), L(30, 0, 0, 18, c, w)]
        for c, w in (("#FFFFFF", 6), (ROUGE, 3.6)):
            parties += [L(15, 0, 15, 18, c, w), L(0, 9, 30, 9, c, w)]
        parties.append(f'<text x="{bande / 2:.2f}" y="{h * 0.8:.2f}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" '
                       f'font-weight="bold" font-size="{h * 0.25:.2f}" fill="{NOIR}">UK</text>')
    elif code:
        couleur = GRIS_BANDE if defaut else bleu
        parties.append(f'<path d="M{e / 2 + r:.2f},{e / 2:.2f} H{bande:.2f} V{h - e / 2:.2f} H{e / 2 + r:.2f} '
                       f'Q{e / 2:.2f},{h - e / 2:.2f} {e / 2:.2f},{h - e / 2 - r:.2f} V{e / 2 + r:.2f} '
                       f'Q{e / 2:.2f},{e / 2:.2f} {e / 2 + r:.2f},{e / 2:.2f} Z" fill="{couleur}"/>')
        cx = bande / 2
        if etoiles:
            cy, rayon = h * 0.30, h * 0.4 * 0.35
            for i in range(12):
                a = -math.pi / 2 + i * math.pi / 6
                parties.append(f'<circle cx="{cx + math.cos(a) * rayon:.2f}" cy="{cy + math.sin(a) * rayon:.2f}" '
                               f'r="{h * 0.4 * 0.065:.2f}" fill="{JAUNE_UE}"/>')
            y_code = h * 0.82
        else:
            y_code = h * 0.62
        t_code = h * 0.27 if len(code) < 3 else h * 0.22
        parties.append(f'<text x="{cx:.2f}" y="{y_code:.2f}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" '
                       f'font-weight="bold" font-size="{t_code:.2f}" fill="#FFFFFF">{escape(code)}</text>')
    parties.append(numero_svg(numero, code_pays, bande + zone / 2, h / 2, taille, texte, h * 0.02, zone - h * 0.2) or
                   f'<text x="{bande + zone / 2:.2f}" y="{h / 2 + taille * 0.36:.2f}" text-anchor="middle" '
                   f'font-family="Arial, Helvetica, sans-serif" font-weight="bold" font-size="{taille:.2f}" '
                   f'letter-spacing="{h * 0.02:.2f}" fill="{texte}">{escape(numero)}</text>')
    if droite:
        x = bande + zone
        parties.append(f'<path d="M{x:.2f},{e / 2:.2f} H{l - e / 2 - r:.2f} Q{l - e / 2:.2f},{e / 2:.2f} {l - e / 2:.2f},{e / 2 + r:.2f} '
                       f'V{h - e / 2 - r:.2f} Q{l - e / 2:.2f},{h - e / 2:.2f} {l - e / 2 - r:.2f},{h - e / 2:.2f} H{x:.2f} Z" '
                       f'fill="{couleur_droite}"/>')
        if code_pays == "FR" and region:
            parties.append(_texte(x + droite / 2, h * 0.82, h * 0.27 if len(region) < 3 else h * 0.22, "#FFFFFF",
                                  region.upper()))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{l:.1f}" height="{h:.1f}" viewBox="0 0 {l:.2f} {h:.2f}" '
            f'style="vertical-align: middle">{"".join(parties)}</svg>')


def _svg(l, h, parties):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{l:.1f}" height="{h:.1f}" viewBox="0 0 {l:.2f} {h:.2f}" '
            f'style="vertical-align: middle">{"".join(parties)}</svg>')


def _texte(x, y, taille, couleur, contenu, gras=True, espacement=0.0):
    poids = 'font-weight="bold" ' if gras else ""
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" '
            f'{poids}font-size="{taille:.2f}" letter-spacing="{espacement:.2f}" '
            f'fill="{couleur}">{escape(contenu)}</text>')


def _monaco(numero, hauteur):
    """Caractères bleus sur fond blanc, écu losangé + « MC », « PRINCIPAUTE DE MONACO » sous le numéro."""
    bleu = "#1F4FA3"
    h = float(hauteur) * 1.15
    taille = h * 0.5
    zone = max(7, len(numero)) * taille * 0.7
    gauche = h * 0.6
    l = gauche + zone + h * 0.2
    e = max(1.0, h * 0.05)
    parties = [f'<rect x="{e / 2:.2f}" y="{e / 2:.2f}" width="{l - e:.2f}" height="{h - e:.2f}" rx="{h * 0.11:.2f}" '
               f'fill="#FFFFFF" stroke="{bleu}" stroke-width="{e:.2f}"/>']
    sx, sy = h * 0.4 / 20, h * 0.48 / 24
    ox, oy = (gauche - h * 0.4) / 2, h * 0.1
    p = lambda x, y: f"{ox + x * sx:.2f},{oy + y * sy:.2f}"  # noqa: E731
    ecu = f"M{p(1, 1)} L{p(19, 1)} L{p(19, 11)} C{p(19, 17)} {p(15, 21)} {p(10, 23)} C{p(5, 21)} {p(1, 17)} {p(1, 11)} Z"
    parties.append(f'<path d="{ecu}" fill="#FFFFFF" stroke="{ROUGE}" stroke-width="{sx:.2f}"/>')
    for x, y in ((4, 1), (10, 1), (16, 1), (7, 11), (13, 11)):
        parties.append(f'<path d="M{p(x, y)} L{p(x + 3, y + 5)} L{p(x, y + 10)} L{p(x - 3, y + 5)} Z" fill="{ROUGE}"/>')
    parties.append(_texte(gauche / 2, h * 0.86, h * 0.19, bleu, "MC"))
    cx = gauche + zone / 2
    parties.append(numero_svg(numero, "MC", cx, h * 0.42, taille, bleu, h * 0.04, zone) or
                   _texte(cx, h * 0.6, taille, bleu, numero, espacement=h * 0.04))
    parties.append(_texte(cx, h * 0.84, h * 0.13, bleu, "PRINCIPAUTE DE MONACO", gras=False))
    return _svg(l, h, parties)


def _amerique(numero, pays, region, comte, hauteur):
    """Plaque 2:1 : nom de l'État / de la province en haut (couleur et police du modèle réel), légende du haut,
    numéro, devise ou comté en bas ; fond dégradé reprenant les couleurs dominantes du décor (plaques US)."""
    from .plaques import style_amerique
    st = style_amerique(pays, region, comte)
    h = float(hauteur) * 1.6
    l = h * 2
    e = max(1.0, h * 0.035)
    parties = []
    fond = st["fond"]
    if st.get("degrade"):
        stops = "".join(f'<stop offset="{p}%" stop-color="{c}"/>' for c, p in st["degrade"])
        parties.append(f'<defs><linearGradient id="fp-{pays}-{region}" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient></defs>')
        fond = f"url(#fp-{pays}-{region})"
    parties.append(f'<rect x="{e / 2:.2f}" y="{e / 2:.2f}" width="{l - e:.2f}" height="{h - e:.2f}" rx="{h * 0.09:.2f}" '
                   f'fill="{fond}" stroke="{st["texte"]}" stroke-width="{e:.2f}"/>')
    if st.get("bandeau"):
        parties.append(f'<rect x="{e:.2f}" y="{e:.2f}" width="{l - 2 * e:.2f}" height="{h * 0.22:.2f}" fill="{st["bandeau"]}"/>')
    couleur_nom = st.get("couleur_nom") or st["texte"]
    if st.get("police") == "script":
        parties.append(f'<text x="{l / 2:.2f}" y="{h * 0.22:.2f}" text-anchor="middle" '
                       f'font-family="Brush Script MT, Segoe Script, cursive" font-style="italic" font-weight="bold" '
                       f'font-size="{h * 0.2:.2f}" fill="{couleur_nom}">{escape(st["nom"])}</text>')
    else:
        parties.append(_texte(l / 2, h * 0.2, h * 0.15, couleur_nom, st["nom"].upper(), espacement=h * 0.008))
    if st.get("haut"):
        parties.append(_texte(l / 2, h * 0.3, h * 0.08, couleur_nom, st["haut"], gras=False))
    taille = min(h * 0.42, (l * 0.86) / max(1, len(numero)) / 0.66)
    parties.append(numero_svg(numero, pays, l / 2, h * 0.54, taille, st["texte"], h * 0.01, l * 0.88) or
                   _texte(l / 2, h * 0.54 + taille * 0.36, taille, st["texte"], numero, espacement=h * 0.01))
    if st["bas"]:
        parties.append(_texte(l / 2, h * 0.9, h * 0.11, st.get("couleur_bas") or st["texte"], st["bas"], gras=False))
    return _svg(l, h, parties)
