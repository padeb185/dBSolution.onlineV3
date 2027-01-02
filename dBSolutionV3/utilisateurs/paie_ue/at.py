# -*- coding: utf-8 -*-
"""
Autriche — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • tarif 2027 : 0 % jusqu'à 13 846 €, 20 % 22 491 €, 30 % 37 285 €, 40 % 71 960 €, 48 % 107 236 €, 50 % 1 million,
    55 % ; Verkehrsabsetzbetrag 508 € — nettorechner.at, finanz.at ;
  • plafond 7 410 € par mois et 14 820 € par an pour les Sonderzahlungen ; chômage du salarié 0,5 % jusqu'à 2 327 €,
    1,5 % jusqu'à 2 539 € (contrats d'avant 2027), 1 % et 2 % (nouveaux contrats), 2,95 % au-delà — oegk.at, bdo.at ;
  • salarié 18,07 % (18,32 % à Vienne), employeur 20,98 % (21,23 % à Vienne), Sonderzahlungen 17,07 et 20,48 % ;
    BV 1,53 %, DB 3,7 %, Kommunalsteuer 3 %, DZ 0,31 à 0,40 % — finanz.at, steuermonitor.at, calcilo.com ;
  • Sonderzahlungen : 620 € exonérés, 6 %, 27 %, 35,75 % ; Freigrenze 2 615 € (valeur 2026) — wko.at.
Contrôle : 3 000 € → net 2 184,35 € (Vienne 2 179,10 €) ; 13e de 3 500 € → net 2 765,60 € (finanz.at).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, bareme

CODE, ANNEE = "AT", 2027
HEURES_MOIS_TEMPS_PLEIN = "173"
MINIMUM_HORAIRE = "0"                    # pas de minimum légal : minimum du Kollektivvertrag
CONGES = "25"
PLAFOND = D("7410")
TARIF = [(13846, 0), (22491, 20), (37285, 30), (71960, 40), (107236, 48), (1000000, 50), (None, 55)]
FREIGRENZE = D("2615")

OPTIONS = [
    Option("vienne", _("Lieu de travail à Vienne"), "bool", False),
    Option("nouveau_contrat", _("Contrat commencé à partir du 1er janvier 2027"), "bool", False),
    Option("dz", _("Zuschlag zum Dienstgeberbeitrag (DZ, % selon le Land)"), "decimal", "0.36"),
    Option("absetzbetraege", _("Familienbonus Plus et autres Absetzbeträge (par mois)"), "decimal", "0",
           aide=_("Montants demandés par le salarié (formulaire E 30), en plus du Verkehrsabsetzbetrag.")),
    Option("freibetrag", _("Pendlerpauschale et Freibetrag (par mois)"), "decimal", "0"),
    Option("premiere_sz", _("Première Sonderzahlung de l'année (620 € exonérés)"), "bool", True),
]

REGLES = {
    "libelle_impot": _("Lohnsteuer"),
    "libelle_cotisations": _("Sozialversicherung (Dienstnehmer)"),
    "libelle_cotisations_patronales": _("Sozialversicherung, DB, DZ, Kommunalsteuer et BV"),
    "impot": (_("Lohnsteuer (Finanzamt)"), _("Paiement au plus tard le 15 du mois suivant."), "j15_mois_suivant", "mois"),
    "social": (_("ÖGK, DB / DZ, Kommunalsteuer"), _("Paiement au plus tard le 15 du mois suivant (mBGM à l'ÖGK)."),
               "j15_mois_suivant", "mois"),
    "organismes": {"oegk": _("Österreichische Gesundheitskasse (ÖGK)"), "finanzamt": _("Finanzamt – DB et DZ"),
                   "gemeinde": _("Commune – Kommunalsteuer")},
    "conseil": _("Steuerberater"),
    "note": _("Paie autrichienne 2027 : Lohnsteuer, Sozialversicherung et Sonderzahlungen (13e et 14e) à taux réduit. "
              "Dépassement du Jahressechstel, apprentis, petits emplois et gérants assurés au GSVG non gérés."),
}


def taux_chomage(base, nouveau):
    if base <= 2327:
        return D("1") if nouveau else D("0.5")
    if base <= 2539:
        return D("2") if nouveau else D("1.5")
    return D("2.95")


def impot_sonderzahlung(net_sv, franchise=True):
    return bareme(max(net_sv - (620 if franchise else 0), ZERO), [(24380, 6), (49380, 27), (83333, "35.75"), (None, 50)])


def calculer(p):
    o = p.o
    wbf = D("0.75") if o.vienne else D("0.5")
    a = min(p.mensuel, PLAFOND)
    sv = p.sal(_g("Kranken- und Pensionsversicherung"), a, "14.12", org="oegk")
    sv += p.sal(_g("Arbeitslosenversicherung"), a, taux_chomage(p.mensuel, o.nouveau_contrat), org="oegk")
    sv += p.sal(_g("Arbeiterkammer et Wohnbauförderung"), a, D("0.5") + wbf, org="oegk")
    p.pat(_g("Sozialversicherung"), a, D("20.48") + wbf, org="oegk")
    sz_sv = ZERO
    if p.prime:
        az = min(p.prime, PLAFOND * 2)
        sz_sv = p.sal(_g("Sozialversicherung sur la Sonderzahlung"), az,
                      D("14.12") + taux_chomage(p.prime, o.nouveau_contrat), org="oegk")
        p.pat(_g("Sozialversicherung sur la Sonderzahlung"), az, "20.48", org="oegk")
    p.pat(_g("Betriebliche Vorsorge (BV)"), p.base, "1.53", org="oegk")
    p.pat(_g("Dienstgeberbeitrag (DB)"), p.base, "3.7", org="finanzamt")
    p.pat(_g("Zuschlag zum DB (DZ)"), p.base, o.dz, org="finanzamt")
    p.pat(_g("Kommunalsteuer"), p.base, "3", org="gemeinde")
    if o.vienne:
        p.pat(_g("Wiener Dienstgeberabgabe (2 € par semaine)"), montant=D("2") * 52 / 12, org="gemeinde")

    p.imposable = p.base - sv - sz_sv
    annuel = max((p.mensuel - sv - (o.freibetrag or ZERO)) * 12 - 132, ZERO)
    p.impot(_g("Lohnsteuer"), max((bareme(annuel, TARIF) - 508) / 12 - (o.absetzbetraege or ZERO), ZERO), p.mensuel - sv)
    if p.prime and p.mensuel * 2 > FREIGRENZE:
        p.impot(_g("Lohnsteuer sur la Sonderzahlung"), impot_sonderzahlung(p.prime - sz_sv, o.premiere_sz),
                p.prime - sz_sv)
