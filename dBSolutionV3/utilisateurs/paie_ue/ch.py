# -*- coding: utf-8 -*-
"""
Suisse — paie 2027 (montants en CHF).

Sources (consultées le 2 janvier 2027) :
  • AVS/AI/APG 5,3 % de chaque côté, AC 1,1 % de chaque côté jusqu'à 148 200 CHF, sans cotisation de solidarité ;
    LPP : seuil d'entrée 23 040, déduction de coordination 26 880, limite supérieure 92 160, salaire coordonné
    minimal 3 840 — baunex.ch, bruttonettorechner.ch, mrg-treuhand.ch ;
  • bonifications de vieillesse LPP 7 / 10 / 15 / 18 % selon l'âge (art. 16 LPP), moitié au moins à l'employeur ;
  • exemple chiffré à 6 000 CHF (net 5 338,00 ; charges employeur 699,08) — saldato.ch.
LAA, indemnités journalières et allocations familiales : taux du contrat ou du canton, à saisir. Impôt à la source :
taux du barème cantonal, à saisir (les Suisses et titulaires d'un permis C paient eux-mêmes leur impôt).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, plafonner

CODE, ANNEE = "CH", 2027
HEURES_MOIS_TEMPS_PLEIN = "182"          # 42 heures par semaine
MINIMUM_HORAIRE = "0"                    # pas de minimum fédéral (minimum cantonal dans certains cantons)
CONGES = "20"
MAX_AC = D("148200")
LPP_SEUIL, LPP_COORD, LPP_MAX, LPP_MIN = D("23040"), D("26880"), D("92160"), D("3840")

OPTIONS = [
    Option("impot_source", _("Impôt à la source : taux du barème cantonal (%)"), "decimal", "0",
           aide=_("0 pour les Suisses et les titulaires d'un permis C.")),
    Option("age_lpp", _("Âge LPP (bonification de vieillesse)"), "choix", "35",
           [("0", _("Moins de 25 ans ou non affilié")), ("25", "25-34 (7 %)"), ("35", "35-44 (10 %)"),
            ("45", "45-54 (15 %)"), ("55", "55-65 (18 %)")]),
    Option("lpp_part_employeur", _("Part de l'employeur dans la LPP (%, 50 au minimum)"), "decimal", "50"),
    Option("lpp_risque", _("Cotisation LPP risque et frais (% du salaire coordonné)"), "decimal", "0"),
    Option("treize", _("Treize salaires par an (salaire annuel LPP)"), "bool", True),
    Option("taux_anp", _("LAA accidents non professionnels, retenue au salarié (%)"), "decimal", "0",
           aide=_("Taux de la police d'assurance ou de la Suva.")),
    Option("taux_ap", _("LAA accidents professionnels, employeur (%)"), "decimal", "0"),
    Option("taux_ijm_salarie", _("Indemnités journalières maladie, salarié (%)"), "decimal", "0"),
    Option("taux_ijm_employeur", _("Indemnités journalières maladie, employeur (%)"), "decimal", "0"),
    Option("taux_caf", _("Allocations familiales, employeur (%, selon le canton)"), "decimal", "0"),
    Option("frais_admin", _("Frais d'administration de la caisse (% des cotisations AVS/AI/APG)"), "decimal", "0"),
    Option("allocations", _("Allocations familiales versées avec le salaire (CHF)"), "decimal", "0",
           aide=_("Remboursées par la caisse : mention sur la fiche, à verser en plus du net.")),
]

REGLES = {
    "libelle_impot": _("Impôt à la source"),
    "libelle_cotisations": _("Cotisations sociales (AVS/AI/APG, AC, LPP, LAA)"),
    "libelle_cotisations_patronales": _("Cotisations de l'employeur"),
    "impot": (_("Impôt à la source (administration fiscale cantonale)"),
              _("Décompte selon le canton, en général dans les 30 jours qui suivent le mois de paie."),
              "fin_mois_suivant", "mois"),
    "social": (_("Caisse de compensation AVS, caisse de pension et assureurs"),
               _("Acomptes AVS payables dans les dix jours qui suivent la période (mois, ou trimestre jusqu'à "
                 "200 000 CHF de salaires par an)."), "j10_mois_suivant", "mois"),
    "organismes": {"avs": _("Caisse de compensation (AVS/AI/APG, AC, allocations familiales)"),
                   "lpp": _("Caisse de pension (LPP)"), "laa": _("Assurance-accidents et indemnités journalières")},
    "conseil": _("fiduciaire"),
    "note": _("Paie suisse 2027 en CHF : AVS/AI/APG, AC et LPP légale. Les taux LAA, indemnités journalières, "
              "allocations familiales et impôt à la source viennent de vos polices et du canton : saisissez-les."),
}


def salaire_coordonne(annuel):
    if annuel <= LPP_SEUIL:
        return ZERO
    return max(min(annuel, LPP_MAX) - LPP_COORD, LPP_MIN)


def calculer(p):
    o = p.o
    avs = p.sal(_g("AVS / AI / APG"), p.base, "5.3", org="avs")
    avs_pat = p.pat(_g("AVS / AI / APG"), p.base, "5.3", org="avs")
    p.pat(_g("Frais d'administration AVS"), avs + avs_pat, o.frais_admin, org="avs")
    a = plafonner(p.mensuel, p.prime, MAX_AC)
    p.sal(_g("Assurance-chômage (AC)"), a, "1.1", org="avs")
    p.pat(_g("Assurance-chômage (AC)"), a, "1.1", org="avs")
    p.pat(_g("Allocations familiales"), p.base, o.taux_caf, org="avs")
    p.sal(_g("Accidents non professionnels (LAA)"), a, o.taux_anp, org="laa", compte="459000")
    p.pat(_g("Accidents professionnels (LAA)"), a, o.taux_ap, org="laa", compte="459000")
    p.sal(_g("Indemnités journalières maladie"), p.base, o.taux_ijm_salarie, org="laa", compte="459000")
    p.pat(_g("Indemnités journalières maladie"), p.base, o.taux_ijm_employeur, org="laa", compte="459000")
    taux = {"25": D("7"), "35": D("10"), "45": D("15"), "55": D("18")}.get(o.age_lpp)
    if taux:
        coord = salaire_coordonne(p.mensuel * (13 if o.treize else 12)) / 12
        part = min(max(o.lpp_part_employeur, D("50")), D("100")) / 100
        taux += o.lpp_risque or ZERO
        p.sal(_g("Prévoyance professionnelle (LPP)"), coord, taux * (1 - part), org="lpp", compte="459000")
        p.pat(_g("Prévoyance professionnelle (LPP)"), coord, taux * part, org="lpp", compte="459000")
    p.imposable = p.base                     # le barème à la source s'applique au salaire brut
    if o.impot_source:
        p.impot(_g("Impôt à la source"), p.imposable * o.impot_source / 100, p.imposable, o.impot_source)
    if o.allocations:
        p.info(_g("Allocations familiales à verser en plus du net"), o.allocations)
