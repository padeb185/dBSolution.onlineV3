"""
Taxes d'achat et taxe annuelle d'une voiture, hors Belgique (particulier/taxes_belgique.py).

Chaque fonction reçoit les données préparées (taxes_belgique.preparer) et rend :
    lignes : [(code, libellé, montant, détail)]   taxes payées une fois, à l'immatriculation
    annuelle, annuelle_detail                     taxe annuelle
    annuelle_ensuite, annees_avant                montant annuel une fois passées les premières années (Suède)
    annees_couvertes                              années de taxe annuelle déjà comprises dans les lignes (Royaume-Uni)
    alertes : [texte]                             ce qui manque ou reste estimé

Règles relevées le 02/01/2027 :
  FR  malus CO2 2027 (103 g → 50 €, 90 000 € dès 190 g : barème 2026 décalé de 5 g) et malus au poids (caroom.fr,
      mondial.paris, mycarisma.fr) ; cheval fiscal par région (cartegrisesimple.fr, service-public) ; puissance
      administrative (impots.gouv.fr, legalplace.fr)
  DE  Kfz-Steuer selon la 1re immatriculation (ADAC, kfzversicherungsvergleich.net, smart-rechnr.de)
  LU  taxe = CO2 × 0,9 (diesel) ou 0,6 × coefficient (transports.public.lu, acl.lu)
  NL  BPM 2027 (easyimport.nl, bpmportaal.nl, d'après le Staatscourant du 22/12/2026) ; MRB 2027 (kennisdomein.nl) et
      opcenten (wegenbelastingwijzer.nl)
  AT  NoVA et motorbezogene Versicherungssteuer 2027 (arboe.at, finanz.at, icon.at)
  ES  impuesto de matriculación par communauté (Agencia Tributaria) ; IVTM : tarif national minimum (TRLRHL art. 95)
  IT  bollo par région et superbollo (infotarga.it) ; IPT : tarif national majoré de 30 % (cas le plus courant)
  GB  Vehicle Excise Duty 2026/27 et 2027/28 (calculatorhub.com, d'après GOV.UK)
  US  taxes_ameriques.py (par État) ; CA  taxes_canada.py (par province) ; MX  taxes_mexique.py (par État) ; CH  taxes_suisse.py ; PT, IE, DK, SE, FI, NO : taxes_europe.py ; Europe centrale et de l'Est, Grèce, Chypre, Monaco : taxes_europe_est.py
Montants INDICATIFS, dans la devise du pays.
"""
import math
from datetime import date
from decimal import ROUND_FLOOR, Decimal as D

from django.utils.translation import gettext as _

from .taxes_ameriques import ETATS, etats_unis
from .taxes_belgique import HYBRIDES, _nombre as nb, preparer, r2
from .taxes_canada import PROVINCES, canada
from .taxes_europe import danemark, finlande, irlande, norvege, portugal, suede
from .taxes_europe_est import CALCULS_EST
from .taxes_mexique import ENTITES, mexique
from .taxes_outils import ELEC, alerte_occasion as _alerte_occasion, co2_manquant as _co2_manquant, est_import as _import, \
    paliers as _paliers
from .taxes_suisse import CANTONS, suisse

# ------------------------------------------------------------------ Régions (code → nom) et région par défaut
REGIONS_FR = {
    "ARA": ("Auvergne-Rhône-Alpes", 43.00), "BFC": ("Bourgogne-Franche-Comté", 60.00), "BRE": ("Bretagne", 60.00),
    "CVL": ("Centre-Val de Loire", 60.00), "COR": ("Corse", 53.00), "GES": ("Grand Est", 60.00),
    "HDF": ("Hauts-de-France", 43.00), "IDF": ("Île-de-France", 71.95), "NOR": ("Normandie", 60.00),
    "NAQ": ("Nouvelle-Aquitaine", 58.00), "OCC": ("Occitanie", 59.50), "PDL": ("Pays de la Loire", 51.00),
    "PAC": ("Provence-Alpes-Côte d'Azur", 60.00), "GUA": ("Guadeloupe", 41.00), "GUY": ("Guyane", 42.50),
    "REU": ("La Réunion", 60.00), "MAR": ("Martinique", 53.00), "MAY": ("Mayotte", 30.00),
}
OPCENTEN_NL = {
    "NL-DR": ("Drenthe", 92.0), "NL-FL": ("Flevoland", 85.5), "NL-FR": ("Friesland", 94.4),
    "NL-GE": ("Gelderland", 101.5), "NL-GR": ("Groningen", 95.7), "NL-LI": ("Limburg", 92.0),
    "NL-NB": ("Noord-Brabant", 89.2), "NL-NH": ("Noord-Holland", 82.1), "NL-OV": ("Overijssel", 84.4),
    "NL-UT": ("Utrecht", 88.2), "NL-ZE": ("Zeeland", 84.4), "NL-ZH": ("Zuid-Holland", 106.3),
}
# Espagne : taux (%) des tranches 120-160, 160-200 et 200 g/km et plus
_ES_ETAT = ("4.75", "9.75", "14.75")
MATRICULACION_ES = {
    "ES-AN": ("Andalucía", _ES_ETAT), "ES-AR": ("Aragón", _ES_ETAT), "ES-AS": ("Asturias", ("4.75", "9.75", "16")),
    "ES-CN": ("Canarias", ("3.75", "8.75", "13.75")), "ES-CB": ("Cantabria", ("4.75", "9.75", "15")),
    "ES-CL": ("Castilla y León", _ES_ETAT), "ES-CM": ("Castilla-La Mancha", _ES_ETAT),
    "ES-CT": ("Cataluña", ("4.75", "9.75", "16")), "ES-CE": ("Ceuta", ("0", "0", "0")),
    "ES-VC": ("Comunitat Valenciana", ("4.75", "9.75", "16")), "ES-EX": ("Extremadura", _ES_ETAT),
    "ES-GA": ("Galicia", _ES_ETAT), "ES-IB": ("Illes Balears", ("4.75", "9.75", "16")), "ES-RI": ("La Rioja", _ES_ETAT),
    "ES-MD": ("Madrid", _ES_ETAT), "ES-ML": ("Melilla", ("0", "0", "0")), "ES-MC": ("Murcia", ("4.75", "9.75", "15.9")),
    "ES-NC": ("Navarra", _ES_ETAT), "ES-PV": ("País Vasco", _ES_ETAT),
}
# Italie : bollo Euro 4 à 6, € par kW jusqu'à 100 kW et au-delà (Piémont : barème propre)
_IT_BASE, _IT_HAUT, _IT_MAX = ("2.58", "3.87"), ("2.84", "4.26"), ("3.12", "4.69")
BOLLO_IT = {
    "IT-ABR": ("Abruzzo", _IT_MAX), "IT-BAS": ("Basilicata", _IT_BASE), "IT-BOL": ("Bolzano", ("1.96", "2.94")),
    "IT-CAL": ("Calabria", _IT_HAUT), "IT-CAM": ("Campania", _IT_MAX), "IT-EMR": ("Emilia-Romagna", _IT_HAUT),
    "IT-FVG": ("Friuli-Venezia Giulia", _IT_BASE), "IT-LAZ": ("Lazio", _IT_HAUT), "IT-LIG": ("Liguria", _IT_HAUT),
    "IT-LOM": ("Lombardia", _IT_BASE), "IT-MAR": ("Marche", ("2.79", "4.18")), "IT-MOL": ("Molise", ("2.76", "4.14")),
    "IT-PIE": ("Piemonte", None), "IT-PUG": ("Puglia", _IT_BASE), "IT-SAR": ("Sardegna", _IT_BASE),
    "IT-SIC": ("Sicilia", _IT_BASE), "IT-TOS": ("Toscana", ("2.71", "4.26")), "IT-TRE": ("Trento", ("1.96", "2.95")),
    "IT-UMB": ("Umbria", _IT_BASE), "IT-VDA": ("Valle d'Aosta", _IT_BASE), "IT-VEN": ("Veneto", _IT_HAUT),
}
REGIONS = {"FR": REGIONS_FR, "NL": OPCENTEN_NL, "ES": MATRICULACION_ES, "IT": BOLLO_IT, "CH": CANTONS, "US": ETATS, "CA": PROVINCES, "MX": ENTITES}
REGION_DEFAUT = {"BE": "wallonie", "FR": "IDF", "NL": "NL-UT", "ES": "ES-MD", "IT": "IT-LOM", "CH": "CH-ZH", "US": "US-CA", "CA": "CA-QC", "MX": "MX-CMX"}


def region_valide(pays, region):
    """Région du pays, ou région par défaut ("" : pays sans région)."""
    if pays == "BE":
        return region if region in ("wallonie", "bruxelles", "flandre") else REGION_DEFAUT["BE"]
    return region if region in REGIONS.get(pays, {}) else REGION_DEFAUT.get(pays, "")


# ------------------------------------------------------------------ France
MALUS_CO2_FR = [50, 75, 100, 125, 150, 170, 190, 210, 230, 240, 260, 280, 310, 330, 360, 400, 450, 540, 650, 740, 818,
                898, 983, 1074, 1172, 1276, 1386, 1504, 1629, 1761, 1901, 2049, 2205, 2370, 2544, 2726, 2918, 3119, 3331,
                3552, 3784, 4026, 4279, 4543, 4818, 5105, 5404, 5715, 6126, 6537, 7248, 7959, 8770, 9681, 10692, 11803,
                13014, 14325, 15736, 17247, 18858, 20569, 22380, 24291, 26302, 28413, 30624, 32935, 35346, 37857, 40468,
                43179, 45990, 48901, 51912, 55023, 58134, 61245, 64356, 67467, 70578, 73689, 76800, 79911, 83022, 86133,
                89244]                              # de 103 à 189 g/km
MALUS_MAX_FR = 90000
MALUS_POIDS_FR = [(1500, 1700, 10), (1700, 1800, 15), (1800, 1900, 20), (1900, 2000, 25), (2000, None, 30)]


def cv_fiscaux_fr(kw, co2=0, wltp=True):
    """Puissance administrative : formule de 2020 (WLTP et électriques), ou ancienne formule CO2 + kW."""
    if not kw:
        return None
    kw = float(kw)
    pa = 1.34 + 1.8 * (kw / 100) ** 2 + 3.87 * kw / 100 if wltp else float(co2 or 0) / 45 + (kw / 40) ** 1.6
    return max(1, int(pa + 0.5))


def malus_co2_fr(co2):
    co2 = int(co2 or 0)
    if co2 < 103:
        return D(0)
    return D(MALUS_CO2_FR[co2 - 103]) if co2 <= 189 else D(MALUS_MAX_FR)


def malus_poids_fr(masse, energie, co2=0):
    if energie == ELEC or not masse:
        return D(0)
    masse = int(masse)
    if energie == "phev":
        masse -= min(200, int(masse * 0.15))
    elif energie == "hybride" and (co2 or 0) < 125:
        masse -= 100
    total = D(0)                     # calcul marginal, tranche par tranche (ex. officiel : 1 950 kg → 6 775 €)
    for debut, fin, prix in MALUS_POIDS_FR:
        if masse >= debut:
            kg = (min(masse, fin - 1) - debut + 1) if fin else (masse - debut + 1)
            total += D(kg) * prix
    return total


def france(v):
    cv = v["cv_saisis"] or cv_fiscaux_fr(v["kw"], v["co2"], v["energie"] == ELEC or v["norme"] == "WLTP") or 1
    nom, prix = REGIONS_FR[v["region"]]
    regionale, detail = D(cv) * D(str(prix)), f"{cv} CV × {nb(prix)} €"
    if v["energie"] == ELEC and v["region"] == "HDF":
        regionale, detail = regionale / 2, detail + " ÷ 2"
    if v["age"] >= 10:
        regionale, detail = regionale / 2, detail + " ÷ 2"
    lignes = [("carte_grise", _("Certificat d'immatriculation (carte grise)"), r2(regionale + D("13.76")), detail + " + 13,76 €")]
    alertes = []
    if not v["kw"] and not v["cv_saisis"]:
        alertes.append(_("Puissance inconnue : la carte grise est calculée pour 1 CV fiscal."))
    if v["energie"] == ELEC and not v["cv_saisis"]:
        alertes.append(_("Électrique : les chevaux fiscaux se calculent sur la puissance sur 30 minutes (case P.2), souvent plus "
                         "basse que la puissance maximale."))
    if _import(v):
        malus = malus_co2_fr(v["co2"]) if v["energie"] != ELEC else D(0)
        poids = min(malus_poids_fr(v["masse"], v["energie"], v["co2"]), MALUS_MAX_FR - malus)
        if malus:
            lignes.append(("malus", _("Malus écologique (CO2)"), r2(malus), f"{nb(v['co2'])} g/km"))
        if poids:
            lignes.append(("malus_poids", _("Malus au poids"), r2(poids), f"{v['masse']} kg"))
        alertes += _co2_manquant(v)
        if v["energie"] != ELEC and not v["masse"]:
            alertes.append(_("Poids inconnu : malus au poids non calculé."))
        if v["age_exact"] and (malus or poids):
            alertes.append(_("Occasion importée : le malus réel est réduit selon l'âge ; le montant affiché est un maximum."))
    alertes.append(_("Société : les taxes annuelles sur les émissions de CO2 et de polluants ne sont pas comptées."))
    return {"lignes": lignes, "annuelle": D(0), "annuelle_detail": _("Aucune pour un particulier"), "alertes": alertes, "cv": cv}


# ------------------------------------------------------------------ Allemagne
KFZ_CO2_DE = [(95, 115, "2.00"), (115, 135, "2.20"), (135, 155, "2.50"), (155, 175, "2.90"), (175, 195, "3.40"), (195, None, "4.00")]


def allemagne(v):
    if v["energie"] == ELEC:
        alertes = [_("Plus de 10 ans : l'exonération des électriques est terminée, taxe au poids non calculée.")] if v["age"] >= 10 else []
        return {"lignes": [], "annuelle": D(0), "annuelle_detail": _("Électrique exonérée 10 ans, jusqu'en 2035 au plus"), "alertes": alertes}
    centaines = math.ceil(v["cylindree"] / 100)
    taux = D("9.50") if v["energie"] == "diesel" else D("2.00")
    montant, detail, co2, alertes = centaines * taux, f"{centaines} × {nb(taux)} €", D(str(v["co2"] or 0)), _co2_manquant(v)
    premiere = v["premiere"]
    if premiere >= date(2021, 1, 1):
        part = sum(((min(co2, fin) if fin else co2) - debut) * D(prix) for debut, fin, prix in KFZ_CO2_DE if co2 > debut)
        detail += f" + CO2 : {nb(r2(part))} €"
    elif premiere >= date(2009, 7, 1):
        seuil = 95 if premiere >= date(2014, 1, 1) else 110 if premiere >= date(2012, 1, 1) else 120
        part = max(co2 - seuil, D(0)) * 2
        detail += f" + CO2 : {nb(r2(part))} € (2 € / g > {seuil} g)"
    else:
        part, alertes = D(0), [_("Immatriculation avant juillet 2009 : la taxe dépend de la classe antipollution ; taux euro 4 utilisé.")]
        taux = D("15.44") if v["energie"] == "diesel" else D("6.75")
        montant, detail = centaines * taux, f"{centaines} × {nb(taux)} €"
    if not v["cylindree"]:
        alertes.append(_("Cylindrée inconnue : la taxe annuelle est sous-estimée."))
    return {"lignes": [], "annuelle": r2((montant + part).to_integral_value(ROUND_FLOOR)), "annuelle_detail": detail, "alertes": alertes}


# ------------------------------------------------------------------ Luxembourg
def luxembourg(v):
    if v["energie"] == ELEC:
        return {"lignes": [], "annuelle": D(30), "annuelle_detail": _("Montant minimum"), "alertes": []}
    co2 = D(str(v["co2"] or 0))
    b = D("0.9") if v["energie"] == "diesel" else D("0.6")
    c = D("0.5") + D("0.1") * max(math.ceil((co2 - 90) / 10), 0)
    alertes = _co2_manquant(v)
    if v["avant_2021"] and v["norme"] == "WLTP" and v["co2"]:
        alertes.append(_("Première immatriculation avant 2021 : la taxe se calcule sur la valeur NEDC, plus basse que la valeur WLTP."))
    return {"lignes": [], "annuelle": r2(max(co2 * b * c, D(30))), "annuelle_detail": f"{nb(co2)} × {nb(b)} × {nb(c)}", "alertes": alertes}


# ------------------------------------------------------------------ Pays-Bas
BPM_NL = [(0, 705, 2), (76, 857, 86), (98, 2749, 188), (137, 10081, 309), (152, 14716, 618)]      # 2027
BPM_DIESEL_NL = (68, D("119.56"))                  # 13 102 − 6 885 € à 120 g/km
# Dépréciation forfaitaire des occasions importées : (âge en mois, % au début, % par mois)
BPM_DEPRECIATION = [(0, 0, 12), (1, 12, 4), (3, 20, 3.5), (5, 27, 1.5), (9, 33, 1), (18, 42, 0.75), (30, 51, 0.5),
                    (42, 57, 0.42), (54, 62, 0.42), (66, 67, 0.42), (78, 72, 0.25), (90, 75, 0.25), (102, 78, 0.25),
                    (114, 81, 0.19)]


def bpm_nl(v):
    co2 = D(str(v["co2"] or 0)) if v["energie"] != ELEC else D(0)
    debut, fixe, prix = [t for t in BPM_NL if co2 >= t[0]][-1]
    brut, detail = fixe + (co2 - debut) * prix, f"{fixe} € + {nb(co2 - debut)} × {prix} €"
    if v["energie"] == "diesel" and co2 > BPM_DIESEL_NL[0]:
        brut += (co2 - BPM_DIESEL_NL[0]) * BPM_DIESEL_NL[1]
        detail += f" + {nb(co2 - BPM_DIESEL_NL[0])} × {nb(BPM_DIESEL_NL[1])} € (diesel)"
    if v["age_exact"]:
        mois = int(v["age_exact"] * 12)
        debut, pct, par_mois = [t for t in BPM_DEPRECIATION if mois >= t[0]][-1]
        pct = min(pct + (mois - debut) * par_mois, 100) if mois < 234 else 100
        brut, detail = brut * (1 - D(str(pct)) / 100), f"({detail}) − {nb(round(pct, 1))} %"
    return r2(brut), detail


def pays_bas(v):
    lignes, alertes = [], _alerte_occasion(v)
    if _import(v):
        montant, detail = bpm_nl(v)
        lignes.append(("bpm", _("BPM (taxe d'achat)"), montant, detail))
        alertes += _co2_manquant(v)
        if v["norme"] == "NEDC" and v["co2"]:
            alertes.append(_("CO2 mesuré en NEDC : la BPM de 2027 est établie pour des valeurs WLTP."))
    nom, opcenten = OPCENTEN_NL[v["region"]]
    n = D(round((v["masse"] or 1400) / 100) - 10)                 # centaines de kilos au-dessus de 1 000 kg
    etat = max(D("65.91") + D("17.72") * n if n >= 0 else D("65.91") + 12 * n, D(20))
    province = max(D("80.85") + D("11.6") * (n - 4), D(10)) * D(str(opcenten)) / 100
    trimestre = etat + province
    if v["energie"] == "diesel":
        trimestre += D("156.98") + 17 * max(n, 0)
    elif v["energie"] == ELEC:
        trimestre *= D("0.70")
    if not v["masse"]:
        alertes.append(_("Poids inconnu : taxe annuelle calculée pour 1 400 kg."))
    if v["energie"] == "gpl":
        alertes.append(_("GPL : supplément de taxe annuelle non compté."))
    detail = _("%(nom)s : opcenten %(taux)s %%, %(kg)s kg") % {"nom": nom, "taux": nb(opcenten), "kg": nb((n + 10) * 100)}
    return {"lignes": lignes, "annuelle": r2(trimestre * 4), "annuelle_detail": detail + (" × 0,70" if v["energie"] == ELEC else ""),
            "alertes": alertes}


# ------------------------------------------------------------------ Autriche
def autriche(v):
    lignes, alertes, annee = [], _alerte_occasion(v), v["jour"].year
    co2 = D(str(v["co2"] or 0))
    if _import(v):
        if v["energie"] == ELEC:
            lignes.append(("nova", _("NoVA (taxe d'achat)"), D("0.00"), _("Électrique exonérée")))
        else:
            deduction = 88 if annee >= 2027 else 91
            taux = min(max((co2 - deduction) / 5, D(0)).quantize(D(1), rounding="ROUND_HALF_UP"), D(80))
            malus = max(co2 - 155, D(0)) * 80
            lignes.append(("nova", _("NoVA (taxe d'achat)"), r2(max(v["prix"] * taux / 100 + malus - 350, D(0))),
                           f"{nb(r2(v['prix']))} € × {nb(taux)} %" + (f" + {nb(malus)} €" if malus else "") + " − 350 €"))
            alertes += _co2_manquant(v)
    if v["energie"] == ELEC:
        kw, kg = max(D(str(v["kw"])) - 45, D(10)), max(D(v["masse"] or 1600) - 900, D(200))
        mois = _paliers(kw, [(35, "0.25"), (25, "0.35"), (None, "0.45")]) + _paliers(kg, [(500, "0.015"), (700, "0.03"), (None, "0.045")])
        detail = f"({nb(kw)} kW + {nb(kg)} kg) × 12"
        alertes.append(_("Électrique : la taxe annuelle se calcule sur la puissance continue du certificat, plus basse que la puissance maximale."))
    elif v["premiere"] >= date(2020, 10, 1):
        recul = max(2027 - max(v["premiere"].year, 2020), 0)
        d_kw, d_co2 = 58 + recul, 24 if v["energie"] == "phev" else 94 + 3 * recul
        kw, g = max(D(str(v["kw"])) - d_kw, D(5)), max(co2 - d_co2, D(5))
        mois, detail = (kw + g) * D("0.72"), f"({nb(kw)} kW + {nb(g)} g) × 0,72 € × 12"
    else:
        kw = max(D(str(v["kw"])) - 24, D(0))
        mois = max(_paliers(kw, [(66, "0.62"), (20, "0.66"), (None, "0.75")]), D("6.20"))
        detail = f"{nb(kw)} kW × 12"
    if not v["kw"]:
        alertes.append(_("Puissance inconnue : la taxe annuelle est sous-estimée."))
    return {"lignes": lignes, "annuelle": r2(mois * 12), "annuelle_detail": detail, "alertes": alertes}


# ------------------------------------------------------------------ Espagne
IVTM_ES = [(8, "12.62"), (12, "34.08"), (16, "71.94"), (20, "89.61"), (None, "112.00")]       # chevaux fiscaux : tarif minimum


def espagne(v):
    lignes, alertes = [], _alerte_occasion(v)
    nom, taux = MATRICULACION_ES[v["region"]]
    if _import(v):
        co2 = 0 if v["energie"] == ELEC else v["co2"]
        t = D(0) if co2 <= 120 else D(taux[0]) if co2 < 160 else D(taux[1]) if co2 < 200 else D(taux[2])
        lignes.append(("matriculacion", _("Impuesto de matriculación (taxe d'achat)"), r2(v["prix"] * t / 100),
                       f"{nb(r2(v['prix']))} € × {nb(t)} % ({nom})"))
        alertes += _co2_manquant(v)
        if v["age_exact"]:
            alertes.append(_("Occasion importée : la taxe porte sur la valeur de marché officielle, pas sur le prix payé."))
    if v["energie"] == ELEC:
        cvf = float(v["kw"]) / 5.152
    else:
        cc = v["cylindree"]
        cylindres = 3 if cc <= 1250 else 4 if cc <= 2500 else 6 if cc <= 4000 else 8
        cvf = 0.08 * (cc / cylindres) ** 0.6 * cylindres
    montant = next(D(m) for maxi, m in IVTM_ES if maxi is None or cvf < maxi)
    alertes.append(_("Taxe annuelle (IVTM) au tarif minimum national : la commune peut la doubler ou la réduire (électriques, hybrides)."))
    return {"lignes": lignes, "annuelle": montant, "annuelle_detail": f"{nb(round(cvf, 2))} CV", "alertes": alertes}


# ------------------------------------------------------------------ Italie
BOLLO_EURO_IT = {0: "3.00", 1: "2.90", 2: "2.80", 3: "2.70"}


def _taux_piemont(kw):
    return ("2.58", "3.87") if kw <= 53 else ("2.73", "4.18") if kw <= 100 else ("2.79", "4.18") if kw <= 130 else ("2.84", "4.26")


def italie(v):
    kw, alertes = int(v["kw"]), []
    nom, taux = BOLLO_IT[v["region"]]
    bas, haut = (D(t) for t in (taux or _taux_piemont(kw)))
    ipt = r2((D("150.81") + D("3.5119") * max(kw - 53, 0)) * D("1.3"))
    lignes = [("ipt", _("IPT (taxe provinciale de transcription)"), ipt, f"(150,81 € + {max(kw - 53, 0)} × 3,5119 €) × 1,3")]
    if v["energie"] == ELEC:
        permanente = v["region"] in ("IT-LOM", "IT-PIE")
        duree = 8 if v["region"] == "IT-VDA" else 5
        if permanente or v["age"] < duree:
            montant, detail = D(0), _("Électrique exonérée") + ("" if permanente else f" ({duree} " + _("ans") + ")")
        else:
            montant, detail = kw * bas / 4, f"{kw} kW × {nb(bas)} € ÷ 4"
    elif v["energie"] in HYBRIDES + ("gpl", "gnc"):
        montant, detail = kw * bas, f"{kw} kW × {nb(bas)} €"
    else:
        majoration = D(BOLLO_EURO_IT.get(v["euro"], "2.58")) / D("2.58")
        bas, haut = r2(bas * majoration), r2(haut * majoration)
        montant = min(kw, 100) * bas + max(kw - 100, 0) * haut
        detail = f"{min(kw, 100)} kW × {nb(bas)} €" + (f" + {kw - 100} × {nb(haut)} €" if kw > 100 else "")
        if v["euro_estimee"] and v["euro"] < 4:
            alertes.append(_("Norme euro %(euro)s déduite de l'âge du véhicule.") % {"euro": v["euro"]})
    if kw > 185 and v["age"] < 20:
        part = D("0.15") if v["age"] >= 15 else D("0.3") if v["age"] >= 10 else D("0.6") if v["age"] >= 5 else D(1)
        if v["energie"] != ELEC:
            montant += (kw - 185) * 20 * part
            detail += f" + superbollo {kw - 185} × {nb(20 * part)} €"
    if not kw:
        alertes.append(_("Puissance inconnue : les taxes sont sous-estimées."))
    alertes.append(_("IPT calculée avec la majoration provinciale de 30 %, la plus courante."))
    return {"lignes": lignes, "annuelle": r2(montant), "annuelle_detail": f"{nom} : {detail}", "alertes": alertes}


# ------------------------------------------------------------------ Royaume-Uni
# 1re année : (CO2 maximum, 2026/27, 2026/27 diesel non RDE2, 2027/28)
VED_1RE_ANNEE = [(0, 10, 10, 10), (50, 115, 135, 120), (75, 135, 280, 140), (90, 280, 365, 295), (100, 365, 405, 380),
                 (110, 405, 455, 425), (130, 455, 560, 475), (150, 560, 1410, 585), (170, 1410, 2270, 1475),
                 (190, 2270, 3420, 2375), (225, 3420, 4850, 3575), (255, 4850, 5690, 5070), (None, 5690, 5690, 5950)]
# Immatriculées de mars 2001 à mars 2017 : (CO2 maximum, 2026/27, 2027/28)
VED_2001_2017 = [(110, 20, 20), (120, 35, 35), (130, 170, 180), (140, 200, 210), (150, 225, 235), (165, 275, 290), (175, 325, 340),
                 (185, 360, 375), (200, 410, 430), (225, 445, 465), (255, 760, 795), (None, 790, 825)]


def royaume_uni(v):
    electrique, suivant = v["energie"] == ELEC, v["jour"] >= date(2027, 4, 1)
    co2 = 0 if electrique else max(int(v["co2"]), 1)
    alertes, lignes, couvertes = [_("Montants en livres sterling : saisissez aussi le prix en livres.")], [], 0
    if v["premiere"] >= date(2017, 4, 1):
        annuel, supplement = (210, 460) if suivant else (200, 440)
        seuil = 50000 if electrique else 40000
        detail = f"£{annuel}"
        if not v["age_exact"]:
            ligne = next(t for t in VED_1RE_ANNEE if t[0] is None or co2 <= t[0])
            lignes.append(("ved", _("Vehicle tax de la première année"), r2(ligne[3] if suivant else ligne[1]), f"{co2} g/km"))
            couvertes = 1
            alertes += _co2_manquant(v)
        if v["age"] < 6 and not (electrique and v["premiere"] < date(2025, 4, 1)):
            if v["prix"] > seuil:
                annuel, detail = annuel + supplement, detail + f" + £{supplement}"
                alertes.append(_("Supplément voiture chère compté chaque année ; il s'arrête après la sixième année du véhicule."))
            elif v["age_exact"]:
                alertes.append(_("Supplément voiture chère possible si le prix neuf dépassait %(seuil)s £.") % {"seuil": seuil})
    elif v["premiere"] >= date(2001, 3, 1):
        ligne = next(t for t in VED_2001_2017 if t[0] is None or co2 <= t[0])
        annuel, detail = ligne[2 if suivant else 1], f"{co2} g/km"
        alertes += _co2_manquant(v)
    else:
        petit = v["cylindree"] <= 1549
        annuel, detail = ((240 if petit else 390) if suivant else (230 if petit else 375)), f"{v['cylindree']} cm³"
    return {"lignes": lignes, "annuelle": r2(annuel), "annuelle_detail": detail, "alertes": alertes, "annees_couvertes": couvertes}


CALCULS = {"FR": france, "DE": allemagne, "LU": luxembourg, "NL": pays_bas, "AT": autriche, "ES": espagne, "IT": italie,
           "GB": royaume_uni, "CH": suisse, "PT": portugal, "IE": irlande, "DK": danemark, "SE": suede, "FI": finlande,
           "NO": norvege, "US": etats_unis, "CA": canada, "MX": mexique, **CALCULS_EST}


def taxes(p, pays, region="", prix=0, aujourdhui=None):
    """Taxes du véhicule dans le pays, ou None si le pays n'a pas de barème."""
    if pays not in CALCULS:
        return None
    v = preparer(p, aujourdhui)
    region = region_valide(pays, region)
    v.update({"region": region, "prix": D(str(prix or 0)), "masse": int(p.get("masse") or 0), "importe": bool(p.get("importe")),
              "age_exact": float(p.get("age") or 0), "cv_saisis": p.get("cv_fiscaux"),
              "prix_neuf": p.get("prix_neuf"), "conso": p.get("conso"),
              "vendeur_particulier": p.get("vendeur_particulier"),
              "etiquette": (p.get("etiquette") or "").upper()})
    res = CALCULS[pays](v)
    if v["energie"] in HYBRIDES and not p.get("kw_thermique") and v["kw"] and pays in ("FR", "IT", "AT"):
        res["alertes"].insert(0, _("Hybride : la taxe se calcule sur la puissance du moteur thermique seul (case P.2). Sans elle, la "
                                   "puissance totale est utilisée et la taxe peut être surestimée."))
    res["lignes"] = [{"code": c, "libelle": str(l), "montant": m, "detail": d} for c, l, m, d in res["lignes"]]
    res.setdefault("annees_couvertes", 0)
    res.setdefault("annuelle_ensuite", res["annuelle"])
    res.setdefault("annees_avant", 0)
    res["region"], res["region_nom"] = region, (REGIONS.get(pays, {}).get(region) or ("",))[0]
    return res
