# -*- coding: utf-8 -*-
"""
Hongrie — egyéni vállalkozó à l'átalányadó (imposition forfaitaire sur les recettes).

Sources (consultées le 2 janvier 2027) :
  • frais forfaitaires 45 % (80 % pour les activités énumérées par la loi, 90 % pour le commerce de détail seul) ; le passage à 50 %
    est annulé ; revenu exonéré 2 082 000 Ft ; limite de recettes 41 640 000 Ft (208 200 000 Ft pour le commerce de détail) —
    berkalkulator.com, taxo.hu ;
  • minimálbér 347 000 Ft, garantált bérminimum 396 000 Ft ; tb-járulék 18,5 %, szocho 13 % sur au moins ce montant chaque mois ;
    szja 15 % — kore-tax.hu, dont l'exemple à 12 000 000 Ft est reproduit.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, q, ZERO

CODE = "HU"
REGIME = _("Egyéni vállalkozó – átalányadó")
LIVRES = _("Registre des recettes (bevételi nyilvántartás), factures et pièces à conserver cinq ans ; déclaration trimestrielle des cotisations.")
SOURCES = [
    ("KORE-Tax – Átalányadózás 2027", "https://kore-tax.hu/news/details/4-atalanyadozas-2027-mit-erdemes-tudni"),
    ("Taxo – Átalányadó 2027", "https://www.taxo.hu/tudastar/atalanyado-2027"),
]

BAREMES = {2027: [
    Param("minimalber", _("Minimálbér (par mois)"), "347000", "montant"),
    Param("garantalt", _("Garantált bérminimum (par mois)"), "396000", "montant"),
    Param("exonere", _("Revenu exonéré (moitié du minimálbér annuel)"), "2082000", "montant"),
    Param("szja", _("Személyi jövedelemadó"), "15", "%"),
    Param("tb", _("Tb-járulék"), "18.5", "%"),
    Param("szocho", _("Szociális hozzájárulási adó"), "13", "%"),
    Param("limite", _("Limite de recettes"), "41640000", "montant"),
    Param("limite_detail", _("Limite de recettes – commerce de détail seul"), "208200000", "montant"),
]}

OPTIONS = [
    Option("frais", _("Frais forfaitaires"), "choix", "45",
           [("45", _("45 % – cas général")), ("80", _("80 % – activités énumérées par la loi")), ("90", _("90 % – commerce de détail seul"))]),
    Option("statut", _("Statut"), "choix", "PRINCIPAL",
           [("PRINCIPAL", _("Activité principale (főállású)")), ("SECONDAIRE", _("Aussi salarié 36 h ou étudiant (mellékállású)")),
            ("PENSION", _("Pensionné : pas de cotisations"))]),
    Option("qualifie", _("Activité exigeant une qualification (garantált bérminimum)"), "bool", True),
]


def seuil(b, o):
    return b.n("limite_detail" if o["frais"] == "90" else "limite")


def bases_mensuelles(revenu, b, minimum):
    """Bases de cotisation de douze mois égaux : le revenu n'est soumis qu'une fois l'exonération dépassée."""
    mois, cumul, bases = d(revenu) / 12, ZERO, []
    for _i in range(12):
        avant = max(cumul - b.n("exonere"), ZERO)
        cumul += mois
        bases.append(max(max(cumul - b.n("exonere"), ZERO) - avant, minimum))
    return bases


def estimer(res, o, b, annee, devise):
    c = Calcul()
    recettes, benefice = res["produits"], res["benefice"]
    s = c.section(_g("Revenu forfaitaire"))
    c.ligne(s, _g("Recettes"), recettes)
    frais = q(recettes * d(o["frais"]) / 100)
    c.ligne(s, _g("Frais forfaitaires (%(t)s %%)") % {"t": o["frais"]}, frais, signe="−")
    revenu = recettes - frais
    c.ligne(s, _g("Revenu forfaitaire"), revenu, gras=True)

    s = c.section(_g("Cotisations sociales"))
    if o["statut"] == "PENSION":
        base = ZERO
    else:
        minimum = b.n("garantalt" if o["qualifie"] else "minimalber") if o["statut"] == "PRINCIPAL" else ZERO
        base = sum(bases_mensuelles(revenu, b, minimum), ZERO)
        c.ligne(s, _g("Base de l'année (minimum mensuel %(m)s)") % {"m": mt(minimum, devise)}, base)
    tb, szocho = q(base * b.n("tb") / 100), q(base * b.n("szocho") / 100)
    c.ligne(s, _g("Tb-járulék (%(t)s %%)") % {"t": pct(b.tb)}, tb)
    c.ligne(s, _g("Szocho (%(t)s %%)") % {"t": pct(b.szocho)}, szocho)
    cot = tb + szocho
    c.ligne(s, _g("Total des cotisations"), cot, gras=True)

    s = c.section(_g("Személyi jövedelemadó"))
    c.ligne(s, _g("Revenu exonéré"), min(b.n("exonere"), revenu), signe="−")
    imposable = max(revenu - b.n("exonere"), ZERO)
    c.ligne(s, _g("Revenu imposable"), imposable)
    impot = q(imposable * b.n("szja") / 100)
    c.ligne(s, _g("Szja (%(t)s %%)") % {"t": pct(b.szja)}, impot, gras=True)
    c.notes.append(_g("Recettes supposées égales chaque mois. Les frais réels ne comptent pas dans le calcul, mais ils réduisent le montant qui vous reste. Non "
                      "calculés : régime réel (vállalkozói szja), KATA, helyi iparűzési adó de la commune, családi kedvezmény."))
    return {"calcul": c, "cotisations": cot, "impot": impot, "net": q(benefice - cot - impot), "base": revenu, "base_libelle": _g("Revenu forfaitaire")}
