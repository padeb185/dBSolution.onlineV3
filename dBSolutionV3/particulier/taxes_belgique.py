"""
Taxes automobiles belges d'un véhicule de tourisme : mise en circulation (TMC / BIV) et taxe annuelle, par région.

Règles et sources (relevées le 02/01/2027, montants du 01/07/2026 au 30/06/2027) :
  • Wallonie, TMC depuis le 01/07/2025 : MB (kW, âge) × CO2 / 136 (WLTP) ou 115 (NEDC) × MMA / 1838 × coefficient
    d'énergie ; de 50 à 9 000 €. SPW Finances (barème TMC et dépliant RTMC), myautotaxes.com, assurances-autos.be.
    Électrique : pas de facteur CO2. Hybride : CO2 combiné simple, jamais la valeur pondérée d'une rechargeable.
  • Bruxelles, TMC : le plus élevé des barèmes CV fiscaux et kW, dégressif avec l'âge (moniteurautomobile.be,
    readytoroad.be).
  • Flandre, BIV : ((CO2 × f × q) / 246)^6 × 4500 + c, × correction d'âge (belastingrekenaar.be, myautotaxes.com).
  • Flandre, taxe annuelle des voitures immatriculées depuis le 01/01/2027 : base (MMA) × facteur CO2 + correction de
    cylindrée + correction diesel, + 10 % d'opdeciem (avant-projet de décret et exposé des motifs, themis.vlaanderen.be ;
    vote du Parlement flamand du 17/12/2026 d'après legarageprive.be).
  • Wallonie et Bruxelles, taxe annuelle : CV fiscaux (cylindrée).
Puissance d'une hybride : celle du moteur thermique seul (case P.2 du certificat d'immatriculation).
Fonctions pures, sans base de données. Montants INDICATIFS.
"""
import math
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal as D

from django.utils.translation import gettext as _

REGIONS = ("wallonie", "bruxelles", "flandre")
CO2_HYPOTHESE = 136                              # valeur neutre de la formule wallonne, si le CO2 est inconnu
MMA_REFERENCE = 1838
ELECTRIQUE, HYBRIDES = "electrique", ("hybride", "phev")

# Chevaux fiscaux selon la cylindrée (cm³) : (cylindrée maximale, CV)
CV_BE = [(750, 4), (950, 5), (1150, 6), (1350, 7), (1550, 8), (1750, 9), (1950, 10), (2150, 11), (2350, 12),
         (2550, 13), (2750, 14), (3050, 15), (3250, 16), (3450, 17), (3650, 18), (3850, 19), (4050, 20)]
# Taxe annuelle Wallonie / Bruxelles par CV ; 13, 14, 16 à 19 CV interpolés
TAXE_CIRC_BE = {4: 107.18, 5: 134.11, 6: 193.91, 7: 253.31, 8: 313.24, 9: 373.16, 10: 432.30, 11: 561.00, 12: 689.70,
                13: 818.31, 14: 946.92, 15: 1075.54, 16: 1408.79, 17: 1742.03, 18: 2075.28, 19: 2408.52, 20: 2741.77}
# Supplément annuel LPG (Wallonie, Bruxelles) : (CV maximum, montant)
SUPPLEMENT_LPG = [(7, "89.16"), (13, "148.68"), (None, "208.20")]
# Dégressivité du montant de base selon l'âge révolu (Wallonie, Bruxelles) ; 15 ans et plus : minimum
AGE_TMC = ["1", "0.9", "0.8", "0.7", "0.6", "0.55", "0.5", "0.45", "0.4", "0.35", "0.3", "0.25", "0.2", "0.15", "0.1"]
TMC_WAL_BASE = [(70, "64.01"), (85, "128.02"), (100, "515.20"), (110, "902.37"), (120, "1289.55"), (155, "2579.10"),
                (None, "5159.25")]
TMC_WAL_ELEC = [(120, "0.01"), (155, "0.10"), (249, "0.18"), (None, "0.26")]
# Bruxelles : (CV maximum, kW maximum, montant)
TMC_BRU = [(8, 70, "78.88"), (10, 85, "157.76"), (11, 100, "634.89"), (14, 110, "1112.01"), (15, 120, "1589.14"),
           (17, 155, "3178.28"), (None, None, "6357.85")]
# Flandre, BIV : composante air c par euronorme (diesel, autres carburants)
BIV_AIR = {0: (3965.46, 1577.21), 1: (1163.40, 705.35), 2: (862.26, 210.92), 3: (683.30, 132.31), 4: (646.88, 31.76),
           5: (636.20, 28.54), 6: (628.89, 28.54)}
BIV_CARBURANT = {"gpl": 0.88, "gnc": 0.93}
# Flandre, taxe annuelle 2027 : (limite incluse, valeur)
VL_BASE = [(1300, 27), (1400, 33), (1500, 40), (1600, 41), (1700, 43), (1800, 52), (1900, 66), (2000, 82), (2100, 94),
           (2200, 108), (2300, 115), (2500, 137), (2600, 156), (3100, 159), (None, 217)]
VL_CO2_DEPUIS_2021 = [(25, "1.00"), (50, "1.04"), (175, "1.84"), (200, "2.87"), (225, "3.61"), (250, "5.60"),
                      (275, "10.68"), (350, "15.66"), (375, "18.15"), (400, "19.56"), (None, "26.98")]
VL_CO2_AVANT_2021 = [(25, "1.31"), (50, "1.32"), (75, "2.04"), (115, "2.37"), (140, "2.54"), (145, "2.98"),
                     (150, "3.13"), (175, "3.51"), (200, "4.48"), (225, "5.76"), (250, "7.86"), (275, "10.35"),
                     (300, "13.38"), (None, "23.52")]
VL_CC = [(2400, 0), (2600, 500), (2800, 750), (3000, 1000), (3250, 1500), (3500, 2000), (3750, 2500), (4000, 3000),
         (4250, 3500), (4500, 4000), (4750, 4500), (5000, 5000), (6000, 6000), (None, 7000)]
VL_DIESEL = {6: 0, 5: 100, 4: 150}               # euro 3 et moins : 200
# Charge utile moyenne (MMA − poids) selon les places : voitures immatriculées depuis 2010, registre néerlandais RDW
CHARGE_UTILE = {1: 250, 2: 250, 3: 350, 4: 370, 5: 500, 6: 600, 7: 680}


def r2(x):
    return D(str(x or 0)).quantize(D("0.01"), rounding=ROUND_HALF_UP)


def _tranche(bareme, valeur):
    return next(ligne[-1] for ligne in bareme if ligne[0] is None or valeur <= ligne[0])


def cv_belges(cylindree):
    if not cylindree:
        return 4
    for maxi, cv in CV_BE:
        if cylindree <= maxi:
            return cv
    return 20 + math.ceil((cylindree - 4050) / 200)


def mma_estimee(poids, places=None):
    """Masse maximale autorisée estimée d'après le poids en ordre de marche et le nombre de places."""
    if not poids:
        return None
    return int(poids) + (CHARGE_UTILE.get(int(places or 5)) or 900)


def euronorme(premiere_immatriculation):
    """Euronorme probable d'après la 1re immatriculation (obligation pour toutes les voitures neuves)."""
    for norme, debut in ((6, date(2015, 9, 1)), (5, date(2011, 1, 1)), (4, date(2006, 1, 1)), (3, date(2001, 1, 1)),
                         (2, date(1997, 1, 1)), (1, date(1993, 1, 1))):
        if premiere_immatriculation >= debut:
            return norme
    return 0


def preparer(p, aujourdhui=None):
    """
    Complète les données du véhicule. p : energie, co2, co2_norme (WLTP / NEDC), co2_simple (hybride rechargeable),
    kw, kw_thermique (hybrides), cylindree, masse (poids), mma, places, age (années), euro.
    """
    jour = aujourdhui or date.today()
    age = float(p.get("age") or 0)
    premiere = jour - timedelta(days=round(age * 365.25))
    hybride = p.get("energie") in HYBRIDES
    euro = p.get("euro")
    v = {
        "energie": p.get("energie") or "essence", "jour": jour, "age": int(age), "premiere": premiere,
        "avant_2021": premiere < date(2021, 1, 1),
        "norme": p.get("co2_norme") if p.get("co2_norme") in ("WLTP", "NEDC") else "WLTP",
        "co2": p.get("co2") or 0, "co2_simple": p.get("co2_simple") or 0,
        "kw": (p.get("kw_thermique") if hybride and p.get("kw_thermique") else p.get("kw")) or 0,
        "cylindree": p.get("cylindree") or 0, "cv": cv_belges(p.get("cylindree")),
        "mma": p.get("mma") or mma_estimee(p.get("masse"), p.get("places")), "mma_estimee": not p.get("mma"),
        "euro": int(euro) if euro not in (None, "") else euronorme(premiere),
        "euro_estimee": euro in (None, ""),
    }
    v["co2_wallonie"] = (v["co2_simple"] or v["co2"]) if v["energie"] == "phev" else v["co2"]
    return v


def alertes(v, region, p):
    """Ce qui manque ou reste estimé, pour la région choisie."""
    res, electrique = [], v["energie"] == ELECTRIQUE
    hybride = v["energie"] in HYBRIDES
    if not electrique and region != "bruxelles" and not v["co2"]:
        res.append(_("CO2 inconnu : calcul fait avec %(co2)s g/km, à remplacer par la valeur du certificat.") % {"co2": CO2_HYPOTHESE})
    if region in ("wallonie", "bruxelles") and not v["kw"]:
        res.append(_("Puissance inconnue : la taxe de mise en circulation est sous-estimée."))
    if hybride and region in ("wallonie", "bruxelles") and v["kw"] and not p.get("kw_thermique"):
        res.append(_("Hybride : la taxe se calcule sur la puissance du moteur thermique seul (case P.2). Sans elle, la "
                     "puissance totale est utilisée et la taxe peut être surestimée."))
    if v["energie"] == "phev" and region == "wallonie" and not v["co2_simple"]:
        res.append(_("Hybride rechargeable : la Wallonie utilise le CO2 combiné simple, plus élevé que la valeur pondérée "
                     "du catalogue. Sans lui, la taxe est sous-estimée."))
    if region != "bruxelles" and not (electrique and region == "flandre"):
        if not v["mma"]:
            res.append(_("Poids inconnu : calcul fait avec une masse maximale de %(mma)s kg.") % {"mma": MMA_REFERENCE})
        elif v["mma_estimee"]:
            res.append(_("Masse maximale autorisée estimée à %(mma)s kg d'après le poids et le nombre de places : indiquez "
                         "celle du certificat (case F.2) pour un montant exact.") % {"mma": v["mma"]})
    if region == "flandre" and not electrique:
        if v["avant_2021"] and v["norme"] == "WLTP" and v["co2"]:
            res.append(_("Voiture immatriculée avant 2021 : la Flandre utilise sa valeur NEDC, plus basse que la valeur WLTP."))
        if v["euro_estimee"] and v["energie"] == "diesel":
            res.append(_("Norme euro %(euro)s déduite de l'âge du véhicule.") % {"euro": v["euro"]})
        if v["energie"] == "gpl":
            res.append(_("LPG : supplément annuel non compté pour la Flandre."))
    if v["age"] >= 30:
        res.append(_("Véhicule de 30 ans ou plus : des forfaits d'ancêtre peuvent s'appliquer."))
    return res


def _nombre(x):
    texte = f"{D(str(x)).normalize():f}"
    return texte.replace(".", ",")


def tmc_wallonie(v):
    """(montant, détail du calcul)."""
    if v["age"] >= 30:
        return D("61.50"), _("Forfait ancêtre (30 ans et plus)")
    base = D(_tranche(TMC_WAL_BASE, v["kw"]))
    if v["age"]:
        base = max(base * D(AGE_TMC[v["age"]] if v["age"] < len(AGE_TMC) else "0"), D("61.50"))
    mma = D(v["mma"] or MMA_REFERENCE)
    facteurs = [f"{_nombre(r2(base))} €"]
    montant = base
    if v["energie"] == ELECTRIQUE:
        coef = D(_tranche(TMC_WAL_ELEC, v["kw"]))
    else:
        coef = D("0.8") if v["energie"] in HYBRIDES else D(1)
        diviseur = 115 if v["norme"] == "NEDC" else 136
        co2 = v["co2_wallonie"] or CO2_HYPOTHESE * diviseur / 136
        montant = montant * D(str(co2)) / diviseur
        facteurs.append(f"{_nombre(r2(co2))} / {diviseur}")
    montant = montant * mma / MMA_REFERENCE * coef
    facteurs += [f"{mma} / {MMA_REFERENCE}", _nombre(coef)]
    return r2(min(max(montant, D(50)), D(9000))), " × ".join(facteurs)


def tmc_bruxelles(v):
    if v["energie"] == ELECTRIQUE:
        return D("78.88"), _("Montant minimum (électrique)")
    par_cv = next(m for cv, _k, m in TMC_BRU if cv is None or v["cv"] <= cv)
    par_kw = next(m for _c, kw, m in TMC_BRU if kw is None or v["kw"] <= kw)
    base = max(D(par_cv), D(par_kw))
    coef = D(AGE_TMC[v["age"]] if v["age"] < len(AGE_TMC) else "0")
    montant = max(base * coef, D("78.88"))
    detail = f"max({v['cv']} CV : {_nombre(par_cv)} €, {_nombre(r2(v['kw']))} kW : {_nombre(par_kw)} €)"
    if v["age"]:
        detail += f" × {_nombre(coef)}"
    if v["energie"] == "gpl":                     # réduction LPG : 634,89 → 252,67 € ; jamais négatif
        montant, detail = max(montant - D("382.22"), D(0)), detail + " − 382,22 € (LPG)"
    return r2(montant), detail


def biv_flandre(v):
    if v["energie"] == ELECTRIQUE:
        return D("61.50"), _("Forfait électrique (immatriculation depuis 2026)")
    f = BIV_CARBURANT.get(v["energie"], 1)
    air = BIV_AIR[v["euro"]][0 if v["energie"] == "diesel" else 1]
    annee = v["jour"].year
    co2 = float(v["co2"] or CO2_HYPOTHESE)
    if v["norme"] == "NEDC":
        x = 63.0 + 4.5 * (annee - 2026)
        terme, texte = co2 * f + x, f"(({_nombre(co2)} × {_nombre(f)} + {_nombre(x)}) / 246)⁶"
    else:
        q = round(1.07 + 0.035 * (annee - 2021), 3)
        terme, texte = co2 * f * q, f"(({_nombre(co2)} × {_nombre(f)} × {_nombre(q)}) / 246)⁶"
    lc = max(1 - 0.1 * v["age"], 0.1)
    montant = ((terme / 246) ** 6 * 4500 + air) * lc
    return r2(min(max(montant, 58.16), 14539.31)), f"({texte} × 4500 + {_nombre(r2(air))} €) × {_nombre(r2(lc))}"


def annuelle_cv(v):
    """Wallonie et Bruxelles."""
    if v["energie"] == ELECTRIQUE:
        return D("107.18"), _("Montant minimum (électrique)")
    cv = v["cv"]
    montant = r2(TAXE_CIRC_BE[max(cv, 4)]) if cv <= 20 else r2(2741.77 + (cv - 20) * 149.56)
    detail = f"{cv} CV"
    if v["energie"] == "gpl":
        supplement = D(_tranche(SUPPLEMENT_LPG, cv))
        montant, detail = montant + supplement, f"{detail} + {_nombre(supplement)} € (LPG)"
    return montant, detail


def annuelle_flandre(v):
    if v["energie"] == ELECTRIQUE:
        return D("107.16"), _("Forfait électrique (immatriculation depuis 2026)")
    base = _tranche(VL_BASE, v["mma"] or MMA_REFERENCE)
    facteur = D(_tranche(VL_CO2_AVANT_2021 if v["avant_2021"] else VL_CO2_DEPUIS_2021,
                         round(v["co2"] or CO2_HYPOTHESE)))
    cc = _tranche(VL_CC, v["cylindree"])
    diesel = VL_DIESEL.get(v["euro"], 200) if v["energie"] == "diesel" else 0
    montant = max(base * facteur + cc + diesel, D(31)) * D("1.10")
    detail = f"{base} € × {_nombre(facteur)}" + (f" + {cc} €" if cc else "") + (f" + {diesel} € (diesel)" if diesel else "")
    return r2(montant), (f"({detail})" if cc or diesel else detail) + " × 1,10"


CALCULS = {"wallonie": (tmc_wallonie, annuelle_cv), "bruxelles": (tmc_bruxelles, annuelle_cv),
           "flandre": (biv_flandre, annuelle_flandre)}


def taxes(p, region, aujourdhui=None):
    """Taxes du véhicule dans la région choisie, comparaison des trois régions, données retenues et alertes."""
    region = region if region in REGIONS else "wallonie"
    v = preparer(p, aujourdhui)
    noms = {"wallonie": _("Wallonie"), "bruxelles": _("Bruxelles"), "flandre": _("Flandre")}
    regions = []
    for code in REGIONS:
        (achat, d_achat), (an, d_an) = (calcul(v) for calcul in CALCULS[code])
        regions.append({"code": code, "nom": noms[code], "achat": achat, "achat_detail": d_achat, "annuelle": an,
                        "annuelle_detail": d_an, "choisie": code == region})
    choisie = next(r for r in regions if r["choisie"])
    return {"region": region, "achat": choisie["achat"], "annuelle": choisie["annuelle"], "regions": regions,
            "alertes": alertes(v, region, p),
            "vehicule": {"kw": v["kw"], "ch": round(v["kw"] / 0.7355) if v["kw"] else None, "cv": v["cv"],
                         "co2": v["co2_wallonie"] if region == "wallonie" else v["co2"], "norme": v["norme"],
                         "mma": v["mma"], "mma_estimee": v["mma_estimee"], "euro": v["euro"], "age": v["age"]}}
