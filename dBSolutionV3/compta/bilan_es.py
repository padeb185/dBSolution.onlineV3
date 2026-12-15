"""
Cuentas anuales espagnoles (Plan General de Contabilidad de PYMES, RD 1515/2007 – modèles de balance et de cuenta de
pérdidas y ganancias ; même structure que les modèles abrégés du PGC, RD 1514/2007) établies à partir des rubriques
internes (compta.bilan.comptes_annuels) : mêmes montants, autre présentation.

    Balance : activo no corriente (A.I à A.VII) et corriente (B.I à B.VI) ; patrimonio neto (A-1 fondos propios,
              A-2 subvenciones), pasivo no corriente (B) et corriente (C)
    Cuenta de pérdidas y ganancias : présentation par nature (postes 1 à 8, otros resultados, résultat
              d'exploitation, résultat financier, résultat avant impôts, impuestos sobre beneficios)

    COMPLET : modèle PYMES avec le détail des postes (terrains et constructions, clients, proveedores…)
    ABREGE  : postes en chiffres romains seulement

Correspondances retenues (à valider par l'asesor fiscal / gestor) :
  • frais d'établissement (inexistants dans le PGC 2007) → inmovilizado intangible ;
  • créances à plus d'un an → A.VII deudores comerciales no corrientes ;
  • plus-values de réévaluation → reservas (reserva de revalorización) ;
  • dettes fiscales, salariales, sociales, acomptes reçus et autres dettes → C.IV.2 otros acreedores ;
  • réductions de valeur sur l'actif circulant et provisions pour risques → 7. otros gastos de explotación ;
  • charges sociales : comptes PCMN 621, 622 et 624 (cuenta 642), le reste des rémunérations en sueldos y salarios.

Impuesto sobre Sociedades (estimation, période commençant dans l'année, sans ajustements extracontables,
compensation de bases négatives, réserve de capitalisation ni déductions) — art. 29 et DT 44ª de la Ley 27/2014
modifiés par la Ley 7/2024 (sede.agenciatributaria.gob.es, « Tipos de gravamen ») :
  • microempresa (importe neto de la cifra de negocios de l'exercice précédent < 1 000 000 €) : 2025 21 % jusqu'à
    50 000 € puis 22 % ; 2026 19 % / 21 % ; à partir de 2027 17 % / 20 % ;
  • entidad de reducida dimensión (art. 101 LIS, < 10 000 000 €) : 2025 24 %, 2026 23 %, 2027 22 %, 2028 21 %,
    à partir de 2029 20 % ;
  • tipo general : 25 % ; entidades de nueva creación (15 %) non gérées automatiquement.
Les territoires forales (País Vasco, Navarra) appliquent leur propre impôt : non couverts.
"""
from decimal import Decimal

from .bilan import _ligne

ZERO = Decimal("0.00")
Q2 = Decimal("0.01")

TIPO_GENERAL = Decimal("25")
SEUIL_MICRO = Decimal("1000000")
SEUIL_ERD = Decimal("10000000")
TRAMO_MICRO = Decimal("50000")
# année : (taux micro jusqu'à 50 000 €, taux micro au-delà, taux ERD)
TIPOS = {
    2024: (Decimal("23"), Decimal("23"), Decimal("25")),
    2025: (Decimal("21"), Decimal("22"), Decimal("24")),
    2026: (Decimal("19"), Decimal("21"), Decimal("23")),
    2027: (Decimal("17"), Decimal("20"), Decimal("22")),
    2028: (Decimal("17"), Decimal("20"), Decimal("21")),
    2029: (Decimal("17"), Decimal("20"), Decimal("20")),
}

CARGAS_SOCIALES = ("621", "622", "624")


def _s(d, *cles):
    return sum((d.get(k, ZERO) for k in cles), ZERO)


def _remunerations(ca, prefixes):
    detail = ca.get("detail_resultat") or {}
    return sum((x.get("montant", ZERO) for c, x in detail.items()
                if x.get("rubrique") == "remunerations" and str(c).startswith(prefixes)), ZERO)


def _postes(ca):
    A, P, R, TR = ca["actif"], ca["passif"], ca["resultat"], ca["totaux_resultat"]
    cargas = _remunerations(ca, CARGAS_SOCIALES)
    x = {
        # ---- Activo
        "intangible": _s(A, "frais_etablissement", "immo_incorporelles"),
        "terrenos": _s(A, "terrains_constructions"),
        "instalaciones": _s(A, "installations", "mobilier_roulant", "location_financement", "autres_corporelles"),
        "en_curso": _s(A, "en_cours"),
        "financieras_lp": _s(A, "immo_financieres"),
        "deudores_nc": _s(A, "creances_plus_un_an"),
        "existencias": _s(A, "stocks"),
        "clientes": _s(A, "creances_commerciales"),
        "otros_deudores": _s(A, "autres_creances"),
        "financieras_cp": _s(A, "placements"),
        "periodif_activo": _s(A, "regul_actif"),
        "efectivo": _s(A, "disponible"),
        # ---- Patrimonio neto y pasivo
        "capital": _s(P, "capital"),
        "reservas": _s(P, "reserves", "plus_values_reevaluation"),
        "anteriores": _s(P, "resultat_reporte"),
        "resultado_ejercicio": _s(P, "resultat_exercice"),
        "subvenciones": _s(P, "subsides"),
        "provisiones_lp": _s(P, "provisions"),
        "credito_lp": _s(P, "dettes_plus_un_an"),
        "credito_cp": _s(P, "dettes_echeant", "dettes_financieres"),
        "proveedores": _s(P, "dettes_commerciales"),
        "otros_acreedores": _s(P, "dettes_impots", "dettes_remunerations", "autres_dettes", "acomptes_recus"),
        "periodif_pasivo": _s(P, "regul_passif"),
        # ---- Cuenta de pérdidas y ganancias (signes : produits +, charges +, soustraites dans les totaux)
        "cifra_negocios": _s(R, "chiffre_affaires"),
        "variacion": _s(R, "variation_en_cours"),
        "trabajos": _s(R, "production_immobilisee"),
        "aprovisionamientos": _s(R, "approvisionnements"),
        "otros_ingresos": _s(R, "autres_produits_exploitation"),
        "sueldos": _s(R, "remunerations") - cargas,
        "cargas_sociales": cargas,
        "servicios_exteriores": _s(R, "services"),
        "otros_gastos_resto": _s(R, "provisions_rc", "autres_charges_exploitation", "reductions_valeur"),
        "amortizacion": _s(R, "amortissements"),
        "otros_resultados": _s(R, "produits_non_recurrents_exploitation") - _s(R, "charges_non_recurrentes_exploitation"),
        "ingresos_financieros": _s(R, "produits_financiers"),
        "gastos_financieros": _s(R, "charges_financieres"),
        "impuestos": _s(R, "impots"),
        "otros_impuestos": _s(R, "autres_resultat"),
        "resultado": TR["exercice"],
    }
    x["material"] = x["terrenos"] + x["instalaciones"] + x["en_curso"]
    x["no_corriente"] = x["intangible"] + x["material"] + x["financieras_lp"] + x["deudores_nc"]
    x["deudores"] = x["clientes"] + x["otros_deudores"]
    x["corriente"] = x["existencias"] + x["deudores"] + x["financieras_cp"] + x["periodif_activo"] + x["efectivo"]
    x["total_activo"] = x["no_corriente"] + x["corriente"]
    x["fondos_propios"] = x["capital"] + x["reservas"] + x["anteriores"] + x["resultado_ejercicio"]
    x["patrimonio_neto"] = x["fondos_propios"] + x["subvenciones"]
    x["pasivo_no_corriente"] = x["provisiones_lp"] + x["credito_lp"]
    x["acreedores"] = x["proveedores"] + x["otros_acreedores"]
    x["pasivo_corriente"] = x["credito_cp"] + x["acreedores"] + x["periodif_pasivo"]
    x["total_pasivo"] = x["patrimonio_neto"] + x["pasivo_no_corriente"] + x["pasivo_corriente"]
    x["personal"] = x["sueldos"] + x["cargas_sociales"]
    x["otros_gastos"] = x["servicios_exteriores"] + x["otros_gastos_resto"]
    x["explotacion"] = (x["cifra_negocios"] + x["variacion"] + x["trabajos"] - x["aprovisionamientos"]
                        + x["otros_ingresos"] - x["personal"] - x["otros_gastos"] - x["amortizacion"]
                        + x["otros_resultados"])
    x["financiero"] = x["ingresos_financieros"] - x["gastos_financieros"]
    x["antes_impuestos"] = x["explotacion"] + x["financiero"]
    x["despues_impuestos"] = x["antes_impuestos"] - x["impuestos"]
    return x


def presentation_es(ca, cb, schema="COMPLET"):
    """Lignes (exercice N et N-1) : balance (activo, patrimonio neto y pasivo) et cuenta de pérdidas y ganancias."""
    n, n1 = _postes(ca), _postes(cb)
    L = lambda code, lib, k, niveau=2, gras=False: _ligne(code, lib, n[k], n1[k], niveau, gras)  # noqa: E731
    # Charges présentées en négatif dans la cuenta de pérdidas y ganancias (usage espagnol : importes entre paréntesis)
    M = lambda code, lib, k, niveau=1, gras=False: _ligne(code, lib, -n[k], -n1[k], niveau, gras)  # noqa: E731
    complet = schema != "ABREGE"

    activo = [L("A)", "ACTIVO NO CORRIENTE", "no_corriente", 0, True),
              L("I.", "Inmovilizado intangible", "intangible", 1),
              L("II.", "Inmovilizado material", "material", 1, complet)]
    if complet:
        activo += [L("1.", "Terrenos y construcciones", "terrenos"),
                   L("2.", "Instalaciones técnicas y otro inmovilizado material", "instalaciones"),
                   L("3.", "Inmovilizado en curso y anticipos", "en_curso")]
    activo += [L("V.", "Inversiones financieras a largo plazo", "financieras_lp", 1),
               L("VII.", "Deudores comerciales no corrientes", "deudores_nc", 1),
               L("B)", "ACTIVO CORRIENTE", "corriente", 0, True),
               L("I.", "Existencias", "existencias", 1),
               L("II.", "Deudores comerciales y otras cuentas a cobrar", "deudores", 1, complet)]
    if complet:
        activo += [L("1.", "Clientes por ventas y prestaciones de servicios", "clientes"),
                   L("3.", "Otros deudores", "otros_deudores")]
    activo += [L("IV.", "Inversiones financieras a corto plazo", "financieras_cp", 1),
               L("V.", "Periodificaciones a corto plazo", "periodif_activo", 1),
               L("VI.", "Efectivo y otros activos líquidos equivalentes", "efectivo", 1),
               L("", "TOTAL ACTIVO (A + B)", "total_activo", 0, True)]

    pasivo = [L("A)", "PATRIMONIO NETO", "patrimonio_neto", 0, True),
              L("A-1)", "Fondos propios", "fondos_propios", 1, True)]
    pasivo += [L("I.", "Capital", "capital", 2),
               L("III.", "Reservas", "reservas", 2),
               L("V.", "Resultados de ejercicios anteriores", "anteriores", 2),
               L("VII.", "Resultado del ejercicio", "resultado_ejercicio", 2),
               L("A-2)", "Subvenciones, donaciones y legados recibidos", "subvenciones", 1),
               L("B)", "PASIVO NO CORRIENTE", "pasivo_no_corriente", 0, True),
               L("I.", "Provisiones a largo plazo", "provisiones_lp", 1),
               L("II.", "Deudas a largo plazo", "credito_lp", 1)]
    if complet:
        pasivo += [L("1.", "Deudas con entidades de crédito", "credito_lp")]
    pasivo += [L("C)", "PASIVO CORRIENTE", "pasivo_corriente", 0, True),
               L("II.", "Deudas a corto plazo", "credito_cp", 1)]
    if complet:
        pasivo += [L("1.", "Deudas con entidades de crédito", "credito_cp")]
    pasivo += [L("IV.", "Acreedores comerciales y otras cuentas a pagar", "acreedores", 1, complet)]
    if complet:
        pasivo += [L("1.", "Proveedores", "proveedores"),
                   L("2.", "Otros acreedores", "otros_acreedores")]
    pasivo += [L("V.", "Periodificaciones a corto plazo", "periodif_pasivo", 1),
               L("", "TOTAL PATRIMONIO NETO Y PASIVO (A + B + C)", "total_pasivo", 0, True)]

    pyg = [L("1.", "Importe neto de la cifra de negocios", "cifra_negocios", 1),
           L("2.", "Variación de existencias de productos terminados y en curso de fabricación", "variacion", 1),
           L("3.", "Trabajos realizados por la empresa para su activo", "trabajos", 1),
           M("4.", "Aprovisionamientos", "aprovisionamientos"),
           L("5.", "Otros ingresos de explotación", "otros_ingresos", 1),
           M("6.", "Gastos de personal", "personal", 1, complet)]
    if complet:
        pyg += [M("a)", "Sueldos, salarios y asimilados", "sueldos", 2),
                M("b)", "Cargas sociales", "cargas_sociales", 2)]
    pyg += [M("7.", "Otros gastos de explotación", "otros_gastos", 1, complet)]
    if complet:
        pyg += [M("", "Servicios exteriores", "servicios_exteriores", 2),
                M("", "Pérdidas, deterioro, variación de provisiones y otros gastos de gestión corriente",
                  "otros_gastos_resto", 2)]
    pyg += [M("8.", "Amortización del inmovilizado", "amortizacion"),
            L("", "Otros resultados", "otros_resultados", 1),
            L("A)", "RESULTADO DE EXPLOTACIÓN", "explotacion", 0, True),
            L("", "Ingresos financieros", "ingresos_financieros", 1),
            M("", "Gastos financieros", "gastos_financieros"),
            L("B)", "RESULTADO FINANCIERO", "financiero", 0, True),
            L("C)", "RESULTADO ANTES DE IMPUESTOS (A + B)", "antes_impuestos", 0, True),
            M("", "Impuestos sobre beneficios", "impuestos"),
            L("D)", "RESULTADO DEL EJERCICIO (C + impuestos)", "despues_impuestos", 0, True)]
    if n["otros_impuestos"] or n1["otros_impuestos"]:
        pyg += [M("", "Otros impuestos y ajustes (rubrique interne « autres résultats »)", "otros_impuestos"),
                L("", "Resultado del ejercicio (cuenta 129)", "resultado", 0, True)]
    return activo, pasivo, pyg


# Poste de la cuenta de pérdidas y ganancias pour le détail par cuenta PGC : (ordre, code, libellé)
PYG_RUBRIQUE = {
    "chiffre_affaires": (1, "1.", "Importe neto de la cifra de negocios"),
    "variation_en_cours": (2, "2.", "Variación de existencias de productos terminados y en curso de fabricación"),
    "production_immobilisee": (3, "3.", "Trabajos realizados por la empresa para su activo"),
    "approvisionnements": (4, "4.", "Aprovisionamientos"),
    "autres_produits_exploitation": (5, "5.", "Otros ingresos de explotación"),
    "remunerations": (6, "6.", "Gastos de personal"),
    "services": (7, "7.", "Otros gastos de explotación"),
    "provisions_rc": (7, "7.", "Otros gastos de explotación"),
    "autres_charges_exploitation": (7, "7.", "Otros gastos de explotación"),
    "reductions_valeur": (7, "7.", "Otros gastos de explotación"),
    "amortissements": (8, "8.", "Amortización del inmovilizado"),
    "produits_non_recurrents_exploitation": (9, "", "Otros resultados"),
    "charges_non_recurrentes_exploitation": (9, "", "Otros resultados"),
    "produits_financiers": (11, "", "Ingresos financieros"),
    "charges_financieres": (12, "", "Gastos financieros"),
    "impots": (13, "", "Impuestos sobre beneficios"),
    "autres_resultat": (14, "", "Otros impuestos y ajustes"),
}


def detail_resultat_es(ca, cb, pays="ES"):
    """Détail de la cuenta de pérdidas y ganancias par cuenta PGC, exercices N et N-1."""
    from .plans_comptables import compte_national

    dn, dn1 = ca.get("detail_resultat") or {}, cb.get("detail_resultat") or {}
    postes = {}
    for c in sorted(set(dn) | set(dn1)):
        x = dn.get(c) or dn1.get(c)
        ordre, code, libelle = PYG_RUBRIQUE.get(x["rubrique"], (99, "", x["rubrique"]))
        national, intitule = compte_national(c, pays)
        g = postes.setdefault(ordre, {"code": code, "libelle": libelle, "comptes": {}})
        ligne = g["comptes"].setdefault(national, _ligne(national, intitule or x["intitule"], ZERO, ZERO, 2))
        ligne["n"] += dn.get(c, {}).get("montant", ZERO)
        ligne["n1"] += dn1.get(c, {}).get("montant", ZERO)
    groupes = []
    for ordre in sorted(postes):
        g = postes[ordre]
        lignes = [g["comptes"][k] for k in sorted(g["comptes"])]
        groupes.append({
            "rubrique": _ligne(g["code"], g["libelle"], sum((l["n"] for l in lignes), ZERO),
                               sum((l["n1"] for l in lignes), ZERO), 1, True),
            "comptes": lignes,
            "produit": ordre in (1, 2, 3, 5, 9, 11),
        })
    return groupes


def _tipos(annee):
    annees = sorted(TIPOS)
    a = max([x for x in annees if x <= annee], default=annees[0])
    return TIPOS[a]


def categorie(cifra_negocios_anterior):
    """'MICRO' (< 1 M€), 'ERD' (< 10 M€) ou 'GENERAL', selon la cifra de negocios de l'exercice précédent."""
    c = Decimal(cifra_negocios_anterior or 0)
    if c < SEUIL_MICRO:
        return "MICRO"
    if c < SEUIL_ERD:
        return "ERD"
    return "GENERAL"


def impuesto_sociedades(base, annee, cifra_negocios_anterior):
    """(cuota íntegra, part 1, part 2, catégorie, taux 1, taux 2) – part 2 / taux 2 : micro au-delà de 50 000 €."""
    b = max(Decimal(base or 0), ZERO)
    cat = categorie(cifra_negocios_anterior)
    micro_bas, micro_haut, erd = _tipos(annee)
    if cat == "MICRO":
        t1, t2 = micro_bas, micro_haut
        p1 = (min(b, TRAMO_MICRO) * t1 / 100).quantize(Q2)
        p2 = (max(b - TRAMO_MICRO, ZERO) * t2 / 100).quantize(Q2)
    else:
        t1 = erd if cat == "ERD" else TIPO_GENERAL
        t2 = ZERO
        p1, p2 = (b * t1 / 100).quantize(Q2), ZERO
    return p1 + p2, p1, p2, cat, t1, t2


def impots_es(ca, cb, annee):
    """Estimation de l'Impuesto sobre Sociedades de l'exercice (catégorie selon la cifra de negocios N-1)."""
    x, x1 = _postes(ca), _postes(cb)
    base = max(x["antes_impuestos"], ZERO)
    cifra_anterior = x1["cifra_negocios"]
    cifra_n1_connue = bool(cifra_anterior)
    if not cifra_n1_connue:
        cifra_anterior = x["cifra_negocios"]
    cuota, p1, p2, cat, t1, t2 = impuesto_sociedades(base, annee, cifra_anterior)
    return {
        "antes_impuestos": x["antes_impuestos"], "cuota": cuota, "part1": p1, "part2": p2,
        "categorie": cat, "taux1": t1, "taux2": t2, "tramo": TRAMO_MICRO,
        "cifra_anterior": cifra_anterior, "cifra_n1_connue": cifra_n1_connue,
        "taux_effectif": (cuota / base * 100).quantize(Q2) if base else ZERO,
        "comptabilise": x["impuestos"],
    }
