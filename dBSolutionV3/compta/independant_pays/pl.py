# -*- coding: utf-8 -*-
"""
Pologne — jednoosobowa działalność gospodarcza (JDG) : skala podatkowa, podatek liniowy ou ryczałt.

Sources (consultées le 2 janvier 2027) :
  • ZUS 2027 par mois : complet 1 904,66 zł sans chorobowe, 2 052,15 zł avec ; préférentiel 433,47 zł ou 469,85 zł — fakturownia.pl,
    norman.finance, ekif.pl ;
  • składka zdrowotna : 9 % du revenu (échelle) ou 4,9 % (liniowy), minimum 445,50 zł par mois à partir de février (432,54 zł en
    janvier) ; déduction plafonnée à 15 100 zł (liniowy) — houseoftax.pl, mpfpartners.pl ; ryczałt : montants fixes de 2026, ceux de
    2027 ne sont publiés qu'en janvier 2027 — biurorachunkowe-rendor.pl, moitié déductible — tritaxoffice.pl ;
  • PIT : 12 % jusqu'à 120 000 zł, 32 % au-delà, réduction de 3 600 zł ; liniowy 19 % ; danina solidarnościowa 4 % au-delà de
    1 000 000 zł — bankbiznes.pl, taxeon.pl ; exemples — madrydochod.pl.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, q, ZERO

CODE = "PL"
REGIME = _("Jednoosobowa działalność gospodarcza (JDG)")
LIVRES = _("Podatkowa księga przychodów i rozchodów (KPiR), ou ewidencja przychodów au ryczałt ; registres de VAT (JPK_V7). Pièces à conserver "
           "cinq ans.")
SOURCES = [
    ("Fakturownia – Składki ZUS 2027", "https://fakturownia.pl/aktualnosci/wysokosc-skladek-zus-2027-znamy-oficjalne-kwoty-dla-firm"),
    ("House of Tax – Składka zdrowotna 2027", "https://www.houseoftax.pl/skladka-zdrowotna-2027/"),
    ("Mądry Dochód – Ryczałt, skala czy liniowy 2027", "https://madrydochod.pl/ryczalt-czy-skala-czy-liniowy-2027/"),
]

BAREMES = {2027: [
    Param("zus", _("ZUS complet sans chorobowe (par mois)"), "1904.66", "montant"),
    Param("zus_ch", _("ZUS complet avec chorobowe (par mois)"), "2052.15", "montant"),
    Param("pref", _("ZUS préférentiel sans chorobowe (par mois)"), "433.47", "montant"),
    Param("pref_ch", _("ZUS préférentiel avec chorobowe (par mois)"), "469.85", "montant"),
    Param("zdr_skala", _("Składka zdrowotna – échelle"), "9", "%"),
    Param("zdr_liniowy", _("Składka zdrowotna – liniowy"), "4.9", "%"),
    Param("zdr_min", _("Składka zdrowotna – minimum mensuel"), "445.50", "montant"),
    Param("zdr_deduction", _("Składka zdrowotna – déduction maximale (liniowy)"), "15100", "montant"),
    Param("zdr_r1", _("Ryczałt – składka jusqu'à 60 000 zł (par mois)"), "498.35", "montant"),
    Param("zdr_r2", _("Ryczałt – składka jusqu'à 300 000 zł (par mois)"), "830.58", "montant"),
    Param("zdr_r3", _("Ryczałt – składka au-delà de 300 000 zł (par mois)"), "1495.04", "montant"),
    Param("seuil_pit", _("PIT – seuil de la tranche à 32 %"), "120000", "montant"),
    Param("reduction", _("PIT – réduction (kwota zmniejszająca podatek)"), "3600", "montant"),
    Param("liniowy", _("Podatek liniowy"), "19", "%"),
    Param("danina", _("Danina solidarnościowa (au-delà de 1 000 000 zł)"), "4", "%"),
    Param("limite_ryczalt", _("Limite de recettes du ryczałt"), "8754000", "montant"),
]}

OPTIONS = [
    Option("forme", _("Forme d'imposition"), "choix", "SKALA",
           [("SKALA", _("Skala podatkowa (12 % et 32 %)")), ("LINIOWY", _("Podatek liniowy (19 %)")), ("RYCZALT", _("Ryczałt (sur les recettes)"))]),
    Option("taux_ryczalt", _("Taux du ryczałt (%)"), "choix", "8.5",
           [(t, t.replace(".", ",") + " %") for t in ("2", "3", "5.5", "8.5", "10", "12", "12.5", "14", "15", "17")]),
    Option("zus", _("Cotisations sociales"), "choix", "PLEIN",
           [("PLEIN", _("ZUS complet")), ("PREF", _("ZUS préférentiel (24 mois)")), ("START", _("Ulga na start (6 premiers mois) : aucune"))]),
    Option("chorobowe", _("Assurance maladie volontaire (chorobowe)"), "bool", False),
]


def seuil(b, o):
    return b.n("limite_ryczalt") if o["forme"] == "RYCZALT" else None


def estimer(res, o, b, annee, devise):
    c = Calcul()
    recettes, benefice = res["produits"], res["benefice"]
    s = c.section(_g("Cotisations ZUS"))
    mensuel = {"PLEIN": b.n("zus_ch" if o["chorobowe"] else "zus"), "PREF": b.n("pref_ch" if o["chorobowe"] else "pref"), "START": ZERO}[o["zus"]]
    social = mensuel * 12
    c.ligne(s, _g("Cotisations sociales (12 × %(m)s)") % {"m": mt(mensuel, devise)}, social)
    ryczalt = o["forme"] == "RYCZALT"
    dochod = max(benefice - social, ZERO)
    if ryczalt:
        mois = b.n("zdr_r1" if recettes <= 60000 else "zdr_r2" if recettes <= 300000 else "zdr_r3")
        sante = mois * 12
        c.ligne(s, _g("Składka zdrowotna (12 × %(m)s)") % {"m": mt(mois, devise)}, sante)
    else:
        taux = b.zdr_skala if o["forme"] == "SKALA" else b.zdr_liniowy
        sante = max(q(dochod * d(taux) / 100), b.n("zdr_min") * 12)
        c.ligne(s, _g("Składka zdrowotna (%(t)s %% du revenu, minimum %(m)s par mois)") % {"t": pct(taux), "m": mt(b.zdr_min, devise)}, sante)
    cot = social + sante
    c.ligne(s, _g("Total ZUS"), cot, gras=True)

    s = c.section(_g("Podatek dochodowy"))
    if ryczalt:
        base = (max(recettes - social - sante / 2, ZERO)).quantize(d(1))
        taux = d(o["taux_ryczalt"])
        c.ligne(s, _g("Recettes après cotisations sociales et moitié de la zdrowotna"), base, gras=True)
        impot = (base * taux / 100).quantize(d(1))
        c.ligne(s, _g("Ryczałt (%(t)s %%)") % {"t": pct(taux)}, impot, gras=True)
        c.notes.append(_g("Składka zdrowotna du ryczałt : montants de 2026, ceux de 2027 sont publiés en janvier et s'appliquent dès février. La part du "
                          "ZUS destinée au Fundusz Pracy est déduite avec le reste ; faites-le confirmer."))
    elif o["forme"] == "LINIOWY":
        deduite = min(sante, b.n("zdr_deduction"))
        base = max(dochod - deduite, ZERO).quantize(d(1))
        c.ligne(s, _g("Revenu après cotisations sociales"), dochod)
        c.ligne(s, _g("Składka zdrowotna déduite (maximum %(m)s)") % {"m": mt(b.zdr_deduction, devise)}, deduite, signe="−")
        impot = (base * b.n("liniowy") / 100).quantize(d(1))
        c.ligne(s, _g("Podatek liniowy (%(t)s %%)") % {"t": pct(b.liniowy)}, impot, gras=True)
    else:
        base = dochod.quantize(d(1))
        c.ligne(s, _g("Revenu après cotisations sociales"), base, gras=True)
        s1 = b.n("seuil_pit")
        impot = max(min(base, s1) * d("0.12") + max(base - s1, ZERO) * d("0.32") - b.n("reduction"), ZERO).quantize(d(1))
        c.ligne(s, _g("PIT (12 %% jusqu'à %(s)s, 32 %% au-delà, moins %(r)s)") % {"s": mt(s1, devise), "r": mt(b.reduction, devise)}, impot, gras=True)
    if not ryczalt and dochod > 1000000:
        danina = q((dochod - 1000000) * b.n("danina") / 100)
        c.ligne(s, _g("Danina solidarnościowa (%(t)s %%)") % {"t": pct(b.danina)}, danina)
        impot += danina
    c.notes.append(_g("Année complète, cotisations supposées payées dans l'année. Minimum de la zdrowotna : 432,54 zł en janvier 2027, compté ici à 445,50 zł. "
                      "Non calculés : Mały ZUS Plus, imposition commune du couple, IP Box, ulgi, wakacje składkowe."))
    return {"calcul": c, "cotisations": q(cot), "impot": q(impot), "net": q(benefice - cot - impot), "base": benefice, "base_libelle": _g("Bénéfice")}
