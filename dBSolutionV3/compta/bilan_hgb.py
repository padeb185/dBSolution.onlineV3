"""
Jahresabschluss allemand : Bilanz selon § 266 HGB et Gewinn- und Verlustrechnung selon § 275 al. 2 HGB
(Gesamtkostenverfahren, numérotation BilRUG), établis à partir des mêmes rubriques que le schéma BNB
(compta.bilan.comptes_annuels) : les montants sont identiques, seule la présentation change.

    COMPLET  : große / mittelgroße Kapitalgesellschaft (§ 266 al. 2 et 3, § 275 al. 2)
    ABREGE   : kleine Kapitalgesellschaft (§ 266 al. 1 phrase 3 : postes à lettres et chiffres romains ;
               § 276 : GuV ouverte par le Rohergebnis, postes 1 à 5 regroupés)

Correspondances retenues (à valider par le Steuerberater) :
  • frais d'établissement → A.I immaterielle Vermögensgegenstände (l'HGB ne les porte pas à l'actif) ;
  • mobilier, matériel roulant, location-financement, autres → A.II.3 andere Anlagen, BGA ;
  • créances à plus d'un an → B.II.4 sonstige Vermögensgegenstände ;
  • plus-values de réévaluation → A.II Kapitalrücklage ; subsides en capital → Sonderposten für Investitionszuschüsse ;
  • dettes à plus d'un an, échéant dans l'année et financières → C.2 Verbindlichkeiten gegenüber Kreditinstituten ;
  • services et biens divers (classe 61) → 8. sonstige betriebliche Aufwendungen ; les taxes de la classe 64
    y restent (le poste 16 « sonstige Steuern » n'est pas isolé).
"""
from decimal import Decimal

from .bilan import _ligne

ZERO = Decimal("0.00")


def _s(d, *cles):
    return sum((d.get(k, ZERO) for k in cles), ZERO)


def _postes(ca):
    A, P, R, TR, T = ca["actif"], ca["passif"], ca["resultat"], ca["totaux_resultat"], ca["totaux"]
    x = {
        # ---- Aktiva
        "immat": _s(A, "frais_etablissement", "immo_incorporelles"),
        "grund": _s(A, "terrains_constructions"),
        "techn": _s(A, "installations"),
        "bga": _s(A, "mobilier_roulant", "location_financement", "autres_corporelles"),
        "anz_bau": _s(A, "en_cours"),
        "finanz": _s(A, "immo_financieres"),
        "vorraete": _s(A, "stocks"),
        "ford_ll": _s(A, "creances_commerciales"),
        "sonst_vg": _s(A, "autres_creances", "creances_plus_un_an"),
        "wertpap": _s(A, "placements"),
        "kasse": _s(A, "disponible"),
        "rap_a": _s(A, "regul_actif"),
        # ---- Passiva
        "gez_kap": _s(P, "capital"),
        "kap_rl": _s(P, "plus_values_reevaluation"),
        "gew_rl": _s(P, "reserves"),
        "vortrag": _s(P, "resultat_reporte"),
        "jue": _s(P, "resultat_exercice"),
        "sonderposten": _s(P, "subsides"),
        "rueckst": _s(P, "provisions"),
        "verb_ki": _s(P, "dettes_plus_un_an", "dettes_echeant", "dettes_financieres"),
        "anz_erh": _s(P, "acomptes_recus"),
        "verb_ll": _s(P, "dettes_commerciales"),
        "sonst_verb": _s(P, "dettes_impots", "dettes_remunerations", "autres_dettes"),
        "davon_steuern": _s(P, "dettes_impots"),
        "davon_sozial": _s(P, "dettes_remunerations"),
        "rap_p": _s(P, "regul_passif"),
        # ---- GuV (§ 275 al. 2)
        "umsatz": _s(R, "chiffre_affaires"),
        "bestand": _s(R, "variation_en_cours"),
        "eigenl": _s(R, "production_immobilisee"),
        "sonst_ertr": _s(R, "autres_produits_exploitation", "produits_non_recurrents_exploitation"),
        "material": _s(R, "approvisionnements"),
        "personal": _s(R, "remunerations"),
        "abschr": _s(R, "amortissements"),
        "sonst_aufw": _s(R, "services", "reductions_valeur", "provisions_rc", "autres_charges_exploitation",
                         "charges_non_recurrentes_exploitation"),
        "zins_ertr": _s(R, "produits_financiers"),
        "zins_aufw": _s(R, "charges_financieres"),
        "steuern_ee": _s(R, "impots"),
        "sonst_steuern": _s(R, "autres_resultat"),
        "jahres": TR["exercice"],
        "ecart": T["ecart"],
    }
    x["sachanl"] = x["grund"] + x["techn"] + x["bga"] + x["anz_bau"]
    x["anlage"] = x["immat"] + x["sachanl"] + x["finanz"]
    x["forderungen"] = x["ford_ll"] + x["sonst_vg"]
    x["umlauf"] = x["vorraete"] + x["forderungen"] + x["wertpap"] + x["kasse"]
    x["summe_a"] = x["anlage"] + x["umlauf"] + x["rap_a"]
    x["ek"] = x["gez_kap"] + x["kap_rl"] + x["gew_rl"] + x["vortrag"] + x["jue"]
    x["verb"] = x["verb_ki"] + x["anz_erh"] + x["verb_ll"] + x["sonst_verb"]
    x["summe_p"] = x["ek"] + x["sonderposten"] + x["rueckst"] + x["verb"] + x["rap_p"]
    x["rohergebnis"] = x["umsatz"] + x["bestand"] + x["eigenl"] + x["sonst_ertr"] - x["material"]
    x["nach_steuern"] = (x["rohergebnis"] - x["personal"] - x["abschr"] - x["sonst_aufw"]
                         + x["zins_ertr"] - x["zins_aufw"] - x["steuern_ee"])
    return x


def presentation_hgb(ca, cb, schema="COMPLET"):
    """Lignes (exercice N et N-1) de la Bilanz (Aktiva, Passiva) et de la GuV selon l'HGB."""
    n, n1 = _postes(ca), _postes(cb)
    L = lambda code, lib, k, niveau=2, gras=False: _ligne(code, lib, n[k], n1[k], niveau, gras)
    complet = schema != "ABREGE"

    aktiva = [L("A.", "Anlagevermögen", "anlage", 0, True),
              L("A.I.", "Immaterielle Vermögensgegenstände", "immat", 1),
              L("A.II.", "Sachanlagen", "sachanl", 1, complet)]
    if complet:
        aktiva += [L("A.II.1.", "Grundstücke, grundstücksgleiche Rechte und Bauten", "grund"),
                   L("A.II.2.", "Technische Anlagen und Maschinen", "techn"),
                   L("A.II.3.", "Andere Anlagen, Betriebs- und Geschäftsausstattung", "bga"),
                   L("A.II.4.", "Geleistete Anzahlungen und Anlagen im Bau", "anz_bau")]
    aktiva += [L("A.III.", "Finanzanlagen", "finanz", 1),
               L("B.", "Umlaufvermögen", "umlauf", 0, True),
               L("B.I.", "Vorräte", "vorraete", 1),
               L("B.II.", "Forderungen und sonstige Vermögensgegenstände", "forderungen", 1, complet)]
    if complet:
        aktiva += [L("B.II.1.", "Forderungen aus Lieferungen und Leistungen", "ford_ll"),
                   L("B.II.4.", "Sonstige Vermögensgegenstände", "sonst_vg")]
    aktiva += [L("B.III.", "Wertpapiere", "wertpap", 1),
               L("B.IV.", "Kassenbestand, Guthaben bei Kreditinstituten und Schecks", "kasse", 1),
               L("C.", "Rechnungsabgrenzungsposten", "rap_a", 0),
               L("", "Summe Aktiva", "summe_a", 0, True)]

    passiva = [L("A.", "Eigenkapital", "ek", 0, True),
               L("A.I.", "Gezeichnetes Kapital", "gez_kap", 1),
               L("A.II.", "Kapitalrücklage", "kap_rl", 1),
               L("A.III.", "Gewinnrücklagen", "gew_rl", 1),
               L("A.IV.", "Gewinnvortrag / Verlustvortrag", "vortrag", 1),
               L("A.V.", "Jahresüberschuss / Jahresfehlbetrag", "jue", 1),
               L("", "Sonderposten für Investitionszuschüsse", "sonderposten", 0),
               L("B.", "Rückstellungen", "rueckst", 0),
               L("C.", "Verbindlichkeiten", "verb", 0, True)]
    if complet:
        passiva += [L("C.2.", "Verbindlichkeiten gegenüber Kreditinstituten", "verb_ki", 1),
                    L("C.3.", "Erhaltene Anzahlungen auf Bestellungen", "anz_erh", 1),
                    L("C.4.", "Verbindlichkeiten aus Lieferungen und Leistungen", "verb_ll", 1),
                    L("C.8.", "Sonstige Verbindlichkeiten", "sonst_verb", 1),
                    L("", "davon aus Steuern", "davon_steuern", 3),
                    L("", "davon im Rahmen der sozialen Sicherheit", "davon_sozial", 3)]
    passiva += [L("D.", "Rechnungsabgrenzungsposten", "rap_p", 0),
                L("", "Summe Passiva", "summe_p", 0, True)]

    if complet:
        guv = [L("1.", "Umsatzerlöse", "umsatz", 1),
               L("2.", "Erhöhung oder Verminderung des Bestands an fertigen und unfertigen Erzeugnissen", "bestand", 1),
               L("3.", "Andere aktivierte Eigenleistungen", "eigenl", 1),
               L("4.", "Sonstige betriebliche Erträge", "sonst_ertr", 1),
               L("5.", "Materialaufwand", "material", 1)]
    else:
        guv = [L("1.–5.", "Rohergebnis (§ 276 HGB)", "rohergebnis", 0, True)]
    guv += [L("6.", "Personalaufwand", "personal", 1),
            L("7.", "Abschreibungen auf immaterielle Vermögensgegenstände und Sachanlagen", "abschr", 1),
            L("8.", "Sonstige betriebliche Aufwendungen", "sonst_aufw", 1),
            L("11.", "Sonstige Zinsen und ähnliche Erträge", "zins_ertr", 1),
            L("13.", "Zinsen und ähnliche Aufwendungen", "zins_aufw", 1),
            L("14.", "Steuern vom Einkommen und vom Ertrag", "steuern_ee", 1),
            L("15.", "Ergebnis nach Steuern", "nach_steuern", 0, True),
            L("16.", "Sonstige Steuern / Übertragungen", "sonst_steuern", 1),
            L("17.", "Jahresüberschuss / Jahresfehlbetrag", "jahres", 0, True)]
    return aktiva, passiva, guv


# Poste de la GuV (§ 275 al. 2) correspondant à chaque rubrique interne du compte de résultats
GUV_RUBRIQUE = {
    "chiffre_affaires": ("1.", "Umsatzerlöse"),
    "variation_en_cours": ("2.", "Bestandsveränderungen"),
    "production_immobilisee": ("3.", "Andere aktivierte Eigenleistungen"),
    "autres_produits_exploitation": ("4.", "Sonstige betriebliche Erträge"),
    "produits_non_recurrents_exploitation": ("4.", "Sonstige betriebliche Erträge"),
    "approvisionnements": ("5.", "Materialaufwand"),
    "remunerations": ("6.", "Personalaufwand"),
    "amortissements": ("7.", "Abschreibungen"),
    "services": ("8.", "Sonstige betriebliche Aufwendungen"),
    "reductions_valeur": ("8.", "Sonstige betriebliche Aufwendungen"),
    "provisions_rc": ("8.", "Sonstige betriebliche Aufwendungen"),
    "autres_charges_exploitation": ("8.", "Sonstige betriebliche Aufwendungen"),
    "charges_non_recurrentes_exploitation": ("8.", "Sonstige betriebliche Aufwendungen"),
    "produits_financiers": ("11.", "Sonstige Zinsen und ähnliche Erträge"),
    "charges_financieres": ("13.", "Zinsen und ähnliche Aufwendungen"),
    "impots": ("14.", "Steuern vom Einkommen und vom Ertrag"),
    "autres_resultat": ("16.", "Sonstige Steuern / Übertragungen"),
}


def detail_resultat_hgb(ca, cb, pays="DE"):
    """Détail de la GuV par compte : postes HGB et comptes du plan national (SKR03), exercices N et N-1."""
    from .plans_comptables import compte_national

    dn, dn1 = ca.get("detail_resultat") or {}, cb.get("detail_resultat") or {}
    postes = {}
    for c in sorted(set(dn) | set(dn1)):
        x = dn.get(c) or dn1.get(c)
        code, libelle = GUV_RUBRIQUE.get(x["rubrique"], ("", x["rubrique"]))
        national, intitule = compte_national(c, pays)
        g = postes.setdefault(code, {"code": code, "libelle": libelle, "comptes": {}})
        ligne = g["comptes"].setdefault(national, _ligne(national, intitule or x["intitule"], ZERO, ZERO, 2))
        ligne["n"] += dn.get(c, {}).get("montant", ZERO)
        ligne["n1"] += dn1.get(c, {}).get("montant", ZERO)
    ordre = lambda code: int(code.rstrip(".") or 99)
    groupes = []
    for code in sorted(postes, key=ordre):
        g = postes[code]
        lignes = [g["comptes"][k] for k in sorted(g["comptes"])]
        groupes.append({
            "rubrique": _ligne(code, g["libelle"], sum((l["n"] for l in lignes), ZERO),
                               sum((l["n1"] for l in lignes), ZERO), 1, True),
            "comptes": lignes,
            "produit": ordre(code) in (1, 2, 3, 4, 11),
        })
    return groupes


# ------------------------------------------------------------------ Steuern vom Einkommen und vom Ertrag (estimation)
# Körperschaftsteuer 15 % (§ 23 KStG) + Solidaritätszuschlag 5,5 % de la KSt (§ 4 SolZG) ; Gewerbesteuer : Gewerbeertrag
# (bénéfice + 25 % des intérêts au-delà de 200 000 €, § 8 Nr. 1 a GewStG), arrondi à 100 € inférieurs (§ 11 al. 1),
# sans Freibetrag pour une Kapitalgesellschaft, × Steuermesszahl 3,5 % (§ 11 al. 2) × Hebesatz de la commune (§ 16,
# minimum 200 %). Ni KSt ni Gewerbesteuer ne sont déductibles (§ 10 Nr. 2 KStG, § 4 al. 5b EStG).
KST = Decimal("15")
SOLI = Decimal("5.5")
MESSZAHL = Decimal("3.5")
ZINS_FREIBETRAG = Decimal("200000")
ZINS_HINZURECHNUNG = Decimal("25")
HEBESATZ_DEFAUT = 400


def impots_hgb(ca, hebesatz=None):
    x = _postes(ca)
    q2 = Decimal("0.01")
    vor = x["rohergebnis"] - x["personal"] - x["abschr"] - x["sonst_aufw"] + x["zins_ertr"] - x["zins_aufw"]
    base = max(vor, ZERO)
    kst = (base * KST / 100).quantize(q2)
    soli = (kst * SOLI / 100).quantize(q2)
    defaut = hebesatz in (None, "")
    h = Decimal(HEBESATZ_DEFAUT if defaut else hebesatz)
    hinzu = (max(x["zins_aufw"] - ZINS_FREIBETRAG, ZERO) * ZINS_HINZURECHNUNG / 100).quantize(q2)
    ertrag = (max(vor + hinzu, ZERO) / 100).to_integral_value(rounding="ROUND_DOWN") * 100
    messbetrag = (ertrag * MESSZAHL / 100).quantize(q2)
    gewst = (messbetrag * h / 100).quantize(q2)
    total = kst + soli + gewst
    return {
        "vor_steuern": vor, "kst": kst, "soli": soli, "hinzurechnung": hinzu, "gewerbeertrag": ertrag,
        "messbetrag": messbetrag, "hebesatz": h, "hebesatz_defaut": defaut, "gewst": gewst, "total": total,
        "taux_effectif": (total / base * 100).quantize(q2) if base else ZERO, "comptabilise": x["steuern_ee"],
        "taux_kst": KST, "taux_soli": SOLI, "messzahl": MESSZAHL,
    }
