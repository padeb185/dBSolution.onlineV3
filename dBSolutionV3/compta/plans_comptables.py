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

    from compta.plans_comptables import convertir_ecritures, plan_du_pays
    E = convertir_ecritures(E, "DE")   # e["compte"] devient le compte SKR03, e["compte_pcmn"] garde l'origine

⚠ Correspondance proposée pour les comptes utilisés par l'application : à valider par le Steuerberater (DE)
  ou l'expert-comptable (FR) ou le CPA (US).
"""
from django.utils.translation import gettext_lazy as _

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
    "454100": ("2120", "FICA and Payroll Taxes Payable"),
    "455000": ("2100", "Accrued Wages Payable"),
    "456000": ("2140", "Accrued Paid Time Off"),
    "459000": ("2130", "Other Payroll Liabilities"),
    "460000": ("2400", "Customer Deposits"),
    "480000": ("2500", "Other Current Liabilities"),
    "489000": ("2500", "Other Current Liabilities"),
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
}


def plan_du_pays(pays):
    """Plan national du pays, ou None si l'application utilise le PCMN tel quel (Belgique, autres pays)."""
    return PLANS.get((pays or "").upper())


# Comptes de trésorerie : sous-comptes PCMN 55xx00 / 57xx00 ↔ comptes nationaux (une banque / caisse = un compte).
#   DE : SKR03 12xx (Bank) / 10xx (Kasse) – 550000 ↔ 1200, 550100 ↔ 1201, 570100 ↔ 1001…
#   FR : PCG 512xx0 (Banque) / 530xx0 (Caisse) – 550000 ↔ 512000, 550100 ↔ 512010, 570100 ↔ 530010…
# (préfixe PCMN) → (préfixe national, intitulé, longueur du compte national)
TRESORERIE = {
    "DE": {"55": ("12", "Bank", 4), "57": ("10", "Kasse", 4)},
    "FR": {"55": ("512", "Banque", 6), "57": ("530", "Caisse", 6)},
    "US": {"55": ("11", "Bank", 4), "57": ("10", "Cash on Hand", 4)},
    "GB": {"55": ("12", "Bank", 4), "57": ("13", "Petty Cash", 4)},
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
INVERSE_PREFERE = {"SKR03": SKR03_INVERSE_PREFERE, "PCG": PCG_INVERSE_PREFERE, "USGAAP": USGAAP_INVERSE_PREFERE,
                   "UKGAAP": UKGAAP_INVERSE_PREFERE}


def _tresorerie_national(compte_pcmn, pays):
    regles = TRESORERIE.get((pays or "").upper())
    if not regles or len(compte_pcmn) != 6 or not compte_pcmn.isdigit() or compte_pcmn[4:] != "00":
        return None
    regle = regles.get(compte_pcmn[:2])
    if not regle:
        return None
    prefixe, nom, longueur = regle
    return f"{prefixe}{compte_pcmn[2:4]}".ljust(longueur, "0"), nom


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
    if not code.isdigit():
        return None
    for prefixe_pcmn, (prefixe_national, _nom, longueur) in TRESORERIE.get(pays.upper(), {}).items():
        n = len(prefixe_national)
        if len(code) == longueur and code.startswith(prefixe_national) and set(code[n + 2:]) <= {"0"}:
            return f"{prefixe_pcmn}{code[n:n + 2]}00"
    prefere = INVERSE_PREFERE.get(plan["code"], {})
    if code in prefere:
        return prefere[code]
    for pcmn, (national, _nom) in plan["comptes"].items():
        if national == code:
            return pcmn
    return None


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
    """'SKR03' (DE), 'PCG' (FR), 'UKGAAP' (GB), 'USGAAP' (US) ou 'PCMN'."""
    plan = plan_du_pays(pays)
    return plan["code"] if plan else "PCMN"
