# -*- coding: utf-8 -*-
"""
Finlande (continent) — toiminimi (yksityinen elinkeinonharjoittaja).

Sources (consultées le 2 janvier 2027) :
  • valtion tuloveroasteikko 2027 — vero.fi, valtioneuvosto.fi ; yrittäjävähennys 5,5 % — valtioneuvosto.fi ; commune 7,6 % en moyenne —
    veroarkki.fi ;
  • perusvähennys 4 400 €, réduite de 18 % du dépassement ; työtulovähennys 18 %, 3 660 € au plus, réduite de 2 % du revenu entre
    38 000 € et 58 250 € — vero.fi (décision 2027), nettopalkka.fi ;
  • YEL 24,4 % du työtulo (de 9 758,84 € à 221 625 €), remise de 22 % aux nouveaux entrepreneurs pendant 48 mois — varma.fi, aspia.fi ;
  • sairaanhoitomaksu 1,11 % et päivärahamaksu 1,01 % (dès 17 870 €) sur le YEL-työtulo — vero.fi ;
  • Yle-vero 160 € au plus — arvento.fi ; taux de 2,5 % et seuil de 15 150 € : valeurs usuelles, à vérifier pour 2027.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "FI"
REGIME = _("Toiminimi – elinkeinotoiminnan veroilmoitus (lomake 5)")
LIVRES = _("Comptabilité simple ou en partie double, pièces à conserver six ans et livres dix ans.")
SOURCES = [
    ("Vero.fi – Ansiotulot, asteikko 2027", "https://www.vero.fi/henkiloasiakkaat/verokortti-ja-veroilmoitus/tulot/ansiotulot/"),
    ("Varma – YEL-työtulo", "https://www.varma.fi/yrittaja/yel-vakuutus/yel-tyotulon-maarittaminen/"),
    ("Vero.fi – Vakuutetun sairausvakuutusmaksu", "https://www.vero.fi/syventavat-vero-ohjeet/ohje-hakusivu/338472/vakuutetun-sairausvakuutusmaksu3/"),
]

BAREMES = {2027: [
    Param("t1", _("Impôt d'État – limite de la tranche à 12,64 %"), "22700", "montant"),
    Param("t2", _("Limite de la tranche à 19 %"), "33600", "montant"),
    Param("t3", _("Limite de la tranche à 30,25 %"), "41400", "montant"),
    Param("t4", _("Limite de la tranche à 33,25 % (37,5 % au-delà)"), "53800", "montant"),
    Param("kunta", _("Impôt communal moyen"), "7.6", "%"),
    Param("yrittaja", _("Yrittäjävähennys"), "5.5", "%"),
    Param("perus", _("Perusvähennys"), "4400", "montant"),
    Param("tyo_max", _("Työtulovähennys – maximum"), "3660", "montant"),
    Param("tyo_debut", _("Työtulovähennys – début de la réduction"), "38000", "montant"),
    Param("tyo_fin", _("Työtulovähennys – fin de la réduction"), "58250", "montant"),
    Param("yel", _("YEL"), "24.4", "%"),
    Param("yel_min", _("YEL-työtulo minimal"), "9758.84", "montant"),
    Param("yel_max", _("YEL-työtulo maximal"), "221625", "montant"),
    Param("yel_remise", _("YEL – remise des nouveaux entrepreneurs"), "22", "%"),
    Param("sairaanhoito", _("Sairaanhoitomaksu"), "1.11", "%"),
    Param("paivaraha", _("Päivärahamaksu (YEL)"), "1.01", "%"),
    Param("paivaraha_seuil", _("Päivärahamaksu – revenu minimal"), "17870", "montant"),
    Param("yle_seuil", _("Yle-vero – seuil (2,5 % au-delà)"), "15150", "montant"),
    Param("yle_max", _("Yle-vero – maximum"), "160", "montant"),
    Param("capital", _("Impôt sur le revenu du capital"), "30", "%"),
]}

OPTIONS = [
    Option("tyotulo", _("YEL-työtulo confirmé (par an)"), "decimal", None, aide=_("Vide : bénéfice de l'année.")),
    Option("aloittava", _("Nouvel entrepreneur (remise YEL de 22 %)"), "bool", False),
    Option("kunnallisvero", _("Impôt de la commune (%)"), "decimal", None, aide=_("Vide : moyenne nationale.")),
    Option("kirkollisvero", _("Impôt d'Église (%)"), "decimal", "0"),
    Option("nettovarallisuus", _("Actif net de l'entreprise à la fin de l'année précédente"), "decimal", "0",
           aide=_("20 % de ce montant est imposé comme revenu du capital.")),
]


def seuil(b, o):
    return None


def impot_etat(x, b):
    return bareme(x, [(b.t1, "12.64"), (b.t2, 19), (b.t3, "30.25"), (b.t4, "33.25"), (None, "37.5")])


def tyotulovahennys(x, b):
    v = min(q(x * d("0.18")), b.n("tyo_max"))
    return max(v - q(max(min(x, b.n("tyo_fin")) - b.n("tyo_debut"), ZERO) * d("0.02")), ZERO)


def estimer(res, o, b, annee, devise):
    c = Calcul()
    benefice = res["benefice"]
    avant = max(benefice, ZERO)
    s = c.section(_g("Cotisations sociales"))
    tyotulo = min(d(o["tyotulo"]) if o["tyotulo"] is not None else avant, b.n("yel_max"))
    c.ligne(s, _g("YEL-työtulo"), tyotulo)
    yel = ZERO
    if tyotulo >= b.n("yel_min"):
        yel = q(tyotulo * b.n("yel") / 100)
        if o["aloittava"]:
            yel = q(yel * (100 - b.n("yel_remise")) / 100)
    c.ligne(s, _g("YEL (%(t)s %%)") % {"t": pct(b.yel)}, yel)
    sairaan = q(tyotulo * b.n("sairaanhoito") / 100) if yel else ZERO
    paiva = q(tyotulo * b.n("paivaraha") / 100) if yel and tyotulo >= b.n("paivaraha_seuil") else ZERO
    c.ligne(s, _g("Sairaanhoitomaksu (%(t)s %%)") % {"t": pct(b.sairaanhoito)}, sairaan)
    c.ligne(s, _g("Päivärahamaksu (%(t)s %%)") % {"t": pct(b.paivaraha)}, paiva)
    cot = yel + sairaan + paiva
    c.ligne(s, _g("Total des cotisations"), cot, gras=True)

    s = c.section(_g("Impôt sur le revenu"))
    yv = q(avant * b.n("yrittaja") / 100)
    c.ligne(s, _g("Yrittäjävähennys (%(t)s %% du bénéfice)") % {"t": pct(b.yrittaja)}, yv, signe="−")
    revenu = avant - yv
    capital = min(q(max(d(o["nettovarallisuus"]), ZERO) * d("0.2")), revenu)
    impot_capital = q(capital * b.n("capital") / 100)
    if capital:
        c.ligne(s, _g("Revenu du capital (20 % de l'actif net)"), capital)
    net = max(revenu - capital - yel - paiva, ZERO)
    c.ligne(s, _g("Revenu du travail après YEL et päivärahamaksu"), net)
    perus = net if net <= b.n("perus") else max(b.n("perus") - q((net - b.n("perus")) * d("0.18")), ZERO)
    if perus:
        c.ligne(s, _g("Perusvähennys"), perus, signe="−")
    imposable = net - perus
    c.ligne(s, _g("Revenu imposable"), imposable, gras=True)
    etat = impot_etat(imposable, b)
    taux = d(o["kunnallisvero"]) if o["kunnallisvero"] is not None else b.n("kunta")
    commune = q(imposable * taux / 100)
    eglise = q(imposable * d(o["kirkollisvero"]) / 100)
    credit = min(tyotulovahennys(net, b), etat + commune + eglise)
    c.ligne(s, _g("Impôt d'État"), etat)
    c.ligne(s, _g("Impôt communal (%(t)s %%)") % {"t": pct(taux)}, commune)
    if eglise:
        c.ligne(s, _g("Impôt d'Église (%(t)s %%)") % {"t": pct(o["kirkollisvero"])}, eglise)
    c.ligne(s, _g("Työtulovähennys"), credit, signe="−")
    yle = min(q(max(net + capital - b.n("yle_seuil"), ZERO) * d("0.025")), b.n("yle_max"))
    c.ligne(s, _g("Yle-vero (maximum %(m)s)") % {"m": mt(b.yle_max, devise)}, yle)
    if capital:
        c.ligne(s, _g("Impôt sur le revenu du capital (%(t)s %%)") % {"t": pct(b.capital)}, impot_capital)
    impot = etat + commune + eglise - credit + yle + impot_capital
    c.ligne(s, _g("Impôt total"), impot, gras=True)
    c.notes.append(_g("Le YEL-työtulo est fixé par l'assureur : sans montant saisi, le bénéfice de l'année est utilisé, ce qui donne souvent une cotisation "
                      "trop élevée. Non calculés : Åland, revenu du capital au-delà de 30 000 € (34 %), couple d'entrepreneurs, autres revenus. Le YEL "
                      "est déduit du revenu personnel."))
    return {"calcul": c, "cotisations": cot, "impot": q(impot), "net": q(benefice - cot - impot), "base": benefice, "base_libelle": _g("Bénéfice")}
