"""
XML Auditfile Financieel 3.2 (XAF) – Pays-Bas : export du grootboek pour la Belastingdienst ou l'accountant.

Structure selon le schéma XmlAuditfileFinancieel3.2.xsd (espace de noms http://www.auditfiles.nl/XAF/3.2) :
header (fiscalYear, startDate, endDate, curCode, dateCreated, softwareDesc, softwareVersion), company
(companyIdent, companyName, taxRegistrationCountry, taxRegIdent, generalLedger, periods, transactions).
Une grootboekrekening par compte du grootboekschema NL (accTp : B balans, P winst-en-verlies), une période
par mois, un journal par code journal de l'application, une transaction par pièce et date, une trLine par
mouvement (amntTp D ou C).

Journaux (jrnTp) : VEN → S (verkoop), ACH → P (inkoop), BQ / BQE → B (bank), CAI → C (kas), autres → G
(memoriaal / diversen).

⚠ Fichier de travail : à faire contrôler (validation XSD, contrôle de l'accountant) avant toute remise.
"""
import re
from datetime import date
from decimal import Decimal
from xml.sax.saxutils import escape

NAMESPACE = "http://www.auditfiles.nl/XAF/3.2"
JOURNAUX = {
    "VEN": ("S", "Verkoopboek"), "ACH": ("P", "Inkoopboek"), "BQ": ("B", "Bankboek"), "BQE": ("B", "Bankboek"),
    "CAI": ("C", "Kasboek"), "OD": ("G", "Memoriaal"), "AN": ("G", "Openingsbalans / beginbalans"),
}
MOIS_NL = ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober",
           "november", "december"]


def _t(valeur, longueur):
    """Texte XML échappé, sans caractères de contrôle, tronqué à la longueur maximale du schéma."""
    texte = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", " ", str(valeur or "")).strip()
    return escape(texte[:longueur])


def _m(x):
    return f"{abs(Decimal(x or 0)):.2f}"


def type_compte(e):
    """B (balans) ou P (winst-en-verlies) d'après la classe du compte interne PCMN (6 et 7 : résultat)."""
    interne = str(e.get("compte_pcmn") or e.get("compte") or "")
    return "P" if interne[:1] in ("6", "7") else "B"


def nom_fichier(societe, annee):
    nom = re.sub(r"[^A-Za-z0-9_-]+", "_", getattr(societe, "nom", "") or "auditfile").strip("_") or "auditfile"
    return f"{nom}_{annee}.xaf"


def contenu(societe, ecritures, annee, logiciel="CarsCosts", version="", aujourdhui=None):
    """XAF 3.2 de l'exercice (année civile) à partir des lignes converties dans le grootboekschema NL."""
    aujourdhui = aujourdhui or date.today()
    debut, fin = date(annee, 1, 1), date(annee, 12, 31)
    E = sorted((e for e in ecritures if debut <= e["date"] <= fin),
               key=lambda e: (e["journal"], e["date"], str(e.get("piece") or "")))

    comptes = {}
    for e in E:
        comptes.setdefault(str(e["compte"]), (e.get("intitule") or str(e["compte"]), type_compte(e)))

    total_d = sum((Decimal(e.get("debit") or 0) for e in E), Decimal("0"))
    total_c = sum((Decimal(e.get("credit") or 0) for e in E), Decimal("0"))
    lignes_mvt = [e for e in E if Decimal(e.get("debit") or 0) or Decimal(e.get("credit") or 0)]

    o = ['<?xml version="1.0" encoding="UTF-8"?>', f'<auditfile xmlns="{NAMESPACE}">', "<header>",
         f"<fiscalYear>{annee}</fiscalYear>", f"<startDate>{debut.isoformat()}</startDate>",
         f"<endDate>{fin.isoformat()}</endDate>", "<curCode>EUR</curCode>",
         f"<dateCreated>{aujourdhui.isoformat()}</dateCreated>", f"<softwareDesc>{_t(logiciel, 50)}</softwareDesc>"]
    if version:
        o.append(f"<softwareVersion>{_t(version, 20)}</softwareVersion>")
    o.append("</header>")

    o += ["<company>", f"<companyIdent>{_t(getattr(societe, 'pk', '') or '', 35)}</companyIdent>",
          f"<companyName>{_t(getattr(societe, 'nom', ''), 999)}</companyName>",
          "<taxRegistrationCountry>NL</taxRegistrationCountry>",
          f"<taxRegIdent>{_t(getattr(societe, 'numero_tva', '') or '-', 30)}</taxRegIdent>"]

    if comptes:
        o.append("<generalLedger>")
        for acc in sorted(comptes):
            desc, tp = comptes[acc]
            o.append(f"<ledgerAccount><accID>{_t(acc, 35)}</accID><accDesc>{_t(desc, 999)}</accDesc>"
                     f"<accTp>{tp}</accTp></ledgerAccount>")
        o.append("</generalLedger>")

    o.append("<periods>")
    for m in range(1, 13):
        fin_mois = date(annee, m + 1, 1).toordinal() - 1 if m < 12 else fin.toordinal()
        o.append(f"<period><periodNumber>{m}</periodNumber><periodDesc>{MOIS_NL[m - 1]} {annee}</periodDesc>"
                 f"<startDatePeriod>{date(annee, m, 1).isoformat()}</startDatePeriod>"
                 f"<endDatePeriod>{date.fromordinal(fin_mois).isoformat()}</endDatePeriod></period>")
    o.append("</periods>")

    o += ["<transactions>", f"<linesCount>{len(lignes_mvt)}</linesCount>",
          f"<totalDebit>{_m(total_d)}</totalDebit>", f"<totalCredit>{_m(total_c)}</totalCredit>"]
    par_journal = {}
    for e in lignes_mvt:
        par_journal.setdefault(e["journal"], []).append(e)
    for code in sorted(par_journal):
        tp, desc = JOURNAUX.get(code, ("G", code))
        o += ["<journal>", f"<jrnID>{_t(code, 35)}</jrnID>", f"<desc>{_t(desc, 9999)}</desc>", f"<jrnTp>{tp}</jrnTp>"]
        transactions = {}
        for e in par_journal[code]:
            transactions.setdefault((e["date"], str(e.get("piece") or "")), []).append(e)
        for numero, ((jour, piece), lignes) in enumerate(sorted(transactions.items()), start=1):
            o += ["<transaction>", f"<nr>{_t(f'{code}{numero:06d}', 35)}</nr>",
                  f"<desc>{_t(lignes[0].get('libelle') or piece, 9999)}</desc>",
                  f"<periodNumber>{jour.month}</periodNumber>", f"<trDt>{jour.isoformat()}</trDt>"]
            for i, e in enumerate(lignes, start=1):
                debit, credit = Decimal(e.get("debit") or 0), Decimal(e.get("credit") or 0)
                montant, sens = (debit - credit, "D") if debit >= credit else (credit - debit, "C")
                o.append(f"<trLine><nr>{i}</nr><accID>{_t(e['compte'], 35)}</accID>"
                         f"<docRef>{_t(piece or f'{code}{numero:06d}', 999)}</docRef>"
                         f"<effDate>{jour.isoformat()}</effDate><desc>{_t(e.get('libelle'), 9999)}</desc>"
                         f"<amnt>{_m(montant)}</amnt><amntTp>{sens}</amntTp></trLine>")
            o.append("</transaction>")
        o.append("</journal>")
    o += ["</transactions>", "</company>", "</auditfile>"]
    return "\n".join(o) + "\n"
