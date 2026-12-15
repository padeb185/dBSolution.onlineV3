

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
