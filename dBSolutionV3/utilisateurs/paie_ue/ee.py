# -*- coding: utf-8 -*-
"""
Estonie — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • tulumaks 22 %, maksuvaba tulu 700 € par mois (776 € à l'âge de la pension), sotsiaalmaks 33 %, töötuskindlustus
    1,6 % et 0,8 %, kogumispension 2, 4 ou 6 % — palgakalkulaator.ee, palgakulu.ee, getuku.com ;
  • base mensuelle minimale du sotsiaalmaks 946 € (312,18 €) — palgakulu.ee ;
  • salaire minimum 946 € (5,67 € par heure) ; hausse à 997 € (5,93 €) convenue, règlement non publié — palgakulu.ee.
Contrôle (palgakalkulaator.ee) : 2 000 € et 2 % de pension → net 1 657,84 €, coût 2 676,00 €.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO

CODE, ANNEE = "EE", 2027
HEURES_MOIS_TEMPS_PLEIN = "166.84"       # 946 € / 5,67 €
MINIMUM_HORAIRE = "5.67"
CONGES = "20"                            # 28 jours calendrier
KUUMAAR = D("946")

OPTIONS = [
    Option("sammas", _("Kogumispension (II sammas)"), "choix", "2", [("0", _("Non affilié")), ("2", "2 %"), ("4", "4 %"), ("6", "6 %")]),
    Option("maksuvaba", _("Maksuvaba tulu appliqué (demande du salarié, par mois)"), "decimal", "700",
           aide=_("700 € ; 776 € à l'âge de la pension ; 0 si un autre employeur l'applique.")),
    Option("minimum_sm", _("Sotsiaalmaks sur 946 € au moins"), "bool", True,
           aide=_("À décocher pour un pensionné, un étudiant, un parent d'enfant de moins de 3 ans ou un salarié ayant un autre emploi.")),
]

REGLES = {
    "libelle_impot": _("Tulumaks"),
    "libelle_cotisations": _("Töötuskindlustus et kogumispension"),
    "libelle_cotisations_patronales": _("Sotsiaalmaks et töötuskindlustus"),
    "impot": (_("Tulumaks (EMTA, TSD)"), _("Déclaration TSD et paiement au plus tard le 10 du mois suivant."),
              "j10_mois_suivant", "mois"),
    "social": (_("Sotsiaalmaks, töötuskindlustus et kogumispension (EMTA)"),
               _("Déclaration TSD et paiement au plus tard le 10 du mois suivant."), "j10_mois_suivant", "mois"),
    "conseil": _("raamatupidaja"),
    "note": _("Paie estonienne 2027 : tulumaks, maksuvaba tulu de 700 €, sotsiaalmaks et kogumispension. Le salaire minimum "
              "contrôlé est celui de 946 € : la hausse à 997 € attendait encore son règlement."),
}


def calculer(p):
    o = p.o
    chomage = ZERO
    if not p.dirigeant:                  # membre du conseil (juhatuse liige) : pas d'assurance chômage
        chomage = p.sal(_g("Töötuskindlustusmakse"), p.base, "1.6", org="emta")
        p.pat(_g("Töötuskindlustusmakse"), p.base, "0.8", org="emta")
    pension = p.sal(_g("Kogumispension"), p.base, o.sammas, org="emta")
    p.pat(_g("Sotsiaalmaks"), max(p.base, KUUMAAR) if o.minimum_sm and p.base else p.base, "33", org="emta")
    p.imposable = max(p.base - chomage - pension - (o.maksuvaba or ZERO), ZERO)
    p.impot(_g("Tulumaks"), p.imposable * D("0.22"), p.imposable, 22)
