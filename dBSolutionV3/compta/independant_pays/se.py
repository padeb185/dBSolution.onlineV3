# -*- coding: utf-8 -*-
"""
Suède — enskild näringsverksamhet (enskild firma).

Sources (consultées le 2 janvier 2027) :
  • egenavgifter 28,97 %, schablonavdrag 25 % (nés en 1960 ou après, 2027) — skatteverket.se ; réduction de 7,5 %, 15 000 kr au plus,
    si l'excédent dépasse 40 000 kr — mig.se, unikbok.se ;
  • prisbasbelopp 59 600 kr (59 200 kr en 2026) — lumion.se ; skiktgräns 660 300 kr et commune + région 32,40 % en moyenne —
    ekonomidata.nu ; 643 000 kr et 32,38 % en 2026 — mig.se ;
  • jobbskatteavdrag et skattereduktion för förvärvsinkomst (1 500 kr au plus) — Skatteverket, SKV 433 2027, regeringen.se ;
  • exemples 2026 — norman.finance.
"""
from decimal import ROUND_CEILING

from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, plancher, q, ZERO

CODE = "SE"
REGIME = _("Enskild firma – förenklat årsbokslut ou årsbokslut")
LIVRES = _("Comptabilité tenue selon la bokföringslagen, pièces à conserver sept ans ; NE-bilaga avec la déclaration.")
SOURCES = [
    ("Skatteverket – Belopp och procent 2027", "https://www.skatteverket.se/privat/skatter/beloppochprocent/2027"),
    ("Skatteverket – Egenavgifter", "https://www.skatteverket.se/foretag/drivaforetag/foretagsformer/enskildnaringsverksamhet/egenavgifterochsarskildloneskatt.4.361dc8c15312eff6fd1f678.html"),
    ("Norman – exemple de calcul", "https://norman.finance/se/blogg/skatt-enskild-firma"),
]


def _annee(pbb, skikt, kommun):
    return [
        Param("egenavgifter", _("Egenavgifter"), "28.97", "%"),
        Param("schablon", _("Schablonavdrag pour egenavgifter"), "25", "%"),
        Param("reduction", _("Réduction des egenavgifter"), "7.5", "%"),
        Param("reduction_max", _("Réduction des egenavgifter – maximum"), "15000", "montant"),
        Param("reduction_seuil", _("Réduction des egenavgifter – excédent minimal"), "40000", "montant"),
        Param("pbb", _("Prisbasbelopp"), pbb, "montant"),
        Param("skiktgrans", _("Skiktgräns de l'impôt d'État"), skikt, "montant"),
        Param("statlig", _("Statlig inkomstskatt"), "20", "%"),
        Param("kommunal", _("Impôt communal et régional moyen"), kommun, "%"),
        Param("forvarv_max", _("Skattereduktion för förvärvsinkomst – maximum"), "1500", "montant"),
    ]


BAREMES = {2026: _annee("59200", "643000", "32.38"), 2027: _annee("59600", "660300", "32.40")}

OPTIONS = [Option("kommunalskatt", _("Impôt de la commune et de la région (%)"), "decimal", None, aide=_("Vide : moyenne nationale."))]


def seuil(b, o):
    return None


def grundavdrag(revenu, b):
    """Arrondi à la centaine supérieure (moins de 67 ans)."""
    p = b.n("pbb")
    if revenu <= d("0.99") * p:
        g = d("0.423") * p
    elif revenu <= d("2.72") * p:
        g = d("0.423") * p + (revenu - d("0.99") * p) * d("0.2")
    elif revenu <= d("3.11") * p:
        g = d("0.77") * p
    elif revenu <= d("7.88") * p:
        g = d("0.77") * p - (revenu - d("3.11") * p) * d("0.1")
    else:
        g = d("0.293") * p
    return min((g / 100).to_integral_value(rounding=ROUND_CEILING) * 100, revenu)


def jobbskatteavdrag(revenu, ga, taux, b):
    p = b.n("pbb")
    if revenu <= d("0.91") * p:
        x = revenu
    elif revenu <= d("3.24") * p:
        x = d("0.91") * p + (revenu - d("0.91") * p) * d("0.3874")
    elif revenu <= d("8.08") * p:
        x = d("1.813") * p + (revenu - d("3.24") * p) * d("0.251")
    else:
        x = d("3.027") * p
    return plancher(max(x - ga, ZERO) * taux / 100)


def estimer(res, o, b, annee, devise):
    c = Calcul()
    benefice = res["benefice"]
    avant = max(benefice, ZERO)
    s = c.section(_g("Egenavgifter"))
    c.ligne(s, _g("Bénéfice avant egenavgifter"), avant)
    schablon = q(avant * b.n("schablon") / 100)
    c.ligne(s, _g("Schablonavdrag (%(t)s %%)") % {"t": pct(b.schablon)}, schablon, signe="−")
    excedent = plancher(avant - schablon)
    c.ligne(s, _g("Excédent de l'activité"), excedent, gras=True)
    brut = q(excedent * b.n("egenavgifter") / 100)
    c.ligne(s, _g("Egenavgifter (%(t)s %%)") % {"t": pct(b.egenavgifter)}, brut)
    reduction = min(q(excedent * b.n("reduction") / 100), b.n("reduction_max")) if excedent > b.n("reduction_seuil") else ZERO
    if reduction:
        c.ligne(s, _g("Réduction (%(t)s %%, maximum %(m)s)") % {"t": pct(b.reduction), "m": mt(b.reduction_max, devise)}, reduction, signe="−")
    cot = brut - reduction
    c.ligne(s, _g("Total des egenavgifter"), cot, gras=True)

    s = c.section(_g("Impôt sur le revenu"))
    revenu = plancher(excedent, 100)
    ga = grundavdrag(revenu, b)
    c.ligne(s, _g("Grundavdrag"), ga, signe="−")
    imposable = max(revenu - ga, ZERO)
    c.ligne(s, _g("Revenu imposable"), imposable, gras=True)
    taux = d(o["kommunalskatt"]) if o["kommunalskatt"] is not None else b.n("kommunal")
    kommunal = plancher(imposable * taux / 100)
    c.ligne(s, _g("Impôt communal et régional (%(t)s %%)") % {"t": pct(taux)}, kommunal)
    statlig = plancher(max(imposable - b.n("skiktgrans"), ZERO) * b.n("statlig") / 100)
    if statlig:
        c.ligne(s, _g("Impôt d'État (%(t)s %% au-delà de %(m)s)") % {"t": pct(b.statlig), "m": mt(b.skiktgrans, devise)}, statlig)
    jsa = min(jobbskatteavdrag(excedent, ga, taux, b), kommunal)
    c.ligne(s, _g("Jobbskatteavdrag"), jsa, signe="−")
    forvarv = min(plancher(max(imposable - 40000, ZERO) * d("0.0075")), b.n("forvarv_max"), kommunal - jsa)
    c.ligne(s, _g("Skattereduktion för förvärvsinkomst"), forvarv, signe="−")
    impot = q(kommunal + statlig - jsa - forvarv)
    c.ligne(s, _g("Impôt total"), impot, gras=True)
    c.notes.append(_g("Non calculés : begravningsavgift, kyrkoavgift, public service-avgift, periodiseringsfond, expansionsfond, räntefördelning. Le "
                      "schablonavdrag est régularisé l'année suivante avec les egenavgifter réelles. L'allmän pensionsavgift est compensée par une "
                      "réduction d'impôt du même montant. Né en 1959 ou avant : egenavgifter de 10,21 %, à saisir dans le barème."))
    return {"calcul": c, "cotisations": cot, "impot": impot, "net": q(benefice - cot - impot), "base": benefice, "base_libelle": _g("Bénéfice")}
