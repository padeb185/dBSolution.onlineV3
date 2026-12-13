"""
Catalogue des plateformes et centrales VTC / taxi proposées à l'ajout (page Plateformes).

Pays où la plateforme est citée par une source publique ; `None` : proposée partout (présence variable selon la ville).
    • France : justice.fr (« Devenir chauffeur VTC ») cite Uber, Heetch, Bolt, Free Now, Marcel, Allocab, LeCab ;
      Marcel a été racheté par LeCab en juin 2024 ; G7, Uber B.V., Bolt Operations et Heetch figurent dans la liste
      des centrales déclarées (ministère de la Transition écologique, DGITM, 2025-2026).
    • Belgique : Uber et Bolt (commissions citées par la Fédération Belge des Taxis, BX1) ; applications belges
      B Taxis (Fédération Belge des Taxis) et Uride (taxis bruxellois, présentée en mars 2026, RTBF).
Autoliquidation : Uber B.V. facture ses commissions depuis les Pays-Bas avec autoliquidation pour les chauffeurs
belges (Accountable, « Uber en Belgique », 2026). Pour les autres plateformes, l'exploitant coche la case d'après
la facture de commission (pays de l'émetteur).
Aucune commission n'est préremplie : elle varie selon la plateforme, la ville et la course ; l'exploitant la saisit.
"""
from .models import PlateformeVTC

P, C = PlateformeVTC.Type.PLATEFORME, PlateformeVTC.Type.CENTRALE

CATALOGUE = [
    # (nom, type, pays où elle est proposée en premier ; None = partout)
    ("Uber", P, None),
    ("Bolt", P, None),
    ("FREENOW", P, ("FR",)),
    ("Heetch", P, ("FR",)),
    ("LeCab", P, ("FR",)),
    ("Allocab", P, ("FR",)),
    ("G7", C, ("FR",)),
    ("B Taxis", C, ("BE",)),
    ("Uride", C, ("BE",)),
    ("Cabify", P, ()),
    ("Lyft", P, ()),
    ("inDrive", P, ()),
    ("DiDi", P, ()),
]


def type_de(nom):
    return next((t for n, t, _p in CATALOGUE if n.lower() == (nom or "").lower()), P)


def proposees(code_pays, existantes):
    """(pour le pays, autres) : noms du catalogue pas encore enregistrés par la société."""
    deja = {n.lower() for n in existantes}
    pays = (code_pays or "").upper()
    du_pays, autres = [], []
    for nom, _t, liste in CATALOGUE:
        if nom.lower() in deja:
            continue
        (du_pays if liste is None or pays in liste else autres).append(nom)
    return du_pays, autres


AUTOLIQUIDATION = {"uber"}


def autoliquidee(nom):
    return (nom or "").lower() in AUTOLIQUIDATION
