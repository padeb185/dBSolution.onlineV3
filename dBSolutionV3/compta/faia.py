"""
FAIA – Fichier d'audit informatisé AED (Luxembourg), version 2.01 (SAF-T de l'OCDE adapté) : export du grand
livre sur demande de l'Administration de l'enregistrement, des domaines et de la TVA.

Contenu : Header (AuditFileVersion, AuditFileCountry, AuditFileDateCreated, SoftwareCompanyName, SoftwareID,
SoftwareVersion, Company, DefaultCurrencyCode, SelectionCriteria, TaxAccountingBasis), MasterFiles /
GeneralLedgerAccounts (comptes du PCN avec soldes d'ouverture et de clôture), GeneralLedgerEntries (journaux,
transactions par pièce et date, lignes au débit ou au crédit).

Noms et ordre des éléments : schéma FAIA_v_2.01_full.xsd (documentation AED). L'espace de noms XML n'est pas
indiqué dans la documentation consultée : celui de la norme SAF-T 2.00 de l'OCDE est utilisé (à vérifier avec le
XSD de l'AED). Les blocs Customers, Suppliers, TaxTable et SourceDocuments ne sont pas produits.

⚠ Fichier de travail : à valider (XSD de l'AED) et à faire contrôler par l'expert-comptable avant toute remise.
"""
import re
from datetime import date
from decimal import Decimal
from xml.sax.saxutils import escape

NAMESPACE = "urn:OECD:StandardAuditFile-Taxation/2.00"   # à vérifier avec FAIA_v_2.01_full.xsd
VERSION = "2.01"
JOURNAUX = {
    "VEN": ("SA", "Ventes"), "ACH": ("PU", "Achats"), "BQ": ("BQ", "Banque"), "BQE": ("BQ", "Banque"),
    "CAI": ("CA", "Caisse"), "OD": ("OD", "Opérations diverses"), "AN": ("AN", "À-nouveaux"),
}
Z = Decimal("0")


def _t(valeur, longueur):
    texte = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", " ", str(valeur or "")).strip()
    return escape(texte[:longueur])


def _m(x):
    return f"{abs(Decimal(x or 0)):.2f}"


def type_compte(e):
    """Type de compte d'après la classe du compte interne PCMN : 6 charges, 7 produits, sinon bilan."""
    interne = str(e.get("compte_pcmn") or e.get("compte") or "")[:1]
    return {"6": "Expense", "7": "Income"}.get(interne, "Balance")


def nom_fichier(societe, annee):
    nom = re.sub(r"[^A-Za-z0-9_-]+", "_", getattr(societe, "nom", "") or "faia").strip("_") or "faia"
    return f"FAIA_{nom}_{annee}.xml"


def _adresse(societe):
    a = getattr(societe, "adresse", None)
    ville = getattr(a, "ville", "") or "-"
    cp = getattr(a, "code_postal", "") or "-"
    rue = " ".join(x for x in (getattr(a, "rue", ""), getattr(a, "numero", "")) if x)
    o = ["<Address>"]
    if rue:
        o.append(f"<StreetName>{_t(rue, 70)}</StreetName>")
    o += [f"<City>{_t(ville, 35)}</City>", f"<PostalCode>{_t(cp, 18)}</PostalCode>", "<Country>LU</Country>",
          "</Address>"]
    return o


def contenu(societe, ecritures, annee, logiciel="CarsCosts", version="1", ouverture=None, aujourdhui=None):
    """
    FAIA 2.01 de l'exercice (année civile) à partir des lignes converties dans le PCN.
    ouverture : {compte: solde débiteur (> 0) ou créditeur (< 0) au 1er janvier}, facultatif.
    """
    aujourdhui = aujourdhui or date.today()
    debut, fin = date(annee, 1, 1), date(annee, 12, 31)
    E = sorted((e for e in ecritures if debut <= e["date"] <= fin),
               key=lambda e: (e["journal"], e["date"], str(e.get("piece") or "")))
    E = [e for e in E if Decimal(e.get("debit") or 0) or Decimal(e.get("credit") or 0)]
    ouverture = {str(k): Decimal(v) for k, v in (ouverture or {}).items()}

    comptes = {}
    for e in E:
        c = comptes.setdefault(str(e["compte"]), {"desc": e.get("intitule") or str(e["compte"]),
                                                   "type": type_compte(e), "mvt": Z})
        c["mvt"] += Decimal(e.get("debit") or 0) - Decimal(e.get("credit") or 0)
    for compte in ouverture:
        comptes.setdefault(compte, {"desc": compte, "type": "Balance", "mvt": Z})

    total_d = sum((Decimal(e.get("debit") or 0) for e in E), Z)
    total_c = sum((Decimal(e.get("credit") or 0) for e in E), Z)
    numero_tva = getattr(societe, "numero_tva", "") or ""

    o = ['<?xml version="1.0" encoding="UTF-8"?>', f'<AuditFile xmlns="{NAMESPACE}">', "<Header>",
         f"<AuditFileVersion>{VERSION}</AuditFileVersion>", "<AuditFileCountry>LU</AuditFileCountry>",
         f"<AuditFileDateCreated>{aujourdhui.isoformat()}</AuditFileDateCreated>",
         f"<SoftwareCompanyName>{_t(logiciel, 70)}</SoftwareCompanyName>", f"<SoftwareID>{_t(logiciel, 256)}</SoftwareID>",
         f"<SoftwareVersion>{_t(version, 18)}</SoftwareVersion>", "<Company>",
         f"<RegistrationNumber>{_t(numero_tva or getattr(societe, 'pk', '') or '-', 35)}</RegistrationNumber>",
         f"<Name>{_t(getattr(societe, 'nom', ''), 70)}</Name>"]
    o += _adresse(societe)
    o += ["<Contact><ContactPerson><FirstName>-</FirstName><LastName>-</LastName></ContactPerson>"
          "<Telephone>-</Telephone></Contact>"]
    if numero_tva:
        o.append(f"<TaxRegistration><TaxRegistrationNumber>{_t(numero_tva, 35)}</TaxRegistrationNumber>"
                 "</TaxRegistration>")
    o += ["</Company>", "<DefaultCurrencyCode>EUR</DefaultCurrencyCode>", "<SelectionCriteria>",
          f"<SelectionStartDate>{debut.isoformat()}</SelectionStartDate>",
          f"<SelectionEndDate>{fin.isoformat()}</SelectionEndDate>", "</SelectionCriteria>",
          "<TaxAccountingBasis>Invoice Accounting</TaxAccountingBasis>", "</Header>"]

    o += ["<MasterFiles>", "<GeneralLedgerAccounts>"]
    for acc in sorted(comptes):
        c = comptes[acc]
        ouv = ouverture.get(acc, Z)
        clo = ouv + c["mvt"]
        o.append(f"<Account><AccountID>{_t(acc, 70)}</AccountID><AccountDescription>{_t(c['desc'], 256)}"
                 f"</AccountDescription><StandardAccountID>{_t(acc, 35)}</StandardAccountID>"
                 f"<AccountType>{c['type']}</AccountType>"
                 f"<OpeningDebitBalance>{_m(max(ouv, Z))}</OpeningDebitBalance>"
                 f"<OpeningCreditBalance>{_m(max(-ouv, Z))}</OpeningCreditBalance>"
                 f"<ClosingDebitBalance>{_m(max(clo, Z))}</ClosingDebitBalance>"
                 f"<ClosingCreditBalance>{_m(max(-clo, Z))}</ClosingCreditBalance></Account>")
    o += ["</GeneralLedgerAccounts>", "</MasterFiles>"]

    par_journal = {}
    for e in E:
        par_journal.setdefault(e["journal"], []).append(e)
    nb_transactions = sum(len({(e["date"], str(e.get("piece") or "")) for e in lignes})
                          for lignes in par_journal.values())
    o += ["<GeneralLedgerEntries>", f"<NumberOfEntries>{nb_transactions}</NumberOfEntries>",
          f"<TotalDebit>{_m(total_d)}</TotalDebit>", f"<TotalCredit>{_m(total_c)}</TotalCredit>"]
    for code in sorted(par_journal):
        tp, desc = JOURNAUX.get(code, ("OD", code))
        o += ["<Journal>", f"<JournalID>{_t(code, 18)}</JournalID>", f"<Description>{_t(desc, 256)}</Description>",
              f"<Type>{_t(tp, 9)}</Type>"]
        transactions = {}
        for e in par_journal[code]:
            transactions.setdefault((e["date"], str(e.get("piece") or "")), []).append(e)
        for numero, ((jour, piece), lignes) in enumerate(sorted(transactions.items()), start=1):
            ident = f"{code}{numero:06d}"
            o += ["<Transaction>", f"<TransactionID>{_t(ident, 70)}</TransactionID>",
                  f"<Period>{jour.month}</Period>", f"<PeriodYear>{jour.year}</PeriodYear>",
                  f"<TransactionDate>{jour.isoformat()}</TransactionDate>",
                  f"<Description>{_t(lignes[0].get('libelle') or piece or ident, 256)}</Description>",
                  f"<SystemEntryDate>{jour.isoformat()}</SystemEntryDate>",
                  f"<GLPostingDate>{jour.isoformat()}</GLPostingDate>"]
            for i, e in enumerate(lignes, start=1):
                debit, credit = Decimal(e.get("debit") or 0), Decimal(e.get("credit") or 0)
                montant = debit - credit
                sens = "DebitAmount" if montant >= 0 else "CreditAmount"
                o.append(f"<Line><RecordID>{i}</RecordID><AccountID>{_t(e['compte'], 70)}</AccountID>"
                         + (f"<SourceDocumentID>{_t(piece, 35)}</SourceDocumentID>" if piece else "")
                         + f"<Description>{_t(e.get('libelle') or piece or ident, 256)}</Description>"
                         f"<{sens}><Amount>{_m(montant)}</Amount></{sens}></Line>")
            o.append("</Transaction>")
        o.append("</Journal>")
    o += ["</GeneralLedgerEntries>", "</AuditFile>"]
    return "\n".join(o) + "\n"
