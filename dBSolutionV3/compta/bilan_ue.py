"""
Comptes annuels nationaux décrits par des tableaux (un seul moteur, un tableau par pays) :
Autriche, Portugal, Danemark, Suède, Finlande, Irlande, Pologne, Tchéquie, Slovaquie, Hongrie,
Slovénie, Croatie, Roumanie, Bulgarie, Estonie, Lettonie, Lituanie, Chypre, Malte.
Les montants viennent des rubriques internes (compta.bilan.comptes_annuels) : mêmes totaux, autre présentation.

AT : Bilanz § 224 UGB et Gewinn- und Verlustrechnung § 231 Abs. 2 UGB (Gesamtkostenverfahren).
     Körperschaftsteuer 23 % (§ 22 KStG) ; exercices commencés à partir de 2028 : 24 % au-delà de 1 000 000 € ; minimum 500 € par an
     pour une GmbH (statzinger.at, klbgwt.at, online-rechnung.at, relevés le 02/01/2027).
PT : Balanço et demonstração dos resultados por naturezas (SNC, modèles de la Portaria n.º 220/2015).
     IRC : taux général 20 % en 2025, 19 % en 2026, 18 % en 2027, 17 % à partir de 2028 ; PME : 16 % en 2025 puis 15 % sur les 50 000
     premiers euros (Lei n.º 64/2025 ; occ.pt, simula.pt) ; derrama municipal jusqu'à 1,5 % du lucro tributável ; derrama estadual au-delà
     de 1 500 000 € (3 %, 5 % et 9 %, tranches de l'art. 87.º-A CIRC).

DK : balance et resultatopgørelse par nature (årsregnskabsloven, klasse B). Selskabsskat 22 % (svmn.dk) ; baisse à 21,5 % pour 2027, 20 % pour
     2028 et 19 % dès 2029 proposée, loi non adoptée au 02/01/2027 : non appliquée.
SE : balansräkning et resultaträkning par nature (årsredovisningslagen). Bolagsskatt 20,6 % depuis 2021 (regeringen.se).
FI : tase et tuloslaskelma par nature (kirjanpitoasetus). Yhteisövero 20 %, 18 % à partir de l'année fiscale 2027 (loi 1099/2026).
IE : balance sheet vertical et profit and loss account par nature (Companies Act 2014). Corporation Tax 12,5 % sur les bénéfices
     d'exploitation, 25 % sur les revenus passifs (irishtaxhub.ie ; inchangé au budget 2027).
PL : bilans et rachunek zysków i strat par nature (annexe 1 de l'ustawa o rachunkowości). CIT 19 %, 9 % pour un mały podatnik :
     2 millions d'euros de ventes, soit 8 754 000 zł pour 2027 (felixres.pl, we-tax.pl).
CZ : rozvaha et výkaz zisku a ztráty par nature (vyhláška 500/2002 Sb.). DPPO 21 %, base arrondie au millier inférieur (ucto.cz).
SK : súvaha et výkaz ziskov a strát par nature. Daň z príjmov 10 % jusqu'à 100 000 € de revenus, 21 % jusqu'à 5 000 000 €, 24 %
     au-delà, sur toute la base ; minimálna daň de 340 à 11 520 € (firmaren.sk, smartuctovnik.sk, arling.sk).
HU : mérleg et eredménykimutatás par nature, modèle « A » (számviteli törvény). Társasági adó 9 % ; 15 % à partir de 500 millions
     d'euros de revenus (bdo.hu). Helyi iparűzési adó : 2 % au plus, selon la commune.
SI : bilanca stanja et izkaz poslovnega izida par nature, version I (ZGD-1). DDPO 22 % de 2024 à 2028, sinon 19 % (pisrs.si).
HR : bilanca et račun dobiti i gubitka par nature. Porez na dobit 10 % jusqu'à 1 000 000 € de revenus, 18 % au-delà, sur toute la
     base (NN 142/2026).
RO : bilanț et cont de profit și pierdere par nature (OMFP 1802/2014). Microîntreprindere 1 % des revenus jusqu'à 100 000 €, soit
     534 940 lei pour 2027 (calculvenituri.ro) ; sinon impozit pe profit 16 %.
BG : bilan et compte de résultat par nature (НСС 1). Корпоративен данък 10 % (delnik.bg, 01/2027).
EE : bilanss et kasumiaruanne skeem 1. Impôt dû seulement sur le bénéfice distribué : 22/78 du dividende net (emta.ee).
LV : bilance et compte de résultat par nature. UIN dû seulement sur le bénéfice distribué : 20/80 du dividende net ; option à 15 %
     pour les sociétés détenues par des personnes physiques (vid.gov.lv).
LT : balansas et pelno (nuostolių) ataskaita. Pelno mokestis 17 %, 7 % jusqu'à 300 000 € de revenus (zitute.lt, airasta.lt).
CY : mêmes états que l'Irlande (directive 2013/34). Corporate income tax 15 % depuis 2026, 12,5 % avant.
MT : mêmes états que l'Irlande. Income tax 35 % (pwc.com) ; 15 % sur option ; remboursement aux actionnaires non calculé.

Correspondances à valider par un comptable du pays.
Formule d'une ligne : « +A.stocks -R.services » (A actif, P passif, R résultats, T totaux, S charges sociales).
"""
from decimal import Decimal

from django.utils.translation import gettext as _

from .bilan import _ligne

ZERO = Decimal("0.00")
Q2 = Decimal("0.01")
CHARGES_SOCIALES = ("621", "622", "624")

IMMO_CORP = "+A.terrains_constructions +A.installations +A.mobilier_roulant +A.location_financement +A.autres_corporelles +A.en_cours"
AUTRES_IMMO = "+A.mobilier_roulant +A.location_financement +A.autres_corporelles"
INCORP = "+A.frais_etablissement +A.immo_incorporelles"
ACTIF_IMMO = f"{INCORP} {IMMO_CORP} +A.immo_financieres"
CREANCES = "+A.creances_commerciales +A.creances_plus_un_an +A.autres_creances"
TOTAL_ACTIF = f"{ACTIF_IMMO} +A.stocks {CREANCES} +A.placements +A.disponible +A.regul_actif"
FONDS_PROPRES = "+P.capital +P.reserves +P.plus_values_reevaluation +P.resultat_reporte +P.resultat_exercice"
BANQUES = "+P.dettes_plus_un_an +P.dettes_echeant +P.dettes_financieres"
AUTRES_DETTES = "+P.dettes_impots +P.dettes_remunerations +P.autres_dettes"
DETTES = f"{BANQUES} +P.acomptes_recus +P.dettes_commerciales {AUTRES_DETTES}"
TOTAL_PASSIF = f"{FONDS_PROPRES} +P.subsides +P.provisions {DETTES} +P.regul_passif"
PRODUITS = ("+R.chiffre_affaires +R.variation_en_cours +R.production_immobilisee +R.autres_produits_exploitation "
            "+R.produits_non_recurrents_exploitation")
AUTRES_CHARGES = "-R.services -R.reductions_valeur -R.provisions_rc -R.autres_charges_exploitation -R.charges_non_recurrentes_exploitation"
EXPLOITATION = f"{PRODUITS} -R.approvisionnements -R.remunerations -R.amortissements {AUTRES_CHARGES}"
AVANT_IMPOTS = f"{EXPLOITATION} +R.produits_financiers -R.charges_financieres"
APRES_IMPOTS = f"{AVANT_IMPOTS} -R.impots"

# (code, libellé, formule, niveau, gras, seulement dans le schéma complet)
AT = {
    "norme": "UGB",
    "actif": [
        ("A.", "Anlagevermögen", ACTIF_IMMO, 0, True, False),
        ("I.", "Immaterielle Vermögensgegenstände", INCORP, 1, False, False),
        ("II.", "Sachanlagen", IMMO_CORP, 1, False, False),
        ("1.", "Grundstücke, grundstücksgleiche Rechte und Bauten", "+A.terrains_constructions", 2, False, True),
        ("2.", "Technische Anlagen und Maschinen", "+A.installations", 2, False, True),
        ("3.", "Andere Anlagen, Betriebs- und Geschäftsausstattung", AUTRES_IMMO, 2, False, True),
        ("4.", "Geleistete Anzahlungen und Anlagen in Bau", "+A.en_cours", 2, False, True),
        ("III.", "Finanzanlagen", "+A.immo_financieres", 1, False, False),
        ("B.", "Umlaufvermögen", f"+A.stocks {CREANCES} +A.placements +A.disponible", 0, True, False),
        ("I.", "Vorräte", "+A.stocks", 1, False, False),
        ("II.", "Forderungen und sonstige Vermögensgegenstände", CREANCES, 1, False, False),
        ("1.", "Forderungen aus Lieferungen und Leistungen", "+A.creances_commerciales +A.creances_plus_un_an", 2, False, True),
        ("4.", "Sonstige Forderungen und Vermögensgegenstände", "+A.autres_creances", 2, False, True),
        ("III.", "Wertpapiere und Anteile", "+A.placements", 1, False, False),
        ("IV.", "Kassenbestand, Schecks, Guthaben bei Kreditinstituten", "+A.disponible", 1, False, False),
        ("C.", "Rechnungsabgrenzungsposten", "+A.regul_actif", 0, True, False),
        ("", "SUMME AKTIVA", TOTAL_ACTIF, 0, True, False),
    ],
    "passif": [
        ("A.", "Eigenkapital", FONDS_PROPRES, 0, True, False),
        ("I.", "Eingefordertes Nennkapital", "+P.capital", 1, False, False),
        ("III.", "Gewinnrücklagen (einschließlich Neubewertung)", "+P.reserves +P.plus_values_reevaluation", 1, False, False),
        ("IV.", "Bilanzgewinn (Bilanzverlust)", "+P.resultat_reporte +P.resultat_exercice", 1, False, False),
        ("", "davon Gewinnvortrag (Verlustvortrag)", "+P.resultat_reporte", 2, False, False),
        ("", "davon Jahresüberschuss (Jahresfehlbetrag)", "+P.resultat_exercice", 2, False, False),
        ("", "Investitionszuschüsse", "+P.subsides", 0, True, False),
        ("B.", "Rückstellungen", "+P.provisions", 0, True, False),
        ("C.", "Verbindlichkeiten", DETTES, 0, True, False),
        ("2.", "Verbindlichkeiten gegenüber Kreditinstituten", BANQUES, 1, False, True),
        ("3.", "Erhaltene Anzahlungen auf Bestellungen", "+P.acomptes_recus", 1, False, True),
        ("4.", "Verbindlichkeiten aus Lieferungen und Leistungen", "+P.dettes_commerciales", 1, False, True),
        ("8.", "Sonstige Verbindlichkeiten (Steuern, soziale Sicherheit, übrige)", AUTRES_DETTES, 1, False, True),
        ("D.", "Rechnungsabgrenzungsposten", "+P.regul_passif", 0, True, False),
        ("", "SUMME PASSIVA", TOTAL_PASSIF, 0, True, False),
    ],
    "resultats": [
        ("1.", "Umsatzerlöse", "+R.chiffre_affaires", 1, False, False),
        ("2.", "Veränderung des Bestands an fertigen und unfertigen Erzeugnissen", "+R.variation_en_cours", 1, False, False),
        ("3.", "Andere aktivierte Eigenleistungen", "+R.production_immobilisee", 1, False, False),
        ("4.", "Sonstige betriebliche Erträge", "+R.autres_produits_exploitation +R.produits_non_recurrents_exploitation", 1, False, False),
        ("5.", "Materialaufwand", "-R.approvisionnements", 1, False, False),
        ("6.", "Personalaufwand", "-R.remunerations", 1, False, False),
        ("a)", "Löhne und Gehälter", "-R.remunerations +S", 2, False, True),
        ("b)", "Soziale Aufwendungen", "-S", 2, False, True),
        ("7.", "Abschreibungen", "-R.amortissements", 1, False, False),
        ("8.", "Sonstige betriebliche Aufwendungen", AUTRES_CHARGES, 1, False, False),
        ("9.", "Betriebsergebnis (Zwischensumme aus Z 1 bis 8)", EXPLOITATION, 0, True, False),
        ("12.", "Sonstige Zinsen und ähnliche Erträge", "+R.produits_financiers", 1, False, False),
        ("15.", "Zinsen und ähnliche Aufwendungen", "-R.charges_financieres", 1, False, False),
        ("16.", "Finanzergebnis", "+R.produits_financiers -R.charges_financieres", 0, True, False),
        ("17.", "Ergebnis vor Steuern", AVANT_IMPOTS, 0, True, False),
        ("18.", "Steuern vom Einkommen und vom Ertrag", "-R.impots", 1, False, False),
        ("19.", "Ergebnis nach Steuern", APRES_IMPOTS, 0, True, False),
        ("20.", "Sonstige Steuern", "-R.autres_resultat", 1, False, False),
        ("21.", "Jahresüberschuss (Jahresfehlbetrag)", "+T.exercice", 0, True, False),
    ],
    "detail": {
        "chiffre_affaires": (1, "1.", "Umsatzerlöse"), "variation_en_cours": (2, "2.", "Bestandsveränderung"),
        "production_immobilisee": (3, "3.", "Andere aktivierte Eigenleistungen"),
        "autres_produits_exploitation": (4, "4.", "Sonstige betriebliche Erträge"),
        "produits_non_recurrents_exploitation": (4, "4.", "Sonstige betriebliche Erträge"),
        "approvisionnements": (5, "5.", "Materialaufwand"), "remunerations": (6, "6.", "Personalaufwand"),
        "amortissements": (7, "7.", "Abschreibungen"), "services": (8, "8.", "Sonstige betriebliche Aufwendungen"),
        "reductions_valeur": (8, "8.", "Sonstige betriebliche Aufwendungen"), "provisions_rc": (8, "8.", "Sonstige betriebliche Aufwendungen"),
        "autres_charges_exploitation": (8, "8.", "Sonstige betriebliche Aufwendungen"),
        "charges_non_recurrentes_exploitation": (8, "8.", "Sonstige betriebliche Aufwendungen"),
        "produits_financiers": (12, "12.", "Sonstige Zinsen und ähnliche Erträge"),
        "charges_financieres": (15, "15.", "Zinsen und ähnliche Aufwendungen"),
        "impots": (18, "18.", "Steuern vom Einkommen und vom Ertrag"), "autres_resultat": (20, "20.", "Sonstige Steuern"),
    },
    "produits": (1, 2, 3, 4, 12),
}

PT_OUTROS_GASTOS = "-R.autres_charges_exploitation -R.charges_non_recurrentes_exploitation"
PT_EBITDA = f"{PRODUITS} -R.approvisionnements -R.services -R.remunerations -R.reductions_valeur -R.provisions_rc {PT_OUTROS_GASTOS}"
PT = {
    "norme": "SNC",
    "actif": [
        ("", "ATIVO NÃO CORRENTE", f"{ACTIF_IMMO} +A.creances_plus_un_an", 0, True, False),
        ("", "Ativos fixos tangíveis", IMMO_CORP, 1, False, False),
        ("", "Terrenos, edifícios e outras construções", "+A.terrains_constructions", 2, False, True),
        ("", "Equipamento básico", "+A.installations", 2, False, True),
        ("", "Equipamento de transporte, administrativo e outros", AUTRES_IMMO, 2, False, True),
        ("", "Investimentos em curso", "+A.en_cours", 2, False, True),
        ("", "Ativos intangíveis", INCORP, 1, False, False),
        ("", "Outros investimentos financeiros", "+A.immo_financieres", 1, False, False),
        ("", "Créditos a receber", "+A.creances_plus_un_an", 1, False, False),
        ("", "ATIVO CORRENTE", "+A.stocks +A.creances_commerciales +A.autres_creances +A.regul_actif +A.placements +A.disponible", 0, True, False),
        ("", "Inventários", "+A.stocks", 1, False, False),
        ("", "Clientes", "+A.creances_commerciales", 1, False, False),
        ("", "Estado e outros entes públicos, outros créditos a receber", "+A.autres_creances", 1, False, False),
        ("", "Diferimentos", "+A.regul_actif", 1, False, False),
        ("", "Outros ativos financeiros", "+A.placements", 1, False, False),
        ("", "Caixa e depósitos bancários", "+A.disponible", 1, False, False),
        ("", "TOTAL DO ATIVO", TOTAL_ACTIF, 0, True, False),
    ],
    "passif": [
        ("", "CAPITAL PRÓPRIO", f"{FONDS_PROPRES} +P.subsides", 0, True, False),
        ("", "Capital subscrito", "+P.capital", 1, False, False),
        ("", "Reservas legais e outras reservas", "+P.reserves", 1, False, False),
        ("", "Resultados transitados", "+P.resultat_reporte", 1, False, False),
        ("", "Excedentes de revalorização", "+P.plus_values_reevaluation", 1, False, False),
        ("", "Ajustamentos / outras variações no capital próprio", "+P.subsides", 1, False, False),
        ("", "Resultado líquido do período", "+P.resultat_exercice", 1, False, False),
        ("", "PASSIVO NÃO CORRENTE", "+P.provisions +P.dettes_plus_un_an", 0, True, False),
        ("", "Provisões", "+P.provisions", 1, False, False),
        ("", "Financiamentos obtidos", "+P.dettes_plus_un_an", 1, False, False),
        ("", "PASSIVO CORRENTE", f"+P.dettes_commerciales +P.acomptes_recus +P.dettes_echeant +P.dettes_financieres {AUTRES_DETTES} +P.regul_passif",
         0, True, False),
        ("", "Fornecedores", "+P.dettes_commerciales", 1, False, False),
        ("", "Adiantamentos de clientes", "+P.acomptes_recus", 1, False, False),
        ("", "Estado e outros entes públicos", "+P.dettes_impots", 1, False, False),
        ("", "Financiamentos obtidos", "+P.dettes_echeant +P.dettes_financieres", 1, False, False),
        ("", "Outras dívidas a pagar (incluindo pessoal e Segurança Social)", "+P.dettes_remunerations +P.autres_dettes", 1, False, False),
        ("", "Diferimentos", "+P.regul_passif", 1, False, False),
        ("", "TOTAL DO CAPITAL PRÓPRIO E DO PASSIVO", TOTAL_PASSIF, 0, True, False),
    ],
    "resultats": [
        ("", "Vendas e serviços prestados", "+R.chiffre_affaires", 1, False, False),
        ("", "Variação nos inventários da produção", "+R.variation_en_cours", 1, False, False),
        ("", "Trabalhos para a própria entidade", "+R.production_immobilisee", 1, False, False),
        ("", "Custo das mercadorias vendidas e das matérias consumidas", "-R.approvisionnements", 1, False, False),
        ("", "Fornecimentos e serviços externos", "-R.services", 1, False, False),
        ("", "Gastos com o pessoal", "-R.remunerations", 1, False, False),
        ("", "Remunerações", "-R.remunerations +S", 2, False, True),
        ("", "Encargos sobre remunerações", "-S", 2, False, True),
        ("", "Imparidades (perdas / reversões)", "-R.reductions_valeur", 1, False, False),
        ("", "Provisões (aumentos / reduções)", "-R.provisions_rc", 1, False, False),
        ("", "Outros rendimentos", "+R.autres_produits_exploitation +R.produits_non_recurrents_exploitation", 1, False, False),
        ("", "Outros gastos", PT_OUTROS_GASTOS, 1, False, False),
        ("", "Resultado antes de depreciações, gastos de financiamento e impostos", PT_EBITDA, 0, True, False),
        ("", "Gastos / reversões de depreciação e de amortização", "-R.amortissements", 1, False, False),
        ("", "Resultado operacional (antes de gastos de financiamento e impostos)", EXPLOITATION, 0, True, False),
        ("", "Juros e rendimentos similares obtidos", "+R.produits_financiers", 1, False, False),
        ("", "Juros e gastos similares suportados", "-R.charges_financieres", 1, False, False),
        ("", "Resultado antes de impostos", AVANT_IMPOTS, 0, True, False),
        ("", "Imposto sobre o rendimento do período", "-R.impots -R.autres_resultat", 1, False, False),
        ("", "Resultado líquido do período", "+T.exercice", 0, True, False),
    ],
    "detail": {
        "chiffre_affaires": (1, "", "Vendas e serviços prestados"), "variation_en_cours": (2, "", "Variação nos inventários da produção"),
        "production_immobilisee": (3, "", "Trabalhos para a própria entidade"),
        "approvisionnements": (4, "", "Custo das mercadorias vendidas e das matérias consumidas"),
        "services": (5, "", "Fornecimentos e serviços externos"), "remunerations": (6, "", "Gastos com o pessoal"),
        "reductions_valeur": (7, "", "Imparidades (perdas / reversões)"), "provisions_rc": (8, "", "Provisões (aumentos / reduções)"),
        "autres_produits_exploitation": (9, "", "Outros rendimentos"), "produits_non_recurrents_exploitation": (9, "", "Outros rendimentos"),
        "autres_charges_exploitation": (10, "", "Outros gastos"), "charges_non_recurrentes_exploitation": (10, "", "Outros gastos"),
        "amortissements": (11, "", "Gastos de depreciação e de amortização"),
        "produits_financiers": (12, "", "Juros e rendimentos similares obtidos"),
        "charges_financieres": (13, "", "Juros e gastos similares suportados"),
        "impots": (14, "", "Imposto sobre o rendimento do período"), "autres_resultat": (14, "", "Imposto sobre o rendimento do período"),
    },
    "produits": (1, 2, 3, 9, 12),
}


def _detail(ca, variation, immobilisee, autres_produits, achats, services, personnel, amort, autres_charges, fin_plus, fin_moins, impot,
            autres_impots):
    """Postes du détail par compte, dans l'ordre usuel d'un compte de résultat par nature."""
    return {
        "chiffre_affaires": (1, "", ca), "variation_en_cours": (2, "", variation), "production_immobilisee": (3, "", immobilisee),
        "autres_produits_exploitation": (4, "", autres_produits), "produits_non_recurrents_exploitation": (4, "", autres_produits),
        "approvisionnements": (5, "", achats), "services": (6, "", services), "remunerations": (7, "", personnel),
        "amortissements": (8, "", amort), "reductions_valeur": (9, "", autres_charges), "provisions_rc": (9, "", autres_charges),
        "autres_charges_exploitation": (9, "", autres_charges), "charges_non_recurrentes_exploitation": (9, "", autres_charges),
        "produits_financiers": (10, "", fin_plus), "charges_financieres": (11, "", fin_moins), "impots": (12, "", impot),
        "autres_resultat": (13, "", autres_impots),
    }


AUTRES_PRODUITS = "+R.autres_produits_exploitation +R.produits_non_recurrents_exploitation"
CHARGES_DIVERSES = "-R.reductions_valeur -R.provisions_rc -R.autres_charges_exploitation -R.charges_non_recurrentes_exploitation"
MARGE = f"{PRODUITS} -R.approvisionnements -R.services"
COURTES = f"+P.dettes_echeant +P.dettes_financieres +P.acomptes_recus +P.dettes_commerciales {AUTRES_DETTES}"
CIRCULANT = f"+A.stocks {CREANCES} +A.regul_actif +A.placements +A.disponible"

DK = {
    "norme": "ÅRL",
    "actif": [
        ("", "ANLÆGSAKTIVER", ACTIF_IMMO, 0, True, False),
        ("", "Immaterielle anlægsaktiver", INCORP, 1, False, False),
        ("", "Materielle anlægsaktiver", IMMO_CORP, 1, False, False),
        ("", "Grunde og bygninger", "+A.terrains_constructions", 2, False, True),
        ("", "Produktionsanlæg og maskiner", "+A.installations", 2, False, True),
        ("", "Andre anlæg, driftsmateriel og inventar", AUTRES_IMMO, 2, False, True),
        ("", "Materielle anlægsaktiver under udførelse og forudbetalinger", "+A.en_cours", 2, False, True),
        ("", "Finansielle anlægsaktiver", "+A.immo_financieres", 1, False, False),
        ("", "OMSÆTNINGSAKTIVER", CIRCULANT, 0, True, False),
        ("", "Varebeholdninger", "+A.stocks", 1, False, False),
        ("", "Tilgodehavender", f"{CREANCES} +A.regul_actif", 1, False, False),
        ("", "Tilgodehavender fra salg og tjenesteydelser", "+A.creances_commerciales +A.creances_plus_un_an", 2, False, True),
        ("", "Andre tilgodehavender", "+A.autres_creances", 2, False, True),
        ("", "Periodeafgrænsningsposter", "+A.regul_actif", 2, False, True),
        ("", "Værdipapirer og kapitalandele", "+A.placements", 1, False, False),
        ("", "Likvide beholdninger", "+A.disponible", 1, False, False),
        ("", "AKTIVER I ALT", TOTAL_ACTIF, 0, True, False),
    ],
    "passif": [
        ("", "EGENKAPITAL", FONDS_PROPRES, 0, True, False),
        ("", "Virksomhedskapital", "+P.capital", 1, False, False),
        ("", "Reserve for opskrivninger", "+P.plus_values_reevaluation", 1, False, False),
        ("", "Andre reserver", "+P.reserves", 1, False, False),
        ("", "Overført overskud eller underskud", "+P.resultat_reporte", 1, False, False),
        ("", "Årets resultat", "+P.resultat_exercice", 1, False, False),
        ("", "HENSATTE FORPLIGTELSER", "+P.provisions", 0, True, False),
        ("", "GÆLDSFORPLIGTELSER", f"+P.dettes_plus_un_an {COURTES} +P.regul_passif +P.subsides", 0, True, False),
        ("", "Langfristede gældsforpligtelser", "+P.dettes_plus_un_an", 1, False, False),
        ("", "Kortfristede gældsforpligtelser", f"{COURTES} +P.regul_passif +P.subsides", 1, False, False),
        ("", "Gæld til kreditinstitutter", "+P.dettes_echeant +P.dettes_financieres", 2, False, True),
        ("", "Modtagne forudbetalinger fra kunder", "+P.acomptes_recus", 2, False, True),
        ("", "Leverandører af varer og tjenesteydelser", "+P.dettes_commerciales", 2, False, True),
        ("", "Anden gæld, herunder skyldige skatter og skyldige bidrag til social sikring", AUTRES_DETTES, 2, False, True),
        ("", "Periodeafgrænsningsposter (herunder tilskud)", "+P.regul_passif +P.subsides", 2, False, True),
        ("", "PASSIVER I ALT", TOTAL_PASSIF, 0, True, False),
    ],
    "resultats": [
        ("", "Nettoomsætning", "+R.chiffre_affaires", 1, False, True),
        ("", "Ændring i lagre af færdigvarer og varer under fremstilling", "+R.variation_en_cours", 1, False, True),
        ("", "Arbejde udført for egen regning og opført under aktiver", "+R.production_immobilisee", 1, False, True),
        ("", "Andre driftsindtægter", AUTRES_PRODUITS, 1, False, True),
        ("", "Omkostninger til råvarer, hjælpematerialer og handelsvarer", "-R.approvisionnements", 1, False, True),
        ("", "Andre eksterne omkostninger", "-R.services", 1, False, True),
        ("", "Bruttofortjeneste (bruttotab)", MARGE, 0, True, False),
        ("", "Personaleomkostninger", "-R.remunerations", 1, False, False),
        ("", "Lønninger", "-R.remunerations +S", 2, False, True),
        ("", "Omkostninger til social sikring og pensioner", "-S", 2, False, True),
        ("", "Af- og nedskrivninger af materielle og immaterielle anlægsaktiver", "-R.amortissements", 1, False, False),
        ("", "Andre driftsomkostninger", CHARGES_DIVERSES, 1, False, False),
        ("", "Resultat før finansielle poster", EXPLOITATION, 0, True, False),
        ("", "Andre finansielle indtægter", "+R.produits_financiers", 1, False, False),
        ("", "Øvrige finansielle omkostninger", "-R.charges_financieres", 1, False, False),
        ("", "Resultat før skat", AVANT_IMPOTS, 0, True, False),
        ("", "Skat af årets resultat", "-R.impots", 1, False, False),
        ("", "Andre skatter", "-R.autres_resultat", 1, False, False),
        ("", "Årets resultat", "+T.exercice", 0, True, False),
    ],
    "detail": _detail("Nettoomsætning", "Ændring i lagre", "Arbejde udført for egen regning", "Andre driftsindtægter",
                      "Omkostninger til råvarer, hjælpematerialer og handelsvarer", "Andre eksterne omkostninger", "Personaleomkostninger",
                      "Af- og nedskrivninger", "Andre driftsomkostninger", "Andre finansielle indtægter", "Øvrige finansielle omkostninger",
                      "Skat af årets resultat", "Andre skatter"),
    "produits": (1, 2, 3, 4, 10),
}

SE = {
    "norme": "ÅRL (SE)",
    "actif": [
        ("", "ANLÄGGNINGSTILLGÅNGAR", f"{ACTIF_IMMO} +A.creances_plus_un_an", 0, True, False),
        ("", "Immateriella anläggningstillgångar", INCORP, 1, False, False),
        ("", "Materiella anläggningstillgångar", IMMO_CORP, 1, False, False),
        ("", "Byggnader och mark", "+A.terrains_constructions", 2, False, True),
        ("", "Maskiner och andra tekniska anläggningar", "+A.installations", 2, False, True),
        ("", "Inventarier, verktyg och installationer", AUTRES_IMMO, 2, False, True),
        ("", "Pågående nyanläggningar och förskott", "+A.en_cours", 2, False, True),
        ("", "Finansiella anläggningstillgångar", "+A.immo_financieres +A.creances_plus_un_an", 1, False, False),
        ("", "OMSÄTTNINGSTILLGÅNGAR", "+A.stocks +A.creances_commerciales +A.autres_creances +A.regul_actif +A.placements +A.disponible",
         0, True, False),
        ("", "Varulager m.m.", "+A.stocks", 1, False, False),
        ("", "Kortfristiga fordringar", "+A.creances_commerciales +A.autres_creances +A.regul_actif", 1, False, False),
        ("", "Kundfordringar", "+A.creances_commerciales", 2, False, True),
        ("", "Övriga fordringar", "+A.autres_creances", 2, False, True),
        ("", "Förutbetalda kostnader och upplupna intäkter", "+A.regul_actif", 2, False, True),
        ("", "Kortfristiga placeringar", "+A.placements", 1, False, False),
        ("", "Kassa och bank", "+A.disponible", 1, False, False),
        ("", "SUMMA TILLGÅNGAR", TOTAL_ACTIF, 0, True, False),
    ],
    "passif": [
        ("", "EGET KAPITAL", FONDS_PROPRES, 0, True, False),
        ("", "Bundet eget kapital", "+P.capital +P.plus_values_reevaluation +P.reserves", 1, False, False),
        ("", "Aktiekapital", "+P.capital", 2, False, True),
        ("", "Uppskrivningsfond", "+P.plus_values_reevaluation", 2, False, True),
        ("", "Reservfond", "+P.reserves", 2, False, True),
        ("", "Fritt eget kapital", "+P.resultat_reporte +P.resultat_exercice", 1, False, False),
        ("", "Balanserat resultat", "+P.resultat_reporte", 2, False, False),
        ("", "Årets resultat", "+P.resultat_exercice", 2, False, False),
        ("", "AVSÄTTNINGAR", "+P.provisions", 0, True, False),
        ("", "LÅNGFRISTIGA SKULDER", "+P.dettes_plus_un_an", 0, True, False),
        ("", "KORTFRISTIGA SKULDER", f"{COURTES} +P.regul_passif +P.subsides", 0, True, False),
        ("", "Skulder till kreditinstitut", "+P.dettes_echeant +P.dettes_financieres", 1, False, True),
        ("", "Förskott från kunder", "+P.acomptes_recus", 1, False, True),
        ("", "Leverantörsskulder", "+P.dettes_commerciales", 1, False, True),
        ("", "Skatteskulder och moms", "+P.dettes_impots", 1, False, True),
        ("", "Övriga skulder", "+P.dettes_remunerations +P.autres_dettes", 1, False, True),
        ("", "Upplupna kostnader och förutbetalda intäkter", "+P.regul_passif +P.subsides", 1, False, True),
        ("", "SUMMA EGET KAPITAL OCH SKULDER", TOTAL_PASSIF, 0, True, False),
    ],
    "resultats": [
        ("", "Nettoomsättning", "+R.chiffre_affaires", 1, False, True),
        ("", "Förändring av lager av produkter i arbete och färdiga varor", "+R.variation_en_cours", 1, False, True),
        ("", "Aktiverat arbete för egen räkning", "+R.production_immobilisee", 1, False, True),
        ("", "Övriga rörelseintäkter", AUTRES_PRODUITS, 1, False, True),
        ("", "Råvaror, förnödenheter och handelsvaror", "-R.approvisionnements", 1, False, True),
        ("", "Övriga externa kostnader", "-R.services", 1, False, True),
        ("", "Bruttoresultat", MARGE, 0, True, False),
        ("", "Personalkostnader", "-R.remunerations", 1, False, False),
        ("", "Löner och andra ersättningar", "-R.remunerations +S", 2, False, True),
        ("", "Sociala kostnader", "-S", 2, False, True),
        ("", "Av- och nedskrivningar av anläggningstillgångar", "-R.amortissements", 1, False, False),
        ("", "Övriga rörelsekostnader", CHARGES_DIVERSES, 1, False, False),
        ("", "Rörelseresultat", EXPLOITATION, 0, True, False),
        ("", "Övriga ränteintäkter och liknande resultatposter", "+R.produits_financiers", 1, False, False),
        ("", "Räntekostnader och liknande resultatposter", "-R.charges_financieres", 1, False, False),
        ("", "Resultat efter finansiella poster", AVANT_IMPOTS, 0, True, False),
        ("", "Skatt på årets resultat", "-R.impots", 1, False, False),
        ("", "Övriga skatter", "-R.autres_resultat", 1, False, False),
        ("", "Årets resultat", "+T.exercice", 0, True, False),
    ],
    "detail": _detail("Nettoomsättning", "Förändring av lager", "Aktiverat arbete för egen räkning", "Övriga rörelseintäkter",
                      "Råvaror, förnödenheter och handelsvaror", "Övriga externa kostnader", "Personalkostnader", "Av- och nedskrivningar",
                      "Övriga rörelsekostnader", "Övriga ränteintäkter", "Räntekostnader", "Skatt på årets resultat", "Övriga skatter"),
    "produits": (1, 2, 3, 4, 10),
}

FI = {
    "norme": "KPA",
    "actif": [
        ("", "PYSYVÄT VASTAAVAT", ACTIF_IMMO, 0, True, False),
        ("", "Aineettomat hyödykkeet", INCORP, 1, False, False),
        ("", "Aineelliset hyödykkeet", IMMO_CORP, 1, False, False),
        ("", "Maa- ja vesialueet, rakennukset ja rakennelmat", "+A.terrains_constructions", 2, False, True),
        ("", "Koneet ja kalusto", f"+A.installations {AUTRES_IMMO}", 2, False, True),
        ("", "Ennakkomaksut ja keskeneräiset hankinnat", "+A.en_cours", 2, False, True),
        ("", "Sijoitukset", "+A.immo_financieres", 1, False, False),
        ("", "VAIHTUVAT VASTAAVAT", CIRCULANT, 0, True, False),
        ("", "Vaihto-omaisuus", "+A.stocks", 1, False, False),
        ("", "Saamiset", f"{CREANCES} +A.regul_actif", 1, False, False),
        ("", "Pitkäaikaiset saamiset", "+A.creances_plus_un_an", 2, False, True),
        ("", "Myyntisaamiset", "+A.creances_commerciales", 2, False, True),
        ("", "Muut saamiset", "+A.autres_creances", 2, False, True),
        ("", "Siirtosaamiset", "+A.regul_actif", 2, False, True),
        ("", "Rahoitusarvopaperit", "+A.placements", 1, False, False),
        ("", "Rahat ja pankkisaamiset", "+A.disponible", 1, False, False),
        ("", "VASTAAVAA YHTEENSÄ", TOTAL_ACTIF, 0, True, False),
    ],
    "passif": [
        ("", "OMA PÄÄOMA", FONDS_PROPRES, 0, True, False),
        ("", "Osakepääoma", "+P.capital", 1, False, False),
        ("", "Arvonkorotusrahasto", "+P.plus_values_reevaluation", 1, False, False),
        ("", "Muut rahastot", "+P.reserves", 1, False, False),
        ("", "Edellisten tilikausien voitto (tappio)", "+P.resultat_reporte", 1, False, False),
        ("", "Tilikauden voitto (tappio)", "+P.resultat_exercice", 1, False, False),
        ("", "PAKOLLISET VARAUKSET", "+P.provisions", 0, True, False),
        ("", "VIERAS PÄÄOMA", f"+P.dettes_plus_un_an {COURTES} +P.regul_passif +P.subsides", 0, True, False),
        ("", "Pitkäaikainen vieras pääoma", "+P.dettes_plus_un_an", 1, False, False),
        ("", "Lyhytaikainen vieras pääoma", f"{COURTES} +P.regul_passif +P.subsides", 1, False, False),
        ("", "Lainat rahoituslaitoksilta", "+P.dettes_echeant +P.dettes_financieres", 2, False, True),
        ("", "Saadut ennakot", "+P.acomptes_recus", 2, False, True),
        ("", "Ostovelat", "+P.dettes_commerciales", 2, False, True),
        ("", "Muut velat", AUTRES_DETTES, 2, False, True),
        ("", "Siirtovelat", "+P.regul_passif +P.subsides", 2, False, True),
        ("", "VASTATTAVAA YHTEENSÄ", TOTAL_PASSIF, 0, True, False),
    ],
    "resultats": [
        ("", "LIIKEVAIHTO", "+R.chiffre_affaires", 0, True, False),
        ("", "Valmiiden ja keskeneräisten tuotteiden varastojen muutos", "+R.variation_en_cours", 1, False, False),
        ("", "Valmistus omaan käyttöön", "+R.production_immobilisee", 1, False, False),
        ("", "Liiketoiminnan muut tuotot", AUTRES_PRODUITS, 1, False, False),
        ("", "Materiaalit ja palvelut", "-R.approvisionnements", 1, False, False),
        ("", "Henkilöstökulut", "-R.remunerations", 1, False, False),
        ("", "Palkat ja palkkiot", "-R.remunerations +S", 2, False, True),
        ("", "Henkilösivukulut", "-S", 2, False, True),
        ("", "Poistot ja arvonalentumiset", "-R.amortissements", 1, False, False),
        ("", "Liiketoiminnan muut kulut", AUTRES_CHARGES, 1, False, False),
        ("", "LIIKEVOITTO (-TAPPIO)", EXPLOITATION, 0, True, False),
        ("", "Muut korko- ja rahoitustuotot", "+R.produits_financiers", 1, False, False),
        ("", "Korkokulut ja muut rahoituskulut", "-R.charges_financieres", 1, False, False),
        ("", "VOITTO (TAPPIO) ENNEN TILINPÄÄTÖSSIIRTOJA JA VEROJA", AVANT_IMPOTS, 0, True, False),
        ("", "Tuloverot", "-R.impots", 1, False, False),
        ("", "Muut välittömät verot", "-R.autres_resultat", 1, False, False),
        ("", "TILIKAUDEN VOITTO (TAPPIO)", "+T.exercice", 0, True, False),
    ],
    "detail": _detail("Liikevaihto", "Varastojen muutos", "Valmistus omaan käyttöön", "Liiketoiminnan muut tuotot", "Materiaalit ja palvelut",
                      "Liiketoiminnan muut kulut (ulkopuoliset palvelut)", "Henkilöstökulut", "Poistot ja arvonalentumiset",
                      "Liiketoiminnan muut kulut", "Muut korko- ja rahoitustuotot", "Korkokulut ja muut rahoituskulut", "Tuloverot",
                      "Muut välittömät verot"),
    "produits": (1, 2, 3, 4, 10),
}

IE_ACTIF_CIRCULANT = f"+A.stocks {CREANCES} +A.regul_actif +A.placements +A.disponible"
IE_NET_COURANT = (f"{IE_ACTIF_CIRCULANT} " + COURTES.replace("+P.", "-P."))
IE = {
    "norme": "CA2014",
    "actif": [
        ("", "Fixed assets", ACTIF_IMMO, 0, True, False),
        ("", "Intangible assets", INCORP, 1, False, False),
        ("", "Tangible assets", IMMO_CORP, 1, False, False),
        ("", "Land and buildings", "+A.terrains_constructions", 2, False, True),
        ("", "Plant and machinery", "+A.installations", 2, False, True),
        ("", "Fixtures, fittings, tools, equipment and motor vehicles", AUTRES_IMMO, 2, False, True),
        ("", "Payments on account and assets in course of construction", "+A.en_cours", 2, False, True),
        ("", "Financial assets", "+A.immo_financieres", 1, False, False),
        ("", "Current assets", IE_ACTIF_CIRCULANT, 0, True, False),
        ("", "Stocks", "+A.stocks", 1, False, False),
        ("", "Debtors", f"{CREANCES} +A.regul_actif", 1, False, False),
        ("", "Trade debtors", "+A.creances_commerciales +A.creances_plus_un_an", 2, False, True),
        ("", "Other debtors", "+A.autres_creances", 2, False, True),
        ("", "Prepayments and accrued income", "+A.regul_actif", 2, False, True),
        ("", "Investments", "+A.placements", 1, False, False),
        ("", "Cash at bank and in hand", "+A.disponible", 1, False, False),
        ("", "Total assets", TOTAL_ACTIF, 0, True, False),
    ],
    "passif": [
        ("", "Creditors: amounts falling due within one year", COURTES, 0, True, False),
        ("", "Bank loans and overdrafts", "+P.dettes_echeant +P.dettes_financieres", 1, False, True),
        ("", "Payments received on account", "+P.acomptes_recus", 1, False, True),
        ("", "Trade creditors", "+P.dettes_commerciales", 1, False, True),
        ("", "Other creditors including tax and social insurance", AUTRES_DETTES, 1, False, True),
        ("", "Net current assets (liabilities)", IE_NET_COURANT, 0, True, False),
        ("", "Total assets less current liabilities", f"{ACTIF_IMMO} {IE_NET_COURANT}", 0, True, False),
        ("", "Creditors: amounts falling due after more than one year", "+P.dettes_plus_un_an", 0, False, False),
        ("", "Provisions for liabilities", "+P.provisions", 0, False, False),
        ("", "Accruals and deferred income (including government grants)", "+P.regul_passif +P.subsides", 0, False, False),
        ("", "Net assets", f"{ACTIF_IMMO} {IE_NET_COURANT} -P.dettes_plus_un_an -P.provisions -P.regul_passif -P.subsides", 0, True, False),
        ("", "Called up share capital presented as equity", "+P.capital", 1, False, False),
        ("", "Revaluation reserve", "+P.plus_values_reevaluation", 1, False, False),
        ("", "Other reserves", "+P.reserves", 1, False, False),
        ("", "Profit and loss account", "+P.resultat_reporte +P.resultat_exercice", 1, False, False),
        ("", "Capital and reserves", FONDS_PROPRES, 0, True, False),
    ],
    "resultats": [
        ("", "Turnover", "+R.chiffre_affaires", 1, False, True),
        ("", "Variation in stocks of finished goods and in work in progress", "+R.variation_en_cours", 1, False, True),
        ("", "Own work capitalised", "+R.production_immobilisee", 1, False, True),
        ("", "Other operating income", AUTRES_PRODUITS, 1, False, True),
        ("", "Raw materials and consumables", "-R.approvisionnements", 1, False, True),
        ("", "Other external charges", "-R.services", 1, False, True),
        ("", "Gross profit or loss", MARGE, 0, True, False),
        ("", "Staff costs", "-R.remunerations", 1, False, False),
        ("", "Wages and salaries", "-R.remunerations +S", 2, False, True),
        ("", "Social insurance and pension costs", "-S", 2, False, True),
        ("", "Depreciation and other amounts written off fixed assets", "-R.amortissements", 1, False, False),
        ("", "Other operating charges", CHARGES_DIVERSES, 1, False, False),
        ("", "Operating profit (loss)", EXPLOITATION, 0, True, False),
        ("", "Other interest receivable and similar income", "+R.produits_financiers", 1, False, False),
        ("", "Interest payable and similar expenses", "-R.charges_financieres", 1, False, False),
        ("", "Profit (loss) before taxation", AVANT_IMPOTS, 0, True, False),
        ("", "Tax on profit (loss)", "-R.impots", 1, False, False),
        ("", "Other taxes", "-R.autres_resultat", 1, False, False),
        ("", "Profit (loss) for the financial year", "+T.exercice", 0, True, False),
    ],
    "detail": _detail("Turnover", "Variation in stocks", "Own work capitalised", "Other operating income", "Raw materials and consumables",
                      "Other external charges", "Staff costs", "Depreciation", "Other operating charges", "Interest receivable",
                      "Interest payable", "Tax on profit (loss)", "Other taxes"),
    "produits": (1, 2, 3, 4, 10),
}


CREANCES_COURTES = "+A.creances_commerciales +A.creances_plus_un_an"
CLES_MODELE = (
    "immo incorp corp terrains machines en_cours financ circulant stocks creances clients autres_creances placements cash regul_a total_a "
    "fp capital reeval reserves reporte exercice prov dettes dettes_lt dettes_ct banques acomptes fourn autres_dettes regul_p total_p "
    "ca variation immobilisee autres_prod achats services personnel salaires sociales amort autres_charges exploitation fin_plus fin_moins "
    "avant impot autres_impots net").split()


def _modele(norme, textes):
    """Modèle usuel d'Europe centrale : régularisations à part, dettes à long puis à court terme, charges par nature."""
    L = dict(zip(CLES_MODELE, textes, strict=True))
    return {
        "norme": norme,
        "actif": [(L[k][0], L[k][1], f, niv, niv == 0, det) for k, f, niv, det in (
            ("immo", ACTIF_IMMO, 0, False), ("incorp", INCORP, 1, False), ("corp", IMMO_CORP, 1, False),
            ("terrains", "+A.terrains_constructions", 2, True), ("machines", f"+A.installations {AUTRES_IMMO}", 2, True),
            ("en_cours", "+A.en_cours", 2, True), ("financ", "+A.immo_financieres", 1, False),
            ("circulant", f"+A.stocks {CREANCES} +A.placements +A.disponible", 0, False), ("stocks", "+A.stocks", 1, False),
            ("creances", CREANCES, 1, False), ("clients", CREANCES_COURTES, 2, True), ("autres_creances", "+A.autres_creances", 2, True),
            ("placements", "+A.placements", 1, False), ("cash", "+A.disponible", 1, False), ("regul_a", "+A.regul_actif", 0, False),
            ("total_a", TOTAL_ACTIF, 0, False))],
        "passif": [(L[k][0], L[k][1], f, niv, niv == 0, det) for k, f, niv, det in (
            ("fp", FONDS_PROPRES, 0, False), ("capital", "+P.capital", 1, False), ("reeval", "+P.plus_values_reevaluation", 1, False),
            ("reserves", "+P.reserves", 1, False), ("reporte", "+P.resultat_reporte", 1, False), ("exercice", "+P.resultat_exercice", 1, False),
            ("prov", "+P.provisions", 0, False), ("dettes", DETTES, 0, False), ("dettes_lt", "+P.dettes_plus_un_an", 1, False),
            ("dettes_ct", COURTES, 1, False), ("banques", "+P.dettes_echeant +P.dettes_financieres", 2, True),
            ("acomptes", "+P.acomptes_recus", 2, True), ("fourn", "+P.dettes_commerciales", 2, True), ("autres_dettes", AUTRES_DETTES, 2, True),
            ("regul_p", "+P.regul_passif +P.subsides", 0, False), ("total_p", TOTAL_PASSIF, 0, False))],
        "resultats": [(L[k][0], L[k][1], f, niv, niv == 0, det) for k, f, niv, det in (
            ("ca", "+R.chiffre_affaires", 1, False), ("variation", "+R.variation_en_cours", 1, False),
            ("immobilisee", "+R.production_immobilisee", 1, False), ("autres_prod", AUTRES_PRODUITS, 1, False),
            ("achats", "-R.approvisionnements", 1, False), ("services", "-R.services", 1, False), ("personnel", "-R.remunerations", 1, False),
            ("salaires", "-R.remunerations +S", 2, True), ("sociales", "-S", 2, True), ("amort", "-R.amortissements", 1, False),
            ("autres_charges", CHARGES_DIVERSES, 1, False), ("exploitation", EXPLOITATION, 0, False), ("fin_plus", "+R.produits_financiers", 1, False),
            ("fin_moins", "-R.charges_financieres", 1, False), ("avant", AVANT_IMPOTS, 0, False), ("impot", "-R.impots", 1, False),
            ("autres_impots", "-R.autres_resultat", 1, False), ("net", "+T.exercice", 0, False))],
        "detail": _detail(*(L[k][1] for k in ("ca", "variation", "immobilisee", "autres_prod", "achats", "services", "personnel", "amort",
                                              "autres_charges", "fin_plus", "fin_moins", "impot", "autres_impots"))),
        "produits": (1, 2, 3, 4, 10),
    }


PL = _modele("UoR", [
    ("A.", "AKTYWA TRWAŁE"), ("I.", "Wartości niematerialne i prawne"), ("II.", "Rzeczowe aktywa trwałe"), ("", "Grunty, budynki i budowle"),
    ("", "Urządzenia techniczne, środki transportu i inne środki trwałe"), ("", "Środki trwałe w budowie i zaliczki"),
    ("IV.", "Inwestycje długoterminowe"), ("B.", "AKTYWA OBROTOWE"), ("I.", "Zapasy"), ("II.", "Należności"),
    ("", "Należności z tytułu dostaw i usług"), ("", "Pozostałe należności"), ("III.", "Inwestycje krótkoterminowe – aktywa finansowe"),
    ("III.", "Inwestycje krótkoterminowe – środki pieniężne"), ("", "Krótkoterminowe rozliczenia międzyokresowe"), ("", "AKTYWA RAZEM"),
    ("A.", "KAPITAŁ (FUNDUSZ) WŁASNY"), ("I.", "Kapitał podstawowy"), ("III.", "Kapitał z aktualizacji wyceny"),
    ("II.", "Kapitał zapasowy i rezerwowy"), ("V.", "Zysk (strata) z lat ubiegłych"), ("VI.", "Zysk (strata) netto"),
    ("B.I", "REZERWY NA ZOBOWIĄZANIA"), ("B.", "ZOBOWIĄZANIA"), ("B.II", "Zobowiązania długoterminowe"), ("B.III", "Zobowiązania krótkoterminowe"),
    ("", "Kredyty i pożyczki"), ("", "Zaliczki otrzymane na dostawy i usługi"), ("", "Zobowiązania z tytułu dostaw i usług"),
    ("", "Podatki, ubezpieczenia społeczne, wynagrodzenia i inne"), ("B.IV", "ROZLICZENIA MIĘDZYOKRESOWE"), ("", "PASYWA RAZEM"),
    ("A.", "Przychody netto ze sprzedaży"), ("", "Zmiana stanu produktów"), ("", "Koszt wytworzenia produktów na własne potrzeby"),
    ("D.", "Pozostałe przychody operacyjne"), ("B.", "Wartość sprzedanych towarów i materiałów"),
    ("B.", "Zużycie materiałów i energii, usługi obce i pozostałe koszty"), ("B.", "Wynagrodzenia i świadczenia na rzecz pracowników"),
    ("", "Wynagrodzenia"), ("", "Ubezpieczenia społeczne i inne świadczenia"), ("B.", "Amortyzacja"), ("E.", "Pozostałe koszty operacyjne"),
    ("F.", "Zysk (strata) z działalności operacyjnej"), ("G.", "Przychody finansowe"), ("H.", "Koszty finansowe"),
    ("I.", "Zysk (strata) brutto"), ("J.", "Podatek dochodowy"), ("K.", "Pozostałe obowiązkowe zmniejszenia zysku"), ("L.", "Zysk (strata) netto")])
CZ = _modele("VYHL500", [
    ("B.", "STÁLÁ AKTIVA"), ("B.I.", "Dlouhodobý nehmotný majetek"), ("B.II.", "Dlouhodobý hmotný majetek"), ("", "Pozemky a stavby"),
    ("", "Hmotné movité věci a jejich soubory"), ("", "Poskytnuté zálohy a nedokončený dlouhodobý hmotný majetek"),
    ("B.III.", "Dlouhodobý finanční majetek"), ("C.", "OBĚŽNÁ AKTIVA"), ("C.I.", "Zásoby"), ("C.II.", "Pohledávky"),
    ("", "Pohledávky z obchodních vztahů"), ("", "Pohledávky – ostatní"), ("C.III.", "Krátkodobý finanční majetek"),
    ("C.IV.", "Peněžní prostředky"), ("D.", "ČASOVÉ ROZLIŠENÍ AKTIV"), ("", "AKTIVA CELKEM"),
    ("A.", "VLASTNÍ KAPITÁL"), ("A.I.", "Základní kapitál"), ("A.II.", "Ážio a kapitálové fondy"), ("A.III.", "Fondy ze zisku"),
    ("A.IV.", "Výsledek hospodaření minulých let"), ("A.V.", "Výsledek hospodaření běžného účetního období"), ("B.", "REZERVY"), ("C.", "ZÁVAZKY"),
    ("C.I.", "Dlouhodobé závazky"), ("C.II.", "Krátkodobé závazky"), ("", "Závazky k úvěrovým institucím"), ("", "Krátkodobé přijaté zálohy"),
    ("", "Závazky z obchodních vztahů"), ("", "Závazky ostatní"), ("D.", "ČASOVÉ ROZLIŠENÍ PASIV"), ("", "PASIVA CELKEM"),
    ("I.–II.", "Tržby z prodeje výrobků, služeb a zboží"), ("B.", "Změna stavu zásob vlastní činnosti"), ("C.", "Aktivace"),
    ("III.", "Ostatní provozní výnosy"), ("A.1.", "Náklady vynaložené na prodané zboží"), ("A.2.–3.", "Spotřeba materiálu a energie, služby"),
    ("D.", "Osobní náklady"), ("D.1.", "Mzdové náklady"), ("D.2.", "Náklady na sociální zabezpečení, zdravotní pojištění a ostatní náklady"),
    ("E.", "Úpravy hodnot v provozní oblasti"), ("F.", "Ostatní provozní náklady"), ("*", "Provozní výsledek hospodaření"),
    ("VI.–VII.", "Výnosové úroky a ostatní finanční výnosy"), ("J.–K.", "Nákladové úroky a ostatní finanční náklady"),
    ("**", "Výsledek hospodaření před zdaněním"), ("L.", "Daň z příjmů"), ("M.", "Převod podílu na výsledku hospodaření společníkům a ostatní"),
    ("***", "Výsledek hospodaření za účetní období")])
SK = _modele("UZ_SK", [
    ("A.", "NEOBEŽNÝ MAJETOK"), ("A.I.", "Dlhodobý nehmotný majetok"), ("A.II.", "Dlhodobý hmotný majetok"), ("", "Pozemky a stavby"),
    ("", "Samostatné hnuteľné veci a súbory hnuteľných vecí"), ("", "Obstarávaný dlhodobý hmotný majetok a preddavky"),
    ("A.III.", "Dlhodobý finančný majetok"), ("B.", "OBEŽNÝ MAJETOK"), ("B.I.", "Zásoby"), ("B.II.–III.", "Pohľadávky"),
    ("", "Pohľadávky z obchodného styku"), ("", "Iné pohľadávky"), ("B.IV.", "Krátkodobý finančný majetok"), ("B.V.", "Finančné účty"),
    ("C.", "ČASOVÉ ROZLÍŠENIE AKTÍV"), ("", "SPOLU MAJETOK"),
    ("A.", "VLASTNÉ IMANIE"), ("", "Základné imanie"), ("", "Oceňovacie rozdiely z precenenia"), ("", "Fondy zo zisku"),
    ("", "Výsledok hospodárenia minulých rokov"), ("", "Výsledok hospodárenia za účtovné obdobie"), ("", "REZERVY"), ("B.", "ZÁVÄZKY"),
    ("", "Dlhodobé záväzky a bankové úvery"), ("", "Krátkodobé záväzky"), ("", "Bežné bankové úvery"), ("", "Prijaté preddavky"),
    ("", "Záväzky z obchodného styku"), ("", "Daňové záväzky, sociálne poistenie, zamestnanci a iné"), ("C.", "ČASOVÉ ROZLÍŠENIE PASÍV"),
    ("", "SPOLU VLASTNÉ IMANIE A ZÁVÄZKY"),
    ("", "Tržby z predaja tovaru, výrobkov a služieb"), ("", "Zmeny stavu vnútroorganizačných zásob"), ("", "Aktivácia"),
    ("", "Ostatné výnosy z hospodárskej činnosti"), ("", "Náklady vynaložené na obstaranie predaného tovaru"),
    ("", "Spotreba materiálu, energie a služby"), ("", "Osobné náklady"), ("", "Mzdové náklady"), ("", "Náklady na sociálne poistenie"),
    ("", "Odpisy a opravné položky k dlhodobému majetku"), ("", "Ostatné náklady na hospodársku činnosť"),
    ("", "Výsledok hospodárenia z hospodárskej činnosti"), ("", "Výnosy z finančnej činnosti"), ("", "Náklady na finančnú činnosť"),
    ("", "Výsledok hospodárenia pred zdanením"), ("", "Daň z príjmov"), ("", "Prevod podielov a ostatné"),
    ("", "Výsledok hospodárenia po zdanení")])
HU = _modele("SZTV", [
    ("A)", "BEFEKTETETT ESZKÖZÖK"), ("I.", "Immateriális javak"), ("II.", "Tárgyi eszközök"), ("", "Ingatlanok és kapcsolódó vagyoni értékű jogok"),
    ("", "Műszaki és egyéb berendezések, gépek, járművek"), ("", "Beruházások, beruházásokra adott előlegek"),
    ("III.", "Befektetett pénzügyi eszközök"), ("B)", "FORGÓESZKÖZÖK"), ("I.", "Készletek"), ("II.", "Követelések"),
    ("", "Követelések áruszállításból és szolgáltatásból (vevők)"), ("", "Egyéb követelések"), ("III.", "Értékpapírok"), ("IV.", "Pénzeszközök"),
    ("C)", "AKTÍV IDŐBELI ELHATÁROLÁSOK"), ("", "ESZKÖZÖK ÖSSZESEN"),
    ("D)", "SAJÁT TŐKE"), ("I.", "Jegyzett tőke"), ("VI.", "Értékelési tartalék"), ("V.", "Tőketartalék és lekötött tartalék"),
    ("IV.", "Eredménytartalék"), ("VII.", "Adózott eredmény"), ("E)", "CÉLTARTALÉKOK"), ("F)", "KÖTELEZETTSÉGEK"),
    ("II.", "Hosszú lejáratú kötelezettségek"), ("III.", "Rövid lejáratú kötelezettségek"), ("", "Rövid lejáratú hitelek"),
    ("", "Vevőktől kapott előlegek"), ("", "Kötelezettségek áruszállításból és szolgáltatásból (szállítók)"),
    ("", "Egyéb rövid lejáratú kötelezettségek"), ("G)", "PASSZÍV IDŐBELI ELHATÁROLÁSOK"), ("", "FORRÁSOK ÖSSZESEN"),
    ("I.", "Értékesítés nettó árbevétele"), ("II.", "Saját termelésű készletek állományváltozása"), ("II.", "Saját előállítású eszközök aktivált értéke"),
    ("III.", "Egyéb bevételek"), ("IV.", "Eladott áruk beszerzési értéke"), ("IV.", "Anyagköltség és igénybe vett szolgáltatások értéke"),
    ("V.", "Személyi jellegű ráfordítások"), ("", "Bérköltség és egyéb kifizetések"), ("", "Bérjárulékok"), ("VI.", "Értékcsökkenési leírás"),
    ("VII.", "Egyéb ráfordítások"), ("A.", "ÜZEMI (ÜZLETI) TEVÉKENYSÉG EREDMÉNYE"), ("VIII.", "Pénzügyi műveletek bevételei"),
    ("IX.", "Pénzügyi műveletek ráfordításai"), ("C.", "ADÓZÁS ELŐTTI EREDMÉNY"), ("X.", "Adófizetési kötelezettség"), ("", "Egyéb adók"),
    ("D.", "ADÓZOTT EREDMÉNY")])
PAYS = {"AT": AT, "PT": PT, "DK": DK, "SE": SE, "FI": FI, "IE": IE, "PL": PL, "CZ": CZ, "SK": SK, "HU": HU}

PAYS["SI"] = _modele("ZGD1", [
    ("A.", "DOLGOROČNA SREDSTVA"), ("I.", "Neopredmetena sredstva"), ("II.", "Opredmetena osnovna sredstva"), ("", "Zemljišča in zgradbe"),
    ("", "Naprave, stroji in druga oprema"), ("", "Osnovna sredstva, ki se pridobivajo"), ("IV.", "Dolgoročne finančne naložbe"),
    ("B.", "KRATKOROČNA SREDSTVA"), ("", "Zaloge"), ("", "Poslovne terjatve"), ("", "Poslovne terjatve do kupcev"),
    ("", "Poslovne terjatve do drugih"), ("", "Kratkoročne finančne naložbe"), ("", "Denarna sredstva"),
    ("C.", "KRATKOROČNE AKTIVNE ČASOVNE RAZMEJITVE"), ("", "SREDSTVA SKUPAJ"),
    ("A.", "KAPITAL"), ("I.", "Vpoklicani kapital"), ("", "Rezerve, nastale zaradi vrednotenja po pošteni vrednosti"), ("III.", "Rezerve iz dobička"),
    ("", "Preneseni čisti poslovni izid"), ("", "Čisti poslovni izid poslovnega leta"), ("B.", "REZERVACIJE"), ("", "OBVEZNOSTI"),
    ("", "Dolgoročne obveznosti"), ("", "Kratkoročne obveznosti"), ("", "Kratkoročne finančne obveznosti"), ("", "Prejeti predujmi"),
    ("", "Poslovne obveznosti do dobaviteljev"), ("", "Druge kratkoročne obveznosti"), ("", "PASIVNE ČASOVNE RAZMEJITVE"),
    ("", "OBVEZNOSTI DO VIROV SREDSTEV SKUPAJ"),
    ("1.", "Čisti prihodki od prodaje"), ("2.", "Sprememba vrednosti zalog proizvodov in nedokončane proizvodnje"),
    ("3.", "Usredstveni lastni proizvodi in lastne storitve"), ("4.", "Drugi poslovni prihodki"),
    ("5.", "Nabavna vrednost prodanega blaga in materiala"), ("5.", "Stroški porabljenega materiala in storitev"), ("6.", "Stroški dela"),
    ("", "Stroški plač"), ("", "Stroški socialnih zavarovanj"), ("7.", "Odpisi vrednosti"), ("8.", "Drugi poslovni odhodki"),
    ("", "Poslovni izid iz poslovanja"), ("", "Finančni prihodki"), ("", "Finančni odhodki"), ("", "Poslovni izid pred davki"),
    ("", "Davek iz dobička"), ("", "Drugi davki"), ("", "Čisti poslovni izid obračunskega obdobja")])
PAYS["HR"] = _modele("GFI_HR", [
    ("B)", "DUGOTRAJNA IMOVINA"), ("I.", "Nematerijalna imovina"), ("II.", "Materijalna imovina"), ("", "Zemljište i građevinski objekti"),
    ("", "Postrojenja, oprema, alati i transportna imovina"), ("", "Materijalna imovina u pripremi i predujmovi"),
    ("III.", "Dugotrajna financijska imovina"), ("C)", "KRATKOTRAJNA IMOVINA"), ("I.", "Zalihe"), ("II.", "Potraživanja"),
    ("", "Potraživanja od kupaca"), ("", "Ostala potraživanja"), ("III.", "Kratkotrajna financijska imovina"), ("IV.", "Novac u banci i blagajni"),
    ("D)", "PLAĆENI TROŠKOVI BUDUĆEG RAZDOBLJA I OBRAČUNATI PRIHODI"), ("E)", "UKUPNO AKTIVA"),
    ("A)", "KAPITAL I REZERVE"), ("I.", "Temeljni (upisani) kapital"), ("", "Revalorizacijske rezerve"), ("III.", "Rezerve iz dobiti"),
    ("", "Zadržana dobit ili preneseni gubitak"), ("", "Dobit ili gubitak poslovne godine"), ("B)", "REZERVIRANJA"), ("", "OBVEZE"),
    ("C)", "Dugoročne obveze"), ("D)", "Kratkoročne obveze"), ("", "Obveze prema bankama i drugim financijskim institucijama"),
    ("", "Obveze za predujmove"), ("", "Obveze prema dobavljačima"), ("", "Obveze za poreze, doprinose, zaposlenike i ostale obveze"),
    ("E)", "ODGOĐENO PLAĆANJE TROŠKOVA I PRIHOD BUDUĆEGA RAZDOBLJA"), ("F)", "UKUPNO PASIVA"),
    ("I.", "Prihodi od prodaje"), ("", "Promjene vrijednosti zaliha"), ("", "Prihodi na temelju upotrebe vlastitih proizvoda, robe i usluga"),
    ("", "Ostali poslovni prihodi"), ("", "Troškovi prodane robe"), ("", "Troškovi sirovina i materijala i ostali vanjski troškovi"),
    ("", "Troškovi osoblja"), ("", "Plaće"), ("", "Doprinosi na plaće"), ("", "Amortizacija"), ("", "Ostali troškovi i poslovni rashodi"),
    ("", "Dobit ili gubitak iz poslovanja"), ("III.", "Financijski prihodi"), ("IV.", "Financijski rashodi"),
    ("", "Dobit ili gubitak prije oporezivanja"), ("", "Porez na dobit"), ("", "Ostali porezi"), ("", "Dobit ili gubitak razdoblja")])
PAYS["RO"] = _modele("OMFP1802", [
    ("A.", "ACTIVE IMOBILIZATE"), ("I.", "Imobilizări necorporale"), ("II.", "Imobilizări corporale"), ("", "Terenuri și construcții"),
    ("", "Instalații tehnice, mijloace de transport, mobilier și alte instalații"), ("", "Imobilizări în curs și avansuri"),
    ("III.", "Imobilizări financiare"), ("B.", "ACTIVE CIRCULANTE"), ("I.", "Stocuri"), ("II.", "Creanțe"), ("", "Creanțe comerciale"),
    ("", "Alte creanțe"), ("III.", "Investiții pe termen scurt"), ("IV.", "Casa și conturi la bănci"), ("C.", "CHELTUIELI ÎN AVANS"),
    ("", "TOTAL ACTIV"),
    ("J.", "CAPITAL ȘI REZERVE"), ("I.", "Capital"), ("III.", "Rezerve din reevaluare"), ("IV.", "Rezerve"), ("V.", "Profitul sau pierderea reportat(ă)"),
    ("VI.", "Profitul sau pierderea exercițiului financiar"), ("H.", "PROVIZIOANE"), ("", "DATORII"),
    ("G.", "Datorii ce trebuie plătite într-o perioadă mai mare de un an"), ("D.", "Datorii ce trebuie plătite într-o perioadă de până la un an"),
    ("", "Sume datorate instituțiilor de credit"), ("", "Avansuri încasate în contul comenzilor"), ("", "Datorii comerciale – furnizori"),
    ("", "Alte datorii, inclusiv datoriile fiscale și cele privind asigurările sociale"), ("I.", "VENITURI ÎN AVANS"), ("", "TOTAL PASIV"),
    ("1.", "Cifra de afaceri netă"), ("2.", "Venituri aferente costului producției în curs de execuție"),
    ("3.", "Venituri din producția de imobilizări"), ("", "Alte venituri din exploatare"), ("", "Cheltuieli privind mărfurile"),
    ("", "Cheltuieli cu materialele, utilitățile și prestațiile externe"), ("", "Cheltuieli cu personalul"), ("", "Salarii și indemnizații"),
    ("", "Cheltuieli cu asigurările și protecția socială"), ("", "Ajustări de valoare privind imobilizările"), ("", "Alte cheltuieli de exploatare"),
    ("", "Profitul sau pierderea din exploatare"), ("", "Venituri financiare"), ("", "Cheltuieli financiare"),
    ("", "Profitul sau pierderea brut(ă)"), ("", "Impozitul pe profit sau pe veniturile microîntreprinderilor"), ("", "Alte impozite"),
    ("", "Profitul sau pierderea net(ă) a exercițiului financiar")])
PAYS["BG"] = _modele("NSS1", [
    ("Б.", "НЕТЕКУЩИ (ДЪЛГОТРАЙНИ) АКТИВИ"), ("I.", "Нематериални активи"), ("II.", "Дълготрайни материални активи"), ("", "Земи и сгради"),
    ("", "Машини, транспортни средства, съоръжения и други"), ("", "Предоставени аванси и активи в процес на изграждане"),
    ("III.", "Дългосрочни финансови активи"), ("В.", "ТЕКУЩИ (КРАТКОТРАЙНИ) АКТИВИ"), ("I.", "Материални запаси"), ("II.", "Вземания"),
    ("", "Вземания от клиенти и доставчици"), ("", "Други вземания"), ("III.", "Инвестиции"), ("IV.", "Парични средства"),
    ("Г.", "РАЗХОДИ ЗА БЪДЕЩИ ПЕРИОДИ"), ("", "СУМА НА АКТИВА"),
    ("А.", "СОБСТВЕН КАПИТАЛ"), ("I.", "Записан капитал"), ("III.", "Резерв от последващи оценки"), ("IV.", "Резерви"),
    ("V.", "Натрупана печалба (загуба) от минали години"), ("VI.", "Текуща печалба (загуба)"), ("Б.", "ПРОВИЗИИ"), ("В.", "ЗАДЪЛЖЕНИЯ"),
    ("", "Задължения над една година"), ("", "Задължения до една година"), ("", "Задължения към финансови предприятия"), ("", "Получени аванси"),
    ("", "Задължения към доставчици"), ("", "Други задължения (персонал, осигурителни, данъчни)"),
    ("Г.", "ФИНАНСИРАНИЯ И ПРИХОДИ ЗА БЪДЕЩИ ПЕРИОДИ"), ("", "СУМА НА ПАСИВА"),
    ("", "Нетни приходи от продажби"), ("", "Изменение на запасите от продукция и незавършено производство"),
    ("", "Разходи за придобиване на активи по стопански начин"), ("", "Други приходи"), ("", "Балансова стойност на продадените стоки"),
    ("", "Разходи за суровини, материали и външни услуги"), ("", "Разходи за персонала"), ("", "Разходи за възнаграждения"),
    ("", "Разходи за осигуровки"), ("", "Разходи за амортизация и обезценка"), ("", "Други разходи"), ("", "Резултат от оперативна дейност"),
    ("", "Финансови приходи"), ("", "Финансови разходи"), ("", "Счетоводна печалба (загуба) преди данъци"), ("", "Разходи за данъци от печалбата"),
    ("", "Други данъци"), ("", "Печалба (загуба) за годината")])


def _charges_sociales(ca):
    return sum((x.get("montant", ZERO) for c, x in (ca.get("detail_resultat") or {}).items()
                if x.get("rubrique") == "remunerations" and str(c).startswith(CHARGES_SOCIALES)), ZERO)


def valeur(ca, formule):
    tables = {"A": ca["actif"], "P": ca["passif"], "R": ca["resultat"], "T": ca["totaux_resultat"]}
    total = ZERO
    for terme in formule.split():
        signe, cle = (-1 if terme[0] == "-" else 1), terme[1:]
        total += signe * (_charges_sociales(ca) if cle == "S" else tables[cle[0]].get(cle[2:], ZERO))
    return total


def presentation_ue(ca, cb, schema, pays):
    """Lignes (exercice N et N-1) de l'actif, du passif et du compte de résultat au modèle du pays."""
    complet = schema != "ABREGE"
    return tuple([_ligne(code, lib, valeur(ca, f), valeur(cb, f), niveau, gras)
                  for code, lib, f, niveau, gras, detail in PAYS[pays][partie] if complet or not detail]
                 for partie in ("actif", "passif", "resultats"))


def detail_resultat_ue(ca, cb, pays):
    """Détail du compte de résultat par compte du plan national, exercices N et N-1."""
    from .plans_comptables import compte_national

    spec, postes = PAYS[pays], {}
    dn, dn1 = ca.get("detail_resultat") or {}, cb.get("detail_resultat") or {}
    for c in sorted(set(dn) | set(dn1)):
        x = dn.get(c) or dn1.get(c)
        ordre, code, libelle = spec["detail"].get(x["rubrique"], (99, "", x["rubrique"]))
        national, intitule = compte_national(c, pays)
        g = postes.setdefault(ordre, {"code": code, "libelle": libelle, "comptes": {}})
        ligne = g["comptes"].setdefault(national, _ligne(national, intitule or x["intitule"], ZERO, ZERO, 2))
        # un poste peut réunir des produits et des charges (rubriques non récurrentes) : montants du même sens
        ligne["n"] += dn.get(c, {}).get("montant", ZERO)
        ligne["n1"] += dn1.get(c, {}).get("montant", ZERO)
    groupes = []
    for ordre in sorted(postes):
        g = postes[ordre]
        lignes = [g["comptes"][k] for k in sorted(g["comptes"])]
        groupes.append({"rubrique": _ligne(g["code"], g["libelle"], sum((l["n"] for l in lignes), ZERO),
                                           sum((l["n1"] for l in lignes), ZERO), 1, True),
                        "comptes": lignes, "produit": ordre in spec["produits"]})
    return groupes


# ---------------------------------------------------------------------- Impôt des sociétés (estimation)
def _pct(base, taux):
    return (Decimal(base) * Decimal(taux) / 100).quantize(Q2)


def koerperschaftsteuer(base, annee):
    """[(libellé, taux ou texte, montant)] et total."""
    b = max(Decimal(base or 0), ZERO)
    seuil = Decimal("1000000")
    if annee < 2023:
        lignes = [("Körperschaftsteuer", "25 %", _pct(b, 25))]
    elif annee == 2023:
        lignes = [("Körperschaftsteuer", "24 %", _pct(b, 24))]
    elif annee >= 2028 and b > seuil:
        lignes = [("Körperschaftsteuer", _("23 % jusqu'à 1 000 000 €"), _pct(seuil, 23)),
                  ("Körperschaftsteuer", _("24 % au-delà"), _pct(b - seuil, 24))]
    else:
        lignes = [("Körperschaftsteuer", "23 %", _pct(b, 23))]
    total = sum((l[2] for l in lignes), ZERO)
    minimum = Decimal("500")
    if annee >= 2024 and total < minimum:
        lignes.append(("Mindestkörperschaftsteuer", _("minimum de 500 € par an pour une GmbH"), minimum - total))
        total = minimum
    return lignes, total


IRC_PT = {2024: ("21", "17"), 2025: ("20", "16"), 2026: ("19", "15"), 2027: ("18", "15"), 2028: ("17", "15")}
DERRAMA_ESTADUAL = [(Decimal("1500000"), Decimal("7500000"), 3), (Decimal("7500000"), Decimal("35000000"), 5), (Decimal("35000000"), None, 9)]


def irc(base, annee):
    b = max(Decimal(base or 0), ZERO)
    geral, pme = IRC_PT[min(max(annee, 2024), 2028)]
    bas = min(b, Decimal("50000"))
    lignes = [("IRC – PME", _("%(t)s %% jusqu'à 50 000 €") % {"t": pme}, _pct(bas, pme))]
    if b > bas:
        lignes.append(("IRC – taxa geral", _("%(t)s %% au-delà") % {"t": geral}, _pct(b - bas, geral)))
    lignes.append(("Derrama municipal", _("1,5 % au maximum, selon la commune"), _pct(b, "1.5")))
    estadual = sum((_pct(min(b, fin or b) - debut, t) for debut, fin, t in DERRAMA_ESTADUAL if b > debut), ZERO)
    if estadual:
        lignes.append(("Derrama estadual", _("au-delà de 1 500 000 €"), estadual))
    return lignes, sum((l[2] for l in lignes), ZERO)


def _taux_unique(nom, taux):
    """Impôt à taux unique : taux = fonction de l'année."""
    def calcul(base, annee):
        t = taux(annee)
        m = _pct(max(Decimal(base or 0), ZERO), t)
        return [(nom, f"{t} %".replace(".", ","), m)], m
    return calcul


def corporation_tax_ie(base, annee, passifs=ZERO):
    """12,5 % sur le bénéfice d'exploitation, 25 % sur les revenus passifs (ici : les produits financiers)."""
    b = max(Decimal(base or 0), ZERO)
    p = min(max(passifs, ZERO), b)
    lignes = [("Corporation Tax – trading income", "12,5 %", _pct(b - p, "12.5"))]
    if p:
        lignes.append(("Corporation Tax – passive income", "25 %", _pct(p, 25)))
    return lignes, sum((l[2] for l in lignes), ZERO)


PAYS["CY"] = {**IE, "norme": "CAP113"}
PAYS["MT"] = {**IE, "norme": "CAP386"}
PAYS["EE"] = _modele("RPS", [
    ("", "PÕHIVARAD"), ("", "Immateriaalsed põhivarad"), ("", "Materiaalsed põhivarad"), ("", "Maa ja ehitised"), ("", "Masinad, seadmed ja muu"),
    ("", "Lõpetamata projektid ja ettemaksed"), ("", "Finantsinvesteeringud"), ("", "KÄIBEVARAD"), ("", "Varud"), ("", "Nõuded"),
    ("", "Nõuded ostjate vastu"), ("", "Muud nõuded"), ("", "Lühiajalised finantsinvesteeringud"), ("", "Raha"), ("", "ETTEMAKSTUD KULUD"),
    ("", "VARAD KOKKU"),
    ("", "OMAKAPITAL"), ("", "Osakapital"), ("", "Ümberhindluse reserv"), ("", "Kohustuslik reservkapital ja muud reservid"),
    ("", "Eelmiste perioodide jaotamata kasum (kahjum)"), ("", "Aruandeaasta kasum (kahjum)"), ("", "ERALDISED"), ("", "KOHUSTISED"),
    ("", "Pikaajalised kohustised"), ("", "Lühiajalised kohustised"), ("", "Laenukohustised"), ("", "Ostjate ettemaksed"),
    ("", "Võlad tarnijatele"), ("", "Võlad töövõtjatele, maksuvõlad ja muud võlad"), ("", "TULEVASTE PERIOODIDE TULUD JA SIHTFINANTSEERIMINE"),
    ("", "KOHUSTISED JA OMAKAPITAL KOKKU"),
    ("", "Müügitulu"), ("", "Valmis- ja lõpetamata toodangu varude jääkide muutus"), ("", "Kapitaliseeritud väljaminekud oma tarbeks"),
    ("", "Muud äritulud"), ("", "Kaubad, toore, materjal"), ("", "Teenused ja mitmesugused tegevuskulud"), ("", "Tööjõukulud"), ("", "Palgakulu"),
    ("", "Sotsiaalmaksud"), ("", "Põhivarade kulum ja väärtuse langus"), ("", "Muud ärikulud"), ("", "Ärikasum (kahjum)"), ("", "Finantstulud"),
    ("", "Finantskulud"), ("", "Kasum (kahjum) enne tulumaksustamist"), ("", "Tulumaks"), ("", "Muud maksud"), ("", "Aruandeaasta kasum (kahjum)")])
PAYS["LV"] = _modele("GPDPL", [
    ("", "ILGTERMIŅA IEGULDĪJUMI"), ("I.", "Nemateriālie ieguldījumi"), ("II.", "Pamatlīdzekļi"), ("", "Nekustamie īpašumi"),
    ("", "Tehnoloģiskās iekārtas, pārējie pamatlīdzekļi un inventārs"), ("", "Pamatlīdzekļu izveidošana un avansa maksājumi"),
    ("", "Ilgtermiņa finanšu ieguldījumi"), ("", "APGROZĀMIE LĪDZEKĻI"), ("I.", "Krājumi"), ("", "Debitori"), ("", "Pircēju un pasūtītāju parādi"),
    ("", "Citi debitori"), ("", "Īstermiņa finanšu ieguldījumi"), ("", "Nauda"), ("", "NĀKAMO PERIODU IZMAKSAS UN UZKRĀTIE IEŅĒMUMI"),
    ("", "AKTĪVU KOPSUMMA"),
    ("", "PAŠU KAPITĀLS"), ("", "Akciju vai daļu kapitāls (pamatkapitāls)"), ("", "Ilgtermiņa ieguldījumu pārvērtēšanas rezerve"), ("", "Rezerves"),
    ("", "Iepriekšējo gadu nesadalītā peļņa vai nesegtie zaudējumi"), ("", "Pārskata gada peļņa vai zaudējumi"), ("", "UZKRĀJUMI"),
    ("", "KREDITORI"), ("", "Ilgtermiņa kreditori"), ("", "Īstermiņa kreditori"), ("", "Aizņēmumi no kredītiestādēm"),
    ("", "No pircējiem saņemtie avansi"), ("", "Parādi piegādātājiem un darbuzņēmējiem"), ("", "Nodokļi, darba algas un pārējie kreditori"),
    ("", "NĀKAMO PERIODU IEŅĒMUMI UN UZKRĀTĀS SAISTĪBAS"), ("", "PASĪVU KOPSUMMA"),
    ("1.", "Neto apgrozījums"), ("", "Gatavās produkcijas un nepabeigto ražojumu krājumu izmaiņas"),
    ("", "Uz pašu ilgtermiņa ieguldījumiem attiecinātās izmaksas"), ("", "Pārējie saimnieciskās darbības ieņēmumi"), ("", "Materiālu un preču izmaksas"),
    ("", "Pārējās ārējās izmaksas"), ("", "Personāla izmaksas"), ("", "Atlīdzība par darbu"), ("", "Valsts sociālās apdrošināšanas obligātās iemaksas"),
    ("", "Vērtības samazinājuma korekcijas (nolietojums)"), ("", "Pārējās saimnieciskās darbības izmaksas"), ("", "Saimnieciskās darbības rezultāts"),
    ("", "Procentu un tamlīdzīgi ieņēmumi"), ("", "Procentu un tamlīdzīgas izmaksas"), ("", "Peļņa vai zaudējumi pirms uzņēmumu ienākuma nodokļa"),
    ("", "Uzņēmumu ienākuma nodoklis"), ("", "Pārējie nodokļi"), ("", "Pārskata gada peļņa vai zaudējumi")])
PAYS["LT"] = _modele("LFAS", [
    ("A.", "ILGALAIKIS TURTAS"), ("1.", "Nematerialusis turtas"), ("2.", "Materialusis turtas"), ("", "Žemė, pastatai ir statiniai"),
    ("", "Mašinos, transporto priemonės ir kiti įrenginiai"), ("", "Sumokėti avansai ir vykdomi statybos darbai"), ("3.", "Finansinis turtas"),
    ("B.", "TRUMPALAIKIS TURTAS"), ("1.", "Atsargos"), ("2.", "Gautinos sumos"), ("", "Pirkėjų skolos"), ("", "Kitos gautinos sumos"),
    ("3.", "Trumpalaikės investicijos"), ("4.", "Pinigai ir pinigų ekvivalentai"),
    ("C.", "ATEINANČIŲ LAIKOTARPIŲ SĄNAUDOS IR SUKAUPTOS PAJAMOS"), ("", "TURTO IŠ VISO"),
    ("D.", "NUOSAVAS KAPITALAS"), ("1.", "Kapitalas"), ("3.", "Perkainojimo rezervas"), ("4.", "Rezervai"),
    ("", "Ankstesnių metų pelnas (nuostoliai)"), ("", "Ataskaitinių metų pelnas (nuostoliai)"), ("F.", "ATIDĖJINIAI"),
    ("G.", "MOKĖTINOS SUMOS IR KITI ĮSIPAREIGOJIMAI"), ("1.", "Po vienų metų mokėtinos sumos"), ("2.", "Per vienus metus mokėtinos sumos"),
    ("", "Skolos kredito įstaigoms"), ("", "Gauti avansai"), ("", "Skolos tiekėjams"), ("", "Mokesčiai, darbo užmokestis ir kitos mokėtinos sumos"),
    ("H.", "SUKAUPTOS SĄNAUDOS, ATEINANČIŲ LAIKOTARPIŲ PAJAMOS IR DOTACIJOS"), ("", "NUOSAVO KAPITALO IR ĮSIPAREIGOJIMŲ IŠ VISO"),
    ("", "Pardavimo pajamos"), ("", "Produkcijos atsargų pokytis"), ("", "Savo reikmėms sukurtas turtas"), ("", "Kitos veiklos pajamos"),
    ("", "Parduotų prekių savikaina"), ("", "Medžiagos, paslaugos ir administracinės sąnaudos"), ("", "Darbo užmokesčio ir susijusios sąnaudos"),
    ("", "Darbo užmokestis"), ("", "Socialinis draudimas"), ("", "Nusidėvėjimas ir amortizacija"), ("", "Kitos veiklos sąnaudos"),
    ("", "Veiklos pelnas (nuostoliai)"), ("", "Palūkanų ir panašios pajamos"), ("", "Palūkanų ir panašios sąnaudos"),
    ("", "Pelnas (nuostoliai) prieš apmokestinimą"), ("", "Pelno mokestis"), ("", "Kiti mokesčiai"), ("", "Grynasis pelnas (nuostoliai)")])


CIT_PL_LIMITE = Decimal("8754000")          # 2 millions d'euros au cours fixé pour le statut de mały podatnik en 2027


def cit_pologne(base, annee, ventes=ZERO):
    """9 % sous 2 millions d'euros de ventes (mały podatnik), sinon 19 %."""
    petit = ventes <= CIT_PL_LIMITE
    m = _pct(max(Decimal(base or 0), ZERO), 9 if petit else 19)
    return [("CIT", _("9 % (mały podatnik)") if petit else "19 %", m)], m


def dppo_tcheque(base, annee):
    """21 % (19 % avant 2024), base arrondie au millier de couronnes inférieur."""
    b = (max(Decimal(base or 0), ZERO) // 1000) * 1000
    t = 21 if annee >= 2024 else 19
    return [("Daň z příjmů právnických osob", f"{t} %", _pct(b, t))], _pct(b, t)


MINIMALNA_DAN = [(Decimal("50000"), 340), (Decimal("250000"), 960), (Decimal("500000"), 1920), (Decimal("5000000"), 3840), (None, 11520)]


def dan_slovaquie(base, annee, revenus=ZERO):
    """Taux selon les revenus, appliqué à toute la base ; au moins la minimálna daň."""
    b = max(Decimal(base or 0), ZERO)
    t = 10 if revenus <= 100000 else 21 if revenus <= 5000000 else 24
    lignes, total = [("Daň z príjmov", f"{t} %", _pct(b, t))], _pct(b, t)
    minimum = Decimal(next(m for maxi, m in MINIMALNA_DAN if maxi is None or revenus <= maxi))
    if total < minimum:
        lignes.append(("Minimálna daň", _("minimum de %(m)s € selon les revenus") % {"m": minimum}, minimum - total))
        total = minimum
    return lignes, total


def porez_na_dobit(base, annee, revenus=ZERO):
    """Croatie : 10 % jusqu'à 1 000 000 € de revenus, sinon 18 % sur toute la base."""
    t = 10 if revenus <= 1000000 else 18
    m = _pct(max(Decimal(base or 0), ZERO), t)
    return [("Porez na dobit", f"{t} %", m)], m


MICRO_RO_LIMITE = Decimal("534940")          # 100 000 € au cours BNR du 31/12/2026


def impozit_roumanie(base, annee, revenus=ZERO):
    """1 % des revenus pour une microîntreprindere, sinon 16 % du bénéfice."""
    if revenus <= MICRO_RO_LIMITE:
        m = _pct(max(revenus, ZERO), 1)
        return [("Impozit pe veniturile microîntreprinderilor", _("1 % des revenus"), m)], m
    m = _pct(max(Decimal(base or 0), ZERO), 16)
    return [("Impozit pe profit", "16 %", m)], m


def impot_distribution(nom):
    """Estonie, Lettonie : rien à payer tant que le bénéfice n'est pas distribué."""
    def calcul(base, annee):
        return [(nom, _("0 % du bénéfice non distribué"), ZERO)], ZERO
    return calcul


TAUX_DISTRIBUTION = {"EE": lambda a: 22 if a >= 2025 else 20, "LV": lambda a: 20}


def pelno_mokestis(base, annee, revenus=ZERO):
    """Lituanie : 7 % jusqu'à 300 000 € de revenus, sinon 17 % sur toute la base (un point de moins en 2025)."""
    reduit, normal = (7, 17) if annee >= 2026 else (6, 16)
    t = reduit if revenus <= 300000 else normal
    m = _pct(max(Decimal(base or 0), ZERO), t)
    return [("Pelno mokestis", f"{t} %", m)], m


REVENUS = f"{PRODUITS} +R.produits_financiers"
# Pays dont l'impôt dépend d'un autre montant que le bénéfice : formule de ce montant
SECOND_MONTANT = {"IE": "+R.produits_financiers", "PL": "+R.chiffre_affaires", "SK": REVENUS, "HR": REVENUS, "RO": REVENUS, "LT": REVENUS}

IMPOTS = {"EE": impot_distribution("Tulumaks"), "LV": impot_distribution("Uzņēmumu ienākuma nodoklis"), "LT": pelno_mokestis,
          "CY": _taux_unique("Corporate income tax", lambda a: "15" if a >= 2026 else "12.5"), "MT": _taux_unique("Income tax", lambda a: "35"),
          "HR": porez_na_dobit, "RO": impozit_roumanie, "BG": _taux_unique("Корпоративен данък", lambda a: "10"),
          "SI": _taux_unique("Davek od dohodkov pravnih oseb", lambda a: "22" if 2024 <= a <= 2028 else "19"),
          "PL": cit_pologne, "CZ": dppo_tcheque, "SK": dan_slovaquie, "HU": _taux_unique("Társasági adó", lambda a: "9"),
          "AT": koerperschaftsteuer, "PT": irc, "IE": corporation_tax_ie,
          "DK": _taux_unique("Selskabsskat", lambda a: "22"),
          "SE": _taux_unique("Bolagsskatt", lambda a: "20.6"),
          "FI": _taux_unique("Yhteisövero", lambda a: "18" if a >= 2027 else "20")}


def impots_ue(ca, annee, pays):
    """Estimation de l'impôt des sociétés : base = résultat comptable avant impôts."""
    avant = valeur(ca, AVANT_IMPOTS)
    base = max(avant, ZERO)
    lignes, total = IMPOTS[pays](base, annee, *([valeur(ca, SECOND_MONTANT[pays])] if pays in SECOND_MONTANT else []))
    distribue = TAUX_DISTRIBUTION[pays](annee) if pays in TAUX_DISTRIBUTION else 0
    si_distribue = {"taux": distribue, "montant": f"{_pct(base, distribue):,.2f}".replace(",", " ").replace(".", ",")}
    textes = {
        "EE": (_("TULUMAKS – ESTIMATION"),
               _("OÜ ou AS. Le bénéfice gardé dans la société n'est pas imposé ; l'impôt est dû quand il est distribué."),
               _("Si tout le bénéfice de l'exercice était distribué, l'impôt serait de %(montant)s € (%(taux)s %% du bénéfice avant impôt, soit "
                 "22/78 du dividende net). Erisoodustused et dépenses étrangères à l'activité, imposées chaque mois, non calculées.") % si_distribue),
        "LV": (_("UZŅĒMUMU IENĀKUMA NODOKLIS – ESTIMATION"),
               _("SIA ou AS. Le bénéfice gardé dans la société n'est pas imposé ; l'impôt est dû quand il est distribué."),
               _("Si tout le bénéfice de l'exercice était distribué, l'impôt serait de %(montant)s € (%(taux)s %% du bénéfice avant impôt, soit "
                 "20/80 du dividende net). Option à 15 %%, avec 6 %% à la charge des associés, et nosacīti sadalītā peļņa non calculées.") % si_distribue),
        "LT": (_("PELNO MOKESTIS – ESTIMATION"),
               _("UAB, MB ou AB. Une individuali veikla ne paie pas cet impôt."),
               _("7 % si les revenus de l'exercice ne dépassent pas 300 000 €, sociétés liées comprises, sinon 17 % sur toute la base. Base assimilée "
                 "au résultat comptable avant impôts, sans corrections fiscales ni report de pertes. Le taux de 0 % des deux premiers "
                 "exercices des petites sociétés n'est pas appliqué.")),
        "CY": (_("CORPORATE INCOME TAX – ESTIMATION"),
               _("Private company limited by shares résidente à Chypre. Un self-employed ne paie pas cet impôt."),
               _("Base assimilée au résultat comptable avant impôts, sans capital allowances, notional interest deduction ni report de pertes ; "
                 "provisional tax non déduite. Dividendes reçus et plus-values sur titres, en principe exonérés, non retirés.")),
        "MT": (_("INCOME TAX – ESTIMATION"),
               _("Private limited liability company résidente. Un self-employed relève du barème des particuliers."),
               _("Base assimilée au résultat comptable avant impôts, sans corrections fiscales ni report de pertes. Le remboursement aux actionnaires "
                 "après distribution (souvent 6/7) et l'option pour un impôt final de 15 % (FITWI) ne sont pas calculés.")),
        "AT": (_("KÖRPERSCHAFTSTEUER – ESTIMATION"),
               _("GmbH ou FlexCo, exercice de douze mois commencé dans l'année. Un Einzelunternehmer ne paie pas la Körperschaftsteuer : son "
                 "bénéfice est soumis à l'Einkommensteuer."),
               _("Base assimilée au résultat comptable avant impôts, sans Mehr-Weniger-Rechnung ni report de pertes ; acomptes trimestriels "
                 "non déduits. La Mindestkörperschaftsteuer s'impute sur l'impôt des années suivantes.")),
        "PT": (_("IRC ET DERRAMAS – ESTIMATION"),
               _("Société commerciale qualifiée de PME, exercice de douze mois commencé dans l'année, Portugal continental. Madère et les "
                 "Açores ont des taux plus bas ; un empresário em nome individual relève de l'IRS."),
               _("Base assimilée au résultat comptable avant impôts, sans corrections fiscales ni report de pertes. Tributação autónoma "
                 "(voitures de société, frais de représentation) non calculée ; pagamentos por conta non déduits.")),
        "DK": (_("SELSKABSSKAT – ESTIMATION"),
               _("ApS ou A/S hors secteur financier. Une enkeltmandsvirksomhed ne paie pas la selskabsskat."),
               _("Base assimilée au résultat comptable avant impôts, sans corrections fiscales ni report de pertes ; acontoskat non déduite. Une "
                 "baisse à 21,5 % pour 2027, 20 % pour 2028 et 19 % à partir de 2029 est proposée : elle n'est pas appliquée ici tant que la loi "
                 "n'est pas adoptée.")),
        "SE": (_("BOLAGSSKATT – ESTIMATION"),
               _("Aktiebolag. Une enskild firma ne paie pas la bolagsskatt."),
               _("Base assimilée au résultat comptable avant impôts, sans corrections fiscales, report de pertes ni periodiseringsfond ; "
                 "preliminärskatt non déduite.")),
        "FI": (_("YHTEISÖVERO – ESTIMATION"),
               _("Osakeyhtiö ; l'année fiscale est celle où l'exercice se termine. Une toiminimi ne paie pas la yhteisövero."),
               _("Base assimilée au résultat comptable avant impôts, sans corrections fiscales ni report de pertes ; ennakkovero non déduite.")),
        "IE": (_("CORPORATION TAX – ESTIMATION"),
               _("Private company limited by shares (LTD) résidente. Un sole trader ne paie pas la Corporation Tax."),
               _("Base assimilée au résultat comptable avant impôts, sans capital allowances, report de pertes ni close company surcharge. Les "
                 "produits financiers sont taxés à 25 % ; les loyers le sont aussi, mais ils ne sont pas séparés ici. Preliminary tax non "
                 "déduite.")),
        "PL": (_("CIT – ESTIMATION"),
               _("Sp. z o.o. ou S.A. hors estoński CIT (ryczałt od dochodów spółek). Une jednoosobowa działalność gospodarcza relève du PIT."),
               _("Base assimilée au résultat comptable avant impôts, sans corrections fiscales ni report de pertes ; zaliczki non déduites. Taux "
                 "de 9 % si les ventes de l'exercice ne dépassent pas 8 754 000 zł (2 millions d'euros, seuil fixé pour 2027) ; il faut aussi "
                 "respecter ce seuil, TVA comprise, l'année précédente. Les gains en capital restent à 19 %.")),
        "CZ": (_("DAŇ Z PŘÍJMŮ PRÁVNICKÝCH OSOB – ESTIMATION"),
               _("S.r.o. ou a.s. Un OSVČ ne paie pas cet impôt."),
               _("Base assimilée au résultat comptable avant impôts, arrondie au millier de couronnes inférieur, sans corrections fiscales ni "
                 "report de pertes ; zálohy non déduites.")),
        "SK": (_("DAŇ Z PRÍJMOV ET MINIMÁLNA DAŇ – ESTIMATION"),
               _("S.r.o. ou a.s. Un živnostník ne paie pas cet impôt. La minimálna daň n'est pas due l'année de création."),
               _("Le taux dépend des revenus de l'exercice et s'applique à toute la base. Base assimilée au résultat comptable avant impôts, sans "
                 "corrections fiscales ni report de pertes ; preddavky non déduits.")),
        "SI": (_("DAVEK OD DOHODKOV PRAVNIH OSEB – ESTIMATION"),
               _("D.o.o. ou d.d. Un samostojni podjetnik ne paie pas cet impôt."),
               _("Base assimilée au résultat comptable avant impôts, sans corrections fiscales, olajšave ni report de pertes ; akontacije non "
                 "déduites. Taux de 22 % prévu de 2024 à 2028.")),
        "HR": (_("POREZ NA DOBIT – ESTIMATION"),
               _("D.o.o., j.d.o.o. ou d.d. Un obrtnik relève en principe du porez na dohodak."),
               _("Le taux dépend des revenus de l'exercice et s'applique à toute la base. Base assimilée au résultat comptable avant impôts, sans "
                 "corrections fiscales ni report de pertes ; predujmovi non déduits. L'impôt croate sur la marge bénéficiaire excessive "
                 "n'est pas calculé.")),
        "RO": (_("IMPOZIT PE VENIT (MICRO) OU PE PROFIT – ESTIMATION"),
               _("SRL ou SA. Un PFA ne paie pas ces impôts."),
               _("Jusqu'à 534 940 lei de revenus (100 000 €, cours fixé pour 2027), la société est supposée microîntreprindere : 1 % des revenus, "
                 "même en cas de perte. Ce régime a d'autres conditions, dont un salarié et les sociétés liées, et le seuil se juge aussi sur "
                 "l'année précédente. Au-delà : 16 % du résultat comptable avant impôts, sans corrections fiscales ni report de pertes ; en cas de "
                 "dépassement en cours d'année, le passage à 16 % se fait par trimestre, ce qui n'est pas calculé.")),
        "BG": (_("КОРПОРАТИВЕН ДАНЪК – ESTIMATION"),
               _("ООД, ЕООД ou АД. Un едноличен търговец ne paie pas cet impôt."),
               _("Base assimilée au résultat comptable avant impôts, sans corrections fiscales ni report de pertes ; авансови вноски non déduites. "
                 "L'impôt exceptionnel sur les surprofits de 2027 et l'impôt sur les dépenses ne sont pas calculés.")),
        "HU": (_("TÁRSASÁGI ADÓ – ESTIMATION"),
               _("Kft. ou Zrt. hors KIVA. Un egyéni vállalkozó ne paie pas la társasági adó."),
               _("Base assimilée au résultat comptable avant impôts, sans corrections fiscales ni report de pertes. Taux de 15 %% à partir de 500 "
                 "millions d'euros de revenus : non géré. Helyi iparűzési adó de la commune (2 %% au plus), à comptabiliser en charges : au plus "
                 "%(hipa)s Ft pour l'exercice, calculée sur les ventes moins les achats.")
               % {"hipa": f"{_pct(max(valeur(ca, '+R.chiffre_affaires -R.approvisionnements'), ZERO), 2):,.0f}".replace(",", " ")}),
    }[pays]
    return {"titre": textes[0], "intro": textes[1], "notes": textes[2], "avant_impots": avant, "total": total,
            "lignes": [{"libelle": l, "taux": t, "montant": m} for l, t, m in lignes],
            "taux_effectif": (total / base * 100).quantize(Q2) if base else ZERO, "comptabilise": ca["resultat"].get("impots", ZERO)}


def texte_norme(pays):
    return {
        "AT": _("Présentation selon l'Unternehmensgesetzbuch : Bilanz § 224 et Gewinn- und Verlustrechnung § 231 al. 2 "
                "(Gesamtkostenverfahren), charges en négatif ; schéma abrégé : regroupements seuls. Détail par compte de "
                "l'Einheitskontenrahmen. Montants en euros."),
        "PT": _("Présentation selon le Sistema de Normalização Contabilística (modèles de la Portaria n.º 220/2015) : balanço et "
                "demonstração dos resultados por naturezas, charges en négatif ; schéma abrégé : regroupements seuls. Détail par conta du "
                "Código de Contas (Portaria n.º 218/2015). Montants en euros."),
        "DK": _("Présentation selon l'årsregnskabsloven (klasse B) : balance et resultatopgørelse par nature, charges en négatif ; schéma "
                "abrégé : bruttofortjeneste et regroupements. Détail par compte du standardkontoplan. Montants en couronnes danoises."),
        "SE": _("Présentation selon l'årsredovisningslagen : balansräkning et kostnadsslagsindelad resultaträkning, charges en négatif ; schéma "
                "abrégé : bruttoresultat et regroupements. Détail par compte du BAS-kontoplan 2026. Montants en couronnes suédoises."),
        "FI": _("Présentation selon la kirjanpitoasetus : tase et kululajikohtainen tuloslaskelma, charges en négatif ; schéma abrégé : "
                "regroupements seuls. Détail par compte du Liikekirjuri-tilikartta. Montants en euros."),
        "IE": _("Présentation selon le Companies Act 2014 : balance sheet vertical et profit and loss account par nature, charges en négatif ; "
                "schéma abrégé : gross profit et regroupements. Détail par nominal code. Montants en euros."),
        "PL": _("Présentation d'après l'annexe 1 de l'ustawa o rachunkowości : bilans et rachunek zysków i strat par nature (wariant porównawczy), "
                "charges en négatif ; schéma abrégé : regroupements seuls. Détail par compte du plan kont. Montants en zlotys."),
        "CZ": _("Présentation d'après la vyhláška 500/2002 Sb. : rozvaha et výkaz zisku a ztráty par nature (druhové členění), charges en "
                "négatif ; schéma abrégé : regroupements seuls. Détail par compte de l'účtová osnova. Montants en couronnes tchèques."),
        "SK": _("Présentation d'après les modèles slovaques : súvaha et výkaz ziskov a strát par nature, charges en négatif ; schéma abrégé : "
                "regroupements seuls. Détail par compte de la rámcová účtová osnova. Montants en euros."),
        "EE": _("Présentation d'après la raamatupidamise seadus : bilanss et kasumiaruanne par nature (skeem 1), charges en négatif ; schéma "
                "abrégé : regroupements seuls. Détail par compte du kontoplaan. Montants en euros."),
        "LV": _("Présentation d'après les modèles lettons : bilance et peļņas vai zaudējumu aprēķins par nature, charges en négatif ; schéma "
                "abrégé : regroupements seuls. Détail par compte du kontu plāns. Montants en euros."),
        "LT": _("Présentation d'après les normes lituaniennes : balansas et pelno (nuostolių) ataskaita, charges présentées par nature et en "
                "négatif ; schéma abrégé : regroupements seuls. Détail par compte du sąskaitų planas. Montants en euros."),
        "CY": _("Présentation selon la directive 2013/34/UE : balance sheet vertical et profit and loss account par nature, charges en négatif ; "
                "schéma abrégé : gross profit et regroupements. Les sociétés chypriotes publient en IFRS ou selon la norme admise pour leur "
                "taille. Détail par nominal code. Montants en euros."),
        "MT": _("Présentation selon la directive 2013/34/UE : balance sheet vertical et profit and loss account par nature, charges en négatif ; "
                "schéma abrégé : gross profit et regroupements. Les petites sociétés maltaises suivent le GAPSME. Détail par nominal code. "
                "Montants en euros."),
        "SI": _("Présentation d'après la ZGD-1 : bilanca stanja et izkaz poslovnega izida par nature (različica I), charges en négatif ; schéma "
                "abrégé : regroupements seuls. Détail par compte du kontni načrt. Montants en euros."),
        "HR": _("Présentation d'après les modèles croates : bilanca et račun dobiti i gubitka par nature, charges en négatif ; schéma abrégé : "
                "regroupements seuls. Détail par compte du računski plan RRiF. Montants en euros."),
        "RO": _("Présentation d'après l'OMFP 1802/2014 : bilanț et cont de profit și pierdere par nature, charges en négatif ; schéma abrégé : "
                "regroupements seuls. Détail par compte du plan de conturi. Montants en lei."),
        "BG": _("Présentation d'après le standard national НСС 1 : счетоводен баланс et отчет за приходите и разходите par nature, charges en "
                "négatif ; schéma abrégé : regroupements seuls. Détail par compte du сметкоплан. Montants en euros."),
        "HU": _("Présentation d'après la számviteli törvény : mérleg et eredménykimutatás par nature (összköltség eljárás), charges en négatif ; "
                "schéma abrégé : regroupements seuls. Détail par compte du számlakeret. Montants en forints."),
    }[pays]
