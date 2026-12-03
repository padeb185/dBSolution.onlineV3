"""
Fichier des Écritures Comptables (FEC) – France, art. L47 A et A47 A-1 du Livre des procédures fiscales.

18 colonnes séparées par une tabulation, une ligne par mouvement, dates AAAAMMJJ, montants avec la virgule
décimale. Nom du fichier : <SIREN>FEC<AAAAMMJJ de clôture>.txt. Les comptes sont ceux du PCG
(compta.plans_comptables, plan « FR »), les écritures sont numérotées par journal + pièce + date.

⚠ Fichier de travail : à contrôler par l'expert-comptable (outil « Test Compta Demat » de la DGFiP)
avant toute remise à l'administration.
"""
import re
from decimal import Decimal

COLONNES = [
    "JournalCode", "JournalLib", "EcritureNum", "EcritureDate", "CompteNum", "CompteLib", "CompAuxNum",
    "CompAuxLib", "PieceRef", "PieceDate", "EcritureLib", "Debit", "Credit", "EcritureLet", "DateLet",
    "ValidDate", "Montantdevise", "Idevise",
]

JOURNAUX = {
    "ACH": "Achats", "VEN": "Ventes", "BQ": "Banque", "BQE": "Banque", "CAI": "Caisse",
    "OD": "Opérations diverses", "AN": "À-nouveaux",
}


def siren(societe):
    """SIREN (9 chiffres) tiré du numéro de TVA intracommunautaire FRxx + SIREN, sinon 000000000."""
    chiffres = re.sub(r"\D", "", getattr(societe, "numero_tva", "") or "")
    return chiffres[-9:] if len(chiffres) >= 9 else "000000000"


def _montant(x):
    return f"{Decimal(x or 0):.2f}".replace(".", ",")


def _texte(x):
    return re.sub(r"[\t\r\n|]+", " ", str(x or "")).strip()


def nom_fichier(societe, cloture):
    return f"{siren(societe)}FEC{cloture.strftime('%Y%m%d')}.txt"


def contenu(ecritures):
    """Texte du FEC à partir des lignes déjà converties en PCG (convertir_ecritures(E, 'FR'))."""
    lignes = ["\t".join(COLONNES)]
    numeros = {}
    triees = sorted(ecritures, key=lambda e: (e["date"], e["journal"], str(e.get("piece") or "")))
    for e in triees:
        cle = (e["journal"], str(e.get("piece") or ""), e["date"])
        if cle not in numeros:
            numeros[cle] = len(numeros) + 1
        jour = e["date"].strftime("%Y%m%d")
        lignes.append("\t".join([
            _texte(e["journal"]),
            _texte(JOURNAUX.get(e["journal"], e["journal"])),
            f"{e['journal']}{numeros[cle]:06d}",
            jour,
            _texte(e["compte"]),
            _texte(e.get("intitule") or e["compte"]),
            "", "",
            _texte(e.get("piece") or f"{e['journal']}{numeros[cle]:06d}"),
            jour,
            _texte(e.get("libelle")),
            _montant(e.get("debit")),
            _montant(e.get("credit")),
            "", "",
            jour,
            "", "",
        ]))
    return "\r\n".join(lignes) + "\r\n"
