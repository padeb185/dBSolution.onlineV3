# -*- coding: utf-8 -*-
"""
Lituanie — individuali veikla pagal pažymą.

Sources (consultées le 2 janvier 2027) :
  • GPM 20 % moins un crédit (taux effectif de 5 % jusqu'à 20 000 €, crédit nul dès 42 500 €), puis 20, 25 et 32 % (90 797,40 € et 151 329 €) ;
    VSD 12,52 % et PSD 6,98 % de 90 % du bénéfice, base maximale 108 452,45 € ; PSD minimum 86,90 € par mois ; frais forfaitaires de 30 % ou réels,
    les cotisations payées étant déductibles avec les frais réels — grynai.lt, avizo.lt, fingida.lt, saskaitos.lt.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "LT"
REGIME = _("Individuali veikla pagal pažymą")
LIVRES = _("Individualios veiklos pajamų ir išlaidų apskaitos žurnalas ; déclaration annuelle GPM311 et déclaration SAV à la Sodra.")
SOURCES = [
    ("Grynai.lt – Individuali veikla 2027", "https://grynai.lt/individualios-veiklos-skaiciuokle/2027/"),
    ("Avizo – Individualios veiklos skaičiuoklė 2027", "https://avizo.lt/individuali-veikla-skaiciuokle"),
]

BAREMES = {2027: [
    Param("forfait", _("Frais forfaitaires"), "30", "%"),
    Param("part", _("Part du bénéfice soumise aux cotisations"), "90", "%"),
    Param("vsd", "VSD", "12.52", "%"),
    Param("pensija", _("VSD – supplément du II pakopa"), "3", "%"),
    Param("psd", "PSD", "6.98", "%"),
    Param("psd_min", _("PSD minimum par mois"), "86.90", "montant"),
    Param("base_max", _("Base annuelle maximale"), "108452.45", "montant"),
    Param("credit1", _("Crédit GPM – plein jusqu'à"), "20000", "montant"),
    Param("credit2", _("Crédit GPM – nul dès"), "42500", "montant"),
    Param("g1", _("GPM – limite du taux de 20 %"), "90797.40", "montant"),
    Param("g2", _("GPM – limite du taux de 25 % (32 % au-delà)"), "151329", "montant"),
]}

OPTIONS = [
    Option("frais_reels", _("Frais réels (au lieu de 30 %)"), "bool", False),
    Option("pensija", _("Cotisant au II pensijų pakopa"), "bool", False),
    Option("assure", _("Déjà assuré (emploi) : pas de PSD minimum"), "bool", False),
    Option("debutant", _("Exonération de VSD de la première année"), "bool", False),
]


def seuil(b, o):
    return None


def credit_gpm(p, b):
    lim1, lim2 = b.n("credit1"), b.n("credit2")
    if p <= lim1:
        return q(p * d("0.15"))
    if p > lim2:
        return ZERO
    return q(p * (d("0.15") - d(2) / d(300000) * (p - lim1)))


def estimer(res, o, b, annee, devise):
    c = Calcul()
    recettes, benefice = res["produits"], res["benefice"]
    s = c.section(_g("Bénéfice imposable"))
    c.ligne(s, _g("Recettes"), recettes)
    if o["frais_reels"]:
        avant = max(benefice, ZERO)
        c.ligne(s, _g("Frais réels"), res["charges"], signe="−")
    else:
        frais = q(recettes * b.n("forfait") / 100)
        c.ligne(s, _g("Frais forfaitaires (%(t)s %%)") % {"t": pct(b.forfait)}, frais, signe="−")
        avant = recettes - frais
    c.ligne(s, _g("Bénéfice avant cotisations"), avant, gras=True)

    s = c.section("Sodra")
    base = min(q(avant * b.n("part") / 100), b.n("base_max"))
    c.ligne(s, _g("Base (%(t)s %% du bénéfice)") % {"t": pct(b.part)}, base)
    taux = ZERO if o["debutant"] else b.n("vsd") + (b.n("pensija") if o["pensija"] else ZERO)
    vsd = q(base * taux / 100)
    c.ligne(s, f"VSD ({pct(taux)} %)", vsd)
    psd = q(base * b.n("psd") / 100)
    mini = b.n("psd_min") * 12
    if not o["assure"] and psd < mini:
        psd = mini
        c.ligne(s, _g("PSD minimum (12 × %(m)s)") % {"m": mt(b.psd_min, devise)}, psd)
    else:
        c.ligne(s, f"PSD ({pct(b.psd)} %)", psd)
    cot = vsd + psd
    c.ligne(s, _g("Total des cotisations"), cot, gras=True)

    s = c.section(_g("Gyventojų pajamų mokestis (GPM)"))
    imposable = avant
    if o["frais_reels"]:
        imposable = max(avant - cot, ZERO)
        c.ligne(s, _g("Cotisations déduites"), cot, signe="−")
    c.ligne(s, _g("Revenu imposable"), imposable, gras=True)
    brut = bareme(imposable, [(b.g1, 20), (b.g2, 25), (None, 32)])
    c.ligne(s, _g("Impôt (20, 25 et 32 %)"), brut)
    cr = credit_gpm(imposable, b)
    c.ligne(s, _g("Crédit d'impôt"), cr, signe="−")
    impot = q(brut - cr)
    c.ligne(s, _g("GPM dû"), impot, gras=True)
    if not o["frais_reels"]:
        c.notes.append(_g("Les frais réels ne comptent pas dans le calcul, mais ils réduisent le montant qui vous reste."))
    c.notes.append(_g("Avec les frais réels, les cotisations de l'année sont supposées payées dans l'année. Non calculés : crédit de 208,80 € par enfant, autres revenus "
                      "(ils comptent pour les seuils de 25 et 32 %), verslo liudijimas."))
    return {"calcul": c, "cotisations": cot, "impot": impot, "net": q(benefice - cot - impot), "base": avant, "base_libelle": _g("Bénéfice avant cotisations")}
