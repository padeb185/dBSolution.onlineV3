"""
Taxes automobiles au Canada, par province et territoire : taxes de vente (neuf, occasion chez un commerçant, occasion entre particuliers),
taxe de luxe fédérale, droits d'immatriculation annuels et suppléments. Montants en dollars canadiens.

Sources (consultées le 2 janvier 2027) :
  • taxes de vente : autokob.ca, wowa.ca, roadtaxguru.com ; Colombie-Britannique : icbc.com, northcalc.ca (Bulletin PST 308) ;
  • taxe de luxe : 10 % du prix ou 20 % au-delà de 100 000 $, le plus petit des deux (cbsa-asfc.gc.ca) ; seuil de 150 000 $ proposé pour
    les électriques depuis le 13/11/2026, loi non votée (doanegrantthornton.ca) ; climatisation 100 $, écoprélèvement de 1 000 à 4 000 $
    dès 13 L/100 km (naira.autos, cartaxcalculator.ca) ;
  • Québec 2027 : 224,01 $ (narcity.com), électriques 125 $ et hybrides rechargeables 62,50 $ (saaq.gouv.qc.ca), luxe 1 % au-delà de
    62 500 $ (annuelauto.ca), forte cylindrée : acquisition (saaq.gouv.qc.ca), droit annuel de 42,75 $ à 453 $ (autoreco.ca) ;
  • immatriculation ailleurs : calk-ca.com (31/10/2026) ; Nouveau-Brunswick : gnb.ca (01/08/2026) ; Nouvelle-Écosse : autotrader.ca ;
    Saskatchewan : wealthnorth.ca ; suppléments électriques : news.novascotia.ca, evnorth.ca.
"""
from datetime import date
from decimal import Decimal as D

from django.utils.translation import gettext as _

from .taxes_belgique import _nombre as nb, r2
from .taxes_outils import ELEC, devise, interpoler

# code : (nom, taxe fédérale ou TVH, taxe provinciale chez un commerçant, taxe entre particuliers) en %
PROVINCES = {
    "CA-AB": ("Alberta", "5", "0", "0"), "CA-BC": ("British Columbia", "5", None, None), "CA-MB": ("Manitoba", "5", "7", "7"),
    "CA-NB": ("New Brunswick", "15", "0", "15"), "CA-NL": ("Newfoundland and Labrador", "15", "0", "15"),
    "CA-NS": ("Nova Scotia", "14", "0", "14"), "CA-NT": ("Northwest Territories", "5", "0", "0"), "CA-NU": ("Nunavut", "5", "0", "0"),
    "CA-ON": ("Ontario", "13", "0", "13"), "CA-PE": ("Prince Edward Island", "15", "0", "15"), "CA-QC": ("Québec", "5", "9.975", "9.975"),
    "CA-SK": ("Saskatchewan", "5", "6", "6"), "CA-YT": ("Yukon", "5", "0", "0"),
}
TVH = {"NB", "NL", "NS", "ON", "PE"}
ANNUEL = {"AB": "102", "BC": "61", "MB": "119", "NL": "90", "NT": "83", "NU": "35", "ON": "0", "PE": "100", "SK": "68", "YT": "35"}
ELECTRIQUES = {"AB": ("200", "0"), "SK": ("300", "0"), "NS": ("250", "125"), "QC": ("125", "62.50")}        # (électrique, rechargeable)
FIN_SEUIL_BC = date(2027, 2, 22)


def tvp_bc(prix, zero_emission, particulier, jour):
    """Taux de la PST de la Colombie-Britannique sur une voiture."""
    x = D(str(prix))
    if x >= 150000:
        return D(20)
    if x >= 125000:
        return D(15)
    if particulier:
        return D(12)
    seuil = 75000 if zero_emission and jour <= FIN_SEUIL_BC else 55000
    return D(7) if x < seuil else min(D(8) + int((x - seuil) // 1000), D(10))


def taxe_luxe(prix):
    x = D(str(prix))
    return min(x * D("0.1"), (x - 100000) * D("0.2")) if x > 100000 else D(0)


def annuel(prov, n, prix, masse, litres, energie):
    """Droit annuel de la n-ième année du véhicule : (montant, détail)."""
    rang = {ELEC: 0, "phev": 1}.get(energie)
    sup = D(ELECTRIQUES[prov][rang]) if prov in ELECTRIQUES and rang is not None else D(0)
    if prov == "QC":
        base, detail = D("224.01"), "224,01 $"
        if n <= 7 and prix > 62500 and masse <= 3000:
            luxe = (D(str(prix)) - 62500) * D("0.01")
            base, detail = base + luxe, detail + " + " + _("luxe %(m)s $") % {"m": nb(luxe)}
        if litres >= D("3.95") and energie != ELEC:
            droit = interpoler(litres, [(4, "42.75"), (7, 453)])
            base, detail = base + droit, detail + " + " + _("forte cylindrée %(m)s $") % {"m": nb(r2(droit))}
    elif prov == "NB":
        base = D(next(m for maxi, m in ((1000, 66), (1200, 83), (1400, 98), (1600, 117), (1800, 133), (2000, 153), (2200, 175), (None, 204))
                      if maxi is None or masse <= maxi))
        detail = _("selon le poids")
    elif prov == "NS":
        base = D(next(m for maxi, m in ((1000, "143.30"), (1500, "176.90"), (3200, "221.70"), (4100, "276.50"), (None, "333.90"))
                      if maxi is None or masse <= maxi)) / 2
        detail = _("moitié du droit de deux ans selon le poids")
    else:
        base, detail = D(ANNUEL[prov]), _("montant fixe") if ANNUEL[prov] != "0" else _("renouvellement gratuit")
    if sup:
        detail += " + " + _("supplément électrique ou hybride de %(m)s $ par an") % {"m": nb(sup)}
    return r2(base + sup), detail


def canada(v):
    region = v["region"]
    prov, (_nom, federal, provincial, prive) = region[3:], PROVINCES[region]
    neuf, energie, prix = not v["age_exact"], v["energie"], v["prix"]
    particulier = bool(v.get("vendeur_particulier")) and not neuf
    masse, litres = v["masse"] or 0, D(str(v["cylindree"] or 0)) / 1000
    conso = float(v.get("conso") or 0)
    jour = v.get("jour") or date.today()
    zero = energie in (ELEC, "phev")
    lignes, alertes = [], [devise(_("dollars canadiens (CAD)"))]

    base = prix
    if neuf:
        luxe = taxe_luxe(prix)
        if luxe:
            lignes.append(("luxe", _("Taxe de luxe fédérale"), r2(luxe), _("la plus petite : 10 % du prix, ou 20 % au-delà de 100 000 $")))
            base = prix + luxe
            if energie == ELEC and prix <= 150000:
                alertes.append(_("Un seuil de 150 000 $ est proposé pour les électriques achetées depuis le 13 novembre 2026 : la taxe de luxe ne serait alors pas due."))
        if conso >= 13 and energie != ELEC:
            eco = min(1000 * (int(conso) - 12), 4000)
            alertes.append(_("Écoprélèvement fédéral de %(m)s $ (13 L/100 km ou plus) : souvent déjà compris dans le prix, non ajouté.") % {"m": nb(eco)})
    if prov == "BC":
        taux_prov = tvp_bc(prix, zero, particulier, jour)
    elif particulier:
        taux_prov = D(0) if prov == "SK" and prix <= 5000 else D(prive)
    else:
        taux_prov = D(provincial)
    if not particulier:
        nom = _("TVH (HST)") if prov in TVH else _("TPS (GST)")
        lignes.append(("taxe_federale", nom, r2(base * D(federal) / 100), f"{nb(D(federal))} % × {nb(base)} $"))
    if taux_prov:
        nom = {"QC": "TVQ (QST)", "MB": "RST"}.get(prov) or (_("Taxe provinciale de vente") if prov in TVH else "PST")
        assiette = base if prov == "QC" else prix
        lignes.append(("taxe_provinciale", nom, r2(assiette * taux_prov / 100), f"{nb(taux_prov)} % × {nb(assiette)} $"))
    if prov == "ON":
        lignes.append(("plaques", _("Certificat et plaques"), r2(91), "32 $ + 59 $"))
    elif prov == "BC":
        lignes.append(("plaques", _("Plaques"), r2(18), ""))
    elif prov == "QC" and litres >= D("3.95") and energie != ELEC:
        droit = 61 if litres < 5 else 120 if litres < 6 else 244
        lignes.append(("acquisition", _("Droit d'acquisition, forte cylindrée"), r2(droit), f"{nb(litres)} L"))

    depart = int(v["age_exact"]) + 1
    calendrier = [annuel(prov, depart + i, prix, masse, litres, energie)[0] for i in range(20)]
    detail = annuel(prov, depart, prix, masse, litres, energie)[1]
    if particulier and taux_prov:
        alertes.append(_("Entre particuliers, la taxe se calcule souvent sur la valeur du guide officiel quand elle dépasse le prix payé."))
    if prov == "QC":
        alertes.append(_("Taxe locale (jusqu'à 158,21 $) et transport en commun (30 $) non comptés : ils dépendent de la ville. Le rabais de 50 $, valable jusqu'au "
                         "31 août 2027 et réservé aux particuliers, n'est pas déduit."))
        if prix > 62500 and depart <= 7:
            alertes.append(_("Droit de luxe calculé sur le prix d'achat : il baisse ensuite avec la valeur du véhicule."))
    if prov == "BC":
        alertes.append(_("Droit annuel publié pour une voiture d'environ 1 450 kg : il change avec le poids. L'assurance de base obligatoire (ICBC) n'est pas comptée."))
    if prov == "BC" and zero and not particulier and 55000 <= prix < 125000:
        alertes.append(_("Le seuil de 75 000 $ des véhicules zéro émission s'arrête après le 22 février 2027 ; ensuite, celui de 55 000 $ s'applique."))
    if prov == "SK" and energie == ELEC:
        alertes.append(_("Saskatchewan : les 300 $ des électriques sont indexés depuis janvier 2027 ; le nouveau montant n'a pas été trouvé."))
    if prov in ("MB", "SK"):
        alertes.append(_("Assurance de base publique, payée avec l'immatriculation : non comptée."))
    if not masse and prov in ("NB", "NS"):
        alertes.append(_("Poids inconnu : le droit annuel le plus bas est utilisé."))
    alertes.append(_("Reprise d'un ancien véhicule, droits sur les pneus et la climatisation (100 $ sur une voiture neuve), frais du vendeur et aides à l'achat non comptés."))
    return {"lignes": lignes, "annuelle": calendrier[0], "annuelle_detail": detail, "alertes": alertes, "calendrier": calendrier}
