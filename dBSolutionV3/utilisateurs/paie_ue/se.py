# -*- coding: utf-8 -*-
"""
Suède — paie 2027 (montants en SEK).

Sources (consultées le 2 janvier 2027) :
  • formules des skattetabeller 2027, colonne 1 (moins de 67 ans) : prisbasbelopp 59 600 kr, inkomstbasbelopp
    86 600 kr, skiktgräns 660 300 kr — Skatteverket, Teknisk beskrivning SKV 433, édition 37 (14/12/2026) ;
  • arbetsgivaravgifter 31,42 % ; 20,81 % jusqu'à 25 000 kr par mois pour les personnes nées de 2004 à 2008, jusqu'au
    30 septembre 2027 ; 10,21 % pour celles nées de 1938 à 1959 — talea.se, siffro.se.
Contrôle : table 32, 30 000 kr → 5 696 kr, 35 000 → 6 915, 40 000 → 8 132 (finanstid.se) ; table 33 → 5 871, 7 127 et
8 382 (hurbra.se).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, multiple

CODE, ANNEE = "SE", 2027
HEURES_MOIS_TEMPS_PLEIN = "173.33"
MINIMUM_HORAIRE = "0"                    # pas de minimum légal : convention collective
CONGES = "25"
PBB, IBB, SKIKT = D("59600"), D("86600"), D("660300")

OPTIONS = [
    Option("tabell", _("Skattetabell du salarié (29 à 42)"), "choix", "32", [(str(t), str(t)) for t in range(29, 43)],
           aide=_("Selon la commune de résidence et l'affiliation à une Église : voir la décision du Skatteverket.")),
    Option("jamkning", _("Taux de retenue décidé par le Skatteverket (%, jämkning)"), "decimal", None),
    Option("age", _("Année de naissance (arbetsgivaravgift)"), "choix", "plein",
           [("plein", _("Taux plein (31,42 %)")), ("jeune", _("2004 à 2008 (20,81 % jusqu'à 25 000 kr)")),
            ("aine", _("1938 à 1959 (10,21 %)"))]),
    Option("pension", _("Tjänstepension versée par l'employeur (%)"), "decimal", "0"),
]

REGLES = {
    "libelle_impot": _("Preliminärskatt"),
    "libelle_cotisations": _("Retenues sociales"),
    "libelle_cotisations_patronales": _("Arbetsgivaravgifter et tjänstepension"),
    "impot": (_("Preliminärskatt (Skatteverket)"),
              _("Arbetsgivardeklaration et paiement le 12 du mois suivant (le 17 en janvier et en août)."),
              "j12_mois_suivant", "mois"),
    "social": (_("Arbetsgivaravgifter (Skatteverket)"),
               _("Avec l'impôt : le 12 du mois suivant (le 17 en janvier et en août)."), "j12_mois_suivant", "mois"),
    "organismes": {"pension": _("Tjänstepension")},
    "conseil": _("redovisningskonsult"),
    "note": _("Paie suédoise 2027 en SEK : impôt selon la skattetabell du salarié (colonne 1), arbetsgivaravgifter. "
              "Salariés de plus de 67 ans (autre colonne), särskild löneskatt et växa-stöd non gérés."),
}


def impot_annuel(revenu, tabell):
    """Impôt d'une année de salaire (colonne 1), formules du SKV 433."""
    ai = multiple(max(revenu, ZERO), 100)
    if ai <= PBB * D("0.99"):
        ga = PBB * D("0.423")
    elif ai <= PBB * D("2.72"):
        ga = PBB * D("0.423") + (ai - PBB * D("0.99")) * D("0.20")
    elif ai <= PBB * D("3.11"):
        ga = PBB * D("0.77")
    elif ai <= PBB * D("7.88"):
        ga = PBB * D("0.77") - (ai - PBB * D("3.11")) * D("0.10")
    else:
        ga = PBB * D("0.293")
    ga = min(multiple(ga, 100, "haut"), ai)
    bfi = ai - ga
    ki = (D(tabell) - D("1.16")) / 100
    if ai <= PBB * D("0.91"):
        x = ai
    elif ai <= PBB * D("3.24"):
        x = PBB * D("0.91") + (ai - PBB * D("0.91")) * D("0.3874")
    elif ai <= PBB * D("8.08"):
        x = PBB * D("1.813") + (ai - PBB * D("3.24")) * D("0.251")
    else:
        x = PBB * D("3.027")
    jobb = multiple(max((x - ga) * ki, ZERO), 1)
    kommunal = multiple(bfi * D(tabell) / 100, 1)
    statlig = multiple(max(bfi - SKIKT, ZERO) * D("0.2"), 1)
    forvarv = min(max(bfi - 40000, ZERO) * D("0.0075"), D("1500"))
    public_service = min(bfi * D("0.01"), D("1229"))
    return max(kommunal - jobb - forvarv, ZERO) + statlig + public_service     # pensionsavgift : réduite à 100 %


def retenue_mensuelle(salaire, tabell):
    if salaire <= 80000:                 # haut de l'intervalle de la table (100 ou 200 kr)
        salaire = multiple(salaire, 100 if salaire <= 20000 else 200, "haut")
    return multiple(impot_annuel(salaire * 12, tabell) / 12, 1)      # couronne inférieure, comme les tables


def calculer(p):
    o = p.o
    p.imposable = p.base
    if o.jamkning is not None:
        p.impot(_g("Preliminärskatt (jämkning)"), p.base * o.jamkning / 100, p.base, o.jamkning)
    else:
        p.impot(_g("Preliminärskatt (tabell %(t)s, colonne 1)") % {"t": o.tabell},
                retenue_mensuelle(p.mensuel, o.tabell), p.mensuel)
        if p.prime:                      # engångsbelopp : taux marginal de l'année
            an = p.mensuel * 12
            p.impot(_g("Preliminärskatt sur la prime (engångsbelopp)"),
                    impot_annuel(an + p.prime, o.tabell) - impot_annuel(an, o.tabell), p.prime)
    if o.age == "aine":
        p.pat(_g("Ålderspensionsavgift"), p.base, "10.21", org="skatteverket")
    elif o.age == "jeune" and (p.annee, p.mois) <= (2027, 9):
        bas = min(p.base, D("25000"))
        p.pat(_g("Arbetsgivaravgifter (19 à 23 ans)"), bas, "20.81", org="skatteverket")
        p.pat(_g("Arbetsgivaravgifter"), p.base - bas, "31.42", org="skatteverket")
    else:
        p.pat(_g("Arbetsgivaravgifter"), p.base, "31.42", org="skatteverket")
    p.pat(_g("Tjänstepension"), p.brut, o.pension, org="pension", compte="459000")
