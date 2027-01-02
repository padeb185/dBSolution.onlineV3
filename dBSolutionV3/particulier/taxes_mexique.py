"""
Taxes automobiles au Mexique, par entité fédérative : refrendo, tenencia, plaques d'une voiture neuve, impôt sur l'achat d'une occasion à un
particulier. L'ISAN fédéral et l'IVA de 16 % sont compris dans le prix public d'une voiture neuve : ils sont affichés, pas ajoutés.

Sources (consultées le 2 janvier 2027) :
  • ISAN 2027 : Anexo 15 de la RMF 2027 (amcp.mx) ; exonération et réduction de moitié : LFISAN art. 8 (diputados.gob.mx) ;
  • refrendo et tenencia : todosobreautos.com (calendrier 2027 au 01/01/2027, comparaison 2026), revistacosas.mx, tramite.com.mx,
    repuveguerrero.com ; seuil de Basse-Californie (685 000 $) : tenenciavehicular.com.mx, gestortenenciasmx.com ;
  • tenencia : 3 % jusqu'à 526 657,78 $ puis 8,7 % (todosobreautos.com, Basse-Californie) ; Mexico : 3 %, factor de 0,85 à 0,075 dès la neuvième
    année (oscarmirandaabogado.com) ; État de Mexico : 0,90 à 0,20 (todosobreautos.com, skilio.com) ; les factores intermédiaires non
    publiés suivent l'écart constant de 0,05 entre ces deux barèmes ;
  • occasion entre particuliers : rutainteligente.net, todosobreautos.com ; UMA 2026 : 117,31 $ (celle de 2027 change le 1er février).
"""
from decimal import Decimal as D

from django.utils.translation import gettext as _

from .taxes_belgique import HYBRIDES, _nombre as nb, r2
from .taxes_outils import ELEC, devise

UMA = D("117.31")
ENTITES = {
    "MX-AGU": ("Aguascalientes",), "MX-BCN": ("Baja California",), "MX-BCS": ("Baja California Sur",), "MX-CAM": ("Campeche",), "MX-CHP": ("Chiapas",),
    "MX-CHH": ("Chihuahua",), "MX-CMX": ("Ciudad de México",), "MX-COA": ("Coahuila",), "MX-COL": ("Colima",), "MX-DUR": ("Durango",),
    "MX-MEX": ("Estado de México",), "MX-GUA": ("Guanajuato",), "MX-GRO": ("Guerrero",), "MX-HID": ("Hidalgo",), "MX-JAL": ("Jalisco",),
    "MX-MIC": ("Michoacán",), "MX-MOR": ("Morelos",), "MX-NAY": ("Nayarit",), "MX-NLE": ("Nuevo León",), "MX-OAX": ("Oaxaca",), "MX-PUE": ("Puebla",),
    "MX-QUE": ("Querétaro",), "MX-ROO": ("Quintana Roo",), "MX-SLP": ("San Luis Potosí",), "MX-SIN": ("Sinaloa",), "MX-SON": ("Sonora",),
    "MX-TAB": ("Tabasco",), "MX-TAM": ("Tamaulipas",), "MX-TLA": ("Tlaxcala",), "MX-VER": ("Veracruz",), "MX-YUC": ("Yucatán",), "MX-ZAC": ("Zacatecas",),
}
# Refrendo annuel ; 2027 pour les entités de REFRENDO_2027, sinon 2026 (NLE : selon l'âge)
REFRENDO = {
    "AGU": "960", "BCN": "1167.33", "BCS": "603", "CAM": "1584", "CHP": "1219", "CHH": "2749", "CMX": "789", "COA": "3001", "COL": "1407.72", "DUR": "2745",
    "MEX": "1070", "GUA": "940", "GRO": "281.55", "HID": "1220", "JAL": "1135", "MIC": "1256", "MOR": "880", "NAY": "2830", "OAX": "1761", "PUE": "700",
    "QUE": "1056", "ROO": "651", "SLP": "1451", "SIN": "2065", "SON": "1914", "TAB": "1173", "TAM": "2346", "TLA": "469", "VER": "1242", "YUC": "410.59",
    "ZAC": "3361",
}
REFRENDO_2027 = {"CMX", "CHH", "DUR", "MEX", "JAL", "QUE", "ROO", "SLP", "TLA", "ZAC"}
INCERTAIN = {"BCS", "CAM", "NLE", "YUC", "CHP", "VER"}                                   # sources contradictoires ou non confirmées
# Plaques et première inscription d'une voiture neuve (2026), refrendo de la première année compris
PLAQUES = {
    "ROO": 2001, "NLE": 5865, "HID": 2440, "COA": 4436, "ZAC": 4626, "NAY": 3171, "CHH": 4043, "DUR": 3942, "TAM": 2933, "SIN": 3226, "SON": 3545,
    "OAX": 2502, "CAM": 1584, "SLP": 1451, "COL": 3168, "VER": 2717, "MIC": 2260, "CHP": 2468, "TAB": 1760, "BCN": 3944, "JAL": 2502, "QUE": 4693,
    "MEX": 2157, "AGU": 1880, "GUA": 1473, "MOR": 1290, "CMX": 972, "PUE": 2675, "TLA": 1877, "YUC": 3027,
}
CAMBIO = {"CHP": 2761, "CHH": 313, "CMX": 449, "DUR": 1687, "GUA": 1473, "HID": 763, "JAL": 928, "MIC": 452, "MOR": 469, "NLE": 587, "PUE": 700, "QUE": 587,
          "SON": 3545, "TAB": 2347, "TLA": 1877, "VER": 572}
# Impôt sur l'achat d'une occasion à un particulier : (taux %, minimum)
OCCASION = {"BCN": ("4", 0), "YUC": ("3", 0), "MIC": ("2.5", 0), "GUA": ("2", 0), "CHH": ("2", 0), "SON": ("2", 0), "ROO": ("2", 0), "NLE": ("1.8", 0),
            "QUE": ("1.5", "1056"), "SIN": ("1.5", 0), "COA": ("1.25", 0), "TAB": ("1", "821.17"), "CHP": ("2", "400"), "HID": ("0.26", 0),
            "MOR": ("1.25", 0), "SLP": ("2", "1290"), "PUE": ("0", 0), "CMX": ("0", 0)}
CONDITION = {"PUE", "VER", "COL", "DUR", "OAX", "MOR", "QUE", "ROO"}                     # tenencia ramenée à 0 pour qui paie à temps et sans dette
FACTOR_CMX = ("1", ".85", ".725", ".6", ".5", ".4", ".3", ".225", ".15", ".075")
ISAN = ((D("717008.30"), D("43817.10"), 17), (D("557673.51"), D("19916.93"), 15), (D("478005.66"), D("11950.18"), 10), (D("398338.11"), D("7966.62"), 5),
        (D(0), D(0), 2))


def isan(x, energie="essence"):
    """Impôt fédéral sur les voitures neuves, sur le prix hors IVA et hors ISAN."""
    x = D(str(x))
    if energie == ELEC or energie in HYBRIDES or x <= D("370747.40"):
        return D(0)
    seuil, fixe, taux = next(t for t in ISAN if x > t[0])
    impot = fixe + (x - seuil) * taux / 100
    if x > D("1099947.05"):
        impot -= (x - D("1099947.05")) * D("0.07")
    return r2(impot / 2 if x <= D("469613.39") else impot)


def decomposer(prix, energie="essence"):
    """Prix public → (prix hors taxes, ISAN, IVA)."""
    ttc = D(str(prix))
    bas, haut = D(0), ttc / D("1.16")
    for _i in range(60):
        milieu = (bas + haut) / 2
        if (milieu + isan(milieu, energie)) * D("1.16") > ttc:
            haut = milieu
        else:
            bas = milieu
    hors = ttc / D("1.16")
    return r2(bas), r2(hors - bas), r2(ttc - hors)


def _tarif(x):
    return x * D("0.03") if x <= D("526657.78") else D("15799.73") + (x - D("526657.78")) * D("0.087")


def tenencia(etat, n, neuf_ttc, energie="essence"):
    """Tenencia de la n-ième année, pour qui paie à temps et sans dette."""
    x = D(str(neuf_ttc)) / D("1.16")                                                    # prix neuf hors IVA
    if energie == ELEC or etat not in ("CMX", "MEX", "BCN", "GUA", "HID", "TLA"):
        return D(0)
    if energie in HYBRIDES and not (etat == "HID" or etat == "MEX" and n > 5):
        return D(0)
    if n > 10:
        return D(0) if etat != "HID" else max(x - 200000, D(0)) * D("0.027") * D("0.05")
    f = D(FACTOR_CMX[n - 1])
    if etat == "CMX":
        return D(0) if x * f * D("1.16") <= 638000 else x * f * D("0.03")
    if etat == "MEX":
        return D(0) if x * D("1.16") <= 638000 else x * (f + D("0.05") if n > 1 else f) * D("0.03")
    if etat == "BCN":
        return _tarif(x * f) if x * f > 685000 else D(0)
    if etat == "TLA":
        return _tarif(max(x * f - 550000, D(0)))
    f = max(D(1) - D(n - 1) / 10, D("0.05"))
    if etat == "GUA":
        return max(x - 450000, D(0)) * D("0.03") * f
    return max(x - 200000, D(0)) * D("0.027") * f                                        # HID


def refrendo(etat, n):
    if etat == "NLE":
        return UMA * (35 if n <= 11 else 25 if n <= 16 else D("19.5"))
    return D(REFRENDO[etat])


def mexique(v):
    etat, neuf, energie, prix = v["region"][3:], not v["age_exact"], v["energie"], v["prix"]
    particulier = bool(v.get("vendeur_particulier")) and not neuf
    catalogue = D(str(v.get("prix_neuf") or 0)) or prix
    lignes, alertes = [], [devise(_("pesos mexicains (MXN)"))]
    if neuf:
        hors, impot, iva = decomposer(prix, energie)
        if prix:
            alertes.append(_("Déjà compris dans le prix public : IVA de 16 %% (%(i)s $) et ISAN (%(s)s $). Ils ne sont pas ajoutés.") % {"i": nb(iva), "s": nb(impot)})
        if etat in PLAQUES:
            lignes.append(("plaques", _("Plaques et inscription"), r2(PLAQUES[etat]), _("montant de 2026, refrendo de l'année compris")))
        else:
            alertes.append(_("Prix des plaques introuvable pour cet État : non compté."))
    else:
        if etat in CAMBIO:
            lignes.append(("changement", _("Changement de propriétaire"), r2(CAMBIO[etat]), ""))
        else:
            alertes.append(_("Frais de changement de propriétaire introuvables pour cet État : non comptés."))
        if particulier and etat in OCCASION:
            taux, mini = OCCASION[etat]
            montant = max(prix * D(taux) / 100, D(mini)) if D(taux) else D(0)
            if montant:
                lignes.append(("occasion", _("Impôt sur l'achat d'une occasion"), r2(montant), f"{nb(D(taux))} %"))
                alertes.append(_("Impôt sur l'occasion : le taux vient parfois d'une loi ancienne, et la base peut être la valeur officielle au lieu du prix."))
        elif particulier and etat == "JAL":
            alertes.append(_("Jalisco : impôt sur l'occasion de 2 à 7,1 % par tranches, non calculé (18 801 $ pour une base de 300 000 $)."))
        elif particulier and etat == "VER":
            alertes.append(_("Veracruz : impôt sur l'occasion de 0,6 %, remis en totalité en 2026 sous conditions ; non compté."))
        elif particulier:
            alertes.append(_("Impôt sur l'achat d'une occasion introuvable pour cet État : non compté."))

    depart = int(v["age_exact"]) + 1

    def annee(n):
        paye = neuf and n == 1 and etat in PLAQUES                                      # refrendo compris dans les plaques
        return r2((D(0) if paye else refrendo(etat, n)) + tenencia(etat, n, catalogue, energie))
    calendrier = [annee(depart + i) for i in range(20)]
    ten = tenencia(etat, depart, catalogue, energie)
    detail = _("refrendo de %(m)s $") % {"m": nb(r2(refrendo(etat, depart)))}
    if neuf and etat in PLAQUES:
        detail += " " + _("dès la deuxième année")
    if ten:
        detail += " + " + _("tenencia de %(m)s $") % {"m": nb(r2(ten))}
    if etat not in REFRENDO_2027:
        alertes.append(_("Refrendo : montant de 2026, celui de 2027 n'était pas publié ou pas trouvé."))
    if etat in INCERTAIN:
        alertes.append(_("Refrendo : les sources se contredisent ou ne sont pas confirmées pour cet État."))
    hors_iva = catalogue / D("1.16")
    if energie != ELEC:
        if etat in CONDITION:
            alertes.append(_("Tenencia comptée à 0 : cet État la remet à qui paie à temps et n'a pas de dette. Sinon, elle part de 3 % de la valeur."))
        if etat == "QUE" and hors_iva > 800000 and energie not in HYBRIDES:
            alertes.append(_("Querétaro : au-delà de 800 000 $ hors IVA, la tenencia (3 à 12 %) est due et n'est pas calculée."))
        if etat in ("CMX", "MEX"):
            alertes.append(_("Tenencia remise jusqu'à 638 000 $, IVA comprise, si elle est payée avant le 31 mars et sans dette."))
        if etat == "GRO":
            alertes.append(_("Guerrero : une tenencia semble exister, mais son barème n'a pas été trouvé ; elle n'est pas comptée."))
        if etat in ("MEX", "BCN", "GUA", "TLA") and hors_iva > 1000000 and ten:
            alertes.append(_("Véhicule de plus d'un million de pesos : les tranches supérieures n'ont pas été trouvées, la tenencia réelle est plus élevée."))
        if etat == "BCN":
            alertes.append(_("Basse-Californie : le seuil de la tenencia est de 500 000 ou 685 000 $ selon les sources ; 685 000 $ est utilisé."))
        if etat in ("CMX", "MEX", "BCN", "GUA", "HID", "TLA") and not neuf and not v.get("prix_neuf"):
            alertes.append(_("La tenencia dépend du prix de la voiture neuve. Sans lui, le prix d'achat est utilisé et la taxe est sous-estimée."))
    alertes.append(_("Actualisation de la tenencia selon l'inflation, contrôle technique (verificación) et amendes non comptés."))
    return {"lignes": lignes, "annuelle": calendrier[0], "annuelle_detail": detail, "alertes": alertes, "calendrier": calendrier}
