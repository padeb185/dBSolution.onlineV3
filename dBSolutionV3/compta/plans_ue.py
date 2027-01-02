"""
Plans comptables nationaux ajoutés en janvier 2027 (pays européens sans comptabilité propre jusque-là).
Mêmes structures que plans_comptables.py, qui les intègre à PLANS, TRESORERIE et INVERSE_PREFERE.

    AT → Einheitskontenrahmen (EKR, usage autrichien à 4 chiffres ; pas de plan imposé par la loi). Amortissements portés
         directement en diminution du compte d'immobilisation (direkte Abschreibung).
    PT → Código de Contas do SNC (Portaria n.º 218/2015) ; amortissements cumulés en 438 (corporels) et 448 (incorporels).

Sources relevées le 02/01/2027 : buchhaltung-lernen.at et mein-lernen.at (EKR), occ.pt et boletimempresarial.pt (SNC).
Les éditeurs autrichiens numérotent différemment certains comptes (véhicules, énergie, assurances) :
⚠ correspondance à valider par le Steuerberater (AT) ou le contabilista certificado (PT).
"""
from django.utils.translation import gettext_lazy as _

from .plans_balkans import INVERSE_BALKANS, PLANS_BALKANS, TRESORERIE_BALKANS
from .plans_baltes import INVERSE_BALTES, PLANS_BALTES, TRESORERIE_BALTES
from .plans_centre import INVERSE_CENTRE, PLANS_CENTRE, TRESORERIE_CENTRE
from .plans_nord import INVERSE_NORD, PLANS_NORD, TRESORERIE_NORD

EKR_AT = {
    "100000": ("9000", "Gezeichnetes Kapital (Stammkapital)"),
    "130000": ("9300", "Gewinnrücklagen"),
    "140000": ("9390", "Gewinnvortrag"),
    "170000": ("3150", "Darlehen"),
    "172000": ("3160", "Leasingverbindlichkeiten"),
    "173000": ("3150", "Darlehen"),
    "200000": ("0100", "Konzessionen, Rechte und Lizenzen"),
    "210000": ("0120", "Software"),
    "220000": ("0200", "Unbebaute Grundstücke"),
    "221000": ("0300", "Betriebs- und Geschäftsgebäude"),
    "221900": ("0300", "Betriebs- und Geschäftsgebäude"),
    "230000": ("0400", "Maschinen"),
    "230900": ("0400", "Maschinen"),
    "235500": ("0500", "Werkzeuge"),
    "240000": ("0620", "Büromaschinen, EDV-Anlagen"),
    "240900": ("0620", "Büromaschinen, EDV-Anlagen"),
    "241000": ("0630", "PKW und Kombi"),
    "241900": ("0630", "PKW und Kombi"),
    "252000": ("0630", "PKW und Kombi (Finanzierungsleasing)"),
    "252900": ("0630", "PKW und Kombi (Finanzierungsleasing)"),
    "260000": ("0660", "Betriebs- und Geschäftsausstattung"),
    "260900": ("0660", "Betriebs- und Geschäftsausstattung"),
    "280000": ("0800", "Beteiligungen"),
    "340000": ("1600", "Handelswarenvorrat"),
    "400000": ("2000", "Forderungen aus Lieferungen und Leistungen Inland"),
    "404000": ("2050", "Noch nicht abgerechnete Leistungen"),
    "411000": ("2500", "Vorsteuer"),
    "416000": ("2300", "Sonstige Forderungen"),
    "416100": ("2300", "Sonstige Forderungen"),
    "430000": ("3110", "Bankkredite"),
    "440000": ("3300", "Verbindlichkeiten aus Lieferungen und Leistungen Inland"),
    "451000": ("3500", "Umsatzsteuer"),
    "453000": ("3540", "Verbindlichkeiten Finanzamt (Lohnsteuer, DB, DZ)"),
    "454000": ("3600", "Verbindlichkeiten Sozialversicherung"),
    "454100": ("3600", "Verbindlichkeiten Sozialversicherung"),
    "455000": ("3850", "Verbindlichkeiten gegenüber Mitarbeitern"),
    "456000": ("3050", "Rückstellungen für nicht konsumierte Urlaube"),
    "459000": ("3600", "Verbindlichkeiten Sozialversicherung"),
    "460000": ("3200", "Erhaltene Anzahlungen"),
    "480000": ("3800", "Sonstige Verbindlichkeiten"),
    "489000": ("3800", "Sonstige Verbindlichkeiten"),
    "488000": ("3810", "Erhaltene Kautionen"),
    "490000": ("2900", "Aktive Rechnungsabgrenzung"),
    "492000": ("3800", "Sonstige Verbindlichkeiten"),
    "493000": ("3900", "Passive Rechnungsabgrenzung"),
    "499000": ("3800", "Sonstige Verbindlichkeiten"),
    "550000": ("2800", "Bank"),
    "570000": ("2700", "Kassa"),
    "580000": ("2890", "Schwebende Geldbewegungen"),
    "600000": ("5010", "Handelswareneinsatz"),
    "604000": ("5010", "Handelswareneinsatz"),
    "604100": ("5010", "Handelswareneinsatz"),
    "609400": ("5090", "Bestandsveränderung Handelswaren"),
    "610000": ("7890", "Sonstige betriebliche Aufwendungen"),
    "612700": ("7320", "PKW-Betriebsaufwand (Treibstoff)"),
    "612710": ("5600", "Energie (Strom)"),
    "612720": ("7890", "Sonstige betriebliche Aufwendungen"),
    "612730": ("7200", "Instandhaltung durch Dritte"),
    "612740": ("7200", "Instandhaltung durch Dritte"),
    "612750": ("7700", "Versicherungen"),
    "612400": ("7400", "Miete, Pacht und Leasing"),
    "613000": ("7750", "Rechts- und Beratungsaufwand"),
    "618000": ("6200", "Gehälter"),
    "620200": ("6200", "Gehälter"),
    "620300": ("6000", "Löhne"),
    "621000": ("6560", "Gesetzlicher Sozialaufwand"),
    "625000": ("6200", "Gehälter"),
    "630200": ("7020", "Planmäßige Abschreibung von Sachanlagen"),
    "640000": ("7890", "Sonstige betriebliche Aufwendungen"),
    "650000": ("8280", "Zinsaufwand für Bankkredite"),
    "663000": ("7820", "Buchwert abgegangener Anlagen"),
    "670000": ("8500", "Körperschaftsteuer"),
    "700000": ("4010", "Erlöse Dienstleistungen"),
    "700100": ("4000", "Umsatzerlöse Inland (Handelswaren)"),
    "700200": ("4010", "Erlöse Dienstleistungen"),
    "700300": ("4810", "Mieterträge"),
    "740000": ("4820", "Versicherungsentschädigungen"),
    "750000": ("8100", "Zinserträge aus Bankguthaben"),
    "763000": ("4600", "Erlöse aus dem Abgang von Anlagen"),
}
EKR_AT_DEFAUT = [
    ("10", ("9000", "Gezeichnetes Kapital (Stammkapital)")), ("13", ("9300", "Gewinnrücklagen")), ("14", ("9390", "Gewinnvortrag")),
    ("16", ("3000", "Rückstellungen")), ("17", ("3150", "Darlehen")), ("2", ("0660", "Betriebs- und Geschäftsausstattung")),
    ("3", ("1600", "Handelswarenvorrat")), ("40", ("2000", "Forderungen aus Lieferungen und Leistungen Inland")),
    ("41", ("2300", "Sonstige Forderungen")), ("44", ("3300", "Verbindlichkeiten aus Lieferungen und Leistungen Inland")),
    ("45", ("3520", "Finanzamt-Zahllast")), ("4", ("3800", "Sonstige Verbindlichkeiten")), ("55", ("2800", "Bank")),
    ("57", ("2700", "Kassa")), ("5", ("2890", "Schwebende Geldbewegungen")), ("60", ("5010", "Handelswareneinsatz")),
    ("61", ("7890", "Sonstige betriebliche Aufwendungen")), ("62", ("6200", "Gehälter")),
    ("63", ("7020", "Planmäßige Abschreibung von Sachanlagen")), ("64", ("7890", "Sonstige betriebliche Aufwendungen")),
    ("65", ("8280", "Zinsaufwand für Bankkredite")), ("66", ("7890", "Sonstige betriebliche Aufwendungen")),
    ("67", ("8500", "Körperschaftsteuer")), ("70", ("4010", "Erlöse Dienstleistungen")), ("7", ("4800", "Sonstige betriebliche Erträge")),
]

SNC_PT = {
    "100000": ("51", "Capital subscrito"),
    "130000": ("551", "Reservas legais"),
    "140000": ("56", "Resultados transitados"),
    "170000": ("2511", "Empréstimos bancários"),
    "172000": ("2513", "Locações financeiras"),
    "173000": ("2511", "Empréstimos bancários"),
    "200000": ("444", "Propriedade industrial"),
    "210000": ("443", "Programas de computador"),
    "220000": ("431", "Terrenos e recursos naturais"),
    "221000": ("432", "Edifícios e outras construções"),
    "221900": ("438", "Depreciações acumuladas"),
    "230000": ("433", "Equipamento básico"),
    "230900": ("438", "Depreciações acumuladas"),
    "235500": ("437", "Outros ativos fixos tangíveis"),
    "240000": ("435", "Equipamento administrativo"),
    "240900": ("438", "Depreciações acumuladas"),
    "241000": ("434", "Equipamento de transporte"),
    "241900": ("438", "Depreciações acumuladas"),
    "252000": ("434", "Equipamento de transporte (locação financeira)"),
    "252900": ("438", "Depreciações acumuladas"),
    "260000": ("435", "Equipamento administrativo"),
    "260900": ("438", "Depreciações acumuladas"),
    "280000": ("414", "Investimentos noutras empresas"),
    "340000": ("32", "Mercadorias"),
    "400000": ("211", "Clientes c/c"),
    "404000": ("2721", "Devedores por acréscimos de rendimentos"),
    "411000": ("2432", "IVA – Dedutível"),
    "416000": ("278", "Outros devedores e credores"),
    "416100": ("278", "Outros devedores e credores"),
    "430000": ("2512", "Descobertos bancários"),
    "440000": ("221", "Fornecedores c/c"),
    "451000": ("2433", "IVA – Liquidado"),
    "453000": ("242", "Retenção de impostos sobre rendimentos"),
    "454000": ("245", "Contribuições para a Segurança Social"),
    "454100": ("245", "Contribuições para a Segurança Social"),
    "455000": ("231", "Remunerações a pagar"),
    "456000": ("2722", "Credores por acréscimos de gastos"),
    "459000": ("245", "Contribuições para a Segurança Social"),
    "460000": ("218", "Adiantamentos de clientes"),
    "480000": ("278", "Outros devedores e credores"),
    "489000": ("278", "Outros devedores e credores"),
    "488000": ("278", "Outros devedores e credores"),
    "490000": ("281", "Gastos a reconhecer"),
    "492000": ("2722", "Credores por acréscimos de gastos"),
    "493000": ("282", "Rendimentos a reconhecer"),
    "499000": ("278", "Outros devedores e credores"),
    "550000": ("12", "Depósitos à ordem"),
    "570000": ("11", "Caixa"),
    "580000": ("278", "Outros devedores e credores"),
    "600000": ("311", "Compras de mercadorias"),
    "604000": ("311", "Compras de mercadorias"),
    "604100": ("311", "Compras de mercadorias"),
    "609400": ("61", "Custo das mercadorias vendidas e das matérias consumidas"),
    "610000": ("6268", "Outros serviços"),
    "612700": ("6242", "Combustíveis"),
    "612710": ("6241", "Eletricidade"),
    "612720": ("6268", "Outros serviços"),
    "612730": ("6226", "Conservação e reparação"),
    "612740": ("6226", "Conservação e reparação"),
    "612750": ("6263", "Seguros"),
    "612400": ("6261", "Rendas e alugueres"),
    "613000": ("6224", "Honorários"),
    "618000": ("631", "Remunerações dos órgãos sociais"),
    "620200": ("632", "Remunerações do pessoal"),
    "620300": ("632", "Remunerações do pessoal"),
    "621000": ("635", "Encargos sobre remunerações"),
    "625000": ("632", "Remunerações do pessoal"),
    "630200": ("642", "Gastos de depreciação – ativos fixos tangíveis"),
    "640000": ("688", "Outros gastos e perdas"),
    "650000": ("691", "Juros suportados"),
    "663000": ("6871", "Alienações de investimentos não financeiros (perdas)"),
    "670000": ("8121", "Imposto estimado para o período"),
    "700000": ("72", "Prestações de serviços"),
    "700100": ("711", "Vendas de mercadorias"),
    "700200": ("72", "Prestações de serviços"),
    "700300": ("7812", "Aluguer de equipamento"),
    "740000": ("7872", "Sinistros (indemnizações)"),
    "750000": ("791", "Juros obtidos"),
    "763000": ("7871", "Alienações de investimentos não financeiros (ganhos)"),
}
SNC_PT_DEFAUT = [
    ("10", ("51", "Capital subscrito")), ("13", ("552", "Outras reservas")), ("14", ("56", "Resultados transitados")),
    ("15", ("593", "Subsídios")), ("16", ("298", "Outras provisões")), ("17", ("2511", "Empréstimos bancários")),
    ("2", ("437", "Outros ativos fixos tangíveis")), ("3", ("32", "Mercadorias")), ("40", ("211", "Clientes c/c")),
    ("41", ("278", "Outros devedores e credores")), ("44", ("221", "Fornecedores c/c")), ("45", ("248", "Outras tributações")),
    ("4", ("278", "Outros devedores e credores")), ("55", ("12", "Depósitos à ordem")), ("57", ("11", "Caixa")),
    ("5", ("278", "Outros devedores e credores")), ("60", ("311", "Compras de mercadorias")), ("61", ("6268", "Outros serviços")),
    ("62", ("632", "Remunerações do pessoal")), ("63", ("642", "Gastos de depreciação – ativos fixos tangíveis")),
    ("64", ("688", "Outros gastos e perdas")), ("65", ("691", "Juros suportados")), ("66", ("688", "Outros gastos e perdas")),
    ("67", ("8121", "Imposto estimado para o período")), ("70", ("72", "Prestações de serviços")), ("7", ("788", "Outros rendimentos e ganhos")),
]

PLANS_UE = {
    "AT": {"code": "EKR_AT", "nom": _("Einheitskontenrahmen (EKR) autrichien, 4 chiffres"), "comptes": EKR_AT, "defaut": EKR_AT_DEFAUT,
           "conseil": _("Steuerberater"), "plages": _("Kassa 2700–2799, Bank 2800–2889"),
           "aide_tresorerie": _("EKR : 2700 pour la caisse (2701, 2702… pour d'autres caisses), 2800 pour la banque (2801, 2802… pour "
                                "d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 3300 Lieferverbindlichkeiten, 2000 Forderungen, 7890 sonstige Aufwendungen, 4000 Umsatzerlöse…")},
    "PT": {"code": "SNC_PT", "nom": _("SNC – Código de Contas (Portaria n.º 218/2015)"), "comptes": SNC_PT, "defaut": SNC_PT_DEFAUT,
           "conseil": _("contabilista certificado"), "plages": _("Caixa 1100–1199, Depósitos à ordem 1200–1299"),
           "aide_tresorerie": _("SNC : 1100 pour la caisse (1101, 1102… pour d'autres caisses), 1200 pour la banque (1201, 1202… pour "
                                "d'autres comptes bancaires)."),
           "aide_contrepartie": _("Ex. : 221 fornecedores, 211 clientes, 6268 outros serviços, 72 prestações de serviços…")},
}
TRESORERIE_UE = {
    "AT": {"55": ("28", "Bank", 4), "57": ("27", "Kassa", 4)},
    "PT": {"55": ("12", "Depósitos à ordem", 4), "57": ("11", "Caixa", 4)},
}
INVERSE_UE = {
    "EKR_AT": {"3150": "173000", "0300": "221000", "0400": "230000", "0620": "240000", "0630": "241000", "0660": "260000", "2300": "416000",
               "3600": "454000", "3800": "480000", "5010": "600000", "7890": "610000", "7200": "612730", "6200": "620200", "4010": "700000"},
    "SNC_PT": {"2511": "173000", "438": "241900", "434": "241000", "435": "240000", "278": "480000", "245": "454000", "2722": "492000",
               "311": "600000", "6268": "610000", "6226": "612730", "632": "620200", "72": "700000"},
}

# Danemark, Suède, Finlande (plans_nord.py) ; l'Irlande est ajoutée par plans_comptables.py (dérivée du plan britannique)
PLANS_UE.update(PLANS_NORD)
TRESORERIE_UE.update(TRESORERIE_NORD)
INVERSE_UE.update(INVERSE_NORD)
# Pologne, Tchéquie, Slovaquie, Hongrie (plans_centre.py)
PLANS_UE.update(PLANS_CENTRE)
TRESORERIE_UE.update(TRESORERIE_CENTRE)
INVERSE_UE.update(INVERSE_CENTRE)
# Slovénie, Croatie, Roumanie, Bulgarie (plans_balkans.py)
PLANS_UE.update(PLANS_BALKANS)
TRESORERIE_UE.update(TRESORERIE_BALKANS)
INVERSE_UE.update(INVERSE_BALKANS)
# Estonie, Lettonie, Lituanie ; trésorerie de Chypre et de Malte (plans_baltes.py)
PLANS_UE.update(PLANS_BALTES)
TRESORERIE_UE.update(TRESORERIE_BALTES)
INVERSE_UE.update(INVERSE_BALTES)
