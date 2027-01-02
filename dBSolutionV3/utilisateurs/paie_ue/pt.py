# -*- coding: utf-8 -*-
"""
Portugal (continent) — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • Segurança Social 11 % (salarié) et 23,75 % (employeur), paiement au plus tard le 25 — nascorreia.pt,
    heraprime.com ;
  • tables de retenue IRS 2026 (Despacho n.º 233-A/2026), à appliquer tant que celles de 2027 ne sont pas publiées —
    getbolso.com, creditosimples.pt, calculosalario.pt ;
  • salaire minimum 970 € × 14 — gestorfinanceiro.pt.
Contrôle : 970 € → IRS 22 €, net 841,30 € (gestorfinanceiro.pt) ; 1 300 € → taux 24,10 %, abattement 193,33 € (cgd.pt).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, multiple

CODE, ANNEE = "PT", 2027
HEURES_MOIS_TEMPS_PLEIN = "173.33"
MINIMUM_HORAIRE = "5.60"                 # 970 € × 12 / (52 × 40 h)
CONGES = "22"

# (rémunération jusqu'à, taux %, abattement) ; abattement en formule : (taux, coefficient, plafond)
TABELA_I = [
    (920, 0, 0), (1042, "12.5", ("12.5", "2.6", "1273.85")), (1108, "15.7", ("15.7", "1.35", "1554.83")),
    (1154, "15.7", "94.71"), (1212, "21.2", "158.18"), (1819, "24.1", "193.33"), (2119, "31.1", "320.66"),
    (2499, "34.9", "401.19"), (3305, "38.36", "487.66"), (5547, "39.69", "531.62"), (20221, "44.95", "823.40"),
    (None, "47.17", "1272.31"),
]
TABELA_III = [
    (991, 0, 0), (1042, "12.5", ("12.5", "2.6", "1372.15")), (1108, "12.5", ("12.5", "1.35", "1677.85")),
    (1119, "12.5", "96.17"), (1432, "12.72", "98.64"), (1962, "15.7", "141.32"), (2240, "19.38", "213.53"),
    (2773, "22.77", "289.47"), (3389, "25.7", "370.72"), (5965, "28.81", "476.12"), (20265, "38.43", "1049.96"),
    (None, "47.17", "2821.13"),
]

OPTIONS = [
    Option("situation", _("Situation familiale (table de retenue)"), "choix", "I",
           [("I", _("Non marié, ou marié avec deux titulaires")), ("III", _("Marié, un seul titulaire"))]),
    Option("irs_jovem", _("IRS Jovem : part exonérée (%)"), "decimal", "0",
           aide=_("100, 75, 50 ou 25 selon l'année d'obtention de revenus ; 0 si non demandé.")),
    Option("seguro_at", _("Assurance accidents du travail (%)"), "decimal", "0",
           aide=_("Obligatoire : taux de votre police.")),
]

REGLES = {
    "libelle_impot": _("Retenção na fonte de IRS"),
    "libelle_cotisations": _("Segurança Social (trabalhador)"),
    "libelle_cotisations_patronales": _("TSU et assurance accidents"),
    "impot": (_("Retenção na fonte de IRS (AT)"), _("Paiement au plus tard le 20 du mois suivant ; DMR le 10."),
              "j20_mois_suivant", "mois"),
    "social": (_("Segurança Social (TSU)"),
               _("Montants calculés par la Segurança Social, à confirmer le 20 et à payer le 25 du mois suivant."),
               "j25_mois_suivant", "mois"),
    "organismes": {"seguro": _("Assurance accidents du travail")},
    "conseil": _("contabilista certificado"),
    "note": _("Paie portugaise (continent) : Segurança Social 2027 et tables de retenue IRS de 2026, applicables "
              "jusqu'à la publication de celles de 2027. Açores, Madère, tables handicap et indemnité de repas "
              "exonérée non gérés."),
}


def retenue_irs(r, situation="I", enfants=0):
    """Retenue mensuelle d'une rémunération, arrondie à l'euro inférieur."""
    for limite, taux, abattement in (TABELA_III if situation == "III" else TABELA_I):
        if limite is None or r <= limite:
            break
    if isinstance(abattement, tuple):
        t, c, plafond = abattement
        abattement = D(t) / 100 * D(c) * (D(plafond) - r)
    par_enfant = D("42.86") if situation == "III" else D("34.29") if situation == "II" else D("21.43")
    return multiple(max(r * D(taux) / 100 - D(abattement) - (enfants * par_enfant if D(taux) else 0), ZERO), 1)


def calculer(p):
    o = p.o
    p.sal(_g("Segurança Social"), p.base, "11", org="ss")
    p.pat(_g("Segurança Social (TSU)"), p.base, "23.75", org="ss")
    p.pat(_g("Assurance accidents du travail"), p.base, o.seguro_at, org="seguro", compte="459000")
    p.imposable = p.base
    imposable = 1 - min(o.irs_jovem or ZERO, D("100")) / 100
    irs = retenue_irs(p.mensuel, o.situation, p.enfants)
    p.impot(_g("Retenção de IRS"), multiple(irs * imposable, 1), p.mensuel)
    if p.prime:                          # subsídios de férias et de Natal : retenue autonome
        p.impot(_g("Retenção de IRS sur le subsídio ou la prime"),
                multiple(retenue_irs(p.prime, o.situation, p.enfants) * imposable, 1), p.prime)
