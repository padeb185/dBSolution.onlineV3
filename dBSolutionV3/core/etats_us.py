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
