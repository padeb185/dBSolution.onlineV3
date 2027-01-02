# -*- coding: utf-8 -*-
"""
Autriche — Einzelunternehmer ou Neue Selbständige, Einnahmen-Ausgaben-Rechnung.

Sources (consultées le 2 janvier 2027) :
  • Einkommensteuer 2027 : 0 % jusqu'à 13 846 €, 20 % jusqu'à 22 491 €, 30 % jusqu'à 37 285 €, 40 % jusqu'à 71 960 €, 48 % jusqu'à
    107 236 €, 50 % jusqu'à 1 000 000 €, 55 % au-delà ; Grundfreibetrag 15 % des premiers 33 000 € de bénéfice — wko.at ;
  • SVS (GSVG) 2027 : pension 18,5 %, maladie 6,8 %, Selbständigenvorsorge 1,53 %, accident 13,55 € par mois ; base de 551,10 € à
    8 645 € par mois — finanz.at, steuerpedia.at, finonur.com ;
  • base SVS = bénéfice fiscal après Gewinnfreibetrag + cotisations pension et maladie (§ 25 GSVG) — svs.at, norman.finance.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "AT"
REGIME = _("Einzelunternehmer – Einnahmen-Ausgaben-Rechnung")
LIVRES = _("Registre des recettes et des dépenses (Einnahmen-Ausgaben-Rechnung), registre des immobilisations (Anlageverzeichnis), pièces "
           "justificatives à conserver sept ans.")
SOURCES = [
    ("WKO – Neuerungen für EPU 2027", "https://www.wko.at/epu/neuerungen"),
    ("SVS – Beitragsgrundlage", "https://www.svs.at/cdscontent/?contentid=10007.816635&portal=svsportal"),
    ("Finonur – Werte 2027", "https://www.finonur.com/werte-2027"),
]

BAREMES = {
    2026: [
        Param("t1", _("Einkommensteuer – limite de la tranche à 0 %"), "13539", "montant"),
        Param("t2", _("Limite de la tranche à 20 %"), "21992", "montant"),
        Param("t3", _("Limite de la tranche à 30 %"), "36458", "montant"),
        Param("t4", _("Limite de la tranche à 40 %"), "70365", "montant"),
        Param("t5", _("Limite de la tranche à 48 %"), "104859", "montant"),
        Param("t6", _("Limite de la tranche à 50 %"), "1000000", "montant"),
        Param("gfb", _("Grundfreibetrag"), "15", "%"),
        Param("gfb_max", _("Grundfreibetrag – bénéfice pris en compte"), "33000", "montant"),
        Param("pv", _("SVS – assurance pension"), "18.5", "%"),
        Param("kv", _("SVS – assurance maladie"), "6.8", "%"),
        Param("vorsorge", _("SVS – Selbständigenvorsorge"), "1.53", "%"),
        Param("uv", _("SVS – assurance accident (par mois)"), "12.95", "montant"),
        Param("base_min", _("SVS – base mensuelle minimale"), "551.10", "montant"),
        Param("base_max", _("SVS – base mensuelle maximale"), "8085", "montant"),
    ],
}
_2027 = {"t1": "13846", "t2": "22491", "t3": "37285", "t4": "71960", "t5": "107236", "uv": "13.55", "base_max": "8645"}
BAREMES[2027] = [Param(p.cle, p.libelle, _2027.get(p.cle, p.defaut), p.unite) for p in BAREMES[2026]]

OPTIONS = [
    Option("autres_revenus", _("Autres revenus imposables (salaires…)"), "decimal", "0"),
    Option("investitions", _("Gewinnfreibetrag lié aux investissements"), "decimal", "0",
           aide=_("Montant déduit en plus du Grundfreibetrag, pour un bénéfice supérieur à 33 000 €.")),
]


def seuil(b, o):
    return None


def impot_tarif(x, b):
    return bareme(x, [(b.t1, 0), (b.t2, 20), (b.t3, 30), (b.t4, 40), (b.t5, 48), (b.t6, 50), (None, 55)])


def svs(benefice, b, autres_abattements=ZERO):
    """Cotisations de l'année déduites du bénéfice : (base mensuelle, {branche: montant}, total, Grundfreibetrag)."""
    total, pvkv, gfb, base = ZERO, ZERO, ZERO, ZERO
    lignes = {}
    for _i in range(60):
        gewinn = max(d(benefice) - total, ZERO)
        gfb = q(min(gewinn, b.n("gfb_max")) * b.n("gfb") / 100)
        einkuenfte = max(gewinn - gfb - autres_abattements, ZERO)
        base = q(min(max((einkuenfte + pvkv) / 12, b.n("base_min")), b.n("base_max")))
        lignes = {k: q(base * b.n(k) / 100) * 12 for k in ("pv", "kv", "vorsorge")}
        lignes["uv"] = b.n("uv") * 12
        nouveau = sum(lignes.values(), ZERO)
        pvkv = lignes["pv"] + lignes["kv"]
        if abs(nouveau - total) < d("0.02"):
            total = nouveau
            break
        total = nouveau
    return base, lignes, total, gfb


def estimer(res, o, b, annee, devise):
    c = Calcul()
    benefice = res["benefice"]
    invest = max(d(o["investitions"]), ZERO)
    base, lignes, cot, gfb = svs(benefice, b, invest)

    s = c.section(_g("Cotisations sociales (SVS)"))
    c.ligne(s, _g("Base mensuelle (bénéfice après Gewinnfreibetrag + cotisations pension et maladie)"), base,
            detail=_g("de %(a)s à %(z)s") % {"a": mt(b.base_min, devise), "z": mt(b.base_max, devise)})
    c.ligne(s, _g("Pensionsversicherung (%(t)s %%)") % {"t": pct(b.pv)}, lignes["pv"])
    c.ligne(s, _g("Krankenversicherung (%(t)s %%)") % {"t": pct(b.kv)}, lignes["kv"])
    c.ligne(s, _g("Selbständigenvorsorge (%(t)s %%)") % {"t": pct(b.vorsorge)}, lignes["vorsorge"])
    c.ligne(s, _g("Unfallversicherung (12 × %(m)s)") % {"m": mt(b.uv, devise)}, lignes["uv"])
    c.ligne(s, _g("Total SVS"), cot, gras=True)

    s = c.section(_g("Einkommensteuer"))
    c.ligne(s, _g("Bénéfice avant cotisations"), benefice)
    c.ligne(s, _g("Cotisations SVS"), cot, signe="−")
    c.ligne(s, _g("Grundfreibetrag (%(t)s %% des premiers %(m)s)") % {"t": pct(b.gfb), "m": mt(b.gfb_max, devise)}, gfb, signe="−")
    if invest:
        c.ligne(s, _g("Gewinnfreibetrag lié aux investissements"), invest, signe="−")
    activite = max(benefice - cot - gfb - invest, ZERO)
    autres = max(d(o["autres_revenus"]), ZERO)
    if autres:
        c.ligne(s, _g("Autres revenus"), autres, signe="+")
    revenu = activite + autres
    c.ligne(s, _g("Revenu imposable"), revenu, gras=True)
    est = impot_tarif(revenu, b)
    c.ligne(s, _g("Einkommensteuer (tarif progressif)"), est, gras=not autres)
    impot = q(est * activite / revenu) if autres and revenu else est
    if autres:
        c.ligne(s, _g("Part due à l'activité (au prorata)"), impot, gras=True)
    c.notes.append(_g("Calcul sur les cotisations définitives de l'année ; la SVS appelle d'abord des cotisations provisoires, puis régularise. "
                      "Non calculés : Absetzbeträge, Familienbonus, Kleinunternehmerpauschalierung, exonération SVS des petites activités, "
                      "pension des professions libérales à 20 % (FSVG)."))
    return {"calcul": c, "cotisations": cot, "impot": impot, "net": q(benefice - cot - impot), "base": benefice,
            "base_libelle": _g("Bénéfice")}
