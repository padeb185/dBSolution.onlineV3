"""
Taxes d'achat et taxe annuelle : Pologne, Tchéquie, Slovaquie, Hongrie, Slovénie, Roumanie, Bulgarie, Grèce, Chypre, Estonie,
Lettonie, Lituanie, Monaco. Même contrat que taxes_pays.py. Règles relevées le 02/01/2027 :
  PL  akcyza 2027 (finansowyflex.pl, kulturalnajazda.pl) ; immatriculation 160 zł (akcyzawarszawa.pl)
  CZ  800 Kč et emisní poplatek (automato.cz, cebia.cz)
  SK  poplatok selon kW × coefficient écologique (startstop.sk, carmate.sk)
  HU  gépjárműadó 2027 (gyorsregado.com, megkimelt.hu) ; regisztrációs adó non calculée (tranches complètes non trouvées)
  SI  DMV (etocka.si) et letna dajatev (xtrslab.com, d'après PISRS)
  RO  impozit auto 2027 (digigov.ro, ritter.ro)
  BG  данък МПС au tarif de Sofia (avtoserviz.bg)
  GR  τέλη κυκλοφορίας 2027 (anytime.gr, latsis.gr) ; τέλος ταξινόμησης non calculé
  CY  road tax 2027 (kiprinform.com, grandcarsale.com) ; immatriculation 150 € (ipas.express)
  EE  mootorsõidukimaks et registreerimistasu (minukalkulaator.ee, kilomotors.ee)
  LV  TEN (fm.gov.lv, csdd.lv, likumi.lv)
  LT  registracijos mokestis 2026 (77.lt, f-1.lt)
  MC  tarifs 2026 (monacopratique.com, marir-service.com)
Croatie et Malte : barèmes complets non trouvés (Malte demande aussi la longueur du véhicule) → saisie manuelle.
Montants INDICATIFS, dans la devise du pays.
"""
from datetime import date
from decimal import ROUND_HALF_UP, Decimal as D

from django.utils.translation import gettext as _

from .taxes_belgique import HYBRIDES, _nombre as nb, _tranche, r2
from .taxes_outils import ELEC, alerte_occasion, co2_manquant, devise, entames, est_import, interpoler, paliers


def _res(lignes, annuelle, detail, alertes):
    return {"lignes": lignes, "annuelle": r2(annuelle), "annuelle_detail": detail, "alertes": alertes}


def _euro_estime(v):
    return [_("Norme euro %(euro)s déduite de l'âge du véhicule.") % {"euro": v["euro"]}] if v["euro_estimee"] and v["energie"] != ELEC else []


def _sans_cylindree(v):
    return [] if v["cylindree"] or v["energie"] == ELEC else [_("Cylindrée inconnue : la taxe est sous-estimée.")]


def _sans_puissance(v):
    return [] if v["kw"] else [_("Puissance inconnue : la taxe est sous-estimée.")]


def _a_saisir(texte):
    return _("%(taxe)s : non calculée, à ajouter à la main.") % {"taxe": texte}


def _co2_wltp(v, petrole="1.22", diesel="1.2"):
    """CO2 ramené en WLTP avec le coefficient légal du pays."""
    co2 = D(str(v["co2"]))
    return co2 * D(diesel if v["energie"] == "diesel" else petrole) if v["norme"] == "NEDC" else co2


# ------------------------------------------------------------------ Pologne
def pologne(v):
    lignes, alertes, cc, e = [], [devise(_("zlotys"))] + alerte_occasion(v), v["cylindree"], v["energie"]
    if est_import(v):
        if e == ELEC or (e == "phev" and cc <= 2000):
            taux = D(0)
        elif e in HYBRIDES and cc <= 3500:
            taux = D("1.55") if cc <= 2000 else D("9.3")
        else:
            taux = D("3.1") if cc <= 2000 else D("18.6")
        lignes.append(("akcyza", _("Akcyza (taxe d'achat)"), r2(v["prix"] * taux / 100), f"{nb(r2(v['prix']))} × {nb(taux)} %"))
        alertes += _sans_cylindree(v)
        if not v["age_exact"]:
            alertes.append(_("Voiture neuve achetée en Pologne : l'akcyza est en général déjà comprise dans le prix affiché."))
    else:
        alertes.append(_a_saisir(_("Taxe sur les contrats entre particuliers (PCC)")))
    lignes.append(("rejestracja", _("Immatriculation et plaques"), D("160.00"), _("Montant fixe")))
    return _res(lignes, 0, _("Aucune"), alertes)


# ------------------------------------------------------------------ Tchéquie
def tchequie(v):
    lignes = [("registrace", _("Immatriculation"), D("800.00"), _("Montant fixe"))]
    alertes = [devise(_("couronnes tchèques"))]
    if v["energie"] != ELEC and v["euro"] < 3:
        montant = {2: 3000, 1: 5000}.get(v["euro"], 10000)
        lignes.append(("emise", _("Emisní poplatek (taxe écologique)"), D(montant), f"Euro {v['euro']}"))
        alertes.append(_("Taxe écologique due une seule fois dans la vie de la voiture : mettez-la à zéro si elle a déjà été payée."))
        alertes += _euro_estime(v)
    return _res(lignes, 0, _("Aucune pour une voiture"), alertes)


# ------------------------------------------------------------------ Slovaquie
SK_KW = [(80, 33), (90, 60), (100, 90), (110, 120), (125, 200), (140, 300), (155, 500), (170, 700), (210, 900), (None, 1000)]


def slovaquie(v):
    alertes = []
    if v["energie"] == ELEC:
        montant, detail = D(33), _("Montant fixe")
    else:
        base = D(_tranche(SK_KW, v["kw"]))
        if v["age"] >= 40:
            coef = D("0.1")
        elif v["energie"] == "phev":
            coef = D("0.2")
        elif v["euro"] >= 6:
            coef = D("0.4") if not v["avant_2021"] else D("0.45")
            if v["avant_2021"]:
                alertes.append(_("Euro 6 d'avant 2021 : coefficient 0,45 retenu (0,40 si le certificat indique Euro 6d)."))
        else:
            coef = {5: D("0.5"), 4: D("0.6"), 3: D("0.7"), 2: D("0.8")}.get(v["euro"], D(1))
            alertes += _euro_estime(v)
        montant, detail = max(base * coef, D(33)), f"{base} € × {nb(coef)}"
        alertes += _sans_puissance(v)
    alertes.append(_a_saisir(_("Taxe sur les véhicules utilisés par une société (daň z motorových vozidiel)")))
    return _res([("registracia", _("Registračný poplatok (immatriculation)"), r2(montant), detail)], 0,
                _("Aucune pour un particulier"), alertes)


# ------------------------------------------------------------------ Hongrie
def hongrie(v):
    alertes = [devise(_("forints"))]
    if v["energie"] == ELEC:
        return _res([], 0, _("Électrique exonérée"), alertes)
    if est_import(v):
        alertes.append(_a_saisir(_("Regisztrációs adó (taxe de première immatriculation ; 96 000 forints pour une voiture neuve de 110 kW)")))
    else:
        alertes.append(_a_saisir(_("Droits de mutation (vagyonszerzési illeték)")))
    alertes += _sans_puissance(v)
    ecart = max(v["jour"].year - v["premiere"].year, 0)
    taux = 380 if ecart <= 3 else 330 if ecart <= 7 else 255 if ecart <= 11 else 205 if ecart <= 15 else 150
    return _res([], D(str(v["kw"])) * taux, f"{nb(v['kw'])} kW × {taux} Ft", alertes)


# ------------------------------------------------------------------ Slovénie
SI_CO2 = {False: [(50, 100, 0, "0.4"), (100, 140, 20, "0.7"), (140, 190, 48, "5"), (190, 230, 298, "30"), (230, None, 1498, "50")],
          True: [(50, 100, 0, "0.5"), (100, 140, 25, "0.8"), (140, 190, 57, "6"), (190, 230, 357, "36"), (230, None, 1797, "60")]}
SI_AGE = (91, 83, 76, 70, 64, 58, 53, 48, 43, 38, 33)
SI_ANNUELLE = [(1350, 62), (1800, 96), (2500, 153), (3000, 282), (4000, 452), (None, 565)]


def slovenie(v):
    lignes, alertes, diesel = [], alerte_occasion(v), v["energie"] == "diesel"
    if est_import(v):
        if v["energie"] == ELEC:
            lignes.append(("dmv", _("DMV (taxe d'achat)"), D("0.00"), _("Électrique exonérée")))
        else:
            co2 = _co2_wltp(v).quantize(D(1), rounding=ROUND_HALF_UP)
            part = D(0)
            for bas, _haut, fixe, prix in SI_CO2[diesel]:
                if co2 > bas:
                    part = fixe + (co2 - bas) * D(prix)
            if not co2:
                part = D("2695.50") if diesel else D(2247)
                alertes.append(_("CO2 inconnu : la Slovénie applique alors un forfait élevé, compté ici. Saisissez la valeur du certificat."))
            n = v["euro"]
            if n >= 6:
                p, d = (30, 45) if v["premiere"] >= date(2021, 1, 1) else (50, 75) if v["premiere"] >= date(2018, 9, 1) else (75, 112)
                alertes.append(_("Sous-classe Euro 6 déduite de l'âge du véhicule : écart possible de quelques dizaines d'euros."))
            else:
                p, d = {5: (150, 225), 4: (400, 800)}.get(n, (500, 1000))
                alertes += _euro_estime(v)
            montant, detail = part + (d if diesel else p), f"{nb(r2(part))} € ({co2} g) + {d if diesel else p} € (Euro {n})"
            if v["age_exact"]:
                pct = SI_AGE[min(v["age"], 10)]
                montant, detail = montant * pct / 100, f"({detail}) × {pct} %"
            lignes.append(("dmv", _("DMV (taxe d'achat)"), r2(montant), detail))
    if v["energie"] == ELEC:
        return _res(lignes, 0, "—", alertes + [_a_saisir(_("Taxe annuelle d'une électrique, selon sa masse maximale"))])
    return _res(lignes, _tranche(SI_ANNUELLE, v["cylindree"]), f"{v['cylindree']} cm³", alertes + _sans_cylindree(v))


# ------------------------------------------------------------------ Roumanie : lei par 200 cm³ (Euro 0-3, 4, 5, 6, hybride)
RO_CC = [(1600, ("19.5", "18.8", "17.6", "16.5", "16.2")), (2000, ("29.7", "28.5", "26.7", "25.1", "24.6")),
         (2600, ("92.2", "88.6", "82.8", "77.8", "76.3")), (3000, ("182.9", "172.8", "154.1", "151.2", "149.8")),
         (None, ("319", "297.3", "294.4", "290", "275.5"))]


def roumanie(v):
    alertes = [devise(_("lei"))]
    if v["energie"] == ELEC:
        return _res([], 40, _("Montant fixe"), alertes)
    groupes, tarifs = entames(v["cylindree"], 200), _tranche(RO_CC, v["cylindree"])
    hybride = v["energie"] in HYBRIDES
    tarif = D(tarifs[4] if hybride else tarifs[min(max(v["euro"] - 3, 0), 3)])
    if hybride and 0 < v["co2"] <= 50:
        alertes.append(_("Hybride jusqu'à 50 g/km : la commune peut réduire la taxe ; réduction non comptée."))
    alertes += ([] if hybride else _euro_estime(v)) + _sans_cylindree(v)
    alertes.append(_("Tarif de base national : la commune peut l'augmenter, jusqu'à le doubler."))
    return _res([], groupes * tarif, f"{groupes} × {nb(tarif)} lei", alertes)


# ------------------------------------------------------------------ Bulgarie (Sofia)
BG_KW = [(55, "0.17"), (74, "0.28"), (110, "0.62"), (150, "0.73"), (245, "0.94"), (None, "1.24")]
BG_AGE = [(5, "2.3"), (10, "1.5"), (15, "1.3"), (20, "1"), (None, "1.1")]
BG_EURO = {6: "0.40", 5: "0.60", 4: "1", 3: "1.10"}


def bulgarie(v):
    if v["energie"] == ELEC:
        return _res([], 0, _("Électrique exonérée"), [])
    taux, age = D(_tranche(BG_KW, v["kw"])), D(_tranche(BG_AGE, v["jour"].year - v["premiere"].year))
    eco = D(BG_EURO.get(v["euro"], "1.40"))
    alertes = _euro_estime(v) + _sans_puissance(v) + [_("Tarif de Sofia : chaque commune fixe le sien.")]
    return _res([], D(str(v["kw"])) * taux * age * eco, f"{nb(v['kw'])} kW × {nb(taux)} € × {nb(age)} × {nb(eco)}", alertes)


# ------------------------------------------------------------------ Grèce
GR_CC = [(300, (22, 22, 22)), (785, (55, 55, 55)), (1071, (120, 120, 120)), (1357, (135, 135, 135)), (1548, (225, 240, 255)),
         (1738, (250, 265, 280)), (1928, (280, 300, 320)), (2357, (615, 630, 690)), (3000, (820, 840, 920)),
         (4000, (1025, 1050, 1150)), (None, (1230, 1260, 1380))]
GR_NEDC = [(90, "0"), (100, "0.90"), (120, "0.98"), (140, "1.20"), (160, "1.85"), (180, "2.45"), (200, "2.78"), (250, "3.05"), (None, "3.72")]
GR_WLTP = [(122, "0"), (139, "0.64"), (166, "0.70"), (208, "0.85"), (224, "1.87"), (240, "2.20"), (260, "2.50"), (280, "2.70"), (None, "2.85")]


def grece(v):
    alertes = alerte_occasion(v) or [_a_saisir(_("Taxe d'immatriculation (τέλος ταξινόμησης)"))]
    if v["energie"] == ELEC:
        return _res([], 0, _("Électrique exonérée"), [] if est_import(v) else alertes)
    if v["premiere"] <= date(2010, 10, 31):
        rang = 0 if v["premiere"].year <= 2000 else 1 if v["premiere"].year <= 2005 else 2
        return _res([], _tranche(GR_CC, v["cylindree"])[rang], f"{v['cylindree']} cm³", alertes + _sans_cylindree(v))
    alertes += co2_manquant(v)
    if v["avant_2021"] and v["norme"] == "WLTP" and v["co2"]:
        alertes.append(_("Première immatriculation avant 2021 : la taxe se calcule sur la valeur NEDC, plus basse que la valeur WLTP."))
    taux = D(_tranche(GR_NEDC if v["avant_2021"] else GR_WLTP, v["co2"]))
    return _res([], D(str(v["co2"])) * taux, f"{nb(v['co2'])} g × {nb(taux)} €", alertes)


# ------------------------------------------------------------------ Chypre
def chypre(v):
    lignes = [("registration", _("Immatriculation"), D("150.00"), _("Montant fixe"))] if est_import(v) else []
    if v["energie"] == ELEC:
        return _res(lignes, 0, _("Aucune (0 g/km)"), [])
    if v["premiere"].year < 2014:
        return _res(lignes, 0, "—", [_a_saisir(_("Taxe annuelle d'une voiture d'avant 2014, selon la cylindrée"))])
    alertes, co2 = co2_manquant(v), v["co2"]
    recente = v["premiere"] >= date(2019, 12, 1)
    montant = paliers(co2, [(120, "0.5"), (30, "3"), (30, "5" if recente else "3"), (None, "10" if recente else "8")])
    if v["norme"] == "WLTP" and co2:
        alertes.append(_("Une source indique que la valeur WLTP est divisée par 1,3 avant le calcul : la taxe réelle peut être plus basse."))
    alertes.append(_("Supplément selon la norme euro et le carburant non compté."))
    return _res(lignes, min(montant, D(1500)), f"{nb(co2)} g/km", alertes)


# ------------------------------------------------------------------ Estonie
EE_AGE = {5: "0.92", 6: "0.84", 7: "0.75", 8: "0.67", 9: "0.59", 10: "0.51", 11: "0.43", 12: "0.35", 13: "0.26", 14: "0.18"}
EE_AGE_TASU = [(0, "1"), (1, "0.87"), (5, "0.48"), (10, "0.22"), (20, "0.05")]


def estonie(v):
    electrique, age = v["energie"] == ELEC, v["age"]
    co2 = D(0) if electrique else D(int(_co2_wltp(v, "1.21", "1.21")))
    mma = v["mma"] or 0
    lignes, alertes = [], alerte_occasion(v) + co2_manquant(v)
    if est_import(v):
        if electrique:
            alertes.append(_a_saisir(_("Taxe d'immatriculation d'une électrique (150 € plus une part selon le poids)")))
        else:
            part = paliers(co2, [(117, "5"), (33, "10"), (50, "30"), (None, "50")]) + min(max(mma - 2000, 0) * 2, 2000)
            coef = interpoler(age, EE_AGE_TASU)
            lignes.append(("registreerimistasu", _("Registreerimistasu (taxe d'immatriculation)"), r2(150 + part * coef),
                           f"150 € + {nb(part)} € × {nb(r2(coef))}"))
            if age not in (0, 1, 5, 10) and age < 20:
                alertes.append(_("Coefficient d'âge de la taxe d'immatriculation estimé entre les valeurs publiées (1, 5, 10 et 20 ans)."))
            if v["energie"] == "phev":
                alertes.append(_("Hybride rechargeable : l'Estonie a un calcul propre pour l'immatriculation ; montant à vérifier."))
    poids = min(max(mma - 2400, 0) * D("0.4"), D(440)) if electrique else min(max(mma - 2000, 0) * D("0.4"), D(400))
    part = poids + paliers(max(co2 - 117, D(0)), [(33, "3"), (50, "3.5"), (None, "4")])
    coef = D(0) if age >= 20 else D(EE_AGE.get(age, "1" if age < 5 else "0.10"))
    if not mma:
        alertes.append(_("Poids inconnu : la part selon le poids total n'est pas comptée."))
    elif v["mma_estimee"]:
        alertes.append(_("Masse maximale estimée à %(mma)s kg d'après le poids et le nombre de places.") % {"mma": mma})
    return _res(lignes, 50 + part * coef, f"50 € + {nb(part)} € × {nb(coef)}", alertes)


# ------------------------------------------------------------------ Lettonie
LV_WLTP = [(50, 0), (95, 12), (115, 39), (130, 72), (155, 99), (175, 126), (200, 147), (225, 186), (250, 225), (275, 285), (300, 351),
           (350, 471), (400, 642), (None, 834)]
LV_NEDC = [(50, 0), (95, 15), (115, 54), (130, 93), (155, 132), (175, 159), (200, 186), (225, 237), (250, 291), (275, 369), (300, 450),
           (350, 609), (None, 831)]


def lettonie(v):
    alertes = []
    if v["premiere"].year < 2009:
        return _res([], 0, "—", [_a_saisir(_("Taxe annuelle d'une voiture d'avant 2009, selon le poids, la cylindrée et la puissance"))])
    co2 = 0 if v["energie"] == ELEC else v["co2"]
    alertes += co2_manquant(v)
    montant, detail = D(_tranche(LV_NEDC if v["avant_2021"] else LV_WLTP, co2)), f"{nb(co2)} g/km"
    if v["energie"] != ELEC and v["cylindree"] > 3500:
        montant, detail = montant + 330, detail + " + 330 € (> 3 500 cm³)"
    if v["avant_2021"] and v["norme"] == "WLTP" and co2:
        alertes.append(_("Première immatriculation avant 2021 : la taxe se calcule sur la valeur NEDC, plus basse que la valeur WLTP."))
    alertes.append(_("Hausse de la taxe annoncée pour les voitures jusqu'à 95 g/km, électriques comprises : date non confirmée, non comptée."))
    alertes.append(_a_saisir(_("Taxe sur les voitures de société (UVTN)")))
    return _res([], montant, detail, alertes)


# ------------------------------------------------------------------ Lituanie
LT_PAR_TRANCHE = {"diesel": "43.26", "gpl": "19.467", "gnc": "19.467"}


def lituanie(v):
    co2 = 0 if v["energie"] == ELEC else v["co2"]
    n, tarif = min(entames(co2 - 130, 10), 18), D(LT_PAR_TRANCHE.get(v["energie"], "21.63"))
    return _res([("registracija", _("Registracijos mokestis (taxe d'immatriculation)"), r2(n * tarif), f"{nb(co2)} g/km")], 0, _("Aucune"),
                co2_manquant(v) + [_("Montants lituaniens de 2026 ; taxe due à chaque changement de propriétaire.")])


# ------------------------------------------------------------------ Monaco
def monaco(v):
    electrique = v["energie"] == ELEC
    alertes = [_("Tarifs monégasques de 2026, pour un particulier.")]
    alertes.append(_("Société : une voiture particulière au nom de la société paie chaque année 408 € (jusqu'à 8 CV), 1 018 € (9 à 16 CV), "
                     "1 526 € (17 à 25 CV) ou 2 034 € (26 CV et plus), et son immatriculation coûte plus cher. À saisir à la main."))
    return _res([("immatriculation_mc", _("Certificat d'immatriculation"), D(69 if electrique else 122), _("Montant fixe"))],
                0 if electrique else 53, _("Renouvellement annuel"), alertes)


CALCULS_EST = {"PL": pologne, "CZ": tchequie, "SK": slovaquie, "HU": hongrie, "SI": slovenie, "RO": roumanie, "BG": bulgarie, "GR": grece,
               "CY": chypre, "EE": estonie, "LV": lettonie, "LT": lituanie, "MC": monaco}
