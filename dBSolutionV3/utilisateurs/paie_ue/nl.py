# -*- coding: utf-8 -*-
"""
Pays-Bas — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • loonheffing (sous l'âge AOW) 35,84 % jusqu'à 39 337 €, 38,02 % jusqu'à 80 819 €, 49,50 % au-delà —
    partnerinsalaris.nl, nettoinzicht.nl ;
  • arbeidskorting 2027 — belastingdienst.nl « Tabel arbeidskorting 2027 » ; algemene heffingskorting 3 164 €,
    réduite de 6,340 % au-delà de 30 910 € — nettonu.nl ;
  • AWf 2,74 / 7,74 %, Aof 6,67 / 8,03 %, opslag kinderopvang 0,50 %, salaire maximal cotisable 82 543 € — 216.nl ;
    Whk moyenne 1,67 % — mijn.bovag.nl ; Zvw 6,27 % (employeur) ou 5,02 % (retenue, dga) — taxence.nl ;
  • salaire minimum 15,29 € par heure (21 ans et plus) — 216.nl ; vakantiegeld 8 %.
Contrôle : 2 000 € brut → net 1 924,58 € ; 4 000 € → 3 205,50 € (nettonu.nl).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, annualiser, bareme, pct, plafonner

CODE, ANNEE = "NL", 2027
HEURES_MOIS_TEMPS_PLEIN = "173.33"
MINIMUM_HORAIRE = "15.29"
CONGES = "20"
MAX_PREMIELOON = D("82543")
SCHIJVEN = [(39337, "35.84"), (80819, "38.02"), (None, "49.50")]

OPTIONS = [
    Option("loonheffingskorting", _("Appliquer la loonheffingskorting (employeur principal)"), "bool", True),
    Option("contrat", _("Contrat (prime AWf)"), "choix", "laag",
           [("laag", _("Fixe, écrit (2,74 %)")), ("hoog", _("Flexible (7,74 %)"))]),
    Option("aof", _("Taille de l'employeur (prime Aof)"), "choix", "klein",
           [("klein", _("Petit (6,67 %)")), ("groot", _("Moyen ou grand (8,03 %)"))]),
    Option("whk", _("Prime Whk (%, mededeling ou beschikking du Belastingdienst)"), "decimal", "1.67"),
    Option("pension_salarie", _("Pension, part du salarié (% du salaire brut)"), "decimal", "0"),
    Option("pension_employeur", _("Pension, part de l'employeur (% du salaire brut)"), "decimal", "0"),
    Option("vakantiegeld", _("Vakantiegeld à réserver (%)"), "decimal", "8"),
]

REGLES = {
    "libelle_impot": _("Loonheffing"),
    "libelle_cotisations": _("Retenues sociales et pension"),
    "libelle_cotisations_patronales": _("Premies werknemersverzekeringen, Zvw et pension"),
    "impot": (_("Loonheffing (Belastingdienst)"),
              _("Aangifte loonheffingen et paiement au plus tard le dernier jour du mois suivant."),
              "fin_mois_suivant", "mois"),
    "social": (_("Premies werknemersverzekeringen et Zvw (Belastingdienst), pension"),
               _("Dans la même aangifte loonheffingen que l'impôt ; pension selon le fonds (garages : PMT)."),
               "fin_mois_suivant", "mois"),
    "organismes": {"pension": _("Fonds de pension")},
    "conseil": _("salarisadministrateur"),
    "note": _("Paie néerlandaise 2027 : loonheffing avec heffingskortingen, primes werknemersverzekeringen, Zvw. "
              "Le taux de pension du fonds (garages : PMT) est à saisir ; salariés ayant l'âge AOW non gérés."),
}


def arbeidskorting(x):
    if x <= 12438:
        return x * D("0.08273")
    if x <= 26865:
        return 1029 + (x - 12438) * D("0.30297")
    if x <= 47784:
        return 5400 + (x - 26865) * D("0.01869")
    return max(5791 - (x - 47784) * D("0.0651"), ZERO)


def algemene_heffingskorting(x):
    return min(D("3164"), max(3164 - (x - 30910) * D("0.0634"), ZERO))


def loonheffing(x, korting=True):
    impot = bareme(x, SCHIJVEN)
    if korting:
        impot -= arbeidskorting(x) + algemene_heffingskorting(x)
    return max(impot, ZERO)


def calculer(p):
    o = p.o
    pens_sal = p.sal(_g("Pension (part du salarié)"), p.brut, o.pension_salarie, org="pension", compte="459000")
    p.pat(_g("Pension (part de l'employeur)"), p.brut, o.pension_employeur, org="pension", compte="459000")
    prime = p.prime * (1 - (o.pension_salarie or ZERO) / 100)
    mensuel = p.base - pens_sal - prime
    p.imposable = p.base - pens_sal
    regulier, speciaal = annualiser(lambda x: loonheffing(x, o.loonheffingskorting), mensuel, prime)
    p.impot(_g("Loonheffing"), regulier, mensuel)
    p.impot(_g("Loonheffing sur la prime (bijzonder tarief)"), speciaal, prime)

    a = plafonner(mensuel, prime, MAX_PREMIELOON)
    if p.dirigeant:                      # dga : non assuré aux werknemersverzekeringen, Zvw retenue sur le net
        p.sal(_g("Bijdrage Zvw"), a, "5.02", org="belastingdienst")
    else:
        p.pat(_g("AWf (chômage)"), a, {"laag": "2.74", "hoog": "7.74"}[o.contrat], org="belastingdienst")
        p.pat(_g("Aof (incapacité)"), a, {"klein": "6.67", "groot": "8.03"}[o.aof], org="belastingdienst")
        p.pat(_g("Supplément kinderopvang"), a, "0.50", org="belastingdienst")
        p.pat(_g("Whk"), a, o.whk, org="belastingdienst")
        p.pat(_g("Werkgeversheffing Zvw"), a, "6.27", org="belastingdienst")
    if o.vakantiegeld:
        p.info(_g("Vakantiegeld réservé ce mois (%(t)s %%), versé en général en mai") % {"t": pct(o.vakantiegeld)},
               p.salaire * o.vakantiegeld / 100)
