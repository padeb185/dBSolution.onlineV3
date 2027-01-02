"""
Impôt annuel sur les véhicules en Suisse : les 26 cantons, règles valables en 2027.

Source : swisscarinfo.ch/fr/impot-vehicule (relevé le 02/01/2027), qui reprend les lois et calculateurs cantonaux.
Nidwald, Obwald et Valais : la source n'a pas d'exemple officiel pour recouper les montants.
Aucun canton ne perçoit de taxe d'achat. « Poids » = poids total autorisé, sauf « poids à vide » (Bâle-Ville, Genève, Tessin).
Montants en francs suisses, INDICATIFS.
"""
from datetime import date
from decimal import ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_UP, Decimal as D

from django.utils.translation import gettext as _

from .taxes_belgique import HYBRIDES, _nombre as nb, _tranche, r2
from .taxes_outils import ELEC, co2_manquant, devise, entames, paliers

# Cantons dont la taxe dépend de l'étiquette-énergie
AVEC_ETIQUETTE = ("BE", "FR", "LU", "NW", "OW", "SG", "TG", "ZG", "ZH")


def _franc(x, sens=ROUND_HALF_UP):
    return D(x).quantize(D(1), rounding=sens)


def _cinq(x, sens=ROUND_HALF_UP):
    return (D(x) * 20).quantize(D(1), rounding=sens) / 20


def _reduits(v, poids="0.8", kw="0.7"):
    """(poids, kW) pris en compte : 80 % et 70 % pour une électrique, 90 % et 85 % pour une hybride."""
    a, b = (D(poids), D(kw)) if v["energie"] == ELEC else (D("0.9"), D("0.85")) if v["energie"] in HYBRIDES else (D(1), D(1))
    return D(v["kg"]) * a, v["kw_d"] * b


def _recente(v, annees):
    """Rabais accordé l'année de la première immatriculation et les `annees` suivantes."""
    return v["jour"].year - v["premiere"].year <= annees


def argovie(v):
    if v["energie"] == "hybride":
        kg, kw = D(v["kg"]), v["kw_d"]                     # seules les hybrides rechargeables sont réduites
    else:
        kg, kw = _reduits(v)
    return _franc(90 + max(kg - 1400, 0) * D("0.085") + 90 + max(kw - 60, 0)), f"{nb(kg)} kg, {nb(kw)} kW"


def appenzell_ri(v):
    return D(200 + 3 * entames(v["kg"] - 1000, 10)), f"200 + 3 × {entames(v['kg'] - 1000, 10)}"


def appenzell_re(v):
    kg = v["kg"]
    return r2(142 + D("2.85") * entames(min(kg, 1500) - 500, 10) + D("3.35") * entames(kg - 1500, 10)), f"{kg} kg"


def berne(v):
    taux, reste, total = D("0.12") if v["energie"] == ELEC else D("0.24"), D(v["kg"]), D(0)
    while reste > 0:
        total += min(reste, 1000) * taux
        reste, taux = reste - 1000, taux * D("0.86")
    rabais = D(0)
    if _recente(v, 3):
        rabais = D("0.6") if v["energie"] == ELEC else {"A": D("0.4"), "B": D("0.2")}.get(v["etiquette"], D(0))
    return _cinq(total * (1 - rabais)), f"{v['kg']} kg" + (f" − {nb(rabais * 100)} %" if rabais else "")


def bale_campagne(v):
    montant, detail, co2 = _franc(v["kg"] * D("0.289846")), f"{v['kg']} kg × 0,2898", v["co2"]
    if v["energie"] == ELEC or (co2 and not v["avant_2021"]):
        rabais = 300 if co2 <= 124 else 150 if co2 <= 139 else 0
        if rabais and _recente(v, 3):
            montant, detail = max(montant - rabais, D(60)), f"{detail} − {rabais}"
        plus = 300 if co2 >= 200 else 150 if co2 >= 185 else 75 if co2 >= 170 else 0
        if plus:
            montant, detail = montant + plus, f"{detail} + {plus}"
    return montant, detail


def bale_ville(v):
    poids = D(v["vide"]) / 10 * D("1.25")
    if v["energie"] == ELEC:
        return _cinq(poids), f"{v['vide']} kg"
    return _cinq(poids + D(str(v["co2"])) * D("1.6") if v["co2"] else poids * D("3.5")), f"{v['vide']} kg + {nb(v['co2'])} g × 1,60"


FRIBOURG = [(25, 259), (50, 327), (75, 396), (100, 464), (125, 532), (150, 601), (175, 690), (200, 780), (225, 869), (250, 958),
            (300, 1137), (350, 1316), (None, 1495)]


def fribourg(v):
    rabais = D("0.3") if v["etiquette"] == "A" else D(0)
    rabais += D("0.3") if v["energie"] == ELEC else D("0.15") if v["energie"] in HYBRIDES + ("gnc", "gpl") else D(0)
    return _franc(_tranche(FRIBOURG, v["kw_d"]) * (1 - rabais)), f"{nb(v['kw_d'])} kW" + (f" − {nb(rabais * 100)} %" if rabais else "")


GENEVE_CO2 = [(120, "0.25"), (135, "0.75"), (155, "1.25"), (175, "2.25"), (200, "3.5"), (250, "4.5"), (300, "8"), (None, "12")]
GENEVE_ELEC = [(1400, 0), (1650, 50), (1750, 100), (1900, 200), (2100, 400), (2300, 600), (2400, 800), (2500, 1100), (2600, 1200),
               (None, 1400)]


def geneve(v):
    if v["energie"] == ELEC:
        plus, detail = D(_tranche(GENEVE_ELEC, v["vide"])), f"120 + {_tranche(GENEVE_ELEC, v['vide'])} ({v['vide']} kg)"
    elif not v["co2"]:
        plus, detail = D(500), "120 + 500"
    else:
        taux = _tranche(GENEVE_CO2, v["co2"])
        plus, detail = D(str(v["co2"])) * D(taux), f"120 + {nb(v['co2'])} g × {nb(taux)}"
    if v["energie"] != ELEC and v["euro"] < 3:
        plus, detail = plus + 200, detail + " + 200"
    return r2(120 + plus), detail


def glaris(v):
    kg, kw = _reduits(v)
    return _franc((kg * D("0.131") + kw * D("0.93")) * (D("0.75") if v["energie"] == ELEC else 1), ROUND_CEILING), f"{nb(kg)} kg, {nb(kw)} kW"


def grisons(v):
    kg, kw, part = D(v["kg"]), v["kw_d"], D(1)
    if v["energie"] in (ELEC, "phev"):
        kg, kw = _reduits(v)
        kw, part = _franc(kw, ROUND_CEILING), D("0.4") if v["energie"] == ELEC else D("0.7")
    montant = (kg * D("0.201") + paliers(kw, [(90, "1.10"), (90, "1.65"), (None, "2.20")])) * part
    return _franc(montant), f"{nb(kg)} kg, {nb(kw)} kW" + (f" × {nb(part)}" if part < 1 else "")


def jura(v):
    montant = (paliers(v["kg"], [(1200, "0.075"), (600, "0.28"), (None, "0.29")])
               + paliers(v["kw_d"], [(52, "0.10"), (23, "0.20"), (36, "0.28"), (51, "0.32"), (None, "0.34")])
               + paliers(v["co2"], [(118, "0.45"), (31, "1.35"), (44, "1.80"), (None, "2.25")]))
    if v["energie"] == ELEC and v["jour"] < date(2027, 7, 1):
        montant *= D("0.8")
    return _cinq(min(montant, D(1015))), f"{v['kg']} kg, {nb(v['kw_d'])} kW, {nb(v['co2'])} g"


def lucerne(v):
    montant = _franc(v["kg"] * D("0.139") + paliers(v["kw_d"], [(75, "0.81"), (75, "1.215"), (None, "1.62")]))
    part = D("0.8") if v["energie"] == ELEC else D(1)
    seuil = D("46.8") if v["premiere"].year >= 2025 else 59
    if v["etiquette"] in ("A", "B") and v["co2"] < seuil and v["age"] < 5:
        part *= D("0.2")
    elif v["energie"] != ELEC and (v["euro"] <= 3 or v["co2"] >= D("187.2")):
        part = D("1.15")
    return _franc(montant * part), f"{v['kg']} kg, {nb(v['kw_d'])} kW" + (f" × {nb(part)}" if part != 1 else "")


def neuchatel(v):
    if v["energie"] == ELEC:
        return D(250), _("part fixe")
    co2 = D(str(v["co2"])) - (0 if v["avant_2021"] or v["norme"] == "NEDC" else 23)
    age = max(v["jour"].year - v["premiere"].year - 1, 0)
    montant = 250 + max(co2, 0) * 4 - age * 15 - 238
    return max(montant * (D("0.8") if v["energie"] == "gnc" else 1), D(250)), f"250 + {nb(co2)} × 4 − {age} × 15 − 238"


def nidwald(v):
    if v["energie"] == ELEC:
        kg = v["kg"]
        return r2((200 + 12 * entames(min(kg, 2500) - 1000, 100) + 10 * entames(kg - 2500, 100)) * D("0.25")), f"{kg} kg × 0,25"
    if v["etiquette"] == "A" and v["age"] < 3:
        return D(0), _("étiquette A : exonérée 36 mois")
    cc = v["cylindree"]
    montant = D(160 + 15 * entames(min(cc, 2500) - 800, 100) + 18 * entames(min(cc, 4000) - 2500, 100) + 21 * entames(cc - 4000, 100))
    part = D("0.5") if v["energie"] in HYBRIDES else D("0.25") if v["energie"] == "gnc" else D(1)
    return r2(montant * part), f"{cc} cm³" + (f" × {nb(part)}" if part < 1 else "")


def obwald(v):
    if v["energie"] == ELEC:
        return D(125), _("forfait")
    montant, rabais = D(200 + 14 * entames(v["cylindree"] - 800, 100)), D(0)
    if v["age"] < 2:
        rabais = max({"A": D("0.5"), "B": D("0.25")}.get(v["etiquette"], D(0)), D("0.5") if v["energie"] in HYBRIDES else D(0))
    if v["energie"] in ("gnc", "gpl"):
        rabais = max(rabais, D("0.3"))
    return r2(montant * (1 - rabais) + (60 if v["etiquette"] == "G" else 0)), f"{v['cylindree']} cm³" + (f" − {nb(rabais * 100)} %" if rabais else "")


def saint_gall(v):
    montant = _franc((D(v["kg"]) * D("0.182") + v["kw_d"] * D("1.27")) * D("0.9"))
    e, part = v["etiquette"], D(0)
    if v["premiere"] >= date(2002, 10, 1):
        part = D("0.25") if e == "G" else D("0.125") if e == "F" else D(0)
        if e in ("A", "B") and _recente(v, 7):
            part = D("-0.5") if e == "A" else D("-0.25")
    ajout = _franc(abs(montant * part)) * (-1 if part < 0 else 1)
    return montant + ajout, f"{v['kg']} kg, {nb(v['kw_d'])} kW" + (f", {nb(part * 100)} %" if part else "")


def schaffhouse(v):
    if v["energie"] == ELEC:
        return D(120 + 3 * entames(v["kw_d"] - 30, 5)), f"{nb(v['kw_d'])} kW"
    return D(120 + 12 * entames(v["cylindree"] - 800, 100)), f"{v['cylindree']} cm³"


def soleure(v):
    kw = D(0) if v["energie"] == ELEC else v["kw_d"]
    return _cinq(v["kg"] * D("0.1") + kw * D("1.15"), ROUND_FLOOR), f"{v['kg']} kg × 0,10 + {nb(kw)} kW × 1,15"


def schwytz(v):
    montant = D(str(float(v["kw_d"]) ** 0.9 / v["kg"] ** 0.05 * 7.125))
    return max(_franc(montant), D(160)), f"{nb(v['kw_d'])} kW, {v['kg']} kg"


def thurgovie(v):
    cc = 0 if v["energie"] == ELEC else v["cylindree"]
    e, part = v["etiquette"], D(1)
    if e in ("A", "B") and _recente(v, 4):
        part = D("0.5") if e == "A" else D("0.75")
    elif e in ("F", "G"):
        part = D("1.5")
    return r2((96 + 24 * entames(cc - 450, 200)) * part), (f"{cc} cm³" if cc else _("Électrique")) + (f" × {nb(part)}" if part != 1 else "")


TESSIN = {"essence": "2.4", "diesel": "2.5", "hybride": "1.4", "phev": "1.4", ELEC: "0.2", "gnc": "1.9", "gpl": "2.0"}


def tessin(v):
    k = D(TESSIN.get(v["energie"], "2.7"))
    return r2(v["vide"] * D("0.1") + v["kw_d"] * k), f"{v['vide']} kg × 0,1 + {nb(v['kw_d'])} kW × {nb(k)}"


def uri(v):
    dizaines = entames(v["kg"], 10)
    taux = D("1.8") if dizaines <= 150 else D("2.0") if dizaines <= 200 else D("2.2")
    part = D(2) / 3 if v["energie"] == ELEC else D(1)
    return max(_franc(r2(dizaines * taux * part), ROUND_CEILING), D(50)), f"{dizaines} × {nb(taux)}" + (" × 2/3" if part < 1 else "")


VAUD_WLTP = [(0, "0.1"), (117, "0.25"), (148, "0.4"), (186, "1"), (222, "1.15"), (247, "1.25"), (None, "1.4")]
VAUD_NEDC = [(0, "0.1"), (94, "0.25"), (119, "0.4"), (149, "1"), (179, "1.15"), (199, "1.25"), (None, "1.4")]


def vaud(v):
    if v["energie"] == ELEC and v["age"] < 2 and v["premiere"].year >= 2024:
        return D(0), _("électrique neuve : exonérée 24 mois")
    kg = v["kg"] * (D("0.75") if v["energie"] == ELEC else D(1))
    montant = paliers(kg, [(2500, "0.15"), (None, "0.30")]) + paliers(v["kw_d"], [(100, "1.60"), (None, "4.00")])
    nedc = v["avant_2021"] or v["norme"] == "NEDC"
    part = D("0.1") if v["energie"] == ELEC else D(_tranche(VAUD_NEDC if nedc else VAUD_WLTP, v["co2"])) if v["co2"] else D("1.25")
    return _cinq(montant * part, ROUND_CEILING), f"({nb(kg)} kg, {nb(v['kw_d'])} kW) × {nb(part)}"


def valais(v):
    if v["energie"] == ELEC:
        return D(90 + 15 * entames(v["kw_d"] - 10, 30)), f"{nb(v['kw_d'])} kW"
    cc = v["cylindree"]
    base, debut = (145, 1000) if cc <= 1300 else (200, 1400) if cc <= 2900 else (400, 3000)
    return r2(base + D("11.5") * entames(cc - debut, 100)), f"{cc} cm³"


def zoug(v):
    if v["etiquette"] in ("A", "B") and v["premiere"].year >= 2027 and v["co2"] < D("46.8") and _recente(v, 1):
        return D(40), _("bonus étiquette A ou B")
    kg, kw = (D(v["kg"]), v["kw_d"]) if v["energie"] == "hybride" else _reduits(v)
    return max(_franc(kg * D("0.083") + kw * D("1.2")), D(40)), f"{nb(kg)} kg, {nb(kw)} kW"


ZURICH_CC = [(1200, 69), (1400, 88), (1600, 108), (1800, 128), (2000, 148), (2500, 208), (3000, 358), (3500, 508), (4000, 658),
             (4500, 808), (5000, 958), (5500, 1108), (6000, 1258)]
ZURICH_KG = [(1200, 50), (1400, 70), (1600, 100), (1800, 130), (2000, 160), (2200, 190), (2400, 310), (2600, 430), (2800, 550),
             (3000, 670), (3200, 790), (3500, 930)]


def zurich(v):
    if v["energie"] == ELEC:
        return D(0), _("Électrique exonérée")
    cc, kg = v["cylindree"], v["kg"]
    a = next((m for maxi, m in ZURICH_CC if cc <= maxi), 1258 + 300 * entames(cc - 6000, 1000))
    b = next((m for maxi, m in ZURICH_KG if kg <= maxi), 930 + 260 * entames(kg - 3500, 500))
    part = D(1)
    if v["co2"] and v["co2"] <= 130 and _recente(v, 3):
        part = {"A": D("0.2"), "B": D("0.5")}.get(v["etiquette"], D(1))
    return r2((a + b) * part), f"{a} ({cc} cm³) + {b} ({kg} kg)" + (f" × {nb(part)}" if part < 1 else "")


# code → (nom, fonction, données utilisées : p = poids total, v = poids à vide, k = puissance, c = cylindrée, g = CO2)
CANTONS = {
    "CH-AG": ("Argovie", argovie, "pk"), "CH-AI": ("Appenzell Rhodes-Intérieures", appenzell_ri, "p"),
    "CH-AR": ("Appenzell Rhodes-Extérieures", appenzell_re, "p"), "CH-BE": ("Berne", berne, "p"),
    "CH-BL": ("Bâle-Campagne", bale_campagne, "pg"), "CH-BS": ("Bâle-Ville", bale_ville, "vg"),
    "CH-FR": ("Fribourg", fribourg, "k"), "CH-GE": ("Genève", geneve, "vg"), "CH-GL": ("Glaris", glaris, "pk"),
    "CH-GR": ("Grisons", grisons, "pk"), "CH-JU": ("Jura", jura, "pkg"), "CH-LU": ("Lucerne", lucerne, "pkg"),
    "CH-NE": ("Neuchâtel", neuchatel, "g"), "CH-NW": ("Nidwald", nidwald, "c"), "CH-OW": ("Obwald", obwald, "c"),
    "CH-SG": ("Saint-Gall", saint_gall, "pk"), "CH-SH": ("Schaffhouse", schaffhouse, "c"),
    "CH-SO": ("Soleure", soleure, "pk"), "CH-SZ": ("Schwytz", schwytz, "pk"), "CH-TG": ("Thurgovie", thurgovie, "c"),
    "CH-TI": ("Tessin", tessin, "vk"), "CH-UR": ("Uri", uri, "p"), "CH-VD": ("Vaud", vaud, "pkg"),
    "CH-VS": ("Valais", valais, "c"), "CH-ZG": ("Zoug", zoug, "pk"), "CH-ZH": ("Zurich", zurich, "pc"),
}


def suisse(v):
    nom, calcul, donnees = CANTONS[v["region"]]
    canton, electrique = v["region"][3:], v["energie"] == ELEC
    exoneree = electrique and canton in ("ZH", "OW", "NE", "TG")
    alertes = [devise(_("francs suisses"))]
    if electrique and canton == "NW":
        donnees = "p"
    elif electrique and canton in ("SH", "VS"):
        donnees = "k"
    v["kg"], v["vide"], v["kw_d"] = v["mma"] or 1900, v["masse"] or 1400, D(str(v["kw"]))
    if electrique:
        v["co2"] = 0
    if not exoneree:
        if "p" in donnees and not v["mma"]:
            alertes.append(_("Poids inconnu : calcul fait avec un poids total de 1 900 kg."))
        elif "p" in donnees and v["mma_estimee"]:
            alertes.append(_("Poids total estimé à %(mma)s kg d'après le poids et le nombre de places : indiquez celui du permis de "
                             "circulation pour un montant exact.") % {"mma": v["mma"]})
        if "v" in donnees and not v["masse"]:
            alertes.append(_("Poids inconnu : calcul fait avec un poids à vide de 1 400 kg."))
        if "k" in donnees and not v["kw"]:
            alertes.append(_("Puissance inconnue : la taxe annuelle est sous-estimée."))
        if "k" in donnees and v["energie"] in HYBRIDES and v["kw"]:
            alertes.append(_("Hybride : utilisez la puissance inscrite sur le permis de circulation."))
        if "c" in donnees and not electrique and not v["cylindree"]:
            alertes.append(_("Cylindrée inconnue : la taxe annuelle est sous-estimée."))
    if "g" in donnees and canton not in ("GE", "BS", "VD"):
        alertes += co2_manquant(v)
    if canton == "BL" and not electrique and v["avant_2021"]:
        alertes.append(_("Bâle-Campagne : bonus ou malus CO2 non compté pour une première immatriculation avant 2021."))
    if canton == "BS" and electrique:
        alertes.append(_("Bâle-Ville : la source se contredit sur le rabais de 50 % des électriques en 2027 ; il n'est pas compté."))
    if canton in AVEC_ETIQUETTE and not v["etiquette"] and not (canton in ("ZH", "OW") and electrique):
        alertes.append(_("Étiquette-énergie non indiquée : le bonus ou le malus du canton n'est pas compté."))
    if canton in ("NW", "OW", "VS"):
        alertes.append(_("Canton sans exemple officiel publié : montant calculé d'après le barème, non recoupé."))
    if v["importe"]:
        alertes.append(_("Véhicule importé : l'impôt fédéral sur les automobiles, la TVA et les droits de douane ne sont pas comptés."))
    montant, detail = calcul(v)
    return {"lignes": [], "annuelle": r2(montant), "annuelle_detail": f"{nom} : {detail}", "alertes": alertes}
