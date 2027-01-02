# -*- coding: utf-8 -*-
"""
Roumanie — persoană fizică autorizată (PFA), sistem real ou normă de venit.

Sources (consultées le 2 janvier 2027) :
  • salaire minimum de référence 4 325 lei ; CAS 25 % d'une base de 12 ou 24 salaires minimums ; CASS 10 % du revenu net, entre 6 et
    72 salaires minimums ; impôt 10 % après CAS et CASS — contapp.ro, econta.ro, qcontabil.ro ;
  • pas de minimum de CASS avec un salaire d'au moins 6 salaires minimums, ni en cas de perte ; exemple à 80 250 lei — just-ideas.ro ;
    exemple à 100 000 lei — birouldigital.ro.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, q, ZERO

CODE = "RO"
REGIME = _("PFA – sistem real ou normă de venit")
LIVRES = _("Registrul-jurnal de încasări și plăți, registrul-inventar, registrul de evidență fiscală ; declarația unică (formular 212).")
SOURCES = [
    ("Just Ideas – Taxe PFA în 2027", "https://just-ideas.ro/taxe-pfa-2027/"),
    ("eConta – Taxe PFA 2027", "https://www.econta.ro/articole/taxe-pfa-2027/"),
]

BAREMES = {2027: [
    Param("smin", _("Salaire minimum de référence"), "4325", "montant"),
    Param("cas", _("CAS (pension)"), "25", "%"),
    Param("cass", _("CASS (santé)"), "10", "%"),
    Param("impot", _("Impozit pe venit"), "10", "%"),
]}

OPTIONS = [
    Option("norma", _("Normă de venit corrigée (par an)"), "decimal", None, aide=_("Vide : sistem real.")),
    Option("cas_volontaire", _("Payer la CAS sous 12 salaires minimums"), "bool", False),
    Option("sans_cas", _("Exonéré de CAS (pensionné, avocat…)"), "bool", False),
    Option("salarie", _("Salaire d'au moins 6 salaires minimums dans l'année (pas de CASS minimale)"), "bool", False),
]


def seuil(b, o):
    return None


def estimer(res, o, b, annee, devise):
    c = Calcul()
    benefice = res["benefice"]
    net = d(o["norma"]) if o["norma"] is not None else max(benefice, ZERO)
    sm = b.n("smin")
    s = c.section(_g("Cotisations sociales"))
    c.ligne(s, _g("Normă de venit") if o["norma"] is not None else _g("Revenu net (recettes − frais)"), net)
    if o["sans_cas"]:
        base = ZERO
    elif net >= 24 * sm:
        base = 24 * sm
    elif net >= 12 * sm or o["cas_volontaire"]:
        base = 12 * sm
    else:
        base = ZERO
    cas = q(base * b.n("cas") / 100)
    c.ligne(s, _g("CAS (%(t)s %% de %(m)s)") % {"t": pct(b.cas), "m": mt(base, devise)}, cas)
    base_s = min(net, 72 * sm)
    if net > 0 and not o["salarie"]:
        base_s = max(base_s, 6 * sm)
    cass = q(base_s * b.n("cass") / 100)
    c.ligne(s, _g("CASS (%(t)s %% de %(m)s)") % {"t": pct(b.cass), "m": mt(base_s, devise)}, cass)
    cot = cas + cass
    c.ligne(s, _g("Total des cotisations"), cot, gras=True)

    s = c.section(_g("Impozit pe venit"))
    norma = o["norma"] is not None
    imposable = net if norma else max(net - cot, ZERO)
    c.ligne(s, _g("Normă de venit") if norma else _g("Revenu net après cotisations"), imposable, gras=True)
    impot = q(imposable * b.n("impot") / 100)
    c.ligne(s, _g("Impôt (%(t)s %%)") % {"t": pct(b.impot)}, impot, gras=True)
    c.notes.append(_g("Le revenu net est celui de cette activité seule. Les seuils utilisent le salaire minimum en vigueur au 1er janvier 2027. Non calculés : "
                      "autres revenus cumulés pour les seuils, pertes reportées, bonification, abattements des personnes handicapées."))
    return {"calcul": c, "cotisations": cot, "impot": impot, "net": q(benefice - cot - impot), "base": net, "base_libelle": _g("Revenu net")}
