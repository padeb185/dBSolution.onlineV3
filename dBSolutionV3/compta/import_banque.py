"""
Import des extraits bancaires dans un compte de trésorerie.

Formats lus :
- CODA (Belgique, enregistrements fixes de 128 caractères, version 2) ;
- CAMT.053 (ISO 20022, XML, toutes banques européennes) ;
- CSV exporté par la banque (BNP Paribas Fortis, KBC, ING, Belfius, Argenta…, colonnes détectées
  d'après les en-têtes ; séparateur « ; » ou « , » ; montant signé ou colonnes débit / crédit).

Chaque ligne lue devient un dict :
    {"date", "montant" (Decimal signé : + entrée / − sortie), "libelle", "communication",
     "contrepartie_nom", "contrepartie_iban", "reference"}
La référence sert à ne jamais importer deux fois le même mouvement.
"""
import csv
import hashlib
import io
import re
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from xml.etree import ElementTree

R2 = Decimal("0.01")


class ErreurImport(Exception):
    pass


# ======================================================================
# Outils
# ======================================================================
def _texte(contenu):
    if isinstance(contenu, str):
        return contenu
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            return contenu.decode(enc)
        except UnicodeDecodeError:
            continue
    return contenu.decode("utf-8", errors="replace")


def _montant(txt):
    """« 1.234,56 » / « 1,234.56 » / « -12,5 » / « 12.50 EUR » → Decimal."""
    if txt is None:
        return None
    s = str(txt).strip().replace(" ", "").replace(" ", "").replace("EUR", "").replace("€", "")
    if not s:
        return None
    negatif = s.startswith("-") or s.endswith("-") or (s.startswith("(") and s.endswith(")"))
    s = s.strip("-+()")
    if "," in s and "." in s:
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        v = Decimal(s).quantize(R2)
    except InvalidOperation:
        return None
    return -v if negatif else v


def _date(txt):
    s = (txt or "").strip()[:10]
    for fmt in ("%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y", "%d.%m.%Y", "%Y%m%d", "%d/%m/%y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None


def communication_structuree(txt):
    """+++123/4567/89002+++ (ou 12 chiffres) → « 123/4567/89002 » si le contrôle modulo 97 est bon."""
    chiffres = re.sub(r"\D", "", txt or "")
    for i in range(0, max(0, len(chiffres) - 11)):
        bloc = chiffres[i:i + 12]
        base, ctrl = int(bloc[:10]), int(bloc[10:])
        if (base % 97 or 97) == ctrl:
            return f"{bloc[:3]}/{bloc[3:7]}/{bloc[7:]}"
    return ""


def _reference(*parts):
    return "H" + hashlib.sha1("|".join(str(p) for p in parts).encode()).hexdigest()[:20]


def _ligne(jour, montant, libelle="", communication="", nom="", iban="", reference=""):
    communication = " ".join((communication or "").split())
    libelle = " ".join((libelle or "").split()) or communication or nom
    return {
        "date": jour, "montant": montant, "libelle": libelle[:255], "communication": communication[:255],
        "contrepartie_nom": " ".join((nom or "").split())[:120], "contrepartie_iban": (iban or "").replace(" ", "")[:34],
        "reference": (reference or _reference(jour, montant, communication, nom, iban))[:60],
    }


# ======================================================================
# CODA
# ======================================================================
def _date_coda(s):
    try:
        return datetime.strptime(s, "%d%m%y").date()
    except ValueError:
        return None


def lire_coda(texte):
    lignes, courant = [], None
    compte_iban = ""
    for brut in texte.splitlines():
        r = brut.rstrip("\r\n").ljust(128)
        t = r[0]
        if t == "1":
            # Ancien solde : n° de compte (structure 2 / 3 = IBAN)
            compte_iban = r[5:39].strip().split(" ")[0]
        elif t == "2" and r[1] == "1":
            if courant:
                lignes.append(courant)
            sens = r[31]
            montant = (Decimal(r[32:47] or "0") / 1000).quantize(R2)
            if sens == "1":
                montant = -montant
            com = r[62:115]
            if r[61] == "1" and com[:3] in ("101", "102"):
                com = "+++%s+++" % communication_structuree(com[3:15])
            courant = {
                "date": _date_coda(r[115:121]) or _date_coda(r[47:53]),
                "montant": montant, "communication": com.strip(), "nom": "", "iban": "",
                "reference": r[10:31].strip() + "-" + r[2:10].strip(),
            }
        elif t == "2" and r[1] == "2" and courant:
            courant["communication"] += " " + r[10:63].strip()
        elif t == "2" and r[1] == "3" and courant:
            courant["iban"] = r[10:47].strip().split(" ")[0]
            courant["nom"] = r[47:82].strip()
            courant["communication"] += " " + r[82:125].strip()
        elif t == "3" and courant and r[1] in "23":
            # informations complémentaires (communication libre longue)
            pass
        elif t in "89" and courant:
            lignes.append(courant)
            courant = None
    if courant:
        lignes.append(courant)
    resultat = [
        _ligne(l["date"], l["montant"], communication=l["communication"], nom=l["nom"], iban=l["iban"],
               reference="CODA-" + l["reference"])
        for l in lignes if l["date"] and l["montant"]
    ]
    return resultat, compte_iban


# ======================================================================
# CAMT.053
# ======================================================================
def _sans_ns(el):
    for e in el.iter():
        if "}" in e.tag:
            e.tag = e.tag.split("}", 1)[1]
    return el


def _t(el, chemin):
    x = el.find(chemin)
    return (x.text or "").strip() if x is not None and x.text else ""


def lire_camt(texte):
    try:
        racine = _sans_ns(ElementTree.fromstring(texte.encode("utf-8") if isinstance(texte, str) else texte))
    except ElementTree.ParseError as e:
        raise ErreurImport(f"XML illisible : {e}")
    compte_iban = _t(racine, ".//Stmt/Acct/Id/IBAN")
    resultat = []
    for i, n in enumerate(racine.iter("Ntry")):
        montant = _montant(_t(n, "Amt"))
        if montant is None:
            continue
        if _t(n, "CdtDbtInd") == "DBIT":
            montant = -montant
        jour = _date(_t(n, "BookgDt/Dt") or _t(n, "BookgDt/DtTm") or _t(n, "ValDt/Dt"))
        tx = n.find(".//TxDtls")
        base = tx if tx is not None else n
        if montant > 0:
            nom = _t(base, ".//RltdPties/Dbtr/Nm") or _t(base, ".//RltdPties/Dbtr/Pty/Nm")
            iban = _t(base, ".//RltdPties/DbtrAcct/Id/IBAN")
        else:
            nom = _t(base, ".//RltdPties/Cdtr/Nm") or _t(base, ".//RltdPties/Cdtr/Pty/Nm")
            iban = _t(base, ".//RltdPties/CdtrAcct/Id/IBAN")
        ustrd = " ".join(x.text.strip() for x in base.iter("Ustrd") if x.text)
        strd = _t(base, ".//RmtInf/Strd/CdtrRefInf/Ref")
        com = ("+++%s+++" % communication_structuree(strd)) if communication_structuree(strd) else (strd + " " + ustrd).strip()
        ref = _t(n, "AcctSvcrRef") or _t(base, ".//Refs/AcctSvcrRef") or _t(base, ".//Refs/EndToEndId")
        if ref in ("", "NOTPROVIDED"):
            ref = ""
        libelle = _t(n, "AddtlNtryInf") or com or nom
        resultat.append(_ligne(jour, montant, libelle, com, nom, iban,
                               ("CAMT-" + ref) if ref else _reference("camt", i, jour, montant, com, nom)))
    return [l for l in resultat if l["date"]], compte_iban


# ======================================================================
# CSV
# ======================================================================
COLONNES = {
    "date": ("date comptable", "date d'exécution", "date d'execution", "date de comptabilisation", "boekingsdatum",
             "datum", "date valeur", "date de valeur", "valutadatum", "date", "buchungstag", "booking date"),
    "montant": ("montant", "bedrag", "amount", "betrag", "montant (eur)", "montant eur"),
    "debit": ("débit", "debit", "uitgaven", "soll", "sortie"),
    "credit": ("crédit", "credit", "inkomsten", "haben", "entrée", "entree"),
    "communication": ("communication", "communications", "mededeling", "mededelingen", "verwendungszweck",
                      "libellé", "libelle", "description", "omschrijving", "détails", "details", "message"),
    "nom": ("nom de la contrepartie", "contrepartie", "nom contrepartie", "naam tegenpartij", "tegenpartij",
            "naam", "auftraggeber / empfänger", "beguenstigter/zahlungspflichtiger", "counterparty", "nom"),
    "iban": ("compte de la contrepartie", "numéro de compte contrepartie", "compte contrepartie",
             "rekening tegenpartij", "tegenrekening", "iban contrepartie", "iban"),
    "reference": ("référence de l'opération", "numéro de séquence", "n° de séquence", "volgnummer",
                  "référence", "reference", "referentie", "transaction id"),
}


def _colonne(entetes, cles):
    norm = [(e or "").strip().lower() for e in entetes]
    for cle in cles:
        if cle in norm:
            return norm.index(cle)
    for cle in cles:
        for i, e in enumerate(norm):
            if cle in e:
                return i
    return None


def lire_csv(texte):
    lignes_txt = [l for l in texte.splitlines() if l.strip()]
    if not lignes_txt:
        raise ErreurImport("Fichier vide.")
    # En-tête : première ligne qui contient une colonne « date » et une colonne de montant
    try:
        dialecte = csv.Sniffer().sniff("\n".join(lignes_txt[:20]), delimiters=";,\t")
        sep = dialecte.delimiter
    except csv.Error:
        sep = ";" if lignes_txt[0].count(";") >= lignes_txt[0].count(",") else ","
    rangs = list(csv.reader(io.StringIO("\n".join(lignes_txt)), delimiter=sep))
    debut = None
    for i, r in enumerate(rangs[:30]):
        if _colonne(r, COLONNES["date"]) is not None and (
                _colonne(r, COLONNES["montant"]) is not None or _colonne(r, COLONNES["credit"]) is not None):
            debut = i
            break
    if debut is None:
        raise ErreurImport("Colonnes « date » et « montant » introuvables dans le CSV.")
    ent = rangs[debut]
    c = {k: _colonne(ent, v) for k, v in COLONNES.items()}
    # IBAN de la contrepartie : colonne dont les valeurs ressemblent à un IBAN
    if c["iban"] is None:
        motif = re.compile(r"^[A-Z]{2}\d{2}[A-Z0-9 ]{8,}$")
        for j in range(len(ent)):
            valeurs = [r[j].strip() for r in rangs[debut + 1:debut + 6] if j < len(r) and r[j].strip()]
            propre = any(x in (ent[j] or "").lower() for x in ("numéro de compte", "numero de compte",
                                                                 "rekeningnummer", "account number", "votre compte"))
            if valeurs and not propre and all(motif.match(v) for v in valeurs) and j != c["nom"]:
                c["iban"] = j
                break
    resultat = []
    for i, r in enumerate(rangs[debut + 1:]):
        val = lambda k: r[c[k]].strip() if c[k] is not None and c[k] < len(r) else ""
        jour = _date(val("date"))
        if c["montant"] is not None and val("montant"):
            montant = _montant(val("montant"))
        else:
            cr, db = _montant(val("credit")) or Decimal("0"), _montant(val("debit")) or Decimal("0")
            montant = cr - abs(db)
        if not jour or not montant:
            continue
        ref = val("reference")
        resultat.append(_ligne(jour, montant, communication=val("communication"), nom=val("nom"), iban=val("iban"),
                               reference=("CSV-" + ref) if ref else _reference("csv", jour, montant, val("communication"),
                                                                                val("nom"), i)))
    return resultat, ""


# ======================================================================
# Entrée unique
# ======================================================================
def lire_extrait(nom_fichier, contenu):
    """Retourne (lignes, iban_du_compte_lu, format)."""
    texte = _texte(contenu)
    nom = (nom_fichier or "").lower()
    debut = texte.lstrip()[:200]
    if nom.endswith(".xml") or debut.startswith("<?xml") or "<Document" in debut:
        lignes, iban = lire_camt(texte)
        return lignes, iban, "CAMT.053"
    premiere = texte.splitlines()[0] if texte.splitlines() else ""
    if nom.endswith((".cod", ".coda")) or (premiere.startswith("0") and len(premiere.rstrip()) in (127, 128)):
        lignes, iban = lire_coda(texte)
        return lignes, iban, "CODA"
    lignes, iban = lire_csv(texte)
    return lignes, iban, "CSV"


# ======================================================================
# Rapprochement avec les factures clients
# ======================================================================
def facture_proposee(ligne, factures):
    """
    Facture émise non payée qui correspond à une entrée :
    1. communication structurée identique ;
    2. numéro de facture cité dans la communication et montant ≤ reste à payer ;
    3. montant exactement égal au reste à payer et nom du client présent dans la contrepartie.
    """
    if ligne["montant"] <= 0:
        return None
    com = (ligne["communication"] + " " + ligne["libelle"]).lower()
    ogm = communication_structuree(com)
    for f in factures:
        if ogm and ogm == communication_structuree(getattr(f, "communication_structuree", "") or ""):
            return f
    for f in factures:
        num = (f.numero or "").lower()
        if num and len(num) >= 4 and num in com and ligne["montant"] <= f.reste_a_payer:
            return f
    nom = ligne["contrepartie_nom"].lower()
    for f in factures:
        client = (f.nom_client_courant() or "").lower()
        if ligne["montant"] == f.reste_a_payer and client and (client in nom or (nom and nom in client)):
            return f
    return None
