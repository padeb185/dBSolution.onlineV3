"""
Comptabilisation par pays.

Toutes les écritures de l'application sont produites sur des comptes internes (numérotation PCMN belge,
utilisée aussi par le bilan). À l'affichage et à l'export (journal général, balance), elles sont
converties dans le plan comptable national du pays de la société :

    BE → PCMN (inchangé)
    DE → SKR03 (DATEV Standardkontenrahmen 03, le plus répandu dans les PME et garages)
    FR → PCG (Plan comptable général, règlement ANC n° 2014-03), comptes à 6 chiffres
    US → plan de comptes US GAAP à 4 chiffres (pas de plan officiel ; sales tax par État)
    GB → nominal codes UK à 4 chiffres (numérotation Sage 50 usuelle)
    IT → piano dei conti à 6 chiffres (mastro – conto – sottoconto, rattaché au bilancio CEE)
    GR → ΕΓΛΣ (Ελληνικό Γενικό Λογιστικό Σχέδιο, ΠΔ 1123/1980), comptes à points (38.03.00, 54.00.70…)
    CH → plan comptable suisse PME (Kontenrahmen KMU), comptes à 4 chiffres
    NL → grootboekschema décimal à 4 chiffres (1000 Kas, 1100 Bank, 1300 Debiteuren, 8000 Omzet)
    LU → PCN (plan comptable normalisé, RGD du 12 septembre 2019 : 4011 Clients, 44111 Fournisseurs, 5131 Banques)
    ES → PGC (Plan General de Contabilidad, RD 1514/2007 et PGC PYMES, RD 1515/2007 : 430 Clientes, 400 Proveedores,
         572 Bancos – subcuentas de trésorerie 5720, 5721… / caja 5700, 5701…)
    AT → Einheitskontenrahmen (EKR) ; PT → Código de Contas do SNC : voir plans_ue.py
    DK → standardkontoplan ; SE → BAS 2026 ; FI → Liikekirjuri ; IE → nominal codes Sage 50 : voir plans_nord.py

    from compta.plans_comptables import convertir_ecritures, plan_du_pays
    E = convertir_ecritures(E, "DE")   # e["compte"] devient le compte SKR03, e["compte_pcmn"] garde l'origine

⚠ Correspondance proposée pour les comptes utilisés par l'application : à valider par le Steuerberater (DE),
  l'expert-comptable (FR, CH), le CPA (US), le commercialista (IT), le λογιστής (GR), le boekhouder (NL), l'expert-comptable (LU) ou l'asesor fiscal (ES).
"""
from django.utils.translation import gettext_lazy as _

from .plans_baltes import plan_sage
from .plans_nord import IRLANDE, plan_irlandais
from .plans_ue import INVERSE_UE, PLANS_UE, TRESORERIE_UE

# PCMN (interne) → (SKR03, intitulé allemand)
SKR03 = {
    # Classe 1 – fonds propres, provisions, dettes à long terme
    "100000": ("0800", "Gezeichnetes Kapital"),
    "130000": ("0846", "Gesetzliche Rücklage"),
    "140000": ("0860", "Gewinnvortrag vor Verwendung"),
    "172000": ("1700", "Sonstige Verbindlichkeiten (Finanzierungsleasing)"),
    "170000": ("0650", "Verbindlichkeiten gegenüber Kreditinstituten (Restlaufzeit > 5 Jahre)"),
    "173000": ("0640", "Verbindlichkeiten gegenüber Kreditinstituten (Restlaufzeit 1–5 Jahre)"),
    # Classe 2 – immobilisations
    "200000": ("0010", "Konzessionen, gewerbliche Schutzrechte"),
    "210000": ("0027", "EDV-Software"),
    "220000": ("0065", "Unbebaute Grundstücke"),
    "221000": ("0090", "Geschäftsbauten"),
    "221900": ("0090", "Geschäftsbauten"),
    "230000": ("0210", "Maschinen"),
    "230900": ("0210", "Maschinen"),
    "235500": ("0440", "Werkzeuge"),
    "240000": ("0420", "Technische Büroeinrichtung"),
    "240900": ("0420", "Technische Büroeinrichtung"),
    "241000": ("0320", "Pkw"),
    "241900": ("0320", "Pkw"),
    "252000": ("0320", "Pkw (Finanzierungsleasing)"),
    "252900": ("0320", "Pkw (Finanzierungsleasing)"),
    "260000": ("0400", "Betriebsausstattung"),
    "260900": ("0400", "Betriebsausstattung"),
    "280000": ("0510", "Beteiligungen"),
    # Classe 3 – stocks
    "340000": ("3980", "Bestand Waren"),
    # Classe 4 – créances et dettes à un an au plus
    "400000": ("1400", "Forderungen aus Lieferungen und Leistungen"),
    "404000": ("1405", "Forderungen aus noch nicht abgerechneten Leistungen"),
    "411000": ("1576", "Abziehbare Vorsteuer 19 %"),
    "416000": ("1500", "Sonstige Vermögensgegenstände"),
    "416100": ("1500", "Sonstige Vermögensgegenstände"),
    "430000": ("0630", "Verbindlichkeiten gegenüber Kreditinstituten (Restlaufzeit bis 1 Jahr)"),
    "440000": ("1600", "Verbindlichkeiten aus Lieferungen und Leistungen"),
    "451000": ("1776", "Umsatzsteuer 19 %"),
    "453000": ("1741", "Verbindlichkeiten aus Lohn- und Kirchensteuer"),
    "454000": ("1742", "Verbindlichkeiten im Rahmen der sozialen Sicherheit"),
    "454100": ("1742", "Verbindlichkeiten im Rahmen der sozialen Sicherheit"),
    "455000": ("1740", "Verbindlichkeiten aus Lohn und Gehalt"),
    "456000": ("0970", "Sonstige Rückstellungen (Urlaub)"),
    "459000": ("1742", "Verbindlichkeiten im Rahmen der sozialen Sicherheit"),
    "460000": ("1710", "Erhaltene Anzahlungen auf Bestellungen"),
    "480000": ("1700", "Sonstige Verbindlichkeiten"),
    "489000": ("1700", "Sonstige Verbindlichkeiten"),
    "488000": ("1734", "Erhaltene Kautionen"),
    "490000": ("0980", "Aktive Rechnungsabgrenzung"),
    "492000": ("1700", "Sonstige Verbindlichkeiten (antizipative Abgrenzung)"),
    "499000": ("1590", "Durchlaufende Posten"),
    # Classe 5 – trésorerie
    "550000": ("1200", "Bank"),
    "570000": ("1000", "Kasse"),
    "580000": ("1360", "Geldtransit"),
    # Classe 6 – charges
    "600000": ("3400", "Wareneingang 19 % Vorsteuer"),
    "604000": ("3400", "Wareneingang 19 % Vorsteuer"),
    "604100": ("3400", "Wareneingang 19 % Vorsteuer"),
    "609400": ("3960", "Bestandsveränderungen"),
    "610000": ("4900", "Sonstige betriebliche Aufwendungen"),
    "612700": ("4500", "Fahrzeugkosten"),
    "612710": ("4500", "Fahrzeugkosten"),
    "612720": ("4500", "Fahrzeugkosten"),
    "612730": ("4540", "Kfz-Reparaturen"),
    "612740": ("4540", "Kfz-Reparaturen"),
    "612750": ("4520", "Kfz-Versicherungen"),
    "612400": ("4570", "Mietleasing Kfz"),
    "613000": ("3100", "Fremdleistungen"),
    "618000": ("4127", "Geschäftsführergehälter"),
    "620200": ("4120", "Gehälter"),
    "620300": ("4110", "Löhne"),
    "621000": ("4130", "Gesetzliche soziale Aufwendungen"),
    "625000": ("4120", "Gehälter (Zuführung Urlaubsrückstellung)"),
    "630200": ("4830", "Abschreibungen auf Sachanlagen"),
    "640000": ("4900", "Sonstige betriebliche Aufwendungen"),
    "650000": ("2100", "Zinsen und ähnliche Aufwendungen"),
    "663000": ("2310", "Anlagenabgänge Sachanlagen (Restbuchwert bei Buchverlust)"),
    "670000": ("2200", "Körperschaftsteuer"),
    # Classe 7 – produits
    "700000": ("8400", "Erlöse 19 % USt"),
    "700100": ("8400", "Erlöse 19 % USt"),
    "700200": ("8400", "Erlöse 19 % USt"),
    "700300": ("8400", "Erlöse 19 % USt"),
    "740000": ("2742", "Versicherungsentschädigungen"),
    "750000": ("2650", "Sonstige Zinsen und ähnliche Erträge"),
    "763000": ("2720", "Erträge aus dem Abgang von Gegenständen des Anlagevermögens"),
}

# Compte non listé : compte SKR03 par défaut selon le début du numéro PCMN
SKR03_DEFAUT = [
    ("10", ("0800", "Gezeichnetes Kapital")), ("13", ("0855", "Andere Gewinnrücklagen")),
    ("14", ("0860", "Gewinnvortrag vor Verwendung")), ("16", ("0970", "Sonstige Rückstellungen")),
    ("17", ("0650", "Verbindlichkeiten gegenüber Kreditinstituten")), ("2", ("0400", "Betriebsausstattung")),
    ("3", ("3980", "Bestand Waren")), ("40", ("1400", "Forderungen aus Lieferungen und Leistungen")),
    ("41", ("1500", "Sonstige Vermögensgegenstände")), ("44", ("1600", "Verbindlichkeiten aus Lieferungen und Leistungen")),
    ("45", ("1700", "Sonstige Verbindlichkeiten")), ("4", ("1700", "Sonstige Verbindlichkeiten")),
    ("55", ("1200", "Bank")), ("57", ("1000", "Kasse")), ("5", ("1360", "Geldtransit")),
    ("60", ("3400", "Wareneingang")), ("61", ("4900", "Sonstige betriebliche Aufwendungen")),
    ("62", ("4100", "Löhne und Gehälter")), ("63", ("4830", "Abschreibungen auf Sachanlagen")),
    ("64", ("4900", "Sonstige betriebliche Aufwendungen")), ("65", ("2100", "Zinsen und ähnliche Aufwendungen")),
    ("66", ("2300", "Sonstige Aufwendungen")), ("67", ("2200", "Körperschaftsteuer")),
    ("70", ("8400", "Erlöse 19 % USt")), ("7", ("2700", "Sonstige Erträge")),
]

# PCMN (interne) → (PCG, intitulé français) – France
PCG = {
    # Classe 1 – capitaux, emprunts
    "100000": ("101300", "Capital souscrit – appelé, versé"),
    "130000": ("106100", "Réserve légale"),
    "140000": ("110000", "Report à nouveau (solde créditeur)"),
    "170000": ("164000", "Emprunts auprès des établissements de crédit"),
    "172000": ("167400", "Dettes de location-financement"),
    "173000": ("164000", "Emprunts auprès des établissements de crédit"),
    # Classe 2 – immobilisations (les comptes PCMN x9 d'amortissements → comptes 28)
    "200000": ("205000", "Concessions et droits similaires, brevets, licences, logiciels"),
    "210000": ("205000", "Concessions et droits similaires, brevets, licences, logiciels"),
    "220000": ("211000", "Terrains"),
    "221000": ("213100", "Bâtiments"),
    "221900": ("281310", "Amortissements des bâtiments"),
    "230000": ("215400", "Matériel industriel"),
    "230900": ("281540", "Amortissements du matériel industriel"),
    "235500": ("215500", "Outillage industriel"),
    "240000": ("218300", "Matériel de bureau et matériel informatique"),
    "240900": ("281830", "Amortissements du matériel de bureau et informatique"),
    "241000": ("218200", "Matériel de transport"),
    "241900": ("281820", "Amortissements du matériel de transport"),
    "252000": ("218210", "Matériel de transport (location-financement)"),
    "252900": ("281821", "Amortissements du matériel de transport (location-financement)"),
    "260000": ("218400", "Mobilier"),
    "260900": ("281840", "Amortissements du mobilier"),
    "280000": ("261000", "Titres de participation"),
    # Classe 3 – stocks
    "340000": ("370000", "Stocks de marchandises"),
    # Classe 4 – tiers
    "400000": ("411000", "Clients"),
    "404000": ("418100", "Clients – factures à établir"),
    "411000": ("445660", "TVA déductible sur autres biens et services"),
    "416000": ("467000", "Autres comptes débiteurs ou créditeurs"),
    "416100": ("467000", "Autres comptes débiteurs ou créditeurs"),
    "430000": ("519000", "Concours bancaires courants"),
    "440000": ("401000", "Fournisseurs"),
    "451000": ("445710", "TVA collectée"),
    "453000": ("442100", "Prélèvement à la source (impôt sur le revenu)"),
    "454000": ("431000", "Sécurité sociale (URSSAF)"),
    "454100": ("437000", "Autres organismes sociaux"),
    "455000": ("421000", "Personnel – rémunérations dues"),
    "456000": ("428200", "Dettes provisionnées pour congés à payer"),
    "459000": ("437000", "Autres organismes sociaux"),
    "460000": ("419100", "Clients – avances et acomptes reçus sur commandes"),
    "480000": ("467000", "Autres comptes débiteurs ou créditeurs"),
    "489000": ("467000", "Autres comptes débiteurs ou créditeurs"),
    "488000": ("165500", "Cautionnements reçus"),
    "490000": ("486000", "Charges constatées d'avance"),
    "492000": ("408000", "Fournisseurs – factures non parvenues"),
    "499000": ("471000", "Compte d'attente"),
    # Classe 5 – trésorerie (sous-comptes : voir TRESORERIE)
    "550000": ("512000", "Banque"),
    "570000": ("530000", "Caisse"),
    "580000": ("580000", "Virements internes"),
    # Classe 6 – charges
    "600000": ("607000", "Achats de marchandises"),
    "604000": ("607000", "Achats de marchandises"),
    "604100": ("607000", "Achats de marchandises"),
    "609400": ("603700", "Variation des stocks de marchandises"),
    "610000": ("628000", "Charges externes diverses"),
    "612700": ("606100", "Fournitures non stockables (carburant, énergie)"),
    "612710": ("606100", "Fournitures non stockables (carburant, énergie)"),
    "612720": ("606100", "Fournitures non stockables (carburant, énergie)"),
    "612730": ("615500", "Entretien et réparations sur biens mobiliers"),
    "612740": ("615500", "Entretien et réparations sur biens mobiliers"),
    "612750": ("616000", "Primes d'assurance"),
    "612400": ("613500", "Locations mobilières"),
    "613000": ("611000", "Sous-traitance générale"),
    "618000": ("641000", "Rémunérations des dirigeants"),
    "620200": ("641100", "Salaires, appointements"),
    "620300": ("641100", "Salaires, appointements"),
    "621000": ("645100", "Cotisations à l'URSSAF"),
    "621100": ("645300", "Cotisations aux caisses de retraite"),
    "622000": ("645800", "Cotisations aux autres organismes sociaux (mutuelle, prévoyance)"),
    "625000": ("641200", "Congés payés"),
    "630200": ("681120", "Dotations aux amortissements des immobilisations corporelles"),
    "640000": ("635000", "Autres impôts, taxes et versements assimilés"),
    "650000": ("661100", "Intérêts des emprunts et dettes"),
    "663000": ("675200", "Valeurs comptables des immobilisations corporelles cédées"),
    "670000": ("695000", "Impôts sur les bénéfices"),
    # Classe 7 – produits
    "700000": ("706000", "Prestations de services"),
    "700100": ("706000", "Prestations de services"),
    "700200": ("706000", "Prestations de services"),
    "700300": ("706000", "Prestations de services"),
    "740000": ("758000", "Produits divers de gestion courante"),
    "750000": ("768000", "Autres produits financiers"),
    "763000": ("775200", "Produits des cessions d'immobilisations corporelles"),
}

# Compte non listé : compte PCG par défaut selon le début du numéro PCMN
PCG_DEFAUT = [
    ("10", ("101300", "Capital souscrit – appelé, versé")), ("13", ("106800", "Autres réserves")),
    ("14", ("110000", "Report à nouveau (solde créditeur)")), ("16", ("158000", "Autres provisions pour charges")),
    ("17", ("164000", "Emprunts auprès des établissements de crédit")),
    ("2", ("218800", "Autres immobilisations corporelles")), ("3", ("370000", "Stocks de marchandises")),
    ("40", ("411000", "Clients")), ("41", ("467000", "Autres comptes débiteurs ou créditeurs")),
    ("44", ("401000", "Fournisseurs")), ("45", ("467000", "Autres comptes débiteurs ou créditeurs")),
    ("4", ("467000", "Autres comptes débiteurs ou créditeurs")),
    ("55", ("512000", "Banque")), ("57", ("530000", "Caisse")), ("5", ("580000", "Virements internes")),
    ("60", ("607000", "Achats de marchandises")), ("61", ("628000", "Charges externes diverses")),
    ("62", ("641100", "Salaires, appointements")),
    ("63", ("681120", "Dotations aux amortissements des immobilisations corporelles")),
    ("64", ("635000", "Autres impôts, taxes et versements assimilés")),
    ("65", ("661100", "Intérêts des emprunts et dettes")), ("66", ("671800", "Autres charges exceptionnelles")),
    ("67", ("695000", "Impôts sur les bénéfices")),
    ("70", ("706000", "Prestations de services")), ("7", ("758000", "Produits divers de gestion courante")),
]

# PCMN (interne) → (compte US, intitulé anglais) – États-Unis : plan de comptes US GAAP à 4 chiffres
# (numérotation usuelle des PME : 1xxx actifs, 2xxx passifs, 3xxx capitaux propres, 4xxx produits,
#  5xxx coût des ventes, 6xxx charges d'exploitation, 7xxx autres produits / charges, 8xxx impôts sur le résultat).
# Il n'existe pas de plan de comptes officiel aux États-Unis : correspondance à valider par le CPA.
# La sales tax collectée (2200) est suffixée du nom de l'État de la société (Societe.etat).
USGAAP = {
    # Capitaux propres, dettes à long terme
    "100000": ("3000", "Common Stock"),
    "130000": ("3200", "Retained Earnings"),
    "140000": ("3200", "Retained Earnings"),
    "170000": ("2700", "Long-Term Debt – Bank Notes Payable"),
    "172000": ("2750", "Finance Lease Liabilities – Noncurrent"),
    "173000": ("2700", "Long-Term Debt – Bank Notes Payable"),
    # Immobilisations (comptes x9 → amortissements cumulés)
    "200000": ("1700", "Intangible Assets"),
    "210000": ("1710", "Software"),
    "220000": ("1500", "Land"),
    "221000": ("1510", "Buildings"),
    "221900": ("1519", "Accumulated Depreciation – Buildings"),
    "230000": ("1520", "Machinery and Equipment"),
    "230900": ("1529", "Accumulated Depreciation – Machinery and Equipment"),
    "235500": ("1530", "Tools and Shop Equipment"),
    "240000": ("1540", "Computer and Office Equipment"),
    "240900": ("1549", "Accumulated Depreciation – Computer and Office Equipment"),
    "241000": ("1550", "Vehicles"),
    "241900": ("1559", "Accumulated Depreciation – Vehicles"),
    "252000": ("1560", "Finance Lease Right-of-Use Assets – Vehicles"),
    "252900": ("1569", "Accumulated Amortization – Finance Lease ROU Assets"),
    "260000": ("1570", "Furniture and Fixtures"),
    "260900": ("1579", "Accumulated Depreciation – Furniture and Fixtures"),
    "280000": ("1800", "Investments"),
    # Stocks
    "340000": ("1300", "Inventory – Parts and Supplies"),
    # Créances et dettes à court terme
    "400000": ("1200", "Accounts Receivable"),
    "404000": ("1210", "Unbilled Receivables"),
    "411000": ("1350", "Sales Tax Paid on Purchases (to review)"),
    "416000": ("1400", "Other Current Assets"),
    "416100": ("1400", "Other Current Assets"),
    "430000": ("2300", "Short-Term Bank Loans / Line of Credit"),
    "440000": ("2000", "Accounts Payable"),
    "451000": ("2200", "Sales Tax Payable"),
    "453000": ("2110", "Federal and State Income Tax Withholding"),
    "454000": ("2120", "FICA and Payroll Taxes Payable"),
    "454100": ("2125", "Federal and State Unemployment Tax Payable"),
    "455000": ("2100", "Accrued Wages Payable"),
    "456000": ("2140", "Accrued Paid Time Off"),
    "459000": ("2130", "401(k) and Other Payroll Liabilities"),
    "460000": ("2400", "Customer Deposits"),
    "480000": ("2500", "Other Current Liabilities"),
    "489000": ("2500", "Other Current Liabilities"),
    "488000": ("2410", "Security Deposits Held"),
    "490000": ("1450", "Prepaid Expenses"),
    "492000": ("2050", "Accrued Expenses"),
    "499000": ("1990", "Suspense"),
    # Trésorerie (sous-comptes : voir TRESORERIE)
    "550000": ("1100", "Checking Account"),
    "570000": ("1000", "Cash on Hand"),
    "580000": ("1950", "Funds in Transit"),
    # Charges
    "600000": ("5000", "Cost of Goods Sold – Parts"),
    "604000": ("5000", "Cost of Goods Sold – Parts"),
    "604100": ("5000", "Cost of Goods Sold – Parts"),
    "609400": ("5900", "Inventory Adjustments"),
    "610000": ("6900", "Other Operating Expenses"),
    "612700": ("6300", "Vehicle Fuel and Energy"),
    "612710": ("6300", "Vehicle Fuel and Energy"),
    "612720": ("6300", "Vehicle Fuel and Energy"),
    "612730": ("6310", "Vehicle Repairs and Maintenance"),
    "612740": ("6310", "Vehicle Repairs and Maintenance"),
    "612750": ("6320", "Insurance – Vehicles"),
    "612400": ("6330", "Vehicle Leases (Operating)"),
    "613000": ("5100", "Subcontracted Services"),
    "618000": ("6010", "Officers' Compensation"),
    "620200": ("6000", "Salaries"),
    "620300": ("6020", "Wages – Hourly"),
    "621000": ("6050", "Payroll Taxes – Employer"),
    "622000": ("6070", "Employee Benefits – Retirement Plan Match"),
    "625000": ("6060", "Paid Time Off"),
    "630200": ("6400", "Depreciation Expense"),
    "640000": ("6500", "Taxes and Licenses"),
    "650000": ("7100", "Interest Expense"),
    "663000": ("7300", "Loss on Disposal of Assets"),
    "670000": ("8000", "Income Tax Expense"),
    # Produits
    "700000": ("4000", "Sales Revenue"),
    "700100": ("4000", "Sales Revenue"),
    "700200": ("4000", "Sales Revenue"),
    "700300": ("4000", "Sales Revenue"),
    "740000": ("7000", "Other Income – Insurance Recoveries"),
    "750000": ("7010", "Interest Income"),
    "763000": ("7200", "Gain on Disposal of Assets"),
}

USGAAP_DEFAUT = [
    ("10", ("3000", "Common Stock")), ("13", ("3200", "Retained Earnings")),
    ("14", ("3200", "Retained Earnings")), ("16", ("2600", "Other Long-Term Liabilities")),
    ("17", ("2700", "Long-Term Debt – Bank Notes Payable")), ("2", ("1590", "Other Property and Equipment")),
    ("3", ("1300", "Inventory – Parts and Supplies")), ("40", ("1200", "Accounts Receivable")),
    ("41", ("1400", "Other Current Assets")), ("44", ("2000", "Accounts Payable")),
    ("45", ("2130", "Other Payroll Liabilities")), ("4", ("2500", "Other Current Liabilities")),
    ("55", ("1100", "Checking Account")), ("57", ("1000", "Cash on Hand")), ("5", ("1950", "Funds in Transit")),
    ("60", ("5000", "Cost of Goods Sold – Parts")), ("61", ("6900", "Other Operating Expenses")),
    ("62", ("6000", "Salaries")), ("63", ("6400", "Depreciation Expense")),
    ("64", ("6500", "Taxes and Licenses")), ("65", ("7100", "Interest Expense")),
    ("66", ("7400", "Other Expense")), ("67", ("8000", "Income Tax Expense")),
    ("70", ("4000", "Sales Revenue")), ("7", ("7000", "Other Income")),
]

# PCMN (interne) → (nominal code, intitulé anglais) – Royaume-Uni : nominal codes à 4 chiffres selon la
# numérotation usuelle de Sage 50 (0000–0999 immobilisations, 1000–1099 stock, 1100–1199 débiteurs,
# 1200–1299 banque, 2100–2399 dettes, 3000–3099 capitaux, 4000–4999 ventes, 5000–5999 achats,
# 6000–6999 coûts directs, 7000–8999 frais généraux). Pas de plan officiel : à valider par l'accountant.
# Caisse : 1300–1399 (Petty Cash) ; banques : 1200, 1201, 1202…
UKGAAP = {
    # Capital and reserves, long-term liabilities
    "100000": ("3000", "Ordinary Shares"),
    "130000": ("3100", "Reserves"),
    "140000": ("3200", "Profit and Loss Account"),
    "170000": ("2300", "Loans"),
    "172000": ("2310", "Hire Purchase / Finance Leases"),
    "173000": ("2300", "Loans"),
    # Fixed assets (x9 → depreciation)
    "200000": ("0060", "Intangible Assets"),
    "210000": ("0070", "Computer Software"),
    "220000": ("0010", "Freehold Property"),
    "221000": ("0010", "Freehold Property"),
    "221900": ("0012", "Freehold Property Depreciation"),
    "230000": ("0020", "Plant and Machinery"),
    "230900": ("0021", "Plant and Machinery Depreciation"),
    "235500": ("0020", "Plant and Machinery"),
    "240000": ("0030", "Office Equipment"),
    "240900": ("0031", "Office Equipment Depreciation"),
    "241000": ("0050", "Motor Vehicles"),
    "241900": ("0051", "Motor Vehicles Depreciation"),
    "252000": ("0055", "Motor Vehicles (Hire Purchase / Finance Lease)"),
    "252900": ("0056", "Motor Vehicles (Hire Purchase) Depreciation"),
    "260000": ("0040", "Furniture and Fixtures"),
    "260900": ("0041", "Furniture and Fixtures Depreciation"),
    "280000": ("0090", "Investments"),
    # Stock
    "340000": ("1001", "Stock"),
    # Debtors and creditors
    "400000": ("1100", "Debtors Control Account"),
    "404000": ("1104", "Accrued Income"),
    "411000": ("2201", "Purchase Tax Control Account (VAT input)"),
    "416000": ("1102", "Other Debtors"),
    "416100": ("1102", "Other Debtors"),
    "430000": ("2320", "Bank Overdraft and Short-term Loans"),
    "440000": ("2100", "Creditors Control Account"),
    "451000": ("2200", "Sales Tax Control Account (VAT output)"),
    "453000": ("2210", "P.A.Y.E."),
    "454000": ("2211", "National Insurance"),
    "454100": ("2211", "National Insurance"),
    "455000": ("2220", "Net Wages"),
    "456000": ("2109", "Accruals"),
    "459000": ("2230", "Pension Fund"),
    "460000": ("2105", "Deposits Received"),
    "480000": ("2102", "Other Creditors"),
    "489000": ("2102", "Other Creditors"),
    "488000": ("2106", "Security Deposits Held"),
    "490000": ("1103", "Prepayments"),
    "492000": ("2109", "Accruals"),
    "499000": ("9998", "Suspense Account"),
    # Bank and cash (sub-accounts: see TRESORERIE)
    "550000": ("1200", "Bank Current Account"),
    "570000": ("1300", "Petty Cash"),
    "580000": ("9997", "Funds in Transit"),
    # Purchases and overheads
    "600000": ("5000", "Materials Purchased"),
    "604000": ("5000", "Materials Purchased"),
    "604100": ("5000", "Materials Purchased"),
    "609400": ("5201", "Stock Movement"),
    "610000": ("8250", "Sundry Expenses"),
    "612700": ("7300", "Fuel and Oil (Motor)"),
    "612710": ("7300", "Fuel and Oil (Motor)"),
    "612720": ("7300", "Fuel and Oil (Motor)"),
    "612730": ("7301", "Repairs and Servicing (Motor)"),
    "612740": ("7301", "Repairs and Servicing (Motor)"),
    "612750": ("7303", "Vehicle Insurance"),
    "612400": ("7305", "Vehicle Leasing"),
    "613000": ("6000", "Subcontracted Labour"),
    "618000": ("7001", "Directors Salaries"),
    "620200": ("7000", "Gross Wages"),
    "620300": ("7000", "Gross Wages"),
    "621000": ("7006", "Employers N.I."),
    "622000": ("7007", "Employers Pensions"),
    "625000": ("7004", "Holiday Pay Accrual"),
    "630200": ("8000", "Depreciation"),
    "640000": ("8204", "Taxes and Licences"),
    "650000": ("7900", "Bank Interest Paid"),
    "663000": ("8005", "Loss on Disposal of Fixed Assets"),
    "670000": ("9000", "Corporation Tax"),
    # Sales and other income
    "700000": ("4000", "Sales"),
    "700100": ("4000", "Sales"),
    "700200": ("4000", "Sales"),
    "700300": ("4000", "Sales"),
    "740000": ("4903", "Insurance Claims"),
    "750000": ("4906", "Interest Received"),
    "763000": ("4910", "Profit on Disposal of Fixed Assets"),
}

UKGAAP_DEFAUT = [
    ("10", ("3000", "Ordinary Shares")), ("13", ("3100", "Reserves")),
    ("14", ("3200", "Profit and Loss Account")), ("16", ("2400", "Provisions for Liabilities")),
    ("17", ("2300", "Loans")), ("2", ("0080", "Other Fixed Assets")),
    ("3", ("1001", "Stock")), ("40", ("1100", "Debtors Control Account")),
    ("41", ("1102", "Other Debtors")), ("44", ("2100", "Creditors Control Account")),
    ("45", ("2230", "Pension Fund")), ("4", ("2102", "Other Creditors")),
    ("55", ("1200", "Bank Current Account")), ("57", ("1300", "Petty Cash")), ("5", ("9997", "Funds in Transit")),
    ("60", ("5000", "Materials Purchased")), ("61", ("8250", "Sundry Expenses")),
    ("62", ("7000", "Gross Wages")), ("63", ("8000", "Depreciation")),
    ("64", ("8204", "Taxes and Licences")), ("65", ("7900", "Bank Interest Paid")),
    ("66", ("8250", "Sundry Expenses")), ("67", ("9000", "Corporation Tax")),
    ("70", ("4000", "Sales")), ("7", ("4900", "Miscellaneous Income")),
]


# PCMN (interne) → (piano dei conti, intitulé italien) – Italie
# Pas de plan officiel : structure usuelle « mastro (2) – conto (2) – sottoconto (2) » des logiciels italiens
# (18 Disponibilità liquide : 1801 banche, 1820 cassa ; 25 Debiti commerciali ; 26 Debiti diversi : 2601 IVA
# n/debito…), rattachée au bilancio CEE (art. 2424 / 2425 c.c.). Correspondance à valider par le commercialista.
PDC_IT = {
    "100000": ("210100", "Capitale sociale"),
    "130000": ("210200", "Riserva legale"),
    "140000": ("211000", "Utili (perdite) portati a nuovo"),
    "170000": ("241000", "Mutui passivi"),
    "172000": ("244000", "Debiti per leasing finanziario"),
    "173000": ("241000", "Mutui passivi"),
    "200000": ("110100", "Costi di impianto e di ampliamento"),
    "210000": ("110600", "Software"),
    "220000": ("120100", "Terreni"),
    "221000": ("120200", "Fabbricati"),
    "221900": ("122200", "Fondo ammortamento fabbricati"),
    "230000": ("120300", "Impianti e macchinari"),
    "230900": ("122300", "Fondo ammortamento impianti e macchinari"),
    "235500": ("120400", "Attrezzature industriali e commerciali"),
    "240000": ("120500", "Macchine d'ufficio elettroniche"),
    "240900": ("122500", "Fondo ammortamento macchine d'ufficio elettroniche"),
    "241000": ("120700", "Autoveicoli"),
    "241900": ("122700", "Fondo ammortamento autoveicoli"),
    "252000": ("120800", "Autoveicoli in leasing finanziario"),
    "252900": ("122800", "Fondo ammortamento autoveicoli in leasing"),
    "260000": ("120600", "Mobili e arredi"),
    "260900": ("122600", "Fondo ammortamento mobili e arredi"),
    "280000": ("130100", "Partecipazioni"),
    "340000": ("140400", "Merci"),
    "400000": ("150100", "Crediti verso clienti"),
    "404000": ("150800", "Fatture da emettere"),
    "411000": ("160100", "IVA n/credito"),
    "416000": ("162000", "Crediti diversi"),
    "416100": ("162000", "Crediti diversi"),
    "430000": ("242000", "Banche c/c passivi"),
    "440000": ("250100", "Debiti verso fornitori"),
    "451000": ("260100", "IVA n/debito"),
    "453000": ("260200", "Erario c/ritenute da versare"),
    "454000": ("263000", "Debiti verso istituti previdenziali (INPS)"),
    "454100": ("263100", "Debiti verso INAIL"),
    "455000": ("264000", "Dipendenti c/retribuzioni"),
    "456000": ("265000", "Debiti verso dipendenti per ferie maturate"),
    "459000": ("263000", "Debiti verso istituti previdenziali (INPS)"),
    "460000": ("253000", "Clienti c/acconti"),
    "480000": ("269000", "Debiti diversi"),
    "489000": ("269000", "Debiti diversi"),
    "488000": ("254000", "Depositi cauzionali ricevuti"),
    "490000": ("190200", "Risconti attivi"),
    "492000": ("270100", "Ratei passivi"),
    "499000": ("299000", "Conto transitorio"),
    "550000": ("180100", "Banca c/c"),
    "570000": ("182000", "Denaro in cassa"),
    "580000": ("189000", "Giroconti"),
    "600000": ("310100", "Merci c/acquisti"),
    "604000": ("310100", "Merci c/acquisti"),
    "604100": ("310100", "Merci c/acquisti"),
    "609400": ("310900", "Variazione delle rimanenze di merci"),
    "610000": ("320900", "Altri costi per servizi"),
    "612700": ("321000", "Carburanti e lubrificanti"),
    "612710": ("321000", "Carburanti e lubrificanti"),
    "612720": ("321000", "Carburanti e lubrificanti"),
    "612730": ("321100", "Manutenzioni e riparazioni automezzi"),
    "612740": ("321100", "Manutenzioni e riparazioni automezzi"),
    "612750": ("321200", "Assicurazioni automezzi"),
    "612400": ("330100", "Canoni di leasing e noleggio automezzi"),
    "613000": ("320100", "Lavorazioni di terzi"),
    "618000": ("340500", "Compensi amministratori"),
    "620200": ("340100", "Salari e stipendi"),
    "620300": ("340100", "Salari e stipendi"),
    "621000": ("340200", "Oneri sociali"),
    "625000": ("340100", "Salari e stipendi (ferie maturate)"),
    "630200": ("350200", "Ammortamento immobilizzazioni materiali"),
    "640000": ("370100", "Oneri diversi di gestione (imposte e tasse)"),
    "650000": ("380100", "Interessi passivi"),
    "663000": ("370200", "Minusvalenze da alienazione cespiti"),
    "670000": ("390100", "Imposte sul reddito dell'esercizio (IRES, IRAP)"),
    "700000": ("410200", "Ricavi per prestazioni di servizi"),
    "700100": ("410200", "Ricavi per prestazioni di servizi"),
    "700200": ("410200", "Ricavi per prestazioni di servizi"),
    "700300": ("410200", "Ricavi per prestazioni di servizi"),
    "740000": ("420100", "Altri ricavi e proventi (rimborsi assicurativi)"),
    "750000": ("430100", "Interessi attivi"),
    "763000": ("420200", "Plusvalenze da alienazione cespiti"),
}

PDC_IT_DEFAUT = [
    ("10", ("210100", "Capitale sociale")), ("13", ("210900", "Altre riserve")),
    ("14", ("211000", "Utili (perdite) portati a nuovo")), ("16", ("220100", "Fondi per rischi e oneri")),
    ("17", ("241000", "Mutui passivi")), ("2", ("129000", "Altre immobilizzazioni materiali")),
    ("3", ("140400", "Merci")), ("40", ("150100", "Crediti verso clienti")), ("41", ("162000", "Crediti diversi")),
    ("44", ("250100", "Debiti verso fornitori")), ("45", ("269000", "Debiti diversi")), ("4", ("269000", "Debiti diversi")),
    ("55", ("180100", "Banca c/c")), ("57", ("182000", "Denaro in cassa")), ("5", ("189000", "Giroconti")),
    ("60", ("310100", "Merci c/acquisti")), ("61", ("320900", "Altri costi per servizi")),
    ("62", ("340100", "Salari e stipendi")), ("63", ("350200", "Ammortamento immobilizzazioni materiali")),
    ("64", ("370100", "Oneri diversi di gestione")), ("65", ("380100", "Interessi passivi")),
    ("66", ("370900", "Altri oneri")), ("67", ("390100", "Imposte sul reddito dell'esercizio")),
    ("70", ("410200", "Ricavi per prestazioni di servizi")), ("7", ("420900", "Altri ricavi e proventi")),
]

# PCMN (interne) → (ΕΓΛΣ, intitulé grec) – Grèce : Ελληνικό Γενικό Λογιστικό Σχέδιο (ΠΔ 1123/1980),
# toujours utilisé comme plan de comptes sous les ΕΛΠ (ν. 4308/2014). Comptes à points (38.03, 54.00.70…).
EGLS = {
    "100000": ("40.00", "Μετοχικό κεφάλαιο"),
    "130000": ("41.02", "Τακτικό αποθεματικό"),
    "140000": ("42.00", "Υπόλοιπο κερδών εις νέο"),
    "170000": ("45.12", "Μακροπρόθεσμα δάνεια τραπεζών"),
    "172000": ("45.98", "Υποχρεώσεις χρηματοδοτικής μίσθωσης"),
    "173000": ("45.12", "Μακροπρόθεσμα δάνεια τραπεζών"),
    "200000": ("16.10", "Έξοδα ιδρύσεως και πρώτης εγκαταστάσεως"),
    "210000": ("16.17", "Λογισμικά προγράμματα"),
    "220000": ("10.00", "Οικόπεδα"),
    "221000": ("11.00", "Κτίρια"),
    "221900": ("11.99", "Αποσβεσμένα κτίρια"),
    "230000": ("12.00", "Μηχανήματα"),
    "230900": ("12.99", "Αποσβεσμένα μηχανήματα"),
    "235500": ("12.03", "Εργαλεία"),
    "240000": ("14.03", "Ηλεκτρονικοί υπολογιστές και ηλεκτρονικά συγκροτήματα"),
    "240900": ("14.99", "Αποσβεσμένα έπιπλα και λοιπός εξοπλισμός"),
    "241000": ("13.00", "Επιβατικά αυτοκίνητα"),
    "241900": ("13.99", "Αποσβεσμένα μεταφορικά μέσα"),
    "252000": ("13.00", "Επιβατικά αυτοκίνητα (χρηματοδοτική μίσθωση)"),
    "252900": ("13.99", "Αποσβεσμένα μεταφορικά μέσα"),
    "260000": ("14.00", "Έπιπλα"),
    "260900": ("14.99", "Αποσβεσμένα έπιπλα και λοιπός εξοπλισμός"),
    "280000": ("18.00", "Συμμετοχές σε συνδεμένες επιχειρήσεις"),
    "340000": ("20.00", "Εμπορεύματα"),
    "400000": ("30.00", "Πελάτες"),
    "404000": ("36.01", "Έσοδα χρήσεως εισπρακτέα"),
    "411000": ("54.00.20", "ΦΠΑ εισροών"),
    "416000": ("33.95", "Λοιποί χρεώστες διάφοροι"),
    "416100": ("33.95", "Λοιποί χρεώστες διάφοροι"),
    "430000": ("52.00", "Τράπεζες – λογαριασμοί βραχυπρόθεσμων υποχρεώσεων"),
    "440000": ("50.00", "Προμηθευτές"),
    "451000": ("54.00.70", "ΦΠΑ εκροών"),
    "453000": ("54.03", "Φόροι – τέλη αμοιβών προσωπικού"),
    "454000": ("55.00", "Ασφαλιστικοί οργανισμοί (e-ΕΦΚΑ)"),
    "454100": ("55.01", "Λοιποί ασφαλιστικοί οργανισμοί"),
    "455000": ("53.00", "Αποδοχές προσωπικού πληρωτέες"),
    "456000": ("56.01", "Έξοδα χρήσεως δουλευμένα"),
    "459000": ("55.01", "Λοιποί ασφαλιστικοί οργανισμοί"),
    "460000": ("30.05", "Προκαταβολές πελατών"),
    "480000": ("53.98", "Πιστωτές διάφοροι"),
    "489000": ("53.98", "Πιστωτές διάφοροι"),
    "488000": ("53.98", "Πιστωτές διάφοροι (εγγυήσεις πελατών)"),
    "490000": ("36.00", "Έξοδα επόμενων χρήσεων"),
    "492000": ("56.01", "Έξοδα χρήσεως δουλευμένα"),
    "499000": ("33.99", "Λογαριασμός αναμονής"),
    "550000": ("38.03.00", "Καταθέσεις όψεως"),
    "570000": ("38.00.00", "Ταμείο"),
    "580000": ("38.98", "Μεταφορές μεταξύ χρηματικών διαθεσίμων"),
    "600000": ("20.01", "Αγορές εμπορευμάτων"),
    "604000": ("20.01", "Αγορές εμπορευμάτων"),
    "604100": ("20.01", "Αγορές εμπορευμάτων"),
    "609400": ("80.00", "Λογαριασμός γενικής εκμεταλλεύσεως (μεταβολή αποθεμάτων)"),
    "610000": ("64.98", "Διάφορα έξοδα"),
    "612700": ("64.08", "Υλικά άμεσης ανάλωσης (καύσιμα)"),
    "612710": ("64.08", "Υλικά άμεσης ανάλωσης (καύσιμα)"),
    "612720": ("64.08", "Υλικά άμεσης ανάλωσης (καύσιμα)"),
    "612730": ("62.07", "Επισκευές και συντηρήσεις"),
    "612740": ("62.07", "Επισκευές και συντηρήσεις"),
    "612750": ("62.05", "Ασφάλιστρα"),
    "612400": ("62.04", "Ενοίκια (μισθώσεις αυτοκινήτων)"),
    "613000": ("61.98", "Διάφορες αμοιβές τρίτων"),
    "618000": ("60.02", "Αμοιβές και έξοδα διοίκησης"),
    "620200": ("60.00", "Αμοιβές έμμισθου προσωπικού"),
    "620300": ("60.01", "Αμοιβές ημερομίσθιου προσωπικού"),
    "621000": ("60.03", "Εργοδοτικές εισφορές"),
    "625000": ("60.00", "Αμοιβές έμμισθου προσωπικού (άδειες)"),
    "630200": ("66.00", "Αποσβέσεις παγίων στοιχείων"),
    "640000": ("63.98", "Διάφοροι φόροι – τέλη"),
    "650000": ("65.01", "Τόκοι και έξοδα βραχυπρόθεσμων υποχρεώσεων"),
    "663000": ("81.02", "Έκτακτες ζημίες (από εκποίηση παγίων)"),
    "670000": ("88.08", "Φόρος εισοδήματος"),
    "700000": ("73.00", "Πωλήσεις υπηρεσιών"),
    "700100": ("73.00", "Πωλήσεις υπηρεσιών"),
    "700200": ("73.00", "Πωλήσεις υπηρεσιών"),
    "700300": ("73.00", "Πωλήσεις υπηρεσιών"),
    "740000": ("75.00", "Έσοδα παρεπόμενων ασχολιών (αποζημιώσεις)"),
    "750000": ("76.03", "Πιστωτικοί τόκοι"),
    "763000": ("81.03", "Έκτακτα κέρδη (από εκποίηση παγίων)"),
}

EGLS_DEFAUT = [
    ("10", ("40.00", "Μετοχικό κεφάλαιο")), ("13", ("41.99", "Λοιπά αποθεματικά")),
    ("14", ("42.00", "Υπόλοιπο κερδών εις νέο")), ("16", ("44.00", "Προβλέψεις")),
    ("17", ("45.12", "Μακροπρόθεσμα δάνεια τραπεζών")), ("2", ("14.09", "Λοιπός εξοπλισμός")),
    ("3", ("20.00", "Εμπορεύματα")), ("40", ("30.00", "Πελάτες")), ("41", ("33.95", "Λοιποί χρεώστες διάφοροι")),
    ("44", ("50.00", "Προμηθευτές")), ("45", ("53.98", "Πιστωτές διάφοροι")), ("4", ("53.98", "Πιστωτές διάφοροι")),
    ("55", ("38.03.00", "Καταθέσεις όψεως")), ("57", ("38.00.00", "Ταμείο")),
    ("5", ("38.98", "Μεταφορές μεταξύ χρηματικών διαθεσίμων")),
    ("60", ("20.01", "Αγορές εμπορευμάτων")), ("61", ("64.98", "Διάφορα έξοδα")),
    ("62", ("60.00", "Αμοιβές έμμισθου προσωπικού")), ("63", ("66.00", "Αποσβέσεις παγίων στοιχείων")),
    ("64", ("63.98", "Διάφοροι φόροι – τέλη")), ("65", ("65.01", "Τόκοι και έξοδα βραχυπρόθεσμων υποχρεώσεων")),
    ("66", ("81.02", "Έκτακτες ζημίες")), ("67", ("88.08", "Φόρος εισοδήματος")),
    ("70", ("73.00", "Πωλήσεις υπηρεσιών")), ("7", ("75.00", "Έσοδα παρεπόμενων ασχολιών")),
]

# PCMN (interne) → (plan comptable suisse PME, intitulé français) – Suisse : Kontenrahmen KMU (Sterchi),
# version française de référence (Portail PME de la Confédération). Comptes à 4 chiffres.
KMU = {
    "100000": ("2800", "Capital-actions, capital social"),
    "130000": ("2950", "Réserve légale issue du bénéfice"),
    "140000": ("2970", "Bénéfice reporté / perte reportée"),
    "170000": ("2400", "Dettes bancaires à long terme"),
    "172000": ("2420", "Engagements de financement par leasing (long terme)"),
    "173000": ("2400", "Dettes bancaires à long terme"),
    "200000": ("1700", "Brevets, know-how, licences, droits, développement"),
    "210000": ("1700", "Brevets, know-how, licences, droits, développement"),
    "220000": ("1600", "Immeubles d'exploitation"),
    "221000": ("1600", "Immeubles d'exploitation"),
    "221900": ("1609", "Ajustement de la valeur des immeubles d'exploitation"),
    "230000": ("1500", "Machines et appareils"),
    "230900": ("1509", "Ajustement de la valeur des machines et appareils"),
    "235500": ("1540", "Outillages et appareils"),
    "240000": ("1520", "Machines de bureau, informatique, systèmes de communication"),
    "240900": ("1529", "Ajustement de la valeur des machines de bureau, inf. et syst. comm."),
    "241000": ("1530", "Véhicules"),
    "241900": ("1539", "Ajustement de la valeur des véhicules"),
    "252000": ("1530", "Véhicules (leasing financier)"),
    "252900": ("1539", "Ajustement de la valeur des véhicules"),
    "260000": ("1510", "Mobilier et installations"),
    "260900": ("1519", "Ajustement de la valeur du mobilier et des installations"),
    "280000": ("1480", "Participations"),
    "340000": ("1200", "Marchandises commerciales"),
    "400000": ("1100", "Créances résultant de livraisons et prestations (débiteurs)"),
    "404000": ("1301", "Produits à recevoir"),
    "411000": ("1170", "Impôt préalable : TVA s/matériel, marchandises, prestations et énergie"),
    "416000": ("1190", "Autres créances à court terme"),
    "416100": ("1190", "Autres créances à court terme"),
    "430000": ("2100", "Dettes bancaires"),
    "440000": ("2000", "Dettes résultant d'achats et de prestations de services (créanciers)"),
    "451000": ("2200", "TVA due"),
    "453000": ("2209", "Impôts à la source"),
    "454000": ("2270", "Assurances sociales et institutions de prévoyance"),
    "454100": ("2270", "Assurances sociales et institutions de prévoyance"),
    "455000": ("2210", "Autres dettes à court terme"),
    "456000": ("2330", "Provisions à court terme"),
    "459000": ("2270", "Assurances sociales et institutions de prévoyance"),
    "460000": ("2030", "Acomptes de tiers"),
    "480000": ("2210", "Autres dettes à court terme"),
    "489000": ("2210", "Autres dettes à court terme"),
    "488000": ("2210", "Autres dettes à court terme (cautions reçues)"),
    "490000": ("1300", "Charges payées d'avance"),
    "492000": ("2300", "Charges à payer"),
    "499000": ("1099", "Compte d'attente"),
    "550000": ("1020", "Banque (avoir)"),
    "570000": ("1000", "Caisse"),
    "580000": ("1090", "Compte de transfert"),
    "600000": ("4200", "Achats de marchandises destinées à la revente"),
    "604000": ("4200", "Achats de marchandises destinées à la revente"),
    "604100": ("4200", "Achats de marchandises destinées à la revente"),
    "609400": ("4280", "Variations de stocks de marchandises"),
    "610000": ("6700", "Autres charges d'exploitation"),
    "612700": ("6210", "Carburants"),
    "612710": ("6210", "Carburants"),
    "612720": ("6210", "Carburants"),
    "612730": ("6220", "Réparations, service et nettoyage des véhicules"),
    "612740": ("6220", "Réparations, service et nettoyage des véhicules"),
    "612750": ("6230", "Assurances des véhicules, taxes et impôts"),
    "612400": ("6260", "Leasing et location de véhicules"),
    "613000": ("4400", "Prestations / travaux de tiers"),
    "618000": ("5000", "Salaires"),
    "620200": ("5000", "Salaires"),
    "620300": ("5000", "Salaires"),
    "621000": ("5700", "Charges sociales (AVS, AI, APG, AC)"),
    "625000": ("5000", "Salaires"),
    "630200": ("6800", "Amortissements et corrections de valeur des immobilisations corporelles"),
    "640000": ("6700", "Autres charges d'exploitation"),
    "650000": ("6900", "Charges financières"),
    "663000": ("8500", "Charges extraordinaires, exceptionnelles ou hors période"),
    "670000": ("8900", "Impôts directs"),
    "700000": ("3400", "Produits des prestations de services"),
    "700100": ("3400", "Produits des prestations de services"),
    "700200": ("3400", "Produits des prestations de services"),
    "700300": ("3400", "Produits des prestations de services"),
    "740000": ("3600", "Autres produits d'exploitation"),
    "750000": ("6950", "Produits financiers"),
    "763000": ("8510", "Produits extraordinaires, exceptionnels ou hors période"),
}

KMU_DEFAUT = [
    ("10", ("2800", "Capital-actions, capital social")), ("13", ("2960", "Réserves libres")),
    ("14", ("2970", "Bénéfice reporté / perte reportée")), ("16", ("2600", "Provisions à long terme")),
    ("17", ("2400", "Dettes bancaires à long terme")), ("2", ("1590", "Autres immobilisations corporelles meubles")),
    ("3", ("1200", "Marchandises commerciales")), ("40", ("1100", "Créances résultant de livraisons et prestations (débiteurs)")),
    ("41", ("1190", "Autres créances à court terme")), ("44", ("2000", "Dettes résultant d'achats et de prestations de services (créanciers)")),
    ("45", ("2210", "Autres dettes à court terme")), ("4", ("2210", "Autres dettes à court terme")),
    ("55", ("1020", "Banque (avoir)")), ("57", ("1000", "Caisse")), ("5", ("1090", "Compte de transfert")),
    ("60", ("4200", "Achats de marchandises destinées à la revente")), ("61", ("6700", "Autres charges d'exploitation")),
    ("62", ("5000", "Salaires")), ("63", ("6800", "Amortissements et corrections de valeur des immobilisations corporelles")),
    ("64", ("6700", "Autres charges d'exploitation")), ("65", ("6900", "Charges financières")),
    ("66", ("8500", "Charges extraordinaires, exceptionnelles ou hors période")), ("67", ("8900", "Impôts directs")),
    ("70", ("3400", "Produits des prestations de services")), ("7", ("3600", "Autres produits d'exploitation")),
]

# PCMN (interne) → (grootboekrekening, intitulé néerlandais) – Pays-Bas : pas de plan officiel,
# schéma décimal usuel à 4 chiffres (0 vaste activa / eigen vermogen, 1 liquide middelen, debiteuren,
# crediteuren, btw, 3 voorraad, 4 kosten, 7 kostprijs, 8 omzet, 9 financiële en overige resultaten) –
# 1000 Kas, 1100 Bank, 1300 Debiteuren, 1600 Crediteuren, 8000 Omzet. À rattacher au RGS par le boekhouder.
GBS_NL = {
    "100000": ("0500", "Aandelenkapitaal"),
    "130000": ("0600", "Wettelijke reserves"),
    "140000": ("0900", "Onverdeeld resultaat"),
    "170000": ("0700", "Langlopende schulden aan kredietinstellingen"),
    "172000": ("0750", "Leaseverplichtingen (financiële lease)"),
    "173000": ("0700", "Langlopende schulden aan kredietinstellingen"),
    "200000": ("0010", "Oprichtingskosten"),
    "210000": ("0030", "Software"),
    "220000": ("0100", "Terreinen"),
    "221000": ("0110", "Bedrijfsgebouwen"),
    "221900": ("0119", "Afschrijving bedrijfsgebouwen"),
    "230000": ("0200", "Machines en installaties"),
    "230900": ("0209", "Afschrijving machines en installaties"),
    "235500": ("0220", "Gereedschappen"),
    "240000": ("0310", "Computers en kantoorapparatuur"),
    "240900": ("0319", "Afschrijving computers en kantoorapparatuur"),
    "241000": ("0400", "Vervoermiddelen (auto's)"),
    "241900": ("0409", "Afschrijving vervoermiddelen"),
    "252000": ("0410", "Vervoermiddelen (financiële lease)"),
    "252900": ("0419", "Afschrijving vervoermiddelen (financiële lease)"),
    "260000": ("0300", "Inventaris"),
    "260900": ("0309", "Afschrijving inventaris"),
    "280000": ("0450", "Deelnemingen"),
    "340000": ("3000", "Voorraad goederen"),
    "400000": ("1300", "Debiteuren"),
    "404000": ("1350", "Nog te factureren"),
    "411000": ("1520", "Te vorderen btw"),
    "416000": ("1400", "Overige vorderingen"),
    "416100": ("1400", "Overige vorderingen"),
    "430000": ("1150", "Kortlopende schulden aan kredietinstellingen"),
    "440000": ("1600", "Crediteuren"),
    "451000": ("1500", "Af te dragen btw"),
    "453000": ("1700", "Af te dragen loonheffing"),
    "454000": ("1710", "Af te dragen sociale premies en pensioenpremies"),
    "454100": ("1710", "Af te dragen sociale premies en pensioenpremies"),
    "455000": ("1720", "Netto lonen"),
    "456000": ("1730", "Reservering vakantiegeld"),
    "459000": ("1710", "Af te dragen sociale premies en pensioenpremies"),
    "460000": ("1650", "Vooruitontvangen bedragen"),
    "480000": ("1690", "Overige schulden"),
    "489000": ("1690", "Overige schulden"),
    "488000": ("1660", "Ontvangen waarborgsommen"),
    "490000": ("1450", "Vooruitbetaalde kosten"),
    "492000": ("1680", "Nog te betalen kosten"),
    "499000": ("2400", "Vraagposten"),
    "550000": ("1100", "Bank"),
    "570000": ("1000", "Kas"),
    "580000": ("2000", "Kruisposten"),
    "600000": ("7000", "Inkoopwaarde van de omzet"),
    "604000": ("7000", "Inkoopwaarde van de omzet"),
    "604100": ("7000", "Inkoopwaarde van de omzet"),
    "609400": ("7100", "Voorraadmutatie"),
    "610000": ("4900", "Algemene kosten"),
    "612700": ("4510", "Brandstofkosten auto's"),
    "612710": ("4510", "Brandstofkosten auto's"),
    "612720": ("4510", "Brandstofkosten auto's"),
    "612730": ("4520", "Onderhoud en reparatie auto's"),
    "612740": ("4520", "Onderhoud en reparatie auto's"),
    "612750": ("4530", "Verzekering auto's"),
    "612400": ("4540", "Leasekosten auto's"),
    "613000": ("7200", "Uitbesteed werk"),
    "618000": ("4010", "Salaris directie"),
    "620200": ("4000", "Lonen en salarissen"),
    "620300": ("4000", "Lonen en salarissen"),
    "621000": ("4100", "Sociale lasten"),
    "625000": ("4020", "Vakantiegeld"),
    "630200": ("4800", "Afschrijvingen"),
    "640000": ("4950", "Belastingen en heffingen"),
    "650000": ("9100", "Rentelasten"),
    "663000": ("9310", "Boekverlies vaste activa"),
    "670000": ("9500", "Vennootschapsbelasting"),
    "700000": ("8000", "Omzet"),
    "700100": ("8000", "Omzet"),
    "700200": ("8000", "Omzet"),
    "700300": ("8000", "Omzet"),
    "740000": ("8900", "Overige opbrengsten"),
    "750000": ("9000", "Rentebaten"),
    "763000": ("9300", "Boekwinst vaste activa"),
}

GBS_NL_DEFAUT = [
    ("10", ("0500", "Aandelenkapitaal")), ("13", ("0650", "Overige reserves")),
    ("14", ("0900", "Onverdeeld resultaat")), ("16", ("0800", "Voorzieningen")),
    ("17", ("0700", "Langlopende schulden aan kredietinstellingen")), ("2", ("0300", "Inventaris")),
    ("3", ("3000", "Voorraad goederen")), ("40", ("1300", "Debiteuren")), ("41", ("1400", "Overige vorderingen")),
    ("44", ("1600", "Crediteuren")), ("45", ("1690", "Overige schulden")), ("4", ("1690", "Overige schulden")),
    ("55", ("1100", "Bank")), ("57", ("1000", "Kas")), ("5", ("2000", "Kruisposten")),
    ("60", ("7000", "Inkoopwaarde van de omzet")), ("61", ("4900", "Algemene kosten")),
    ("62", ("4000", "Lonen en salarissen")), ("63", ("4800", "Afschrijvingen")),
    ("64", ("4950", "Belastingen en heffingen")), ("65", ("9100", "Rentelasten")),
    ("66", ("9310", "Boekverlies vaste activa")), ("67", ("9500", "Vennootschapsbelasting")),
    ("70", ("8000", "Omzet")), ("7", ("8900", "Overige opbrengsten")),
]


# Luxembourg : plan comptable normalisé (PCN), règlement grand-ducal du 12 septembre 2019, exercices ouverts
# à partir du 1er janvier 2020 (numéros et intitulés : PCN publié par KPMG Luxembourg).
# Les corrections de valeur (amortissements) des immobilisations sont portées sur le compte de l'immobilisation
# (valeur nette) ; dettes envers établissements de crédit : 1941 (≤ 1 an) / 1942 (> 1 an).
PCN = {
    "100000": ("101", "Capital souscrit"),
    "130000": ("131", "Réserve légale"),
    "140000": ("1412", "Résultats reportés (affectés)"),
    "170000": ("1942", "Dettes envers des établissements de crédit – plus d'un an"),
    "172000": ("47262", "Dettes de leasing – plus d'un an"),
    "173000": ("1942", "Dettes envers des établissements de crédit – plus d'un an"),
    "200000": ("201", "Frais de constitution et de premier établissement"),
    "210000": ("21213", "Licences informatiques"),
    "220000": ("2211", "Terrains"),
    "221000": ("2213", "Constructions"),
    "221900": ("2213", "Constructions"),
    "230000": ("2221", "Installations techniques"),
    "230900": ("2221", "Installations techniques"),
    "235500": ("2233", "Outillage"),
    "240000": ("2235", "Matériel informatique"),
    "240900": ("2235", "Matériel informatique"),
    "241000": ("2232", "Véhicules de transport"),
    "241900": ("2232", "Véhicules de transport"),
    "252000": ("2232", "Véhicules de transport (location-financement)"),
    "252900": ("2232", "Véhicules de transport (location-financement)"),
    "260000": ("2234", "Mobilier"),
    "260900": ("2234", "Mobilier"),
    "280000": ("233", "Participations"),
    "340000": ("361", "Stocks de marchandises"),
    "400000": ("4011", "Clients"),
    "404000": ("4014", "Clients – Factures à établir"),
    "411000": ("421611", "TVA en amont"),
    "416000": ("42188", "Autres créances diverses"),
    "416100": ("42188", "Autres créances diverses"),
    "430000": ("1941", "Dettes envers des établissements de crédit – un an au plus"),
    "440000": ("44111", "Fournisseurs"),
    "451000": ("461411", "TVA en aval"),
    "453000": ("46124", "ACD – retenue d'impôt sur traitements et salaires"),
    "454000": ("4621", "Centre commun de la sécurité sociale (CCSS)"),
    "454100": ("4621", "Centre commun de la sécurité sociale (CCSS)"),
    "455000": ("4714", "Dettes envers le personnel"),
    "456000": ("4714", "Dettes envers le personnel"),
    "459000": ("4628", "Autres organismes sociaux"),
    "460000": ("4311", "Acomptes reçus sur commandes – un an au plus"),
    "480000": ("4718", "Autres dettes diverses"),
    "489000": ("4718", "Autres dettes diverses"),
    "488000": ("4718", "Autres dettes diverses"),
    "490000": ("481", "Charges à reporter"),
    "492000": ("44112", "Fournisseurs – Factures non parvenues"),
    "493000": ("482", "Produits à reporter"),
    "499000": ("4718", "Autres dettes diverses"),
    "550000": ("5131", "Banques et CCP : avoirs"),
    "570000": ("516", "Caisse"),
    "580000": ("517", "Virements internes"),
    "600000": ("6061", "Achats de marchandises"),
    "604000": ("6061", "Achats de marchandises"),
    "604100": ("6061", "Achats de marchandises"),
    "609400": ("60761", "Variation des stocks de marchandises"),
    "610000": ("6188", "Autres charges externes diverses"),
    "612700": ("6036", "Carburants"),
    "612710": ("61845", "Électricité"),
    "612720": ("6188", "Autres charges externes diverses"),
    "612730": ("61223", "Entretien et réparations – matériel roulant"),
    "612740": ("61223", "Entretien et réparations – matériel roulant"),
    "612750": ("61412", "Assurances – matériel roulant"),
    "612400": ("61123", "Locations et leasing opérationnel – matériel roulant"),
    "613000": ("6134", "Honoraires"),
    "618000": ("6211", "Salaires bruts"),
    "620200": ("6211", "Salaires bruts"),
    "620300": ("6211", "Salaires bruts"),
    "621000": ("6232", "Autres charges sociales"),
    "625000": ("6211", "Salaires bruts"),
    "630200": ("6333", "Dotations aux corrections de valeur – autres installations, outillage, mobilier et matériel roulant"),
    "640000": ("6488", "Autres charges d'exploitation diverses"),
    "650000": ("65522", "Intérêts bancaires – opérations de financement"),
    "663000": ("6442", "Moins-values de cession d'immobilisations corporelles"),
    "670000": ("6711", "Impôt sur le revenu des collectivités – exercice courant"),
    "700000": ("7033", "Prestations de services non visées ailleurs"),
    "700100": ("7061", "Ventes de marchandises"),
    "700200": ("7033", "Prestations de services non visées ailleurs"),
    "700300": ("70322", "Revenus de location mobilière"),
    "740000": ("7481", "Indemnités d'assurance"),
    "750000": ("7552", "Intérêts bancaires et assimilés"),
    "763000": ("7442", "Plus-values de cession d'immobilisations corporelles"),
}

PCN_DEFAUT = [
    ("10", ("101", "Capital souscrit")), ("13", ("1381", "Autres réserves disponibles")),
    ("14", ("1412", "Résultats reportés (affectés)")), ("16", ("1881", "Provisions d'exploitation")),
    ("17", ("1942", "Dettes envers des établissements de crédit – plus d'un an")),
    ("2", ("2238", "Autres installations")), ("3", ("361", "Stocks de marchandises")),
    ("40", ("4011", "Clients")), ("41", ("42188", "Autres créances diverses")), ("44", ("44111", "Fournisseurs")),
    ("45", ("4718", "Autres dettes diverses")), ("4", ("4718", "Autres dettes diverses")),
    ("55", ("5131", "Banques et CCP : avoirs")), ("57", ("516", "Caisse")), ("5", ("517", "Virements internes")),
    ("60", ("6061", "Achats de marchandises")), ("61", ("6188", "Autres charges externes diverses")),
    ("62", ("6211", "Salaires bruts")),
    ("63", ("6333", "Dotations aux corrections de valeur – autres installations, outillage, mobilier et matériel roulant")),
    ("64", ("6488", "Autres charges d'exploitation diverses")),
    ("65", ("65522", "Intérêts bancaires – opérations de financement")),
    ("66", ("6488", "Autres charges d'exploitation diverses")),
    ("67", ("6711", "Impôt sur le revenu des collectivités – exercice courant")),
    ("70", ("7033", "Prestations de services non visées ailleurs")), ("7", ("7488", "Autres produits d'exploitation divers")),
]


# PCMN (interne) → (PGC, intitulé espagnol) – Plan General de Contabilidad (RD 1514/2007) / PGC PYMES (RD 1515/2007).
# Cuentas officielles à 3 ou 4 chiffres (les subcuentas sont libres) ; amortissements cumulés en 281x.
PGC_ES = {
    "100000": ("100", "Capital social"),
    "130000": ("112", "Reserva legal y estatutaria"),
    "140000": ("120", "Remanente"),
    "170000": ("170", "Deudas a largo plazo con entidades de crédito"),
    "172000": ("174", "Acreedores por arrendamiento financiero a largo plazo"),
    "173000": ("170", "Deudas a largo plazo con entidades de crédito"),
    "200000": ("203", "Propiedad industrial"),
    "210000": ("206", "Aplicaciones informáticas"),
    "220000": ("210", "Terrenos y bienes naturales"),
    "221000": ("211", "Construcciones"),
    "221900": ("2811", "Amortización acumulada de construcciones"),
    "230000": ("212", "Instalaciones técnicas"),
    "230900": ("2812", "Amortización acumulada de instalaciones técnicas"),
    "235500": ("214", "Utillaje"),
    "240000": ("217", "Equipos para procesos de información"),
    "240900": ("2817", "Amortización acumulada de equipos para procesos de información"),
    "241000": ("218", "Elementos de transporte"),
    "241900": ("2818", "Amortización acumulada de elementos de transporte"),
    "252000": ("218", "Elementos de transporte (arrendamiento financiero)"),
    "252900": ("2818", "Amortización acumulada de elementos de transporte"),
    "260000": ("216", "Mobiliario"),
    "260900": ("2816", "Amortización acumulada de mobiliario"),
    "280000": ("250", "Inversiones financieras a largo plazo en instrumentos de patrimonio"),
    "340000": ("300", "Mercaderías"),
    "400000": ("430", "Clientes"),
    "404000": ("4309", "Clientes, facturas pendientes de formalizar"),
    "411000": ("472", "Hacienda Pública, IVA soportado"),
    "416000": ("440", "Deudores"),
    "416100": ("440", "Deudores"),
    "430000": ("520", "Deudas a corto plazo con entidades de crédito"),
    "440000": ("400", "Proveedores"),
    "451000": ("477", "Hacienda Pública, IVA repercutido"),
    "453000": ("4751", "Hacienda Pública, acreedora por retenciones practicadas"),
    "454000": ("476", "Organismos de la Seguridad Social, acreedores"),
    "454100": ("476", "Organismos de la Seguridad Social, acreedores"),
    "455000": ("465", "Remuneraciones pendientes de pago"),
    "456000": ("465", "Remuneraciones pendientes de pago"),
    "459000": ("476", "Organismos de la Seguridad Social, acreedores"),
    "460000": ("438", "Anticipos de clientes"),
    "480000": ("410", "Acreedores por prestaciones de servicios"),
    "489000": ("410", "Acreedores por prestaciones de servicios"),
    "488000": ("560", "Fianzas recibidas a corto plazo"),
    "490000": ("480", "Gastos anticipados"),
    "492000": ("4109", "Acreedores por prestaciones de servicios, facturas pendientes de recibir o de formalizar"),
    "493000": ("485", "Ingresos anticipados"),
    "499000": ("555", "Partidas pendientes de aplicación"),
    "550000": ("572", "Bancos e instituciones de crédito c/c vista, euros"),
    "570000": ("570", "Caja, euros"),
    "580000": ("555", "Partidas pendientes de aplicación"),
    "600000": ("600", "Compras de mercaderías"),
    "604000": ("600", "Compras de mercaderías"),
    "604100": ("600", "Compras de mercaderías"),
    "609400": ("610", "Variación de existencias de mercaderías"),
    "610000": ("629", "Otros servicios"),
    "612700": ("628", "Suministros"),
    "612710": ("628", "Suministros"),
    "612720": ("629", "Otros servicios"),
    "612730": ("622", "Reparaciones y conservación"),
    "612740": ("622", "Reparaciones y conservación"),
    "612750": ("625", "Primas de seguros"),
    "612400": ("621", "Arrendamientos y cánones"),
    "613000": ("623", "Servicios de profesionales independientes"),
    "618000": ("640", "Sueldos y salarios"),
    "620200": ("640", "Sueldos y salarios"),
    "620300": ("640", "Sueldos y salarios"),
    "621000": ("642", "Seguridad Social a cargo de la empresa"),
    "625000": ("640", "Sueldos y salarios"),
    "630200": ("681", "Amortización del inmovilizado material"),
    "640000": ("659", "Otras pérdidas en gestión corriente"),
    "650000": ("662", "Intereses de deudas"),
    "663000": ("671", "Pérdidas procedentes del inmovilizado material"),
    "670000": ("6300", "Impuesto corriente"),
    "700000": ("705", "Prestaciones de servicios"),
    "700100": ("700", "Ventas de mercaderías"),
    "700200": ("705", "Prestaciones de servicios"),
    "700300": ("752", "Ingresos por arrendamientos"),
    "740000": ("778", "Ingresos excepcionales"),
    "750000": ("769", "Otros ingresos financieros"),
    "763000": ("771", "Beneficios procedentes del inmovilizado material"),
}

PGC_ES_DEFAUT = [
    ("10", ("100", "Capital social")), ("13", ("113", "Reservas voluntarias")),
    ("14", ("120", "Remanente")), ("16", ("142", "Provisión para otras responsabilidades")),
    ("17", ("170", "Deudas a largo plazo con entidades de crédito")),
    ("2", ("219", "Otro inmovilizado material")), ("3", ("300", "Mercaderías")),
    ("40", ("430", "Clientes")), ("41", ("440", "Deudores")), ("44", ("400", "Proveedores")),
    ("45", ("475", "Hacienda Pública, acreedora por conceptos fiscales")), ("4", ("410", "Acreedores por prestaciones de servicios")),
    ("55", ("572", "Bancos e instituciones de crédito c/c vista, euros")), ("57", ("570", "Caja, euros")),
    ("5", ("555", "Partidas pendientes de aplicación")),
    ("60", ("600", "Compras de mercaderías")), ("61", ("629", "Otros servicios")),
    ("62", ("640", "Sueldos y salarios")), ("63", ("681", "Amortización del inmovilizado material")),
    ("64", ("659", "Otras pérdidas en gestión corriente")), ("65", ("662", "Intereses de deudas")),
    ("66", ("678", "Gastos excepcionales")), ("67", ("6300", "Impuesto corriente")),
    ("70", ("705", "Prestaciones de servicios")), ("7", ("759", "Ingresos por servicios diversos")),
]


PLANS = {
    "DE": {"code": "SKR03", "nom": _("SKR03 (DATEV Standardkontenrahmen 03)"), "comptes": SKR03, "defaut": SKR03_DEFAUT,
           "conseil": _("Steuerberater"), "plages": _("Kasse 1000–1099, Bank 1200–1299")},
    "FR": {"code": "PCG", "nom": _("PCG (Plan comptable général – ANC 2014-03)"), "comptes": PCG, "defaut": PCG_DEFAUT,
           "conseil": _("expert-comptable"), "plages": _("Caisse 530000–539990, Banque 512000–512990")},
    "GB": {"code": "UKGAAP", "nom": _("Nominal codes UK (Sage 50)"), "comptes": UKGAAP, "defaut": UKGAAP_DEFAUT,
           "conseil": _("accountant (ACCA / ICAEW)"), "plages": _("Bank 1200–1299, Petty Cash 1300–1399")},
    "US": {"code": "USGAAP", "nom": _("US GAAP (plan de comptes à 4 chiffres)"), "comptes": USGAAP,
           "defaut": USGAAP_DEFAUT, "conseil": _("CPA (Certified Public Accountant)"),
           "plages": _("Cash on Hand 1000–1089, Bank 1100–1189")},
    "IT": {"code": "PDC_IT", "nom": _("Piano dei conti (6 chiffres, bilancio CEE art. 2424-2425 c.c.)"), "comptes": PDC_IT,
           "defaut": PDC_IT_DEFAUT, "conseil": _("commercialista"),
           "plages": _("Banca c/c 180100–180199, Cassa 182000–182099"),
           "aide_tresorerie": _("Piano dei conti : 182000 pour la caisse (182001, 182002… pour d'autres caisses), "
                                "180100 pour la banque (180101, 180102… pour d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 250100 debiti v/fornitori, 150100 crediti v/clienti, 320900 altri costi "
                                  "per servizi, 410200 ricavi per prestazioni…")},
    "GR": {"code": "EGLS", "nom": _("ΕΓΛΣ – Ελληνικό Γενικό Λογιστικό Σχέδιο (ΠΔ 1123/1980)"), "comptes": EGLS,
           "defaut": EGLS_DEFAUT, "conseil": _("λογιστής – φοροτεχνικός"), "points": True,
           "plages": _("Ταμείο 38.00.00–38.00.99, Καταθέσεις όψεως 38.03.00–38.03.99"),
           "aide_tresorerie": _("ΕΓΛΣ : 38.00.00 pour la caisse (38.00.01, 38.00.02… pour d'autres caisses), "
                                "38.03.00 pour la banque (38.03.01, 38.03.02… pour d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 50.00 προμηθευτές, 30.00 πελάτες, 64.98 διάφορα έξοδα, "
                                  "73.00 πωλήσεις υπηρεσιών… (avec ou sans points)")},
    "CH": {"code": "KMU", "nom": _("Plan comptable suisse PME (Kontenrahmen KMU)"), "comptes": KMU,
           "defaut": KMU_DEFAUT, "conseil": _("fiduciaire / expert-comptable"),
           "plages": _("Caisse 1000–1009, Banque 1020–1029"),
           "aide_tresorerie": _("Plan PME : 1000 pour la caisse (1001, 1002… pour d'autres caisses), "
                                "1020 pour la banque (1021, 1022… pour d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 2000 créanciers, 1100 débiteurs, 6700 autres charges d'exploitation, "
                                  "3400 produits des prestations de services…")},
    "NL": {"code": "GBS_NL", "nom": _("Grootboekschema (4 chiffres, schéma décimal usuel)"), "comptes": GBS_NL,
           "defaut": GBS_NL_DEFAUT, "conseil": _("boekhouder / accountant"),
           "plages": _("Kas 1000–1099, Bank 1100–1199"),
           "aide_tresorerie": _("Grootboekschema : 1000 pour la caisse (1001, 1002… pour d'autres caisses), "
                                "1100 pour la banque (1101, 1102… pour d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 1600 crediteuren, 1300 debiteuren, 4900 algemene kosten, 8000 omzet…")},
    "LU": {"code": "PCN", "nom": _("PCN – plan comptable normalisé luxembourgeois (RGD du 12 septembre 2019)"),
           "comptes": PCN, "defaut": PCN_DEFAUT, "conseil": _("expert-comptable ou fiduciaire"),
           "plages": _("Banques 513100–513199, Caisse 51600–51699"),
           "aide_tresorerie": _("PCN : 516 pour la caisse (51601, 51602… pour d'autres caisses), 5131 pour la banque "
                                "(513101, 513102… pour d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 44111 fournisseurs, 4011 clients, 6188 autres charges externes, "
                                  "7033 prestations de services, 7061 ventes de marchandises…")},
    "ES": {"code": "PGC_ES", "nom": _("PGC – Plan General de Contabilidad (RD 1514/2007, PGC PYMES RD 1515/2007)"),
           "comptes": PGC_ES, "defaut": PGC_ES_DEFAUT, "conseil": _("asesor fiscal / gestor"),
           "plages": _("Caja 5700–5709, Bancos 5720–5729"),
           "aide_tresorerie": _("PGC : 5700 pour la caisse (5701, 5702… pour d'autres caisses), 5720 pour la banque "
                                "(5721, 5722… pour d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 400 proveedores, 430 clientes, 629 otros servicios, 705 prestaciones de "
                                  "servicios, 700 ventas de mercaderías…")},
}


def plan_du_pays(pays):
    """Plan national du pays, ou None si l'application utilise le PCMN tel quel (Belgique, autres pays)."""
    return PLANS.get((pays or "").upper())


# Comptes de trésorerie : sous-comptes PCMN 55xx00 / 57xx00 ↔ comptes nationaux (une banque / caisse = un compte).
#   DE : SKR03 12xx (Bank) / 10xx (Kasse) – 550000 ↔ 1200, 550100 ↔ 1201, 570100 ↔ 1001…
#   FR : PCG 512xx0 (Banque) / 530xx0 (Caisse) – 550000 ↔ 512000, 550100 ↔ 512010, 570100 ↔ 530010…
#   CH : PME 102x (Banque) / 100x (Caisse) – un seul chiffre de rang : 550000 ↔ 1020, 550100 ↔ 1021…
#   GR : ΕΓΛΣ 38.03.xx / 38.00.xx – 550000 ↔ 38.03.00, 550100 ↔ 38.03.01…
# (préfixe PCMN) → (préfixe national, intitulé, longueur du compte national[, chiffres du rang, 2 par défaut])
TRESORERIE = {
    "DE": {"55": ("12", "Bank", 4), "57": ("10", "Kasse", 4)},
    "FR": {"55": ("512", "Banque", 6), "57": ("530", "Caisse", 6)},
    "US": {"55": ("11", "Bank", 4), "57": ("10", "Cash on Hand", 4)},
    "GB": {"55": ("12", "Bank", 4), "57": ("13", "Petty Cash", 4)},
    "IT": {"55": ("1801", "Banca c/c", 6), "57": ("1820", "Denaro in cassa", 6)},
    "GR": {"55": ("38.03.", "Καταθέσεις όψεως", 8), "57": ("38.00.", "Ταμείο", 8)},
    "CH": {"55": ("102", "Banque", 4, 1), "57": ("100", "Caisse", 4, 1)},
    "NL": {"55": ("11", "Bank", 4), "57": ("10", "Kas", 4)},
    "LU": {"55": ("5131", "Banques et CCP : avoirs", 6), "57": ("516", "Caisse", 5)},
    "ES": {"55": ("572", "Bancos e instituciones de crédito c/c vista, euros", 4, 1), "57": ("570", "Caja, euros", 4, 1)},
}

# Compte national → PCMN interne quand plusieurs comptes PCMN partagent le même compte national
SKR03_INVERSE_PREFERE = {
    "1700": "480000", "1742": "454000", "0320": "241000", "0420": "240000", "0400": "260000",
    "0090": "221000", "0210": "230000", "3400": "600000", "4500": "612700", "4120": "620200",
    "1500": "416000", "4900": "610000",
}
PCG_INVERSE_PREFERE = {
    "164000": "173000", "205000": "210000", "467000": "416000", "437000": "459000", "607000": "600000",
    "606100": "612700", "615500": "612730", "641100": "620200", "706000": "700000",
}
USGAAP_INVERSE_PREFERE = {
    "3200": "140000", "2700": "173000", "1400": "416000", "2120": "454000", "2500": "480000",
    "5000": "600000", "6300": "612700", "6310": "612730", "4000": "700000",
}
UKGAAP_INVERSE_PREFERE = {
    "3200": "140000", "2300": "173000", "0010": "221000", "0020": "230000", "1102": "416000", "2211": "454000",
    "2109": "492000", "2102": "480000", "5000": "600000", "7300": "612700", "7301": "612730", "7000": "620200",
    "4000": "700000",
}
PCN_INVERSE_PREFERE = {
    "1942": "173000", "2213": "221000", "2221": "230000", "2232": "241000", "2234": "260000", "2235": "240000",
    "42188": "416000", "4621": "454000", "4714": "455000", "4718": "480000", "6061": "600000", "6188": "610000",
    "61223": "612730", "6211": "620200", "7033": "700200",
}
PGC_ES_INVERSE_PREFERE = {
    "170": "173000", "218": "241000", "2818": "241900", "440": "416000", "476": "454000", "465": "455000",
    "410": "480000", "555": "499000", "600": "600000", "628": "612700", "629": "610000", "622": "612730",
    "640": "620200", "705": "700000",
}
INVERSE_PREFERE = {"PGC_ES": PGC_ES_INVERSE_PREFERE, "SKR03": SKR03_INVERSE_PREFERE, "PCG": PCG_INVERSE_PREFERE, "USGAAP": USGAAP_INVERSE_PREFERE,
                   "UKGAAP": UKGAAP_INVERSE_PREFERE, "PCN": PCN_INVERSE_PREFERE}

# Autres pays européens (plans_ue.py)
PLANS.update(PLANS_UE)
TRESORERIE.update(TRESORERIE_UE)
INVERSE_PREFERE.update(INVERSE_UE)
_comptes_ie, _defaut_ie = plan_irlandais(UKGAAP, UKGAAP_DEFAUT)
PLANS["IE"] = {**IRLANDE, "comptes": _comptes_ie, "defaut": _defaut_ie}
INVERSE_PREFERE["SAGE_IE"] = UKGAAP_INVERSE_PREFERE
for _pays in ("CY", "MT"):
    PLANS[_pays] = plan_sage(_pays, UKGAAP, UKGAAP_DEFAUT)
    INVERSE_PREFERE[PLANS[_pays]["code"]] = UKGAAP_INVERSE_PREFERE


def _tresorerie_national(compte_pcmn, pays):
    regles = TRESORERIE.get((pays or "").upper())
    if not regles or len(compte_pcmn) != 6 or not compte_pcmn.isdigit() or compte_pcmn[4:] != "00":
        return None
    regle = regles.get(compte_pcmn[:2])
    if not regle:
        return None
    prefixe, nom, longueur, rang = (regle + (2,))[:4]
    if rang == 2:
        return f"{prefixe}{compte_pcmn[2:4]}".ljust(longueur, "0"), nom
    n = int(compte_pcmn[2:4])
    if n >= 10 ** rang:
        return None
    return f"{prefixe}{n:0{rang}d}".ljust(longueur, "0"), nom


def compte_national(compte_pcmn, pays):
    """(compte national, intitulé national) ou (compte_pcmn, '') si pas de plan national."""
    plan = plan_du_pays(pays)
    compte_pcmn = str(compte_pcmn or "")
    if not plan:
        return compte_pcmn, ""
    tresorerie = _tresorerie_national(compte_pcmn, pays)
    if tresorerie:
        return tresorerie
    if compte_pcmn in plan["comptes"]:
        return _intitule_etat(plan["comptes"][compte_pcmn], pays)
    for prefixe, valeur in plan["defaut"]:
        if compte_pcmn.startswith(prefixe):
            return _intitule_etat(valeur, pays)
    return compte_pcmn, ""


def _intitule_etat(valeur, pays):
    """États-Unis : la sales tax collectée (2200) porte le nom de l'État de la société (« Sales Tax Payable – Texas »)."""
    if (pays or "").upper() != "US" or valeur[0] != "2200":
        return valeur
    from core.pays import etat_societe
    from core.etats_us import nom_etat
    nom = nom_etat(etat_societe())
    return (valeur[0], f"{valeur[1]} – {nom}") if nom else valeur


def convertir_ecritures(ecritures, pays):
    """Convertit les lignes du journal dans le plan national (sans modifier les montants)."""
    if not plan_du_pays(pays):
        return ecritures
    resultat = []
    for e in ecritures:
        compte, intitule = compte_national(e["compte"], pays)
        resultat.append(dict(e, compte_pcmn=e["compte"], compte=compte, intitule=intitule or e.get("intitule", "")))
    return resultat


def compte_interne(code, pays):
    """
    Compte saisi dans le plan national → compte interne (PCMN). Retourne None si le compte national
    n'est pas reconnu. Sans plan national (Belgique, autres pays), le code est rendu tel quel.
        compte_interne("1200", "DE") → "550000"     compte_interne("1001", "DE") → "570100"
        compte_interne("4900", "DE") → "610000"     compte_interne("610000", "BE") → "610000"
    """
    code = str(code or "").strip()
    plan = plan_du_pays(pays)
    if not plan:
        return code
    if not code.replace(".", "").isdigit():
        return None
    if plan.get("points"):
        code = avec_points(code)
    for prefixe_pcmn, regle in TRESORERIE.get(pays.upper(), {}).items():
        prefixe_national, _nom, longueur, rang = (regle + (2,))[:4]
        n = len(prefixe_national)
        if len(code) == longueur and code.startswith(prefixe_national) and set(code[n + rang:]) <= {"0"} \
                and code[n:n + rang].isdigit():
            return f"{prefixe_pcmn}{int(code[n:n + rang]):02d}00"
    prefere = INVERSE_PREFERE.get(plan["code"], {})
    if code in prefere:
        return prefere[code]
    for pcmn, (national, _nom) in plan["comptes"].items():
        if national == code:
            return pcmn
    return None


def avec_points(code):
    """ΕΓΛΣ : « 3803 » → « 38.03 », « 380301 » → « 38.03.01 », « 540070 » → « 54.00.70 » (déjà pointé : inchangé)."""
    code = str(code or "").strip()
    if "." in code or not code.isdigit() or len(code) < 4 or len(code) % 2:
        return code
    return ".".join(code[i:i + 2] for i in range(0, len(code), 2))


def comptes_proposes(comptes_pcmn, pays):
    """
    Liste (code, intitulé) des comptes de contrepartie proposés, dans le plan du pays.
    DE : codes SKR03 avec l'intitulé allemand officiel ; FR : codes PCG (doublons fusionnés).
    """
    if not plan_du_pays(pays):
        return list(comptes_pcmn)
    vus, resultat = set(), []
    for pcmn, _intitule in comptes_pcmn:
        code = compte_national(pcmn, pays)[0]
        interne = compte_interne(code, pays)
        if code not in vus and interne:
            vus.add(code)
            resultat.append((code, compte_national(interne, pays)[1]))
    return sorted(resultat)


def code_plan(pays):
    """'SKR03' (DE), 'PCG' (FR), 'UKGAAP' (GB), 'USGAAP' (US), 'PDC_IT' (IT), 'EGLS' (GR), 'KMU' (CH),
    'GBS_NL' (NL), 'PCN' (LU), 'PGC_ES' (ES), 'EKR_AT' (AT), 'SNC_PT' (PT), ceux de plans_nord.py ou 'PCMN'."""
    plan = plan_du_pays(pays)
    return plan["code"] if plan else "PCMN"
