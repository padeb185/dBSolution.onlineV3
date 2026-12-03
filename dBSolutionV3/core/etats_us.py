"""
États-Unis : États (et district fédéral) et taux de sales tax de l'État.

Aux États-Unis, il n'y a pas de TVA fédérale : la taxe sur les ventes (sales tax) est fixée par
chaque État, à laquelle s'ajoutent des taxes locales (comté, ville). Le taux ci-dessous est le
taux de l'État, hors taxes locales.

Source : Tax Foundation, « State and Local Sales Tax Rates, Midyear 2026 » (taux au 1er juillet 2026).
Aucun taux d'État n'a changé entre janvier et juillet 2026.
"""
from decimal import Decimal

from django.utils.translation import gettext_lazy as _

ETATS_US = [
    ("AL", "Alabama"), ("AK", "Alaska"), ("AZ", "Arizona"), ("AR", "Arkansas"), ("CA", "California"),
    ("CO", "Colorado"), ("CT", "Connecticut"), ("DE", "Delaware"), ("DC", "District of Columbia"),
    ("FL", "Florida"), ("GA", "Georgia"), ("HI", "Hawaii"), ("ID", "Idaho"), ("IL", "Illinois"),
    ("IN", "Indiana"), ("IA", "Iowa"), ("KS", "Kansas"), ("KY", "Kentucky"), ("LA", "Louisiana"),
    ("ME", "Maine"), ("MD", "Maryland"), ("MA", "Massachusetts"), ("MI", "Michigan"), ("MN", "Minnesota"),
    ("MS", "Mississippi"), ("MO", "Missouri"), ("MT", "Montana"), ("NE", "Nebraska"), ("NV", "Nevada"),
    ("NH", "New Hampshire"), ("NJ", "New Jersey"), ("NM", "New Mexico"), ("NY", "New York"),
    ("NC", "North Carolina"), ("ND", "North Dakota"), ("OH", "Ohio"), ("OK", "Oklahoma"), ("OR", "Oregon"),
    ("PA", "Pennsylvania"), ("RI", "Rhode Island"), ("SC", "South Carolina"), ("SD", "South Dakota"),
    ("TN", "Tennessee"), ("TX", "Texas"), ("UT", "Utah"), ("VT", "Vermont"), ("VA", "Virginia"),
    ("WA", "Washington"), ("WV", "West Virginia"), ("WI", "Wisconsin"), ("WY", "Wyoming"),
]

# Taux de sales tax de l'État en % (hors taxes locales), au 1er juillet 2026.
SALES_TAX_ETATS = {
    "AL": "4.00", "AK": "0.00", "AZ": "5.60", "AR": "6.50", "CA": "7.25", "CO": "2.90", "CT": "6.35",
    "DE": "0.00", "DC": "6.00", "FL": "6.00", "GA": "4.00", "HI": "4.00", "ID": "6.00", "IL": "6.25",
    "IN": "7.00", "IA": "6.00", "KS": "6.50", "KY": "6.00", "LA": "5.00", "ME": "5.50", "MD": "6.00",
    "MA": "6.25", "MI": "6.00", "MN": "6.875", "MS": "7.00", "MO": "4.225", "MT": "0.00", "NE": "5.50",
    "NV": "6.85", "NH": "0.00", "NJ": "6.625", "NM": "4.875", "NY": "4.00", "NC": "4.75", "ND": "5.00",
    "OH": "5.75", "OK": "4.50", "OR": "0.00", "PA": "6.00", "RI": "7.00", "SC": "6.00", "SD": "4.20",
    "TN": "7.00", "TX": "6.25", "UT": "6.10", "VT": "6.00", "VA": "5.30", "WA": "6.50", "WV": "6.00",
    "WI": "5.00", "WY": "4.00",
}

SOURCE_SALES_TAX = _("Tax Foundation – taux de sales tax des États au 1er juillet 2026 (hors taxes locales)")


def normaliser_etat(valeur):
    code = str(valeur or "").strip()[:2].upper()
    return code if code in SALES_TAX_ETATS else ""


def nom_etat(code):
    return dict(ETATS_US).get(normaliser_etat(code), "")


def taux_sales_tax(code):
    """Taux de l'État en float (0.0 si l'État est inconnu ou sans sales tax)."""
    return float(Decimal(SALES_TAX_ETATS.get(normaliser_etat(code), "0")))


# ------------------------------------------------------------------------------------------------
# Impôt fédéral et impôt des États sur le bénéfice des sociétés (C corporations)
# Source : Tax Foundation, « State Corporate Income Tax Rates and Brackets, 2026 » (taux au 1er janvier 2026)
# et « Combined State and Federal Corporate Income Tax Rates in 2026 » (taux fédéral 21 %).
# Barèmes : liste (seuil en USD à partir duquel le taux s'applique, taux en %). Les S corporations, LLC et
# entreprises individuelles (pass-through) ne paient pas cet impôt : le bénéfice est imposé chez l'associé.
# ------------------------------------------------------------------------------------------------
TAUX_FEDERAL_IS = Decimal("21.00")

IMPOT_SOCIETES_ETATS = {
    "AL": [(0, "6.50")],
    "AK": [(0, "0.00"), (25000, "2.00"), (49000, "3.00"), (74000, "4.00"), (99000, "5.00"), (124000, "6.00"),
           (148000, "7.00"), (173000, "8.00"), (198000, "9.00"), (222000, "9.40")],
    "AZ": [(0, "4.90")],
    "AR": [(0, "1.00"), (3000, "2.00"), (5000, "3.00"), (11000, "4.30")],
    "CA": [(0, "8.84")],
    "CO": [(0, "4.40")],
    "CT": [(0, "7.50")],          # + surtaxe de 10 % de l'impôt si recettes brutes ≥ 100 M$ (jusqu'au 1/1/2029)
    "DE": [(0, "8.70")],
    "DC": [(0, "8.25")],
    "FL": [(0, "0.00"), (50000, "5.50")],
    "GA": [(0, "5.19")],
    "HI": [(0, "4.40"), (25000, "5.40"), (100000, "6.40")],
    "ID": [(0, "5.30")],
    "IL": [(0, "9.50")],          # 7 % (corporate income tax) + 2,5 % (personal property replacement tax)
    "IN": [(0, "4.90")],
    "IA": [(0, "5.50"), (100000, "7.10")],
    "KS": [(0, "4.00"), (50000, "7.00")],
    "KY": [(0, "5.00")],
    "LA": [(0, "5.50")],
    "ME": [(0, "3.50"), (350000, "7.93"), (1050000, "8.33"), (3500000, "8.93")],
    "MD": [(0, "8.25")],
    "MA": [(0, "8.00")],
    "MI": [(0, "6.00")],
    "MN": [(0, "9.80")],
    "MS": [(0, "0.00"), (5000, "4.00"), (10000, "5.00")],
    "MO": [(0, "4.00")],
    "MT": [(0, "6.75")],
    "NE": [(0, "4.55")],
    "NV": [],
    "NH": [(0, "7.50")],
    "NJ": [(0, "6.50"), (50000, "7.50"), (100000, "9.00"), (10000000, "11.50")],  # taux sur tout le bénéfice
    "NM": [(0, "5.90")],
    "NY": [(0, "6.50"), (5000000, "7.25")],
    "NC": [(0, "2.00")],
    "ND": [(0, "1.41"), (25000, "3.55"), (50000, "4.31")],
    "OH": [],
    "OK": [(0, "4.00")],
    "OR": [(0, "6.60"), (1000000, "7.60")],
    "PA": [(0, "7.49")],
    "RI": [(0, "7.00")],
    "SC": [(0, "5.00")],
    "SD": [],
    "TN": [(0, "6.50")],
    "TX": [],
    "UT": [(0, "4.50")],
    "VT": [(0, "6.00"), (10000, "7.00"), (25000, "8.50")],
    "VA": [(0, "6.00")],
    "WA": [],
    "WV": [(0, "6.50")],
    "WI": [(0, "7.90")],
    "WY": [],
}

# Barème appliqué à la totalité du bénéfice (pas par tranches)
TAUX_SUR_TOUT_LE_BENEFICE = {"NJ"}

# Taxes d'État sur le chiffre d'affaires brut (gross receipts taxes), en plus ou à la place de l'impôt sur le bénéfice
TAXES_CA_BRUT = {
    "DE": _("Delaware gross receipts tax (en plus de l'impôt sur le bénéfice)"),
    "NV": _("Nevada Commerce Tax (premiers 4 M$ de recettes exonérés)"),
    "OH": _("Ohio Commercial Activity Tax (CAT)"),
    "OR": _("Oregon Corporate Activity Tax (CAT), en plus de l'impôt sur le bénéfice"),
    "TN": _("Tennessee business tax, en plus de l'impôt sur le bénéfice (franchise & excise)"),
    "TX": _("Texas franchise tax (margin tax)"),
    "WA": _("Washington Business & Occupation (B&O) tax"),
}

SOURCE_IMPOT_SOCIETES = _("Tax Foundation – taux d'impôt des sociétés des États 2026 et taux fédéral de 21 %")


def bareme_impot_etat(code):
    return IMPOT_SOCIETES_ETATS.get(normaliser_etat(code), [])


def impot_etat(code, benefice):
    """Estimation de l'impôt de l'État sur un bénéfice imposable (Decimal), barème 2026. 0 si perte ou pas d'impôt."""
    code = normaliser_etat(code)
    bareme = bareme_impot_etat(code)
    benefice = Decimal(benefice or 0)
    if benefice <= 0 or not bareme:
        return Decimal("0.00")
    if code in TAUX_SUR_TOUT_LE_BENEFICE:
        taux = max((Decimal(t) for seuil, t in bareme if benefice > seuil), default=Decimal("0"))
        impot = benefice * taux / 100
    else:
        impot = Decimal("0")
        for i, (seuil, taux) in enumerate(bareme):
            haut = bareme[i + 1][0] if i + 1 < len(bareme) else None
            if benefice <= seuil:
                break
            tranche = (min(benefice, Decimal(haut)) if haut is not None else benefice) - seuil
            impot += tranche * Decimal(taux) / 100
    return impot.quantize(Decimal("0.01"))


def libelle_bareme_etat(code):
    """« 8.84 % » ou « 4.40 % → 6.40 % (3 tranches) », ou « aucun impôt sur le bénéfice »."""
    bareme = bareme_impot_etat(code)
    if not bareme:
        return str(_("aucun impôt sur le bénéfice"))
    if len(bareme) == 1:
        return f"{bareme[0][1]} %"
    return f"{bareme[0][1]} % → {bareme[-1][1]} % ({len(bareme)} " + str(_("tranches")) + ")"
