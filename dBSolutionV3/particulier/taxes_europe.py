"""
Taxes d'achat et taxe annuelle : Portugal, Irlande, Danemark, Suède, Finlande, Norvège.
Même contrat que taxes_pays.py. Règles relevées le 02/01/2027 :
  PT  ISV et IUC (growinportugal.com ; barème 2026 encore affiché, 2027 à confirmer)
  IE  VRT 2027 (vrt.ie : barème annoncé au budget 2027) ; motor tax (irishcars.ie, odo.ie)
  DK  registreringsafgift 2027 (hjemmy.dk, danskmotorfinans.dk, loi L 105 pour les électriques) ; ejerafgift (bildrift.dk)
  SE  fordonsskatt 2027 (taux relevés sur des sites suédois)
  FI  autovero et ajoneuvovero 2026 (laskee.com) : points du barème publié, interpolés
  NO  engangsavgift et trafikkforsikringsavgift 2027 (regjeringen.no), bruksfradrag (skatteetaten.no) ;
      omregistreringsavgift : montants de 2026
Montants INDICATIFS, dans la devise du pays.
"""
from datetime import date
from decimal import Decimal as D

from django.utils.translation import gettext as _

from .taxes_belgique import _nombre as nb, _tranche, r2
from .taxes_outils import ELEC, alerte_occasion, co2_manquant, devise, entames, est_import, interpoler, paliers


# ------------------------------------------------------------------ Portugal
ISV_CC = [(1000, "1.09", "849.03"), (1250, "1.18", "850.69"), (None, "5.61", "6194.88")]
ISV_ESSENCE = [(110, "0.44", "43.02"), (115, "1.10", "115.80"), (120, "1.38", "147.79"), (130, "5.27", "619.17"),
               (145, "6.38", "762.73"), (175, "41.54", "5819.56"), (195, "51.38", "7247.39"), (235, "193.01", "34190.52"),
               (None, "233.81", "41910.96")]
ISV_DIESEL = [(110, "1.72", "11.50"), (120, "18.96", "1906.19"), (140, "65.04", "7360.85"), (150, "127.40", "16080.57"),
              (160, "160.81", "21176.06"), (170, "221.69", "29227.38"), (190, "274.08", "36987.98"), (None, "282.35", "38271.32")]
ISV_AGE = [(1, 10), (2, 20), (3, 28), (4, 35), (5, 43), (6, 52), (7, 60), (8, 65), (9, 70), (10, 75), (None, 80)]
IUC_CC = [(1250, "31.77"), (1750, "63.74"), (2500, "127.35"), (None, "435.84")]
IUC_DIESEL = [(1250, "5.02"), (1750, "10.07"), (2500, "20.12"), (None, "68.85")]
IUC_CO2 = ["65.15", "97.63", "212.04", "363.25"]
IUC_ADICIONAL = ["0", "0", "31.77", "63.74"]


def _ligne(bareme, valeur):
    return next(l for l in bareme if l[0] is None or valeur <= l[0])


def portugal(v):
    lignes, alertes, cc, co2 = [], alerte_occasion(v), v["cylindree"], D(str(v["co2"]))
    diesel = v["energie"] == "diesel"
    if v["energie"] == ELEC:
        if est_import(v):
            lignes.append(("isv", _("ISV (taxe d'achat)"), D("0.00"), _("Électrique exonérée")))
        return {"lignes": lignes, "annuelle": D(0), "annuelle_detail": _("Électrique exonérée"), "alertes": alertes}
    if not cc:
        alertes.append(_("Cylindrée inconnue : les taxes sont sous-estimées."))
    alertes += co2_manquant(v)
    if est_import(v):
        _m, t1, a1 = _ligne(ISV_CC, cc)
        _m, t2, a2 = _ligne(ISV_DIESEL if diesel else ISV_ESSENCE, co2)
        part_cc = max(cc * D(t1) - D(a1), D(0))
        part_co2 = co2 * D(t2) - D(a2) if co2 else D(0)
        montant, detail = part_cc + part_co2, f"{nb(r2(part_cc))} € ({cc} cm³) + {nb(r2(part_co2))} € ({nb(co2)} g)"
        if v["energie"] == "phev" and 0 < co2 < 50:
            montant, detail = montant / 4, f"({detail}) × 25 %"
            alertes.append(_("Hybride rechargeable : taux réduit de 25 % compté ; il demande au moins 50 km d'autonomie électrique."))
        if v["age_exact"]:
            pct = next(p for maxi, p in ISV_AGE if maxi is None or v["age_exact"] <= maxi)
            montant, detail = montant * (100 - pct) / 100, f"({detail}) − {pct} %"
        lignes.append(("isv", _("ISV (taxe d'achat)"), max(r2(montant), D(100)), detail))
        if diesel:
            alertes.append(_("Diesel : supplément de 500 € non compté ; il s'applique si le certificat indique 0,001 g/km de particules ou plus."))
        if v["norme"] == "NEDC":
            alertes.append(_("CO2 mesuré en NEDC : le barème utilisé est celui des valeurs WLTP."))
        alertes.append(_("Barème portugais de 2026 : les montants de 2027 restent à confirmer."))
    if v["premiere"] < date(2007, 7, 1):
        alertes.append(_("Première immatriculation avant juillet 2007 : ancienne taxe annuelle non calculée, à saisir à la main."))
        return {"lignes": lignes, "annuelle": D(0), "annuelle_detail": "—", "alertes": alertes}
    limites = (120, 180, 250) if v["norme"] == "NEDC" else (140, 205, 260)
    rang = sum(co2 > l for l in limites)
    coef = {2007: D(1), 2008: D("1.05"), 2009: D("1.10")}.get(v["premiere"].year, D("1.15"))
    base = D(_tranche(IUC_CC, cc)) + D(IUC_CO2[rang]) + (D(IUC_ADICIONAL[rang]) if v["premiere"].year >= 2017 else 0)
    plus = D(_tranche(IUC_DIESEL, cc)) if diesel else D(0)
    return {"lignes": lignes, "annuelle": r2(base * coef + plus), "alertes": alertes,
            "annuelle_detail": f"IUC : {nb(base)} € × {nb(coef)}" + (f" + {nb(plus)} € (diesel)" if plus else "")}


# ------------------------------------------------------------------ Irlande
VRT_IE = [(50, "7"), (80, "9"), (85, "10.75"), (90, "11.5"), (95, "12.25"), (100, "13"), (105, "13.75"), (110, "14.5"), (115, "16.25"),
          (120, "17"), (125, "17.75"), (130, "18.5"), (135, "20.25"), (140, "21"), (145, "22.5"), (150, "26"), (155, "28.5"),
          (170, "31"), (190, "36"), (None, "42")]
MOTOR_TAX_WLTP = [(0, 120), (50, 140), (80, 150), (90, 160), (100, 170), (110, 180), (120, 190), (130, 200), (140, 210), (150, 270),
                  (160, 280), (170, 420), (190, 600), (200, 790), (225, 1250), (None, 2400)]
MOTOR_TAX_NEDC = [(0, 120), (80, 170), (100, 180), (110, 190), (120, 200), (130, 270), (140, 280), (155, 400), (170, 600), (190, 790),
                  (225, 1250), (None, 2400)]


def irlande(v):
    lignes, alertes, co2 = [], alerte_occasion(v), 0 if v["energie"] == ELEC else v["co2"]
    alertes += co2_manquant(v)
    if est_import(v):
        taux = D(_tranche(VRT_IE, co2))
        montant, detail = max(v["prix"] * taux / 100, taux * 20), f"{nb(r2(v['prix']))} € × {nb(taux)} %"
        if v["energie"] == ELEC:
            remise = 5000 * min(max((50000 - v["prix"]) / 10000, D(0)), D(1))
            montant, detail = max(montant - remise, D(0)), detail + (f" − {nb(r2(remise))} €" if remise else "")
        else:
            alertes.append(_("Taxe sur les oxydes d'azote (NOx) non comptée : au plus 600 € en essence et 4 850 € en diesel."))
        lignes.append(("vrt", _("VRT (taxe d'achat)"), r2(montant), detail))
        alertes.append(_("La VRT porte sur le prix de vente en Irlande, toutes taxes comprises, fixé par l'administration."))
        if co2 and v["norme"] == "NEDC":
            alertes.append(_("CO2 mesuré en NEDC : la VRT le convertit en WLTP, le taux peut être plus élevé."))
    if v["premiere"] < date(2008, 7, 1):
        alertes.append(_("Première immatriculation avant juillet 2008 : taxe annuelle selon la cylindrée, non calculée, à saisir à la main."))
        return {"lignes": lignes, "annuelle": D(0), "annuelle_detail": "—", "alertes": alertes}
    if v["avant_2021"] and v["norme"] == "WLTP" and co2:
        alertes.append(_("Première immatriculation avant 2021 : la taxe se calcule sur la valeur NEDC, plus basse que la valeur WLTP."))
    bareme = MOTOR_TAX_NEDC if v["avant_2021"] else MOTOR_TAX_WLTP
    return {"lignes": lignes, "annuelle": D(_tranche(bareme, co2)), "annuelle_detail": f"{nb(co2)} g/km", "alertes": alertes}


# ------------------------------------------------------------------ Danemark
# CO2 WLTP maximum → (essence, diesel) par semestre, en 2027
EJERAFGIFT_DK = [(58, 460, 590), (65, 520, 650), (73, 540, 670), (80, 570, 700), (87, 600, 730), (102, 640, 770), (116, 700, 1290),
                 (131, 760, 1810), (145, 800, 1930), (160, 1220, 2470), (174, 1630, 2970), (189, 2080, 3520), (203, 2500, 4050),
                 (218, 2910, 4570), (232, 3330, 5120), (246, 3740, 5640), (262, 4180, 6210), (277, 4600, 6720), (290, 5020, 7240),
                 (319, 5840, 8300), (350, 6720, 9390), (377, 7550, 10420), (409, 8380, 11510), (433, 9230, 12540), (461, 10080, 13590),
                 (492, 10920, 14690), (519, 11760, 15730), (548, 12630, 16810), (581, 13470, 17900), (605, 14300, 18950),
                 (645, 15140, 20070), (None, 16000, 21160)]


def danemark(v):
    lignes, alertes = [], [devise(_("couronnes danoises"))] + alerte_occasion(v) + co2_manquant(v)
    co2 = D(0) if v["energie"] == ELEC else D(str(v["co2"]))
    if est_import(v):
        valeur = paliers(v["prix"], [(78600, "0.25"), (165800, "0.85"), (None, "1.50")])
        plus = paliers(co2, [(106, "302"), (30, "604"), (None, "1148")])
        montant, detail = valeur + plus - 26200, f"{nb(r2(valeur))} + CO2 {nb(plus)} − 26 200"
        if v["energie"] == ELEC:
            montant, detail = montant * D("0.4") - 158700, f"({detail}) × 40 % − 158 700"
        elif v["energie"] == "phev" and 0 < co2 < 50:
            montant, detail = montant * D("0.71") - 41000, f"({detail}) × 71 % − 41 000"
        lignes.append(("registreringsafgift", _("Registreringsafgift (taxe d'achat)"), max(r2(montant), D(0)), detail))
        alertes.append(_("Prix à saisir TVA comprise mais sans la taxe d'immatriculation danoise."))
        if v["age_exact"]:
            alertes.append(_("Occasion importée : l'administration fixe la valeur et réduit la taxe ; le montant affiché est un maximum."))
    if v["premiere"] < date(2021, 7, 1):
        alertes.append(_("Première immatriculation avant juillet 2021 : taxe annuelle selon la consommation en km/l, à saisir à la main."))
        return {"lignes": lignes, "annuelle": D(0), "annuelle_detail": "—", "alertes": alertes}
    ligne = _ligne(EJERAFGIFT_DK, co2)
    semestre = ligne[2 if v["energie"] == "diesel" else 1]
    if semestre < 650:
        alertes.append(_("Un projet de loi porte la taxe minimale à 650 couronnes par semestre dès le 1er février 2027 ; non adopté, non compté."))
    return {"lignes": lignes, "annuelle": D(semestre * 2), "annuelle_detail": f"{semestre} × 2 ({nb(co2)} g/km)", "alertes": alertes}


# ------------------------------------------------------------------ Suède
# Majoration des trois premières années selon la 1re immatriculation : (depuis, [(seuil, kr par g)])
MALUS_SE = [(date(2022, 6, 1), [(75, 107), (125, 132)]), (date(2021, 4, 1), [(90, 107), (130, 132)]),
            (date(2018, 7, 1), [(95, 82), (140, 107)])]


def suede(v):
    alertes = [devise(_("couronnes suédoises"))]
    if v["energie"] == ELEC:
        return {"lignes": [], "annuelle": D(360), "annuelle_detail": _("Montant de base"), "alertes": alertes}
    if v["premiere"].year < 2006:
        alertes.append(_("Voiture d'avant 2006 : taxe annuelle souvent calculée sur le poids, à saisir à la main."))
        return {"lignes": [], "annuelle": D(0), "annuelle_detail": "—", "alertes": alertes}
    alertes += co2_manquant(v)
    co2, gaz = D(str(v["co2"])), v["energie"] in ("gnc", "gpl")
    base, detail = D(360), "360"
    if v["energie"] == "diesel":
        base += 250 + co2 * D("13.52")
        detail += f" + 250 + {nb(co2)} × 13,52"
    taux = 11 if gaz else 22
    ensuite = r2(base + max(co2 - 111, D(0)) * taux)
    res = {"lignes": [], "annuelle": ensuite, "annuelle_detail": f"{detail} + {nb(max(co2 - 111, D(0)))} g × {taux}", "alertes": alertes}
    bareme = next((t for debut, t in MALUS_SE if v["premiere"] >= debut), None)
    restant = 3 - v["age"]
    if bareme and restant > 0 and not gaz and co2 > bareme[0][0]:
        (s1, t1), (s2, t2) = bareme
        malus = max(min(co2, s2) - s1, D(0)) * t1 + max(co2 - s2, D(0)) * t2
        res.update({"annuelle": r2(base + malus), "annuelle_detail": f"{detail} + malus {nb(malus)}", "annuelle_ensuite": ensuite,
                    "annees_avant": restant})
        alertes.append(_("Majoration CO2 pendant les trois premières années du véhicule : la taxe passe ensuite à %(montant)s couronnes par an.")
                       % {"montant": nb(ensuite)})
    return res


# ------------------------------------------------------------------ Finlande
AUTOVERO_FI = [(1, "2.7"), (50, "3.9"), (80, "5.4"), (95, "6.4"), (100, "6.8"), (110, "8"), (120, "9.5"), (130, "11.5"), (145, "15.3"),
               (150, "16.8"), (160, "20"), (180, "25.8"), (200, "29.7"), (250, "38.6"), (300, "44.8"), (360, "48.9")]
PERUSVERO_FI = [(103, "106.21"), (110, "112.05"), (120, "120.81"), (130, "130.30"), (140, "142.71"), (160, "181.04"), (200, "285.43"),
                (250, "424.49"), (400, "654.44")]
KAYTTOVOIMA_FI = {"diesel": "5.5", ELEC: "1.9", "phev": "0.95", "gnc": "3.1"}            # cents par jour et par 100 kg entamés


def finlande(v):
    lignes, alertes = [], alerte_occasion(v) + co2_manquant(v)
    electrique, co2 = v["energie"] == ELEC, v["co2"]
    if est_import(v):
        if electrique:
            lignes.append(("autovero", _("Autovero (taxe d'achat)"), D("0.00"), _("Électrique exonérée")))
        else:
            taux = interpoler(co2, AUTOVERO_FI).quantize(D("0.1"))
            lignes.append(("autovero", _("Autovero (taxe d'achat)"), r2(v["prix"] * taux / 100), f"{nb(r2(v['prix']))} € × {nb(taux)} %"))
            alertes.append(_("Taux finlandais lu entre les points publiés du barème : écart possible de quelques dixièmes de pour cent."))
            if v["age_exact"]:
                alertes.append(_("Occasion importée : la taxe porte sur la valeur de vente en Finlande, pas sur le prix payé."))
    base = (D("171.18") if v["premiere"] >= date(2021, 10, 1) else D("106.21")) if electrique else r2(interpoler(co2, PERUSVERO_FI))
    cents, tranches = D(KAYTTOVOIMA_FI.get(v["energie"], "0")), entames(v["mma"] or 0, 100)
    energie = r2(cents * tranches * 365 / 100)
    if cents:
        if not v["mma"]:
            alertes.append(_("Poids inconnu : la taxe sur l'énergie, selon le poids total, n'est pas comptée."))
        elif v["mma_estimee"]:
            alertes.append(_("Masse maximale estimée à %(mma)s kg d'après le poids et le nombre de places.") % {"mma": v["mma"]})
    if not electrique and co2 and v["norme"] == "NEDC":
        alertes.append(_("CO2 mesuré en NEDC : le barème utilisé est celui des valeurs WLTP."))
    alertes.append(_("Barème finlandais de 2026."))
    return {"lignes": lignes, "annuelle": base + energie, "alertes": alertes,
            "annuelle_detail": f"{nb(base)} €" + (f" + {tranches} × {nb(cents)} c × 365 j" if energie else "")}


# ------------------------------------------------------------------ Norvège
# Réduction des occasions importées : (âge atteint en mois, %)
BRUKSFRADRAG_NO = ([(m, 2 * m) for m in range(1, 8)] + [(8, 15), (9, 16), (10, 17), (11, 18), (12, 19), (14, 20), (16, 21), (18, 22),
                   (20, 23), (22, 24), (24, 26), (30, 30), (36, 33), (42, 37), (48, 40), (54, 44), (60, 50), (66, 54), (72, 58), (78, 62),
                   (84, 66), (90, 70), (96, 74), (102, 78), (108, 82), (120, 90), (132, 91), (144, 92), (156, 93), (168, 94), (180, 95),
                   (192, 96), (216, 98), (240, 100)])
OMREGISTRERING_NO = {False: (4918, 3236, 1942), True: (7505, 4532, 1942)}                 # jusqu'à 1 200 kg, au-delà (2026)


def norvege(v):
    lignes, alertes, electrique = [], [devise(_("couronnes norvégiennes"))], v["energie"] == ELEC
    kg = max(v["masse"] - 75, 0)                                   # egenvekt : sans les 75 kg du conducteur
    if est_import(v):
        alertes += co2_manquant(v)
        montant, detail = max(kg - 500, 0) * D("13.05"), f"{kg} kg"
        if not electrique:
            co2 = D(str(v["co2"])) * (D("1.24") if v["norme"] == "NEDC" else 1)
            part = paliers(co2, [(100, "822"), (50, "1643"), (75, "3286"), (None, "5135")])
            montant += max(kg - 1200, 0) * 267 + part
            detail += f" ; CO2 {nb(r2(co2))} g : {nb(r2(part))}"
        if v["age_exact"]:
            mois = v["age_exact"] * 12
            pct = max([p for m, p in BRUKSFRADRAG_NO if mois >= m] or [0])
            montant, detail = montant * (100 - pct) / 100, f"{detail} − {pct} %"
        lignes.append(("engangsavgift", _("Engangsavgift (taxe d'achat)"), r2(montant), detail))
        lignes.append(("vrakpant", _("Vrakpantavgift (recyclage)"), D("2400.00"), _("Montant fixe")))
        alertes.append(_("Poids inconnu : la taxe d'achat est sous-estimée.") if not v["masse"] else
                       _("Poids compté sans les 75 kg du conducteur."))
        if electrique:
            alertes.append(_("Électrique : la TVA de 25 % s'applique à la part du prix au-dessus de 150 000 couronnes."))
    elif v["age_exact"] < 30:
        rang = 0 if v["age"] <= 3 else 1 if v["age"] <= 11 else 2
        lignes.append(("omregistrering", _("Omregistreringsavgift (changement de propriétaire)"),
                       D(OMREGISTRERING_NO[kg > 1200][rang]), f"{kg} kg, {v['age']} " + _("ans")))
        alertes.append(_("Changement de propriétaire : montants de 2026."))
    jour = D("9.41") if electrique else D("6.70")
    return {"lignes": lignes, "annuelle": r2(jour * 365), "annuelle_detail": f"{nb(jour)} × 365 j", "alertes": alertes}
