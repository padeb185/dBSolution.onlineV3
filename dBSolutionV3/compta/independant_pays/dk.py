# -*- coding: utf-8 -*-
"""
Danemark — enkeltmandsvirksomhed imposée selon la personskatteloven.

Sources (consultées le 2 janvier 2027) :
  • 2027 : AM-bidrag 8 %, personfradrag 55 700 kr., bundskat 12,01 %, mellemskat 7,5 % au-delà de 659 900 kr., topskat 7,5 % au-delà de
    800 500 kr., top-topskat 5 % au-delà de 2 668 200 kr. (après AM-bidrag) ; beskæftigelsesfradrag 12,75 %, 65 200 kr. au plus —
    skat.dk, skatteguiden.dk, statsbudget.dk ;
  • jobfradrag 4,5 % au-delà de 242 100 kr., 3 200 kr. au plus — talogtanker.dk ; commune : 25,07 % en moyenne — myntr.dk ;
  • skatteloft de 44,57 % pour la commune, la bundskat et la mellemskat — myntr.dk ; exemple 2026 — selvstaendigskat.dk.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, q, ZERO

CODE = "DK"
REGIME = _("Enkeltmandsvirksomhed – personskatteloven")
LIVRES = _("Comptabilité des recettes et des dépenses (bogføringsloven), pièces à conserver cinq ans ; oplysningsskema du selvstændig.")
SOURCES = [
    ("Skat.dk – Satser", "https://skat.dk/hjaelp/satser"),
    ("Skatteguiden – Skattesatser 2027", "https://www.skatteguiden.dk/skattesatser/"),
    ("Selvstaendigskat.dk – exemple de calcul", "https://selvstaendigskat.dk/"),
]


def _annee(**v):
    return [
        Param("am", _("AM-bidrag"), "8", "%"),
        Param("personfradrag", _("Personfradrag"), v["pf"], "montant"),
        Param("bund", _("Bundskat"), "12.01", "%"),
        Param("mellem", _("Mellemskat"), "7.5", "%"),
        Param("mellem_seuil", _("Mellemskat – seuil après AM-bidrag"), v["mellem"], "montant"),
        Param("top", _("Topskat"), "7.5", "%"),
        Param("top_seuil", _("Topskat – seuil après AM-bidrag"), v["top"], "montant"),
        Param("toptop", _("Top-topskat"), "5", "%"),
        Param("toptop_seuil", _("Top-topskat – seuil après AM-bidrag"), v["toptop"], "montant"),
        Param("loft", _("Skatteloft (commune + bundskat + mellemskat)"), "44.57", "%"),
        Param("besk", _("Beskæftigelsesfradrag"), "12.75", "%"),
        Param("besk_max", _("Beskæftigelsesfradrag – maximum"), v["besk"], "montant"),
        Param("job", _("Jobfradrag"), "4.5", "%"),
        Param("job_seuil", _("Jobfradrag – seuil"), v["job_seuil"], "montant"),
        Param("job_max", _("Jobfradrag – maximum"), v["job"], "montant"),
        Param("kommune", _("Kommuneskat moyenne"), v["kommune"], "%"),
    ]


BAREMES = {
    2026: _annee(pf="54100", mellem="641200", top="777900", toptop="2592700", besk="63300", job_seuil="235200", job="3100", kommune="25.05"),
    2027: _annee(pf="55700", mellem="659900", top="800500", toptop="2668200", besk="65200", job_seuil="242100", job="3200", kommune="25.07"),
}

OPTIONS = [
    Option("kommuneskat", _("Kommuneskat de la commune (%)"), "decimal", None, aide=_("Vide : moyenne nationale.")),
    Option("kirkeskat", _("Kirkeskat (%)"), "decimal", "0", aide=_("Seulement pour les membres de la folkekirke ; 0,87 % en moyenne.")),
]


def seuil(b, o):
    return None


def estimer(res, o, b, annee, devise):
    c = Calcul()
    benefice = res["benefice"]
    base = max(benefice, ZERO)
    s = c.section(_g("Arbejdsmarkedsbidrag"))
    am = q(base * b.n("am") / 100)
    c.ligne(s, _g("AM-bidrag (%(t)s %% du bénéfice)") % {"t": pct(b.am)}, am, gras=True)

    s = c.section(_g("Impôt sur le revenu"))
    personnel = base - am
    c.ligne(s, _g("Revenu personnel après AM-bidrag"), personnel, gras=True)
    pf = b.n("personfradrag")
    besk = min(q(base * b.n("besk") / 100), b.n("besk_max"))
    job = min(q(max(base - b.n("job_seuil"), ZERO) * b.n("job") / 100), b.n("job_max"))
    bund = q(max(personnel - pf, ZERO) * b.n("bund") / 100)
    c.ligne(s, _g("Bundskat (%(t)s %% au-delà du personfradrag de %(m)s)") % {"t": pct(b.bund), "m": mt(pf, devise)}, bund)
    communal = max(personnel - besk - job - pf, ZERO)
    c.ligne(s, _g("Base communale (après beskæftigelsesfradrag %(a)s et jobfradrag %(b)s)") % {"a": mt(besk, devise), "b": mt(job, devise)}, communal)
    taux = d(o["kommuneskat"]) if o["kommuneskat"] is not None else b.n("kommune")
    kommune = q(communal * taux / 100)
    c.ligne(s, _g("Kommuneskat (%(t)s %%)") % {"t": pct(taux)}, kommune)
    kirke = q(communal * d(o["kirkeskat"]) / 100)
    if kirke:
        c.ligne(s, _g("Kirkeskat (%(t)s %%)") % {"t": pct(o["kirkeskat"])}, kirke)
    depassement = max(taux + b.n("bund") + b.n("mellem") - b.n("loft"), ZERO)
    mellem = q(max(personnel - b.n("mellem_seuil"), ZERO) * max(b.n("mellem") - depassement, ZERO) / 100)
    top = q(max(personnel - b.n("top_seuil"), ZERO) * b.n("top") / 100)
    toptop = q(max(personnel - b.n("toptop_seuil"), ZERO) * b.n("toptop") / 100)
    for nom, m in ((_g("Mellemskat (après skatteloft)"), mellem), ("Topskat", top), ("Top-topskat", toptop)):
        if m:
            c.ligne(s, nom, m)
    impot = bund + kommune + kirke + mellem + top + toptop
    c.ligne(s, _g("Impôt total"), impot, gras=True)
    c.notes.append(_g("Le Danemark ne prélève pas d'autre cotisation sociale obligatoire : seul l'AM-bidrag est compté comme cotisation. Non calculés : "
                      "virksomhedsordning, kapitalafkastordning, pension, déductions des intérêts, grundskyld. Une réforme des seuils de la "
                      "mellemskat est annoncée pour 2027 ; elle n'est pas appliquée tant qu'elle n'est pas adoptée."))
    return {"calcul": c, "cotisations": am, "impot": impot, "net": q(benefice - am - impot), "base": benefice, "base_libelle": _g("Bénéfice")}
