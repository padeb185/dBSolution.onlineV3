"""
Lecture d'une police d'assurance ou d'une carte verte (PDF ou photo) pour préremplir le formulaire.

Moteur : l'API Claude (ANTHROPIC_API_KEY du .env, comme la lecture des tickets de carburant) ; le document
est envoyé à Anthropic et la réponse est un JSON structuré. Les PDF scannés sont lus aussi.
Sans clé API, la lecture n'est pas disponible (le formulaire reste à remplir à la main).

Rien n'est enregistré par la lecture : les valeurs sont proposées dans le formulaire, à vérifier avant
l'enregistrement.
"""
import base64
import json
import re
from datetime import datetime
from decimal import Decimal, InvalidOperation

from django.conf import settings

URL_API = "https://api.anthropic.com/v1/messages"
MODELE_DEFAUT = "claude-haiku-5-5"
TAILLE_MAX = 10 * 1024 * 1024
TYPES = {"application/pdf", "image/jpeg", "image/png", "image/webp"}
COUVERTURES = ("rc", "mini_omnium", "omnium", "omnium_financiere")
FREQUENCES = ("mensuel", "annuel")
MODES = ("virement", "domiciliation", "cash", "carte")


class LectureImpossible(Exception):
    pass


def disponible():
    return bool(getattr(settings, "ANTHROPIC_API_KEY", ""))


def type_media(contenu, nom=""):
    if contenu[:5] == b"%PDF-":
        return "application/pdf"
    if contenu[:3] == b"\xff\xd8\xff":
        return "image/jpeg"
    if contenu[:8] == b"\x89PNG\r\n\x1a\n":
        return "image/png"
    if contenu[:4] == b"RIFF" and contenu[8:12] == b"WEBP":
        return "image/webp"
    return ""


CONSIGNE_POLICE = (
    "Tu lis un document d'assurance automobile (conditions particulières, avis d'échéance, attestation ou "
    "contrat). Réponds uniquement par un objet JSON, sans texte autour, avec les clés : "
    '"compagnie" (nom de l\'assureur, ou ""), "courtier" (intermédiaire / courtier, ou ""), '
    '"numero_contrat" (numéro de police, ou ""), "immatriculation" (plaque du véhicule assuré, ou ""), '
    '"vehicule" (marque et modèle, ou ""), "date_debut" et "date_fin" (AAAA-MM-JJ : période de couverture ou '
    'échéance annuelle ; date_fin = veille de l\'échéance suivante si seule l\'échéance est indiquée ; "" si absent), '
    '"type_couverture" ("rc" responsabilité civile seule, "mini_omnium" RC + vol / incendie / bris de vitre / '
    'forces de la nature, "omnium" dégâts matériels tous risques, "omnium_financiere" omnium « valeur à neuf » '
    'liée à un financement, ou ""), '
    '"prime_annuelle" (prime totale annuelle TTC, taxes comprises, ou null), '
    '"prime_mensuelle" (montant mensuel TTC s\'il y a un fractionnement mensuel, ou null), '
    '"frequence_paiement" ("mensuel" ou "annuel" ou ""), '
    '"mode_paiement" ("virement", "domiciliation", "carte", "cash" ou ""), '
    '"franchise" (montant principal de la franchise dégâts matériels en euros, ou null), '
    '"franchise_detail" (texte court des franchises : pourcentage, minimum, maximum, franchise vol / bris de '
    'vitre…, ou ""), "bonus_malus" (degré bonus-malus entier, ou null), '
    '"carte_verte_numero" (numéro de la carte verte / certificat international, ou ""), '
    '"carte_verte_debut" et "carte_verte_fin" (validité de la carte verte AAAA-MM-JJ, ou ""), '
    '"texte" (résumé de 2 lignes maximum). '
    "Utilise le point comme séparateur décimal. N'invente rien : mets null ou \"\" si une valeur ne figure pas "
    "dans le document."
)

CONSIGNE_CARTE_VERTE = (
    "Tu lis une carte verte (certificat international d'assurance automobile). Réponds uniquement par un objet "
    "JSON, sans texte autour, avec les clés : \"compagnie\" (assureur, ou \"\"), \"numero_contrat\" (numéro de "
    "police s'il figure, ou \"\"), \"carte_verte_numero\" (numéro de la carte, ou \"\"), \"immatriculation\" "
    "(plaque, ou \"\"), \"vehicule\" (catégorie, marque, ou \"\"), \"carte_verte_debut\" et \"carte_verte_fin\" "
    "(période de validité AAAA-MM-JJ, ou \"\"), \"texte\" (résumé court). N'invente rien."
)


def _nombre(v):
    if v in (None, ""):
        return None
    s = str(v).replace("€", "").replace("EUR", "").replace(" ", "").replace(" ", "")
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    else:
        s = s.replace(",", ".")
    try:
        d = Decimal(s)
    except InvalidOperation:
        return None
    return d.quantize(Decimal("0.01")) if d >= 0 else None


def _date(v):
    v = str(v or "").strip()[:10]
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d.%m.%Y"):
        try:
            return datetime.strptime(v, fmt).date()
        except ValueError:
            continue
    return None


def plaque(v):
    return re.sub(r"[^A-Z0-9]", "", str(v or "").upper())


def normaliser(donnees):
    """Réponse brute → valeurs prêtes pour le formulaire (dates ISO, montants, choix valides)."""
    d = donnees if isinstance(donnees, dict) else {}
    res = {}
    for k in ("compagnie", "courtier", "numero_contrat", "immatriculation", "vehicule", "franchise_detail",
              "carte_verte_numero", "texte"):
        res[k] = str(d.get(k) or "").strip()[:255]
    res["numero_contrat"] = res["numero_contrat"][:100]
    for k in ("date_debut", "date_fin", "carte_verte_debut", "carte_verte_fin"):
        dt = _date(d.get(k))
        res[k] = dt.isoformat() if dt else ""
    for k in ("prime_annuelle", "prime_mensuelle", "franchise"):
        n = _nombre(d.get(k))
        res[k] = str(n) if n is not None else ""
    pa, pm = _nombre(d.get("prime_annuelle")), _nombre(d.get("prime_mensuelle"))
    if pa and not pm:
        res["prime_mensuelle"] = str((pa / 12).quantize(Decimal("0.01")))
    elif pm and not pa:
        res["prime_annuelle"] = str((pm * 12).quantize(Decimal("0.01")))
    elif pa and pm and abs(pm * 12 - pa) > Decimal("0.01"):
        # Le formulaire exige mensuelle × 12 = annuelle : on garde l'annuelle, la mensuelle en découle
        res["prime_mensuelle"] = str((pa / 12).quantize(Decimal("0.01")))
    t = str(d.get("type_couverture") or "").strip().lower()
    res["type_couverture"] = t if t in COUVERTURES else ""
    f = str(d.get("frequence_paiement") or "").strip().lower()
    res["frequence_paiement"] = f if f in FREQUENCES else ("mensuel" if pm and not pa else "")
    m = str(d.get("mode_paiement") or "").strip().lower()
    res["mode_paiement"] = m if m in MODES else ""
    try:
        bm = int(str(d.get("bonus_malus")).strip())
        res["bonus_malus"] = str(bm) if -10 <= bm <= 30 else ""
    except (TypeError, ValueError):
        res["bonus_malus"] = ""
    return res


def lire(contenu, type_doc="police"):
    """Lit le document (bytes) et retourne les valeurs normalisées. Lève LectureImpossible."""
    import requests
    if not disponible():
        raise LectureImpossible("cle")
    if len(contenu) > TAILLE_MAX:
        raise LectureImpossible("taille")
    media = type_media(contenu)
    if media not in TYPES:
        raise LectureImpossible("format")
    bloc = {"type": "document" if media == "application/pdf" else "image",
            "source": {"type": "base64", "media_type": media, "data": base64.b64encode(contenu).decode()}}
    consigne = CONSIGNE_CARTE_VERTE if type_doc == "carte_verte" else CONSIGNE_POLICE
    try:
        r = requests.post(URL_API, timeout=90, headers={
            "x-api-key": settings.ANTHROPIC_API_KEY, "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        }, json={
            "model": getattr(settings, "ANTHROPIC_MODELE_TICKETS", MODELE_DEFAUT),
            "max_tokens": 1200,
            "messages": [{"role": "user", "content": [bloc, {"type": "text", "text": consigne}]}],
        })
        r.raise_for_status()
    except requests.RequestException as e:
        raise LectureImpossible("api") from e
    texte = "".join(b.get("text", "") for b in r.json().get("content", []) if b.get("type") == "text")
    m = re.search(r"\{.*\}", texte, re.S)
    try:
        donnees = json.loads(m.group(0)) if m else {}
    except ValueError:
        donnees = {}
    return normaliser(donnees)


def correspondances(res, societe=None):
    """Assureur (fiche Assurance) et véhicule (plaque) reconnus, pour présélectionner les listes."""
    from assurance.models import Assurance
    from voiture.voiture_exemplaire.models import VoitureExemplaire
    out = {"assurance": "", "voiture_exemplaire": ""}
    nom = res.get("compagnie", "").lower()
    if nom:
        meilleure = None
        for a in Assurance.objects.exclude(nom_compagnie__isnull=True).exclude(nom_compagnie=""):
            n = a.nom_compagnie.lower().strip()
            if n and (n in nom or nom in n):
                if meilleure is None or len(n) > len(meilleure[1]):
                    meilleure = (a, n)
        if meilleure:
            out["assurance"] = str(meilleure[0].pk)
    p = plaque(res.get("immatriculation"))
    if len(p) >= 4:
        for v in VoitureExemplaire.objects.exclude(immatriculation__isnull=True).only("pk", "immatriculation"):
            if plaque(v.immatriculation) == p:
                out["voiture_exemplaire"] = str(v.pk)
                break
    return out
