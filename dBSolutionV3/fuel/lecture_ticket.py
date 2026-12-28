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
from collections import Counter
from datetime import date, datetime, timedelta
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
    alias = {"total access": "TotalEnergies", "esso express": "Esso", "q8 easy": "Q8", "supercharger": "Tesla Supercharger"}
    if type_plein != "recharge" and re.search(r"(?:^| )[0oq9]8 (?:station|easy|shop)\b|smiles q8|app q8", t) \
            and any(n == "Q8" for n, _z in liste):
        return "Q8"
    # « Total » seul est aussi le mot « total » des tickets (Total TTC, Total ticket…) : on retire ces emplois
    t_alias = re.sub(r" (?:sous )?total (?:ttc|tvac|ht|htva|ticket|a payer|eur|general|article|articles|tva|du)\b", " ", t)
    t_alias = re.sub(r" total (?=\d)", " ", t_alias)
    for a, nom in alias.items():
        if f" {a} " in t_alias and any(n == nom for n, _z in liste):
            return nom
    return ""


CARBURANTS = [
    ("DIESELPLUS", r"(diesel|gazole|gasoil|b7)\s*(\+|plus|premium|ultimate|excellium|v-?power)"),
    ("DIESEL", r"\b(diesel|gazole|gasoil|b7|b10|hvo)\b"),
    ("ESSENCE98", r"\b(98|sp\s*98|super\s*98|e5\s*98|super\s*plus|v-?power|ultimate\s*102|excellium\s*98)\b|super\s*\+|hiq\s*super|super\s*plus"),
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
    dates = []
    for m in re.finditer(r"\b(\d{1,2})[/.,\-](\d{1,2})[/.,\-](\d{2,4})\b", texte):
        j, mo, a = int(m.group(1)), int(m.group(2)), int(m.group(3))
        a = a + 2000 if a < 100 else a
        try:
            d = date(a, mo, j)
        except ValueError:
            continue
        if 2000 <= d.year and d <= date.today() + timedelta(days=1):
            dates.append(d)
    if dates:
        # date imprimée plusieurs fois : la plus fréquente, puis la plus récente
        compte = Counter(dates)
        return max(compte, key=lambda d: (compte[d], d))
    m = re.search(r"\b(20\d{2})-(\d{2})-(\d{2})\b", texte)
    if m:
        try:
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            pass
    return None


# Nombre sur une seule ligne (les séparateurs de milliers ne franchissent pas un retour à la ligne)
NB_LIGNE = r"(?<![\d.,])(\d{1,4}(?:[ .,]\d{3})*[.,]\d{1,3}|\d+)(?![\d])"
# Prix unitaire plausible (€/L ou €/kWh) : écarte n° de pompe, TVA, etc.
# E85 (bioéthanol) et GPL descendent sous 0,50 €/L (ticket Leclerc E85 à 0,487 €/L)
PLAGE_PRIX_UNITAIRE = {"fuel": (Decimal("0.3"), Decimal("4")), "recharge": (Decimal("0.05"), Decimal("2"))}


def _a_decimales(txt):
    return bool(re.search(r"[.,]\d{1,3}$", txt.strip()))


def _candidats(motifs, bas):
    """Valeurs trouvées par les motifs (dans l'ordre), les nombres à décimales d'abord."""
    vus, avec, sans = set(), [], []
    for motif in motifs:
        for brut in re.findall(motif, bas):
            v = _nombre(brut)
            if v is None or v in vus:
                continue
            vus.add(v)
            (avec if _a_decimales(brut) else sans).append(v)
    return avec + sans


def _quantites_et_prix(bas, type_plein="fuel", total_impose=None):
    """Lecture globale (afficheur de pompe, ticket sans ligne « quantité × prix ») : (quantité, prix unitaire, total)."""
    res = {"quantite": None, "prix_total": None, "prix_unitaire": None}
    mini, maxi = PLAGE_PRIX_UNITAIRE.get(type_plein, PLAGE_PRIX_UNITAIRE["fuel"])

    # --- Quantité : « 41,37 L » sur la même ligne, ou étiquette (Litres, Volume…) suivie du nombre,
    #     éventuellement à la ligne suivante (afficheur de pompe). Jamais « n° de pompe 7 ⏎ Litres ».
    unite = r"(?:kwh|kw\s*h)" if type_plein == "recharge" else r"(?:l|ltr|lt|litres?|liters?)"
    etiquette = (r"(?:energie|energy|kwh|consomm)" if type_plein == "recharge"
                 else r"(?:volume|\bvol\b|quantite|qte|litres?|liters?|menge|qty|liter)")
    quantites = _candidats([NB_LIGNE + r"[ \t]*" + unite + r"\b(?!\s*/)",
                            etiquette + r"[^0-9\n]{0,25}\n?[^0-9\n]{0,10}" + NB_LIGNE], bas)

    # --- Prix unitaire : « 1,759 EUR/L », « EUR/L 1,759 », « Prix/L 1,759 »
    prix_unitaires = _candidats([
        r"(?:eur|€)[ \t]*/[ \t]*(?:l|kwh)\b[^0-9\n]{0,5}\n?[^0-9\n]{0,5}" + NB_LIGNE,
        NB_LIGNE + r"[ \t]*(?:eur|€)?[ \t]*/[ \t]*(?:l|lt|ltr|kwh)\b",
        r"(?:prix unitaire|p\.?\s?u\.?|unit price|prix/l|prix au litre|preis/l|prijs/l|prix|\bpr\b|\bpt\b)[^0-9\n]{0,15}\n?[^0-9\n]{0,5}" + NB_LIGNE,
    ], bas)
    # un prix au litre a des décimales (1.759) : un entier lu après « EUR/l » est un code ou un déchet de lecture
    prix_unitaires = [v for v in prix_unitaires if mini <= v <= maxi and v.as_tuple().exponent < 0]

    # --- Montant total
    for motif in (() if total_impose else (r"(?:total(?:\s*ttc|\s*tvac|\s*a payer)?|montant|a payer|bedrag|betrag|amount|summe)[^0-9\n]{0,40}\n?[^0-9\n]{0,5}" + NB_LIGNE,
                  r"(?:eur|€)[ \t]*" + NB_LIGNE, NB_LIGNE + r"[ \t]*(?:eur|€)(?![ \t]*/)")):
        valeurs = [_nombre(x) for x in re.findall(motif, bas)]
        # un total a des centimes : « 5470 » (virgule perdue) n'en est pas un
        valeurs = [v for v in valeurs if v and v not in prix_unitaires and v.as_tuple().exponent < 0]
        # « 210.485 » (déchet collé au montant) : un total a 2 décimales, sinon on essaie le motif suivant
        valeurs = [v for v in valeurs if v.as_tuple().exponent == -2]
        if valeurs:
            tous = Counter(_nombre(x) for x in re.findall(NB_LIGNE, bas))
            repetes = [v for v in valeurs if tous[v] >= 2]
            res["prix_total"] = max(repetes or valeurs)
            break
    if total_impose:
        res["prix_total"] = total_impose
    total = res["prix_total"]

    # --- Cohérence quantité × prix unitaire ≈ total : choisit le bon couple parmi les nombres lus.
    #     Un prix unitaire écrit comme tel (« 1.901 €/L », « Prix/L ») est prioritaire : sans quantité lue
    #     qui colle, la quantité est calculée (total ÷ prix) plutôt que de prendre un nombre au hasard.
    if total:
        # nombres à décimales seulement (les entiers sont des n° de pompe, dates, codes…)
        decimaux = [v for v in _candidats([NB_LIGNE], bas) if v != total and v.as_tuple().exponent < 0]
        tol = max(Decimal("0.015"), total * Decimal("0.002"))
        if prix_unitaires:
            choix_pu = prix_unitaires
        else:
            # sans prix étiqueté : prix à 3 décimales d'abord (1.759), puis les autres
            plausibles = [v for v in decimaux if mini <= v <= maxi]
            choix_pu = ([v for v in plausibles if v.as_tuple().exponent == -3]
                        + [v for v in plausibles if v.as_tuple().exponent != -3])
        meilleur = None
        for rang_p, pu in enumerate(choix_pu):
            for rang_q, q in enumerate(quantites + [v for v in decimaux if v not in quantites]):
                if q == pu:
                    continue
                ecart = abs(q * pu - total)
                if ecart <= tol:
                    cle = (rang_p, rang_q >= len(quantites), ecart)
                    if meilleur is None or cle < meilleur[0]:
                        meilleur = (cle, q, pu)
        # prix au litre à 3 décimales (1.901) lu sans étiquette : aussi fiable qu'un prix étiqueté
        trois_decimales = [v for v in choix_pu if v.as_tuple().exponent == -3]
        if meilleur:
            res["quantite"], res["prix_unitaire"] = meilleur[1], meilleur[2]
        elif prix_unitaires or trois_decimales:
            pu = (prix_unitaires or trois_decimales)[0]
            q = (total / pu).quantize(Decimal("0.01"))
            if Decimal("0.5") <= q <= Decimal("1500"):
                res["prix_unitaire"], res["quantite"] = pu, q

    if res["quantite"] is None and quantites:
        res["quantite"] = quantites[0]
    if res["prix_unitaire"] is None and prix_unitaires:
        res["prix_unitaire"] = prix_unitaires[0]

    # 2 valeurs connues → la 3e (prix unitaire calculé seulement s'il est plausible)
    q, pt, pu = res["quantite"], res["prix_total"], res["prix_unitaire"]
    if q and pu and not pt:
        res["prix_total"] = (q * pu).quantize(Decimal("0.01"))
    elif pt and pu and not q:
        res["quantite"] = (pt / pu).quantize(Decimal("0.01"))
    elif pt and q and not pu:
        calcule = (pt / q).quantize(Decimal("0.001"))
        if mini <= calcule <= maxi:
            res["prix_unitaire"] = calcule
        else:
            # quantité incohérente avec le total (ex. n° de pompe lu comme litres) : on la retire
            res["quantite"] = None

    return res["quantite"], res["prix_unitaire"], res["prix_total"]


# ----------------------------------------------------------------------
# Ticket avec plusieurs articles : carburant / recharge, AdBlue, boutique…
# ----------------------------------------------------------------------
MOTS_ADBLUE = r"(?:ad\s?-?\s?blue|arla\s?32|\bdef\b|urea|uree)"
MOTS_RECHARGE = r"(?:kwh|recharge|charging|laden|ladestrom|borne|charge\b)"
# « 41,37 L x 1,759 EUR/L 72,77 » ; « 41,37 L 1,759 €/L 72,77 » ; « 2 x 1,50 2,00 » ; « 32.62 ℓ * € 1.651/ℓ » (Esso)
LIGNE_ARTICLE = re.compile(
    NB_LIGNE + r"[ \t]*(l|lt|ltr|litres?|kwh)?[ \t]*(?:[x\*@][ \t]*(?:(?:eur|€)[ \t]*)?)?" + NB_LIGNE
    + r"[ \t]*(?:eur|€)?[ \t]*(/[ \t]*(?:l|lt|ltr|litre|kwh)\b)?(?:[^0-9\n]{0,12}?" + NB_LIGNE + r")?")


def _articles(lignes, type_plein):
    """Articles « quantité × prix unitaire (= montant) » du ticket, avec leur type."""
    articles = []
    for i, ligne in enumerate(lignes):
        # essai à chaque nombre de la ligne (pas de finditer : un faux départ « 08/1 21,11 » avalerait le vrai article)
        matches, fin = [], -1
        for depart in re.finditer(NB_LIGNE, ligne):
            if depart.start() < fin:
                continue
            m = LIGNE_ARTICLE.match(ligne, depart.start())
            if not m:
                continue
            a_fois = bool(re.search(r"[x\*@]", ligne[m.start(1):m.start(3)]))
            if m.group(2) or m.group(4) or a_fois:
                matches.append(m)
                fin = m.end()
        for m in matches:
            q_txt, unite, pu_txt, par_unite, montant_txt = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
            a_fois = bool(re.search(r"[x\*@]", ligne[m.start(1):m.start(3)]))
            if not (unite or par_unite or a_fois):
                continue   # deux nombres côte à côte sans « x », « L » ni « /L » : pas un article
            q, pu = _nombre(q_txt), _nombre(pu_txt)
            if not q or not pu:
                continue
            calcule = (q * pu).quantize(Decimal("0.01"))
            montant = _nombre(montant_txt)
            if not montant or abs(montant - calcule) > max(Decimal("0.06"), calcule * Decimal("0.015")):
                # montant sur la ligne précédente (« HIQ SUPER+ 98  36,48 EUR ») ou suivante, sinon calculé
                voisines = [_nombre(x) for j in (i - 1, i + 1) if 0 <= j < len(lignes) for x in re.findall(NB_LIGNE, lignes[j])]
                proche = [v for v in voisines if v and abs(v - calcule) <= max(Decimal("0.011"), calcule * Decimal("0.0003"))]
                montant = proche[0] if proche else calcule
            contexte = " ".join(lignes[max(0, i - 1):i + 2])
            ligne_seule = ligne
            if re.search(MOTS_ADBLUE, ligne_seule) or (re.search(MOTS_ADBLUE, lignes[i - 1]) if i else False):
                genre = "adblue"
            elif (unite or "").startswith("kwh") or "kwh" in (par_unite or "") or (
                    type_plein == "recharge" and re.search(MOTS_RECHARGE, contexte)):
                genre = "recharge"
            elif type_plein != "recharge" and (unite or par_unite or carburant_du_texte(contexte)) \
                    and (_a_decimales(q_txt) or unite or par_unite):
                genre = "carburant"
            else:
                genre = "autre"
            plages = {"carburant": PLAGE_PRIX_UNITAIRE["fuel"], "recharge": PLAGE_PRIX_UNITAIRE["recharge"],
                      "adblue": (Decimal("0.3"), Decimal("3"))}
            if genre in plages and not (plages[genre][0] <= pu <= plages[genre][1]):
                genre = "autre"   # prix au litre impossible : pas du carburant (ou lecture fausse)
            articles.append({"genre": genre, "quantite": q, "prix_unitaire": pu, "montant": montant,
                             "carburant": carburant_du_texte(contexte) if genre == "carburant" else ""})
    return articles


# ----------------------------------------------------------------------
# Adresse et pays de la station (TVA du pays où le carburant est acheté)
# ----------------------------------------------------------------------
MOTS_RUE = (r"(?:\b(?:rue|r\.|avenue|av\.?|chaussee|chee|boulevard|bd|place|route|rte|chemin|quai|allee|impasse|"
            r"autoroute|aire|via|viale|calle|avda|road|rd|street|st\.|rte|pte|r\.te)\b"
            r"|(?:strasse|straße|str\.|straat|steenweg|laan|weg|plein|dreef|baan|platz|ring)\b)")
CODE_POSTAL = re.compile(r"(?<![\d.,/:])(?:(?:b|f|d|nl|l|a|i|e)\s?-\s?)?\d{4,5}(?:\s?[a-z]{2}\b)?[ \t]+[a-z][a-z' -]{2,}")
PAYS_MOTS = [
    ("BE", r"\b(?:belgique|belgie|belgien|belgium)\b"), ("FR", r"\bfrance\b"),
    ("DE", r"\b(?:deutschland|allemagne|germany)\b"), ("NL", r"\b(?:nederland|pays-bas|netherlands)\b"),
    ("LU", r"\b(?:grand-duche|letzebuerg|luxemburg)\b"), ("IT", r"\bitalia\b"), ("ES", r"\bespana\b"),
    ("AT", r"\b(?:osterreich|oesterreich|autriche|austria)\b"), ("PT", r"\bportugal\b"),
]
TELEPHONES = [("LU", "352"), ("BE", "32"), ("FR", "33"), ("DE", "49"), ("NL", "31"), ("IT", "39"), ("ES", "34"),
              ("AT", "43"), ("PT", "351"), ("PL", "48"), ("GB", "44")]
PREFIXES_CP = {"b": "BE", "f": "FR", "d": "DE", "nl": "NL", "l": "LU", "a": "AT", "i": "IT", "e": "ES"}


def pays_du_texte(bas):
    """Code pays de la station : n° de TVA, nom du pays, indicatif téléphonique, préfixe du code postal."""
    m = re.search(r"(?:tva|btw|vat|ust[ .-]?id(?:nr)?|mwst|iva|n[°o]\s*tva|numero de tva)[^a-z0-9]{0,12}"
                  r"(be|fr|de|nl|lu|it|es|at|pt|pl|cz|dk|se|fi|ie|el|gr|ro|hu|sk|si|hr|bg|lt|lv|ee|cy|mt|gb)[ .]?\d", bas)
    if not m:
        m = re.search(r"\b(be|fr|de|lu|it|es|at|pt|pl)[ .]?0?\d{8,11}\b|\b(nl)\d{9}b\d{2}\b", bas)
    if m:
        code = (m.group(1) or m.group(2) or "").upper()
        return {"EL": "GR"}.get(code, code)
    for code, motif in PAYS_MOTS:
        if re.search(motif, bas):
            return code
    for code, indicatif in TELEPHONES:
        if re.search(r"(?:\+|\b00)" + indicatif + r"[\s./-]?\d", bas) \
                or re.search(r"(?<![\d.,])0{1,2}" + indicatif + r"[ \t]*[/.-][ \t]*\d", bas):
            return code
    m = re.search(r"\b(b|f|d|nl|l|a|i|e)\s?-\s?\d{4,5}\b", bas)
    if m:
        return PREFIXES_CP.get(m.group(1), "")
    return ""


def adresse_du_texte(lignes_orig, lignes_bas):
    """« Chaussée de Louvain 123, 1030 Schaerbeek » : ligne de rue + ligne code postal / localité."""
    rue = cp = None
    for i, l in enumerate(lignes_bas):
        if cp is None and CODE_POSTAL.search(l) and not re.search(r"\d+[.,]\d{2}", l):
            cp = i
        # un n° de maison a 4 chiffres au plus (« RTE ae 10780 » : déchet de lecture, pas une adresse)
        if rue is None and re.search(MOTS_RUE, l) and re.search(r"(?<!\d)\d{1,4}[a-z]?(?![\da-z])", l) \
                and not re.search(r"\d+[.,]\d{2}\b", l):
            rue = i
    if rue is None and cp:
        precedente = lignes_bas[cp - 1]
        if re.search(r"[a-z]{3}", precedente) and re.search(r"\b\d{1,4}[a-z]?\b", precedente) \
                and not re.search(r"tel|fax|tva|btw|vat|no|n°|\d[.,]\d{2}", precedente):
            rue = cp - 1
    morceaux = []
    if rue is not None:
        morceaux.append(lignes_orig[rue].strip())
    if cp is not None and cp != rue:
        morceaux.append(lignes_orig[cp].strip())
    def propre(m):
        # déchets de la marge lus par l'OCR : « se        OP D'Schmett 18      ps »
        m = re.sub(r"^\s*\S{1,3}\s{5,}(?=\S)", "", m)
        m = re.sub(r"(?<=\S)\s{5,}\S{1,3}\s*$", "", m)
        m = re.sub(r"\s{2,}", " ", m).strip(" ;:,.+*#%-")
        m = re.sub(r"^[^A-Za-z0-9]{1,3}\s+", "", m)                     # « ; 9964 … » → « 9964 … »
        m = re.sub(r"\s+(?![IVX]{1,3}$)(?!\d{1,2}$)\S{1,2}$", "", m)                # « … Huldange II Éu » → « … Huldange II »
        return m
    return ", ".join(propre(m) for m in morceaux)[:150]


MOTS_MONTANTS = re.compile(r"(?i)\b(?:vol|volume|qte|quantite|litres?|prix|pt|pu|total|montant|net|eur|kwh)\b|€")
MOTS_HEURE = re.compile(r"(?i)\b(?:date|heure|time|datum|uhrzeit|tijd)\b")


def normaliser_ocr(texte):
    """
    Corrige les confusions fréquentes de la lecture optique des tickets :
    « 10:53 » pour 10.53 (sur les lignes de montants, jamais sur l'heure), le symbole litre « ℓ » lu « £ », « & »
    ou « 2 » (« 1.901/2 » → 1.901/l).
    """
    lignes = []
    for l in (texte or "").replace("ℓ", "l").splitlines():
        if MOTS_MONTANTS.search(l) and not MOTS_HEURE.search(l) and not re.search(r"\d{1,2}:\d{2}:\d{2}", l):
            l = re.sub(r"(?<![\d:])(\d{1,4}):(\d{2,3})(?![\d]|:\d)", r"\1.\2", l)
        l = l.replace("¥", "*")                                                      # « * » lu « ¥ »
        l = re.sub(r"(?i)\bv\s?m(?:in|ax)\s*[=:]?\s*\d+[.,]?\d*\s*l(?:itres?)?\b", " ", l)  # « Vmin=5L » : plaque de la pompe, pas une quantité
        # « 32.62 ℓ * € 1.651/ℓ » lu « 32.62 8 * € 1.651/L », « 32.62 2 + € 1.651/2 » : litres × prix à 3 décimales par litre
        l = re.sub(r"(?i)(\d[.,]\d{2})[ \t]+\S[ \t]*[x\*+@][ \t]*((?:€|eur)[ \t]*\d[.,]\d{3})[ \t]*/[ \t]*[^\s)]",
                   r"\1 l * \2/l", l)
        l = re.sub(r"(\d[.,]\d{1,3})\s*/\s*(?:[2£&$|1](?![0-9A-Za-z])|\?)", r"\1/l", l)
        l = re.sub(r"(\d[.,]?\d{2,3})\s*[:;]?\s*[£&$?](?=\s|$)", r"\1 l", l)
        l = re.sub(r"€\s*[:;]\s*(?=\d)", "€ ", l)
        l = re.sub(r"(?i)\b(eur|€)\s*/\s*[1|i!](?=\s|$|\W)", r"\1/l", l)             # « EUR/1 », « EUR/! » → EUR/l
        l = re.sub(r"(?<![\d.,])(\d{1,3}[.,]\d)[)\]|](?=\s|$)", r"\g<1>1", l)        # « 21,1) » → 21,11
        l = re.sub(r"(\d[.,]\d{2})[ \t]+[1|][ \t]+(?=\d)", r"\1 l ", l)              # « 21,11 1 1,728 » → 21,11 l 1,728
        l = re.sub(r"(\d[.,]\d{2})[ \t]+[2£&|1][ \t]*(?=[x\*@][ \t]*(?:€|eur)?[ \t]*\d)", r"\1 l ", l,
                   flags=re.I)                                                     # « 32.62 2 * € 1.651 » → 32.62 l * € 1.651
        lignes.append(l)
    return "\n".join(lignes)


def tableau_tva(lignes):
    """
    Tableau TVA du ticket (« E:17,00%  31,18  5,30  36,48 » … « Total 49,48 5,30 54,78 ») :
    ({code: brut}, total brut). Une ligne n'est gardée que si net + TVA = brut (lecture fiable).
    """
    def montants(l):
        return [v for v in (_nombre(x) for x in re.findall(r"(?<![\d.,])\d{1,5}[.,]\d{2}(?![\d])", l)) if v is not None]
    def coherent(net, tva, brut):
        return abs(net + tva - brut) <= Decimal("0.02")
    codes, total = {}, None
    for l in lignes:
        m = re.match(r"\s*([a-h])\s*[:;]\s*\d{1,2}[.,]\d{1,2}\s*%?", l)
        vals = montants(l[m.end():]) if m else []
        if m and len(vals) >= 3 and coherent(*vals[-3:]):
            codes[m.group(1)] = vals[-1]
        elif re.match(r"\s*[ft][o0]ta[l!|1i](?![a-z])", l):
            vals = montants(l)
            if len(vals) >= 3 and coherent(*vals[-3:]):
                total = vals[-1]
    return codes, total


def code_tva_carburant(lignes):
    """Code TVA de la ligne carburant (« … 36,48 EUR E* » juste au-dessus de « 21,11 l 1,728 EUR/l »)."""
    for i, l in enumerate(lignes):
        if re.search(r"(?:eur)?[ \t]*/[ \t]*(?:l|lt|ltr|litre)\b", l) and "/pc" not in l:
            for cand in (l, lignes[i - 1] if i else ""):
                m = re.search(r"(?:eur|€)[ \t]+\*?([a-h])\b\*?[ \t]*$", cand.strip()) or \
                    re.search(r"\d[.,]\d{2}[ \t]+(?:eur)?[ \t]*([a-h])\*?[ \t]*$", cand.strip())
                if m:
                    code = m.group(1)
                    # le code ne doit pas être partagé avec un autre article (boutique)
                    autres = [x for j, x in enumerate(lignes) if j not in (i, i - 1)
                              and re.search(r"(?:eur|€)[ \t]+#?\*?" + code + r"\b\*?[ \t]*$", x.strip())]
                    return None if autres else code
    return None


def _reconstruire(lignes, total, type_plein="fuel"):
    """
    Ligne carburant mal lue (« 21,11   28 EUR/l » : prix tronqué, montant illisible) : on cherche le montant M
    du ticket (ligne article ou tableau TVA) tel que M ÷ quantité donne un prix au litre qui finit par les
    chiffres lus avant « EUR/l » (…28 → 1,728). Sans ces chiffres, rien n'est deviné.
    """
    mini, maxi = PLAGE_PRIX_UNITAIRE.get(type_plein, PLAGE_PRIX_UNITAIRE["fuel"])
    partiels, quantites = [], []
    for l in lignes:
        m = re.search(r"(\d[\d.,]*)[ \t]*(?:eur)?[ \t]*/[ \t]*(?:l|lt|ltr|litre)\b", l)
        if not m:
            continue
        chiffres = re.sub(r"\D", "", m.group(1))
        if len(chiffres) >= 2:
            partiels.append(chiffres)
        for brut in re.findall(NB_LIGNE, l[:m.start()]):
            v = _nombre(brut)
            if v and _a_decimales(brut) and Decimal("1") <= v <= Decimal("1500"):
                quantites.append(v)
    if not partiels or not quantites:
        return None
    texte = "\n".join(lignes)
    montants = Counter(v for v in (_nombre(x) for x in re.findall(r"(?<![\d.,])\d{1,4}[.,]\d{2}(?![\d])", texte)) if v)
    candidats = []
    for q in quantites:
        for mt, nb in montants.items():
            if mt == q or (total and mt > total):
                continue
            pu = (mt / q).quantize(Decimal("0.001"))
            if not (mini <= pu <= maxi) or abs((q * pu).quantize(Decimal("0.01")) - mt) > Decimal("0.01"):
                continue
            chiffres_pu = re.sub(r"\D", "", f"{pu:.3f}")
            if any(chiffres_pu.endswith(p) for p in partiels):
                candidats.append((-(mt != total), nb, q, pu, mt))
    if not candidats:
        return None
    # montant différent du total quand le ticket a d'autres articles, puis le plus souvent imprimé
    candidats.sort(key=lambda c: (c[0], c[1]), reverse=True)
    _a, _b, q, pu, mt = candidats[0]
    return q, pu, mt


def analyser_texte(texte, type_plein="fuel"):
    t = normaliser_ocr(texte).replace("€", " EUR ")
    lignes_orig = t.splitlines()
    lignes = [_sans_accents(l) for l in lignes_orig]
    bas = "\n".join(lignes)
    res = {"date": "", "quantite": None, "prix_total": None, "prix_unitaire": None, "carburant": "",
           "station": "", "adresse": "", "pays": "", "adblue": None, "recharge_ticket": None,
           "total_ticket": None, "autres_montant": None, "moteur": "texte"}

    articles = _articles(lignes, type_plein)
    principal = "recharge" if type_plein == "recharge" else "carburant"
    _q, _pu, total_ticket = _quantites_et_prix(bas, type_plein)
    res["total_ticket"] = total_ticket

    a = next((x for x in articles if x["genre"] == principal), None)
    if a:
        res["quantite"], res["prix_unitaire"], res["prix_total"] = a["quantite"], a["prix_unitaire"], a["montant"]
        res["carburant"] = a.get("carburant", "")
    else:
        # Pas de ligne « quantité × prix » : lecture globale, total diminué des autres articles reconnus
        autres = sum((x["montant"] for x in articles), Decimal("0"))
        total = (total_ticket - autres) if total_ticket and autres and total_ticket > autres else None
        res["quantite"], res["prix_unitaire"], res["prix_total"] = _quantites_et_prix(bas, type_plein, total)

    # Tableau TVA : total du ticket fiable (net + TVA = brut) et montant de la ligne carburant par son code TVA
    codes_tva, total_tva = tableau_tva(lignes)
    if total_tva:
        total_ticket = res["total_ticket"] = total_tva
    if type_plein != "recharge" and (not res["quantite"] or not res["prix_unitaire"]):
        rec = _reconstruire(lignes, total_ticket, type_plein)
        if rec:
            res["quantite"], res["prix_unitaire"], res["prix_total"] = rec
        else:
            code = code_tva_carburant(lignes)
            if code and code in codes_tva and (not total_ticket or codes_tva[code] < total_ticket):
                # quantité illisible : au moins le montant du carburant (sans les autres articles)
                res["prix_total"] = codes_tva[code]
                q, pu = res["quantite"], res["prix_unitaire"]
                if q and not (pu and abs(q * Decimal(str(pu)) - codes_tva[code]) <= Decimal("0.05")):
                    res["quantite"] = res["prix_unitaire"] = None
                if res["quantite"] is None and res["prix_unitaire"]:
                    res["quantite"] = (codes_tva[code] / Decimal(str(res["prix_unitaire"]))).quantize(Decimal("0.01"))

    ad = next((x for x in articles if x["genre"] == "adblue"), None)
    if ad:
        res["adblue"] = {k: float(ad[k]) for k in ("quantite", "prix_unitaire", "montant")}
    if type_plein != "recharge":
        rc = next((x for x in articles if x["genre"] == "recharge"), None)
        if rc:
            res["recharge_ticket"] = {k: float(rc[k]) for k in ("quantite", "prix_unitaire", "montant")}
    # Autres articles (boutique, lavage…) : total du ticket moins ce qui a été reconnu
    if total_ticket and res["prix_total"]:
        reste = total_ticket - Decimal(str(res["prix_total"])) - sum(
            (Decimal(str(x["montant"])) for x in (res["adblue"], res["recharge_ticket"]) if x), Decimal("0"))
        if reste > Decimal("0.05"):
            res["autres_montant"] = reste.quantize(Decimal("0.01"))

    d = _date_du_texte(t)
    res["date"] = d.isoformat() if d else ""
    if not res["carburant"]:
        res["carburant"] = "" if type_plein == "recharge" else carburant_du_texte(t)
    res["station"] = station_connue(t, type_plein)
    res["adresse"] = adresse_du_texte(lignes_orig, lignes)
    res["pays"] = pays_du_texte(bas)
    if not any(res[k] for k in ("quantite", "prix_total", "date", "station", "pays")):
        res["adresse"] = ""   # rien d'autre de lisible : une « adresse » seule est un déchet de lecture
    return _nettoyer(res)


def _nettoyer(res):
    for k in ("quantite", "prix_total", "prix_unitaire", "total_ticket", "autres_montant"):
        v = res.get(k)
        res[k] = float(v) if v not in (None, "") else None
    return res


# ======================================================================
# API Claude (vision)
# ======================================================================
CONSIGNE = (
    "Tu lis une photo de {objet}. Le ticket peut contenir d'autres articles (AdBlue, boutique, tabac, lavage…). "
    "Sur un afficheur de pompe ou de borne : le grand écran donne le montant en euros et la quantité, le petit écran "
    "le prix unitaire ; les étiquettes de prix des autres carburants ne font pas partie du plein, et le carburant "
    "servi est celui dont l'étiquette porte le même prix que le prix unitaire affiché. Ignore les zéros de tête "
    "(« 0014,87 » = 14.87) et les mentions fixes comme « Vmin=5L ». "
    "Réponds uniquement par un objet JSON, sans texte autour, avec les clés : "
    '"date" (AAAA-MM-JJ ou ""), "quantite" (nombre de {unite} de la ligne {ligne} ou null), '
    '"prix_unitaire" (euros par {unite_courte} de cette ligne ou null), '
    '"prix_total" (montant de la seule ligne {ligne}, pas le total du ticket, ou null), '
    '"total_ticket" (total payé du ticket ou null), '
    '"adblue" (objet {{"quantite", "prix_unitaire", "montant"}} si le ticket contient de l\'AdBlue, sinon null), '
    '"autres_montant" (montant des autres articles hors {ligne} et AdBlue, ou null), "carburant" ({carburants} ou ""), '
    '"station" (enseigne de la station ou du réseau de recharge, ou ""), '
    '"adresse" (rue et numéro, code postal et localité de la station, ou ""), '
    '"pays" (code ISO à 2 lettres du pays de la station, d\'après l\'adresse, le n° de TVA ou le téléphone, ou ""), '
    '"texte" (le texte lu, court). '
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
        ligne="de recharge" if recharge else "de carburant",
        carburants='"ELECTRICITE"' if recharge else
        '"ESSENCE95", "ESSENCE98", "DIESEL", "DIESELPLUS", "LPG", "CNG", "ETHANOL", "HYDROGENE"',
    )
    reponse = requests.post(URL_API, timeout=60, headers={
        "x-api-key": cle_api(), "anthropic-version": "2023-06-01", "content-type": "application/json",
    }, json={
        "model": getattr(settings, "ANTHROPIC_MODELE_TICKETS", MODELE_DEFAUT),
        "max_tokens": 900,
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
    res["total_ticket"] = _nombre(donnees.get("total_ticket"))
    res["autres_montant"] = _nombre(donnees.get("autres_montant"))
    ad = donnees.get("adblue") if isinstance(donnees.get("adblue"), dict) else None
    if ad and _nombre(ad.get("montant")):
        res["adblue"] = {k: float(_nombre(ad.get(k)) or 0) for k in ("quantite", "prix_unitaire", "montant")}
    else:
        res["adblue"] = None
    res["recharge_ticket"] = None
    res["adresse"] = str(donnees.get("adresse") or "")[:150]
    pays = str(donnees.get("pays") or "").strip().upper()[:2]
    res["pays"] = {"EL": "GR", "UK": "GB"}.get(pays, pays) if re.fullmatch(r"[A-Z]{2}", pays) else ""
    q, pt, pu = res["quantite"], res["prix_total"], res["prix_unitaire"]
    if pt and pu and not q:
        res["quantite"] = (pt / pu).quantize(Decimal("0.01"))
    elif pt and q and not pu:
        res["prix_unitaire"] = (pt / q).quantize(Decimal("0.001"))
    elif q and pu and not pt:
        res["prix_total"] = (q * pu).quantize(Decimal("0.01"))
    return _nettoyer(res)
