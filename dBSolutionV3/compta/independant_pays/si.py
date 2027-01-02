# -*- coding: utf-8 -*-
"""
Slovénie — samostojni podjetnik (s.p.) : frais réels ou normirani odhodki.

Sources (consultées le 2 janvier 2027) :
  • normirani : frais de 80 % jusqu'à 60 000 € de recettes (activité principale), ou 80 % jusqu'à 12 500 € et 40 % jusqu'à 30 000 €
    (popoldanski) — moj-racun.si, mojsp.si ; impôt final 20 %, 35 % au-delà de 72 000 € de base (33 000 € pour un popoldanski) —
    normiranec.com ;
  • frais réels : dohodninska lestvica 2027 de 16 à 50 %, splošna olajšava 5 897,54 €, supplément jusqu'à 18 872,12 € de revenu —
    izracunplace.si, moj-racun.si (pravilnik publié le 23/12/2026) ;
  • cotisations 40,2 % de la base ; base = 75 % du bénéfice avant cotisations — mojizracun.si, fu.gov.si ; minimum 1 634,20 € par mois et
    OZP 39,36 € : PRÉVISION d'esimplee.com, les montants officiels de 2027 n'étaient pas publiés ; maximum 3,5 × salaire moyen ;
  • popoldanski : 113,01 € par mois, montant de 2026 — makerspace.si.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "SI"
REGIME = _("Samostojni podjetnik (s.p.)")
LIVRES = _("Comptabilité simple ou en partie double, registre des immobilisations ; les normirani gardent les factures émises et reçues. Pièces à "
           "conserver dix ans.")
SOURCES = [
    ("Moj račun – Normiran s.p. 2026 in 2027", "https://moj-racun.si/blog/normiran-sp-kaj-morate-vedeti"),
    ("Dohodninska lestvica 2027", "https://izracunplace.si/dohodninska-lestvica-2027"),
    ("eSIMPLEE – Prispevki 2027 (prévision)", "https://esimplee.com/sl/blog/prispevki-za-polni-s-p-2027-napoved-minimalnih-prispevkov"),
]

BAREMES = {2027: [
    Param("t1", _("Dohodnina – limite de la tranche à 16 %"), "10326.59", "montant"),
    Param("t2", _("Limite de la tranche à 26 %"), "30372.32", "montant"),
    Param("t3", _("Limite de la tranche à 33 %"), "60744.64", "montant"),
    Param("t4", _("Limite de la tranche à 39 % (50 % au-delà)"), "87472.28", "montant"),
    Param("olajsava", _("Splošna olajšava"), "5897.54", "montant"),
    Param("dod_seuil", _("Supplément d'olajšava – revenu maximal"), "18872.12", "montant"),
    Param("dod_const", _("Supplément d'olajšava – constante"), "22129.21", "montant"),
    Param("dod_coef", _("Supplément d'olajšava – coefficient"), "1.17259"),
    Param("prispevki", _("Cotisations sociales"), "40.2", "%"),
    Param("base_min", _("Base mensuelle minimale (prévision 2027)"), "1634.20", "montant"),
    Param("base_max", _("Base mensuelle maximale (prévision 2027)"), "9532.83", "montant"),
    Param("ozp", _("Obvezni zdravstveni prispevek (par mois)"), "39.36", "montant"),
    Param("popoldanski", _("Popoldanski s.p. – cotisations par mois (2026)"), "113.01", "montant"),
    Param("norm_taux", _("Normirani – impôt"), "20", "%"),
    Param("norm_taux2", _("Normirani – impôt supérieur"), "35", "%"),
    Param("norm_seuil", _("Normirani – seuil du taux supérieur"), "72000", "montant"),
    Param("norm_seuil_pop", _("Normirani popoldanski – seuil du taux supérieur"), "33000", "montant"),
]}

OPTIONS = [
    Option("normiran", _("Normirani odhodki (frais forfaitaires)"), "bool", False),
    Option("popoldanski", _("Popoldanski s.p. (déjà assuré par un emploi)"), "bool", False),
]


def seuil(b, o):
    return None


def frais_normirani(recettes, popoldanski):
    r = d(recettes)
    if popoldanski:
        return q(min(r, d(12500)) * d("0.8") + max(min(r, d(30000)) - 12500, ZERO) * d("0.4"))
    return q(min(r, d(60000)) * d("0.8"))


def olajsava(revenu, b):
    v = b.n("olajsava")
    if revenu <= b.n("dod_seuil"):
        v += max(b.n("dod_const") - b.n("dod_coef") * revenu, ZERO)
    return q(v)


def estimer(res, o, b, annee, devise):
    c = Calcul()
    recettes, benefice = res["produits"], res["benefice"]
    s = c.section(_g("Bénéfice avant cotisations"))
    if o["normiran"]:
        c.ligne(s, _g("Recettes"), recettes)
        frais = frais_normirani(recettes, o["popoldanski"])
        c.ligne(s, _g("Normirani odhodki"), frais, signe="−")
        avant = recettes - frais
    else:
        avant = max(benefice, ZERO)
    c.ligne(s, _g("Bénéfice avant cotisations"), avant, gras=True)

    s = c.section(_g("Cotisations sociales"))
    if o["popoldanski"]:
        cot = b.n("popoldanski") * 12
        c.ligne(s, _g("Cotisations forfaitaires (12 × %(m)s)") % {"m": mt(b.popoldanski, devise)}, cot)
    else:
        base = q(min(max(avant * d("0.75") / 12, b.n("base_min")), b.n("base_max")))
        c.ligne(s, _g("Base mensuelle (75 %% du bénéfice, minimum %(m)s)") % {"m": mt(b.base_min, devise)}, base)
        part = q(base * b.n("prispevki") / 100) * 12
        ozp = b.n("ozp") * 12
        c.ligne(s, _g("Cotisations (%(t)s %%)") % {"t": pct(b.prispevki)}, part)
        c.ligne(s, _g("Obvezni zdravstveni prispevek (12 × %(m)s)") % {"m": mt(b.ozp, devise)}, ozp)
        cot = part + ozp
    c.ligne(s, _g("Total des cotisations"), cot, gras=True)

    s = c.section(_g("Dohodnina"))
    if o["normiran"]:
        lim = b.n("norm_seuil_pop" if o["popoldanski"] else "norm_seuil")
        impot = q((min(avant, lim) * b.n("norm_taux") + max(avant - lim, ZERO) * b.n("norm_taux2")) / 100)
        c.ligne(s, _g("Impôt final (%(a)s %%, %(b)s %% au-delà de %(m)s)") % {"a": pct(b.norm_taux), "b": pct(b.norm_taux2), "m": mt(lim, devise)}, impot, gras=True)
        c.notes.append(_g("Normirani : les cotisations ne réduisent pas la base et aucun abattement ne s'applique. Les limites de recettes pour entrer et "
                          "rester dans ce régime ne sont pas contrôlées ici."))
    else:
        net = max(avant - cot, ZERO)
        c.ligne(s, _g("Bénéfice après cotisations"), net)
        ol = min(olajsava(net, b), net)
        c.ligne(s, _g("Splošna olajšava"), ol, signe="−")
        imposable = net - ol
        c.ligne(s, _g("Revenu imposable"), imposable, gras=True)
        impot = bareme(imposable, [(b.t1, 16), (b.t2, 26), (b.t3, 33), (b.t4, 39), (None, 50)])
        c.ligne(s, _g("Dohodnina (16 à 50 %)"), impot, gras=True)
    c.notes.append(_g("La base minimale et l'OZP de 2027 sont des prévisions, à remplacer par les montants officiels. En réalité, la base des cotisations suit le "
                      "bénéfice de l'année précédente. Non calculés : olajšave pour enfants et investissements, réduction des débutants, autres revenus."))
    return {"calcul": c, "cotisations": q(cot), "impot": impot, "net": q(benefice - cot - impot), "base": avant,
            "base_libelle": _g("Bénéfice avant cotisations")}
