"""
Taxes automobiles aux États-Unis, par État (et district fédéral) : taxe d'achat du véhicule, titre, immatriculation annuelle et supplément
annuel des électriques et hybrides. Montants en dollars, hors taxes locales (comté, ville, école), sauf mention contraire.

Sources (consultées le 2 janvier 2027) :
  • taxe d'achat : digitalwealthsource.com (relevé du 15/11 au 22/12/2026), recoupé avec stateautofees.com ;
  • titre : stateautofees.com, carworthit.com, dmvfeecalc ; immatriculation : carworthit.com (15/09/2026), sellmycarhub.com ;
  • changements au 1er janvier 2027 (Californie, Kentucky, Minnesota, Tennessee, Utah, Michigan, Vermont, New Hampshire, Pennsylvanie,
    Nouveau-Mexique) : usvehicletaxcalculator.com, ridecheckpro.com, californiadmvappointment.us ;
  • suppléments des électriques : Tax Foundation (juillet 2026) ; Nebraska : Neb. Rev. Stat. 60-3,187 ; Dakota du Nord : N.D.C.C. 39-04-19 ;
    Massachusetts : sec.state.ma.us ;
  • REFERENCE : total annuel publié pour une berline à essence de 35 000 $ et 3 400 lb, neuve puis en 5e année, dans le comté le plus
    peuplé (calk-usa.com). Affiché à titre de repère quand l'impôt local sur la valeur n'est pas calculé ici.
Les règles selon la valeur utilisent le prix catalogue neuf ; à défaut, le prix d'achat.
"""
from decimal import Decimal as D

from django.utils.translation import gettext as _

from core.etats_us import ETATS_US

from .taxes_belgique import _nombre as nb, r2
from .taxes_outils import ELEC, devise

LB = D("2.20462")
# Taxe d'achat : taux (%) de l'État, ou de la taxe propre aux véhicules
ACHAT = {
    "AL": "2", "AK": "0", "AZ": "5.6", "AR": "6.5", "CA": "7.25", "CO": "2.9", "CT": "6.35", "DE": "5.25", "DC": None, "FL": "6", "GA": "7",
    "HI": "4", "ID": "6", "IL": "6.25", "IN": "7", "IA": "5", "KS": "6.5", "KY": "6", "LA": "5", "ME": "5.5", "MD": "6.5", "MA": "6.25",
    "MI": "6", "MN": "6.875", "MS": "5", "MO": "4.225", "MT": "0", "NE": "5.5", "NV": "6.85", "NH": "0", "NJ": "6.625", "NM": "4", "NY": "4",
    "NC": "3", "ND": "5", "OH": "5.75", "OK": "4.5", "OR": "0", "PA": "6", "RI": "7", "SC": "5", "SD": "4", "TN": "7", "TX": "6.25",
    "UT": "4.85", "VT": "6", "VA": "4.15", "WA": "7", "WV": "6", "WI": "5", "WY": "4",
}
NOMS_TAXE = {"DE": "Document fee", "GA": "Title ad valorem tax (TAVT)", "IA": "Fee for new registration", "KY": "Motor vehicle usage tax",
             "MD": "Vehicle excise tax", "NM": "Motor vehicle excise tax", "NC": "Highway use tax", "ND": "Motor vehicle excise tax",
             "OK": "Excise tax + sales tax", "SC": "Infrastructure maintenance fee", "SD": "Motor vehicle excise tax",
             "VT": "Purchase and use tax", "VA": "Motor vehicle sales and use tax", "WV": "Titling privilege tax", "HI": "General excise tax",
             "MN": "Motor vehicle sales tax", "TX": "Motor vehicle sales tax", "AZ": "Transaction privilege tax"}
# États où des taxes locales s'ajoutent à la taxe d'achat
LOCALES = {"AL", "AK", "AZ", "AR", "CA", "CO", "FL", "HI", "ID", "IL", "KS", "LA", "MO", "NE", "NV", "NY", "OH", "PA", "TN", "UT", "WA", "WI", "WY"}
TITRE = {
    "AL": "18", "AK": "15", "AZ": "4", "AR": "10", "CA": "15", "CO": "7.20", "CT": "25", "DE": "55", "DC": "30", "FL": "77.25", "GA": "18", "HI": "10",
    "ID": "14", "IL": "165", "IN": "15", "IA": "25", "KS": "10", "KY": "15", "LA": "68.50", "ME": "33", "MD": "200", "MA": "75", "MI": "15",
    "MN": "8.25", "MS": "9", "MO": "14.50", "MT": "12", "NE": "10", "NV": "28.25", "NH": "35", "NJ": "60", "NM": "5", "NY": "50", "NC": "66.75",
    "ND": "5", "OH": "18", "OK": "11", "OR": "101", "PA": "72", "RI": "52.50", "SC": "15", "SD": "10", "TN": "14", "TX": "33", "UT": "6",
    "VT": "42", "VA": "15", "WA": "15", "WV": "15", "WI": "214.50", "WY": "15",
}
# Supplément annuel : (électrique, hybride rechargeable, hybride)
SUPPLEMENT = {
    "AL": ("203", "103", "0"), "AR": ("200", "100", "50"), "CA": ("127", "0", "0"), "CO": ("89.05", "76.05", "0"), "DE": ("110", "85", "60"),
    "GA": ("273.59", "273.59", "0"), "HI": ("50", "0", "0"), "ID": ("140", "75", "0"), "IL": ("100", "0", "0"), "IN": ("242", "81", "81"),
    "IA": ("130", "65", "0"), "KS": ("135", "70", "40"), "KY": ("126", "126", "0"), "LA": ("110", "60", "60"), "MD": ("125", "100", "0"),
    "MI": ("276", "118", "0"), "MN": ("150", "75", "0"), "MS": ("150", "75", "0"), "MO": ("150", "75", "0"), "MT": ("130", "70", "0"),
    "NE": ("150", "75", "0"), "NJ": ("270", "0", "0"), "NM": ("70", "35", "0"), "NC": ("214.50", "107.25", "0"), "ND": ("120", "50", "0"),
    "OH": ("200", "150", "100"), "OK": ("110", "82", "0"), "PA": ("259", "65", "0"), "RI": ("200", "100", "0"), "SC": ("60", "30", "0"),
    "SD": ("100", "0", "0"), "TN": ("274", "100", "100"), "TX": ("200", "0", "0"), "UT": ("280", "71.50", "0"), "VT": ("87", "44.50", "0"),
    "VA": ("135.63", "0", "0"), "WA": ("225", "225", "0"), "WV": ("200", "100", "100"), "WI": ("175", "75", "75"), "WY": ("100", "50", "0"),
}
# Impôt local ou droit sur la valeur non calculé : total annuel publié (voiture de 35 000 $ neuve, puis en 5e année)
REFERENCE = {
    "AL": ("347.78", "214.56"), "AR": ("444.00", "272.50"), "CT": ("714.19", "441.94"), "IN": ("552.25", "323.45"), "KS": ("670.65", "370.27"),
    "KY": ("378.30", "231.18"), "MS": ("1113.86", "452.75"), "MO": ("986.30", "592.63"), "MT": ("391.31", "319.56"), "NC": ("274.37", "180.44"),
    "SC": ("611.73", "368.08"), "VA": ("1005.95", "502.10"), "WA": ("518.00", "417.90"), "WV": ("627.27", "390.19"), "HI": ("374.00", "374.00"),
    "AK": ("125.00", "105.00"),
}
ETATS = {f"US-{code}": (nom, code) for code, nom in ETATS_US}


def _rang(liste, n):
    """Valeur de l'année n (1 = première), la dernière se répète."""
    return D(str(liste[min(n, len(liste)) - 1]))


def _bande(valeur, bandes):
    """bandes = [(maximum inclus, montant), …, (None, montant)]."""
    return D(next(m for maxi, m in bandes if maxi is None or valeur <= maxi))


def _base_nebraska(x):
    if x < 10000:
        return _bande(x, [(3999, "25"), (5999, "35"), (7999, "45"), (None, "60")])
    return D(min(100 + 40 * int((x - 10000) // 2000), 1900))


def _michigan(x, n):
    """36 $ jusqu'à 6 000 $, 178 $ à 30 000 $, puis 6 $ par millier ; entre les deux : interpolation."""
    if x <= 6000:
        droit = D(36)
    elif x <= 30000:
        droit = D(36) + (x - 6000) * D(142) / D(24000)
    else:
        droit = D(178) + D(6) * (-(-(x - 30000) // 1000))
    return droit * D("0.9") ** min(n - 1, 3) + 8


FIXES = {
    "AL": "24.25", "AK": "50", "CT": "40", "DE": "40", "GA": "20", "IL": "151", "IN": "36.35", "KY": "28", "NC": "46.25", "OH": "36",
    "PA": "48", "SC": "20", "TN": "29", "VT": "91", "WV": "51.50", "WI": "85",
}


def immatriculation(etat, n, prix, lb, energie="essence", mpg=None):
    """Droit annuel de l'État pour la n-ième année du véhicule (sans le supplément électrique ou hybride) : (montant, détail)."""
    x = D(str(prix))
    if etat in FIXES:
        return D(FIXES[etat]), _("montant fixe")
    if etat == "AZ":
        val = x * D("0.6") * D("0.8375") ** (n - 1)
        return max(val * D("2.80" if n == 1 else "2.89") / 100, D(10)) + D("9.50"), _("8 $ + 1,50 $ + VLT de 2,80 à 2,89 % de 60 % du prix neuf, −16,25 % par an")
    if etat == "AR":
        return _bande(lb, [(3000, "17"), (4500, "25"), (None, "30")]) + D("2.50"), _("selon le poids")
    if etat == "CA":
        val = x * _rang([100, 90, 80, 70, 60, 50, 40, 30, 25, 20, 15], n) / 100
        tif = _bande(val, [(D("4999.99"), "35"), (D("24999.99"), "69"), (D("34999.99"), "138"), (D("59999.99"), "208"), (None, "242")])
        return D(114) + val * D("0.0065") + tif, _("79 $ + 35 $ + VLF de 0,65 %% + TIF de %(t)s $, sur la valeur de l'année") % {"t": tif}
    if etat == "CO":
        sot = D(3) if n >= 10 else x * D("0.85") * _rang(["2.1", "1.5", "1.2", "0.9", "0.45"], n) / 100
        poids = D(6) if lb <= 2000 else D(6) + D("0.2") * (lb - 2000) / 100 if lb <= 4500 else D("12.5") + D("0.6") * (lb - 4500) / 100
        suppl = _bande(lb, [(2000, "29"), (5000, "41"), (None, "51")])
        return sot + poids + suppl + D("2.50"), _("taxe de propriété sur 85 % du prix neuf + droits selon le poids")
    if etat == "DC":
        return _bande(lb, [(3499, "70"), (4999, "175"), (None, "300")]), _("selon le poids")
    if etat == "FL":
        return _bande(lb, [(2499, "27.60"), (3499, "35.60"), (None, "45.60")]), _("selon le poids")
    if etat == "HI":
        taux = "0.0175" if lb <= 4000 else "0.02" if lb <= 7000 else "0.0225"
        return D(46) + (D(300) if lb > 10000 else lb * D(taux)), _("46 $ + taxe de l'État selon le poids")
    if etat == "ID":
        return D(69 if n <= 2 else 57 if n <= 6 else 45), _("selon l'âge")
    if etat == "IA":
        if n > 12:
            return D(50), _("plus de 12 ans")
        part = D("0.01") if n <= 7 else D("0.0075") if n <= 9 else D("0.005")
        return max(x * part + D("0.4") * lb / 100, D(50)), _("1 % du prix neuf (réduit après 7 et 9 ans) + 0,40 $ par 100 lb")
    if etat == "KS":
        return D("42.25" if lb <= 4500 else "52.25"), _("selon le poids, frais de 12,25 $ compris")
    if etat == "LA":
        return max(x / 1000, D(10)), _("0,1 % de la valeur, 10 $ au moins")
    if etat == "ME":
        return D(35) + x * _rang(["24", "17.5", "13.5", "10", "6.5", "4"], n) / 1000, _("35 $ + excise tax de 24 à 4 ‰ du prix neuf")
    if etat == "MD":
        return _bande(lb, [(3500, "120.50"), (3700, "125.50"), (None, "191.50")]), _("selon le poids, surtaxe de 40 $ comprise")
    if etat == "MA":
        return D(30) + max(x * _rang([90, 60, 40, 25, 10], n) / 100 * D("0.025"), D(5)), _("30 $ + excise tax de 25 ‰ de 90 à 10 % du prix neuf")
    if etat == "MI":
        return _michigan(x, n), _("selon le prix neuf + 8 $ de frais")
    if etat == "MN":
        if n >= 11:
            return D(20), _("11 ans et plus")
        return D(10) + x * D("0.01285") * _rang([100, 95, 90, 80, 70, 60, 50, 40, 25, 10], n) / 100, _("10 $ + 1,285 % du prix neuf, réduit selon l'âge")
    if etat == "MS":
        return D("14" if n == 1 else "12.75"), _("montant fixe")
    if etat == "MO":
        return D("27.25" if energie == ELEC else "33.25"), _("classe de 24 à 35 taxable horsepower + 9 $ de frais")
    if etat == "MT":
        return D(217 if n <= 4 else 87 if n <= 10 else 28) + (D(825) if x > 150000 and n <= 10 else 0), _("selon l'âge")
    if etat == "NE":
        part = _rang(["1", ".9", ".8", ".7", ".6", ".51", ".42", ".33", ".24", ".15", ".15", ".07", ".07", "0"], n)
        return D("20.50") + _base_nebraska(x) * part + (5 if x < 20000 else 20 if x < 40000 else 30), _("20,50 $ + taxe selon le prix neuf et l'âge + droit de 5 à 30 $")
    if etat == "NV":
        val = x * D("0.35") * _rang([100, 95, 85, 75, 65, 55, 45, 35, 25, 15], n) / 100
        return D(33) + max(val * D("0.04"), D(16)), _("33 $ + 4 % de 35 % du prix neuf, réduit selon l'âge")
    if etat == "NH":
        return _bande(lb, [(3000, "42"), (5000, "48"), (None, "66")]) + max(x * _rang([18, 15, 12, 9, 6, 3], n) / 1000, D(5)), \
            _("selon le poids + permis communal de 18 à 3 ‰ du prix neuf")
    if etat == "NJ":
        return (D("59") if n <= 2 else D("46.50")) if lb < 3500 else (D("84") if n <= 2 else D("71.50")), _("selon le poids et l'âge")
    if etat == "NM":
        jeune = n <= 5
        return _bande(lb, [(2000, "27" if jeune else "21"), (3000, "39" if jeune else "31"), (None, "56" if jeune else "45")]) + D("1.50"), _("selon le poids et l'âge")
    if etat == "NY":
        from .taxes_outils import interpoler
        return interpoler(lb, [(1650, 26), (3500, "56.5"), (6951, 140)]) / 2, _("moitié du droit de deux ans selon le poids (interpolé)")
    if etat == "ND":
        rang = 0 if n <= 6 else 1 if n <= 9 else 2 if n <= 12 else 3
        ligne = (("73", None, None, "49") if lb < 3200 else ("93", "81", "69", "57") if lb < 4500 else ("111", "94", "79", "63") if lb < 5000
                 else ("142", "120", "98", "76") if lb < 6000 else ("175", "146", "117", "89"))
        return D(ligne[rang] or ligne[0]), _("selon le poids et l'âge")
    if etat == "OK":
        return D(96 if n <= 4 else 86 if n <= 8 else 66 if n <= 12 else 46 if n <= 16 else 26), _("selon l'âge")
    if etat == "OR":
        if energie == ELEC:
            return D(188), _("moitié du droit de deux ans d'une électrique")
        return D(63 if mpg and mpg < 20 else 108 if mpg and mpg >= 40 else 68), _("moitié du droit de deux ans selon la consommation (mpg)")
    if etat == "RI":
        return D(30 if lb <= 4000 else 40), _("selon le poids")
    if etat == "SD":
        return _bande(lb, [(2000, "36"), (4000, "72"), (6000, "108"), (None, "144")]) * (D("0.7") if n > 10 else 1), _("selon le poids, 70 % après dix ans")
    if etat == "TX":
        return D("50.75" if lb <= 6000 else "54"), _("selon le poids, hors frais du comté")
    if etat == "UT":
        return D(51) + (150 if n <= 3 else 110 if n <= 6 else 80 if n <= 9 else 50 if n <= 12 else 10), _("51 $ + taxe selon l'âge")
    if etat == "VA":
        return D("30.75" if lb <= 4000 else "35.75"), _("selon le poids")
    if etat == "WA":
        return D(47) + _bande(lb, [(4000, "35"), (6000, "65"), (None, "82.50")]), _("30 $ + 17 $ de frais + droit selon le poids")
    return D(30) + max(x * _rang([60, 50, 40, 30, 20, 15], n) / 100 * D("0.03"), D(5)), _("30 $ + 3 % de 60 à 15 % du prix neuf")          # WY


def supplement(etat, energie, n, lb, neuf):
    rang = {ELEC: 0, "phev": 1, "hybride": 2}.get(energie)
    if rang is None:
        return D(0)
    if etat == "NH":
        return D(0) if rang == 2 else D(50) if rang == 1 else D(50 if lb <= 3000 else 100 if lb <= 8000 else 150)
    if etat == "CA" and neuf and n == 1:
        return D(0)                                            # dû à partir du premier renouvellement
    return D(SUPPLEMENT.get(etat, ("0", "0", "0"))[rang])


def taxe_achat(etat, prix, neuf):
    """Taxe d'achat de l'État : (montant, détail) ou (None, "") si elle n'est pas calculable."""
    x = D(str(prix))
    if ACHAT[etat] is None:
        return None, ""
    taux = D(ACHAT[etat])
    if etat == "CT" and x > 50000:
        taux = D("7.75")
    elif etat == "AR" and not neuf and x < 10000:
        taux = D("3.5") if x >= 4000 else D(0)
    elif etat == "OR" and neuf:
        taux = D("0.5")
    montant, detail = x * taux / 100, f"{nb(taux)} %"
    if etat == "SC" and montant > 500:
        montant, detail = D(500), _("5 %, plafonné à 500 $")
    elif etat == "VA" and x and montant < 75:
        montant, detail = D(75), _("minimum")
    elif etat == "IA":
        montant, detail = montant + 10, "5 % + 10 $"
    elif etat == "WV" and x and x < 500:
        montant, detail = D(30), _("forfait sous 500 $")
    return montant, detail


def etats_unis(v):
    etat = ETATS[v["region"]][1]
    neuf, energie, prix = not v["age_exact"], v["energie"], v["prix"]
    catalogue = D(str(v.get("prix_neuf") or 0)) or prix
    lb = D(v["masse"] or 0) * LB
    conso = D(str(v.get("conso") or 0))
    mpg = D("235.215") / conso if conso and energie != ELEC else None
    alertes = [devise(_("dollars américains (USD)"))]

    lignes = []
    taxe, detail = taxe_achat(etat, prix, neuf)
    if taxe is None:
        alertes.append(_("District of Columbia : la taxe d'achat va de 1 à 11 %, selon le poids et la consommation. Elle n'est pas calculée : "
                         "saisissez son montant."))
    elif taxe:
        lignes.append(("taxe_vente", NOMS_TAXE.get(etat, "Sales tax") if etat != "OR" else "Vehicle privilege tax", r2(taxe), detail))
    if etat == "NJ" and neuf and prix >= 45000:
        lignes.append(("supplement", "Supplemental titling fee", r2(prix * D("0.004")), "0,4 %"))
    titre = D(TITRE[etat])
    if etat == "OR" and energie == ELEC:
        titre = D(192)
    lignes.append(("titre", _("Titre de propriété (title)"), r2(titre), ""))
    if etat == "FL":
        lignes.append(("premiere_immat", "Initial registration fee", r2(225), _("sauf reprise d'une plaque existante")))

    def annee(n):
        return r2(immatriculation(etat, n, catalogue, lb, energie, mpg)[0] + supplement(etat, energie, n, lb, neuf))
    depart = int(v["age_exact"]) + 1
    if etat in ("CA", "LA"):                                   # valeur fixée au prix payé par le propriétaire, à chaque achat
        catalogue, depart = prix, 1
    calendrier = [annee(depart + i) for i in range(20)]
    detail = immatriculation(etat, depart, catalogue, lb, energie, mpg)[1]
    sup = supplement(etat, energie, depart + 1, lb, neuf)
    if sup:
        detail += " + " + _("supplément électrique ou hybride de %(m)s $ par an") % {"m": nb(sup)}
    if calendrier[4] != calendrier[0]:
        detail += " ; " + _("5e année de détention : %(m)s $") % {"m": nb(calendrier[4])}

    if etat in LOCALES:
        alertes.append(_("Des taxes locales (comté, ville) peuvent s'ajouter à la taxe d'achat : elles ne sont pas comptées."))
    if etat in REFERENCE:
        a, b = REFERENCE[etat]
        alertes.append(_("Une taxe locale ou un droit selon la valeur s'ajoute chaque année et n'est pas calculé. Repère publié, tout compris : %(a)s $ la première "
                         "année et %(b)s $ la cinquième pour une voiture à essence de 35 000 $.") % {"a": nb(D(a)), "b": nb(D(b))})
    if not neuf and not v.get("prix_neuf") and etat in ("AZ", "CO", "IA", "ME", "MA", "MI", "MN", "MT", "NE", "NV", "NH", "WY"):
        alertes.append(_("La taxe annuelle dépend du prix catalogue neuf. Sans lui, le prix d'achat est utilisé et la taxe est sous-estimée."))
    if not v["masse"] and etat in ("AR", "CO", "DC", "FL", "HI", "IA", "KS", "MD", "NH", "NJ", "NM", "NY", "ND", "RI", "SD", "TX", "VA", "WA"):
        alertes.append(_("Poids inconnu : le droit annuel le plus bas est utilisé."))
    if etat == "ND" and lb >= 7000:
        alertes.append(_("Plus de 7 000 lb : le droit annuel réel est plus élevé."))
    if etat == "MO":
        alertes.append(_("Le droit annuel du Missouri dépend de la puissance fiscale américaine (taxable horsepower) ; une classe courante est supposée."))
    if etat == "VA" and energie == "phev" or etat == "NJ" and energie == "phev":
        alertes.append(_("Supplément des hybrides rechargeables : sources contradictoires ou montant variable, non compté."))
    if etat == "VT" and energie == ELEC:
        alertes.append(_("Électrique au Vermont : la taxe est de 1,4 cent par mile depuis 2027 ; le maximum est compté ici."))
    alertes.append(_("Reprise d'un ancien véhicule, plaques, frais du vendeur (doc fee) et aides à l'achat non comptés."))
    return {"lignes": lignes, "annuelle": calendrier[0], "annuelle_detail": detail, "alertes": alertes, "calendrier": calendrier}
