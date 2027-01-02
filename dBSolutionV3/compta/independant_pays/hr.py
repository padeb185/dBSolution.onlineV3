# -*- coding: utf-8 -*-
"""
Croatie — obrt imposé au réel (obrt na dohodak) ou paušalni obrt.

Sources (consultées le 2 janvier 2027) :
  • salaire moyen 2 166,00 € (NN 136/26) ; base mensuelle 65 % au réel (1 407,90 €), 40 %, 45 % ou 50 % au forfait selon les recettes de
    l'année précédente ; MIO 15 % + 5 %, santé 16,5 % — racunovodstvo.hr, mojobrt.hr, racunovodstvo-porezi.hr ;
  • activité secondaire : 7,5 % + 2,5 % + 7,5 % du revenu, base annuelle maximale 16 894,80 € — mojobrt.hr, racunovodstvo.hr ;
  • paušalni obrt : sept classes jusqu'à 60 000 €, impôt de 12 % du revenu forfaitaire (NN 142/2026) — solventaservices.hr, billko.eu ;
  • impôt au réel : taux de la commune jusqu'à 60 000 €, puis taux supérieur ; 20 % et 30 % à défaut de décision locale ; Zagreb 23 % et
    33 % — porezna-uprava.gov.hr ; osobni odbitak 7 200 € — racunovodstvo.hr.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, q, ZERO

CODE = "HR"
REGIME = _("Obrt na dohodak ou paušalni obrt")
LIVRES = _("Au réel : knjiga primitaka i izdataka, popis dugotrajne imovine, evidencija o tražbinama i obvezama. Au forfait : evidencija o prometu (KPR) et "
           "izvješće PO-SD en janvier.")
SOURCES = [
    ("Računovodstvo.hr – Doprinosi obrtnika 2027", "https://racunovodstvo.hr/korisne-informacije/obrti/doprinosi-obrtnika/"),
    ("Računovodstvo.hr – Paušalni obrt 2027", "https://racunovodstvo.hr/korisne-informacije/obrti/pausalni-obrt-uvjeti-porez-i-rokovi/"),
    ("Porezna uprava – Porezna osnovica i stope", "https://porezna-uprava.gov.hr/hr/porezna-osnovica-i-stope/4775"),
]

CLASSES = ((11300, "1695"), (15300, "2295"), (19900, "2985"), (30600, "4590"), (40000, "6000"), (50000, "15000"), (60000, "27000"))
BAREMES = {2027: [
    Param("salaire", _("Salaire moyen servant de base"), "2166", "montant"),
    Param("coef_reel", _("Coefficient – obrt na dohodak"), "0.65"),
    Param("coef1", _("Coefficient – forfait jusqu'à 40 000 €"), "0.40"),
    Param("coef2", _("Coefficient – forfait jusqu'à 50 000 €"), "0.45"),
    Param("coef3", _("Coefficient – forfait jusqu'à 60 000 €"), "0.50"),
    Param("mio1", _("MIO I. stup"), "15", "%"),
    Param("mio2", _("MIO II. stup"), "5", "%"),
    Param("zo", _("Zdravstveno osiguranje"), "16.5", "%"),
    Param("sec_mio1", _("Activité secondaire – MIO I. stup"), "7.5", "%"),
    Param("sec_mio2", _("Activité secondaire – MIO II. stup"), "2.5", "%"),
    Param("sec_zo", _("Activité secondaire – santé"), "7.5", "%"),
    Param("sec_max", _("Activité secondaire – base annuelle maximale"), "16894.80", "montant"),
    *[Param(f"p{i}", _("Revenu forfaitaire – recettes jusqu'à %(m)s €") % {"m": f"{lim:,}".replace(",", " ")}, v, "montant")
      for i, (lim, v) in enumerate(CLASSES, 1)],
    Param("taux_pausal", _("Impôt du paušalni obrt"), "12", "%"),
    Param("odbitak", _("Osobni odbitak (par an)"), "7200", "montant"),
    Param("seuil_taux", _("Seuil du taux supérieur"), "60000", "montant"),
    Param("limite", _("Limite de recettes du paušalni obrt"), "60000", "montant"),
]}

OPTIONS = [
    Option("pausalni", _("Paušalni obrt (forfait)"), "bool", False),
    Option("secondaire", _("Activité secondaire (déjà assuré par un emploi)"), "bool", False),
    Option("recettes_n1", _("Paušalni obrt : recettes de l'année précédente"), "decimal", None, aide=_("Elles fixent les cotisations. Vide : recettes de l'année.")),
    Option("taux_bas", _("Taux inférieur de la commune (%)"), "decimal", "20", aide=_("Zagreb : 23 %.")),
    Option("taux_haut", _("Taux supérieur de la commune (%)"), "decimal", "30", aide=_("Zagreb : 33 %.")),
]


def seuil(b, o):
    return b.n("limite") if o["pausalni"] else None


def estimer(res, o, b, annee, devise):
    c = Calcul()
    recettes, benefice = res["produits"], res["benefice"]
    if o["pausalni"]:
        revenu = b.n(next((f"p{i}" for i, (lim, _v) in enumerate(CLASSES, 1) if recettes <= lim), "p7"))
        if recettes > b.n("limite"):
            c.a_verifier.append(_g("Recettes supérieures à %(m)s : le paušalni obrt n'est plus possible.") % {"m": mt(b.limite, devise)})
    else:
        revenu = max(benefice, ZERO)

    s = c.section(_g("Cotisations (doprinosi)"))
    if o["secondaire"]:
        base = min(revenu, b.n("sec_max"))
        c.ligne(s, _g("Base annuelle (revenu, maximum %(m)s)") % {"m": mt(b.sec_max, devise)}, base)
        parts = [q(base * b.n(k) / 100) for k in ("sec_mio1", "sec_mio2", "sec_zo")]
        taux = (b.sec_mio1, b.sec_mio2, b.sec_zo)
    else:
        if o["pausalni"]:
            ref = d(o["recettes_n1"]) if o["recettes_n1"] is not None else recettes
            coef = b.n("coef1" if ref <= 40000 else "coef2" if ref <= 50000 else "coef3")
        else:
            coef = b.n("coef_reel")
        mois = q(b.n("salaire") * coef)
        c.ligne(s, _g("Base mensuelle (%(s)s × %(k)s)") % {"s": mt(b.salaire, devise), "k": pct(coef)}, mois)
        parts = [q(mois * b.n(k) / 100) * 12 for k in ("mio1", "mio2", "zo")]
        taux = (b.mio1, b.mio2, b.zo)
    for nom, t, m in zip((_g("MIO I. stup"), _g("MIO II. stup"), _g("Zdravstveno osiguranje")), taux, parts):
        c.ligne(s, f"{nom} ({pct(t)} %)", m)
    cot = sum(parts, ZERO)
    c.ligne(s, _g("Total des cotisations"), cot, gras=True)

    s = c.section(_g("Porez na dohodak"))
    if o["pausalni"]:
        c.ligne(s, _g("Revenu forfaitaire de la classe"), revenu, gras=True)
        impot = q(revenu * b.n("taux_pausal") / 100)
        c.ligne(s, _g("Paušalni porez (%(t)s %%)") % {"t": pct(b.taux_pausal)}, impot, gras=True)
    else:
        c.ligne(s, _g("Bénéfice"), revenu)
        c.ligne(s, _g("Cotisations"), cot, signe="−")
        odb = ZERO if o["secondaire"] else b.n("odbitak")
        if odb:
            c.ligne(s, _g("Osobni odbitak"), odb, signe="−")
        imposable = max(revenu - cot - odb, ZERO)
        c.ligne(s, _g("Revenu imposable"), imposable, gras=True)
        lim = b.n("seuil_taux")
        impot = q((min(imposable, lim) * d(o["taux_bas"]) + max(imposable - lim, ZERO) * d(o["taux_haut"])) / 100)
        c.ligne(s, _g("Impôt (%(a)s %% jusqu'à %(m)s, %(b)s %% au-delà)") % {"a": pct(o["taux_bas"]), "b": pct(o["taux_haut"]), "m": mt(lim, devise)}, impot, gras=True)
    c.notes.append(_g("Les taux d'impôt au réel sont ceux de la commune : 20 % et 30 % sont les taux légaux à défaut de décision locale. En activité secondaire, "
                      "l'osobni odbitak est supposé utilisé par l'emploi. Non calculés : personnes à charge, chambre des métiers (obrtnička komora), TVA."))
    return {"calcul": c, "cotisations": cot, "impot": impot, "net": q(benefice - cot - impot), "base": revenu, "base_libelle": _g("Revenu retenu")}
