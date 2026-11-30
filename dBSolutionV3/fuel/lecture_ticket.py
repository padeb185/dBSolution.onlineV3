"""
Lecture d'un ticket de carburant / de recharge, ou d'une photo de la pompe / de la borne.

Deux moteurs :
- l'API Claude (vision) si ANTHROPIC_API_KEY est configurée (.env) : la photo est envoyée à Anthropic
  et la réponse est un JSON structuré (très bon sur les tickets et les afficheurs à segments) ;
- sinon Tesseract.js dans le navigateur : le texte lu est envoyé ici et analysé par expressions régulières.

Les deux renvoient le même dict :
    {"date": "AAAA-MM-JJ", "quantite": litres ou kWh, "prix_total": €, "prix_unitaire": €/L ou €/kWh,
     "carburant": code TypeCarburant ou "", "station": nom de la liste des stations ou "", "moteur": "claude"|"texte"}
"""
import base64
import json
import re
import unicodedata
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from django.conf import settings

from .stations import BORNES_RECHARGE, STATIONS_CARBURANT

URL_API = "https://api.anthropic.com/v1/messages"
MODELE_DEFAUT = "claude-haiku-5-5"
TAILLE_MAX = 5 * 1024 * 1024
TYPES_IMAGE = {"image/jpeg", "image/png", "image/webp", "image/gif"}


def cle_api():
    return getattr(settings, "ANTHROPIC_API_KEY", "") or ""


def claude_disponible():
    return bool(cle_api())


# ======================================================================
# Outils
# ======================================================================
def _sans_accents(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s or "") if not unicodedata.combining(c)).lower()


def _nombre(txt):
    if txt in (None, ""):
        return None
    s = str(txt).replace(" ", "").replace(" ", "")
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    else:
        s = s.replace(",", ".")
    try:
        v = Decimal(s)
    except InvalidOperation:
        return None
    return v if v > 0 else None


def station_connue(texte, type_plein):
    """Nom de station / réseau de la liste cité dans le texte (le plus long d'abord : « Shell Recharge » avant « Shell »)."""
    t = " " + re.sub(r"[^a-z0-9+]+", " ", _sans_accents(texte)) + " "
    liste = BORNES_RECHARGE if type_plein == "recharge" else STATIONS_CARBURANT
    for nom, _zone in sorted(liste, key=lambda x: -len(x[0])):
        cle = " " + re.sub(r"[^a-z0-9+]+", " ", _sans_accents(nom)).strip() + " "
        if len(cle.strip()) >= 2 and cle in t:
            return nom
    # alias fréquents sur les tickets
    alias = {"total": "TotalEnergies", "esso express": "Esso", "q8 easy": "Q8", "supercharger": "Tesla Supercharger"}
    for a, nom in alias.items():
        if f" {a} " in t and any(n == nom for n, _z in liste):
            return nom
    return ""


CARBURANTS = [
    ("DIESELPLUS", r"(diesel|gazole|gasoil|b7)\s*(\+|plus|premium|ultimate|excellium|v-?power)"),
    ("DIESEL", r"\b(diesel|gazole|gasoil|b7|b10|hvo)\b"),
    ("ESSENCE98", r"\b(98|sp\s*98|super\s*98|e5\s*98|super\s*plus|v-?power|ultimate\s*102|excellium\s*98)\b"),
    ("ESSENCE95", r"\b(95|sp\s*95|e10|e5|euro\s*95|super\s*95|sans\s*plomb)\b"),
    ("LPG", r"\b(lpg|gpl|autogas)\b"),
    ("CNG", r"\b(cng|gnv|erdgas)\b"),
    ("ETHANOL", r"\b(e85|ethanol|bioethanol)\b"),
    ("HYDROGENE", r"\b(h2|hydrog[eè]ne|hydrogen)\b"),
]


def carburant_du_texte(texte):
    t = _sans_accents(texte)
    for code, motif in CARBURANTS:
        if re.search(motif, t):
            return code
    return ""


# ======================================================================
# Analyse d'un texte (Tesseract.js)
# ======================================================================
NB = r"(\d{1,4}(?:[.,\s]\d{3})*[.,]\d{1,3}|\d+)"


def _date_du_texte(texte):
    for m in re.finditer(r"\b(\d{1,2})[/.\-](\d{1,2})[/.\-](\d{2,4})\b", texte):
        j, mo, a = int(m.group(1)), int(m.group(2)), int(m.group(3))
        a = a + 2000 if a < 100 else a
        try:
            d = date(a, mo, j)
        except ValueError:
            continue
        if 2000 <= d.year <= date.today().year + 1:
            return d
    m = re.search(r"\b(20\d{2})-(\d{2})-(\d{2})\b", texte)
    if m:
        try:
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            pass
    return None


def analyser_texte(texte, type_plein="fuel"):
    t = (texte or "").replace("€", " EUR ")
    bas = _sans_accents(t)
    res = {"date": "", "quantite": None, "prix_total": None, "prix_unitaire": None,
           "carburant": "", "station": "", "moteur": "texte"}

    unite = r"(?:kwh|kw\s*h)" if type_plein == "recharge" else r"(?:l|ltr|litres?|liters?)"
    m = re.search(NB + r"\s*" + unite + r"\b", bas)
    if not m:
        etiquette = r"(?:energie|energy|kwh|consomm)" if type_plein == "recharge" else r"(?:volume|quantite|litres?|liters?|menge|qty)"
        m = re.search(etiquette + r"[^0-9\n]{0,20}" + NB, bas)
    if m:
        res["quantite"] = _nombre(m.group(1))

    m = re.search(r"(?:eur|€)\s*/\s*(?:l|kwh)\s*[: ]*" + NB, bas) or re.search(NB + r"\s*(?:eur|€)?\s*/\s*(?:l|kwh)\b", bas) \
        or re.search(r"(?:prix unitaire|p\.?\s?u\.?|unit price|prix/l|preis/l)[^0-9\n]{0,15}" + NB, bas)
    if m:
        res["prix_unitaire"] = _nombre(m.group(1))

    for motif in (r"(?:total(?:\s*ttc|\s*tvac|\s*a payer)?|montant|a payer|bedrag|betrag|amount|summe)[^0-9\n]{0,20}" + NB,
                  r"(?:eur|€)\s*" + NB, NB + r"\s*(?:eur|€)"):
        valeurs = [_nombre(x) for x in re.findall(motif, bas)]
        valeurs = [v for v in valeurs if v and v != res["prix_unitaire"]]
        if valeurs:
            res["prix_total"] = max(valeurs)
            break

    # Cohérence : 2 valeurs connues → la 3e
    q, pt, pu = res["quantite"], res["prix_total"], res["prix_unitaire"]
    if q and pu and not pt:
        res["prix_total"] = (q * pu).quantize(Decimal("0.01"))
    elif pt and pu and not q:
        res["quantite"] = (pt / pu).quantize(Decimal("0.01"))
    elif pt and q and not pu:
        res["prix_unitaire"] = (pt / q).quantize(Decimal("0.001"))

    d = _date_du_texte(t)
    res["date"] = d.isoformat() if d else ""
    res["carburant"] = "" if type_plein == "recharge" else carburant_du_texte(t)
    res["station"] = station_connue(t, type_plein)
    return _nettoyer(res)


def _nettoyer(res):
    for k in ("quantite", "prix_total", "prix_unitaire"):
        v = res.get(k)
        res[k] = float(v) if v not in (None, "") else None
    return res


# ======================================================================
# API Claude (vision)
# ======================================================================
CONSIGNE = (
    "Tu lis une photo de {objet}. Réponds uniquement par un objet JSON, sans texte autour, avec les clés : "
    '"date" (AAAA-MM-JJ ou ""), "quantite" (nombre de {unite} ou null), "prix_total" (montant payé en euros ou null), '
    '"prix_unitaire" (euros par {unite_courte} ou null), "carburant" ({carburants} ou ""), '
    '"station" (enseigne de la station ou du réseau de recharge, ou ""), "texte" (le texte lu, court). '
    "Utilise le point comme séparateur décimal. N'invente rien : mets null ou \"\" si une valeur n'est pas lisible."
)


def lire_avec_claude(image, type_media, type_plein="fuel"):
    import requests

    if type_media not in TYPES_IMAGE:
        type_media = "image/jpeg"
    recharge = type_plein == "recharge"
    consigne = CONSIGNE.format(
        objet="un ticket de recharge électrique ou de l'écran d'une borne de recharge" if recharge
        else "un ticket de station-service ou de l'afficheur d'une pompe à carburant",
        unite="kWh" if recharge else "litres", unite_courte="kWh" if recharge else "litre",
        carburants='"ELECTRICITE"' if recharge else
        '"ESSENCE95", "ESSENCE98", "DIESEL", "DIESELPLUS", "LPG", "CNG", "ETHANOL", "HYDROGENE"',
    )
    reponse = requests.post(URL_API, timeout=60, headers={
        "x-api-key": cle_api(), "anthropic-version": "2023-06-01", "content-type": "application/json",
    }, json={
        "model": getattr(settings, "ANTHROPIC_MODELE_TICKETS", MODELE_DEFAUT),
        "max_tokens": 600,
        "messages": [{"role": "user", "content": [
            {"type": "image", "source": {"type": "base64", "media_type": type_media,
                                         "data": base64.b64encode(image).decode()}},
            {"type": "text", "text": consigne},
        ]}],
    })
    reponse.raise_for_status()
    texte = "".join(b.get("text", "") for b in reponse.json().get("content", []) if b.get("type") == "text")
    m = re.search(r"\{.*\}", texte, re.S)
    donnees = json.loads(m.group(0)) if m else {}

    res = {"date": "", "quantite": _nombre(donnees.get("quantite")), "prix_total": _nombre(donnees.get("prix_total")),
           "prix_unitaire": _nombre(donnees.get("prix_unitaire")), "carburant": "", "station": "", "moteur": "claude"}
    try:
        res["date"] = datetime.strptime(str(donnees.get("date") or "")[:10], "%Y-%m-%d").date().isoformat()
    except ValueError:
        pass
    if not recharge:
        code = str(donnees.get("carburant") or "").upper()
        from .models import TypeCarburant
        res["carburant"] = code if code in TypeCarburant.values else carburant_du_texte(code)
    res["station"] = station_connue(f"{donnees.get('station') or ''} {donnees.get('texte') or ''}", type_plein)
    q, pt, pu = res["quantite"], res["prix_total"], res["prix_unitaire"]
    if pt and pu and not q:
        res["quantite"] = (pt / pu).quantize(Decimal("0.01"))
    elif pt and q and not pu:
        res["prix_unitaire"] = (pt / q).quantize(Decimal("0.001"))
    elif q and pu and not pt:
        res["prix_total"] = (q * pu).quantize(Decimal("0.01"))
    return _nettoyer(res)
