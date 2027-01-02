"""
Comptes annuels nationaux décrits par des tableaux (un seul moteur, un tableau par pays) : Autriche, Portugal.
Les montants viennent des rubriques internes (compta.bilan.comptes_annuels) : mêmes totaux, autre présentation.

AT : Bilanz § 224 UGB et Gewinn- und Verlustrechnung § 231 Abs. 2 UGB (Gesamtkostenverfahren).
     Körperschaftsteuer 23 % (§ 22 KStG) ; exercices commencés à partir de 2028 : 24 % au-delà de 1 000 000 € ; minimum 500 € par an
     pour une GmbH (statzinger.at, klbgwt.at, online-rechnung.at, relevés le 02/01/2027).
PT : Balanço et demonstração dos resultados por naturezas (SNC, modèles de la Portaria n.º 220/2015).
     IRC : taux général 20 % en 2025, 19 % en 2026, 18 % en 2027, 17 % à partir de 2028 ; PME : 16 % en 2025 puis 15 % sur les 50 000
     premiers euros (Lei n.º 64/2025 ; occ.pt, simula.pt) ; derrama municipal jusqu'à 1,5 % du lucro tributável ; derrama estadual au-delà
     de 1 500 000 € (3 %, 5 % et 9 %, tranches de l'art. 87.º-A CIRC).

Correspondances à valider par le Steuerberater (AT) ou le contabilista certificado (PT).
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
PAYS = {"AT": AT, "PT": PT}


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


IMPOTS = {"AT": koerperschaftsteuer, "PT": irc}


def impots_ue(ca, annee, pays):
    """Estimation de l'impôt des sociétés : base = résultat comptable avant impôts."""
    avant = valeur(ca, AVANT_IMPOTS)
    base = max(avant, ZERO)
    lignes, total = IMPOTS[pays](base, annee)
    textes = {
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
    }[pays]
