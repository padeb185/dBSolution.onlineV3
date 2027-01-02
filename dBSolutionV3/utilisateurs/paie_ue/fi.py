# -*- coding: utf-8 -*-
"""
Finlande — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • TyEL 24,96 % pour un employeur sans contrat d'assurance particulier (sopimustyönantaja), dont 7,30 % au salarié,
    17,10 % en moyenne à l'employeur — ilmarinen.fi, aarnio.fi ; assurance chômage 0,74 % (salarié) et 0,26 %
    (employeur, jusqu'à 2 568 000 € de salaires, 1,04 % au-delà) — talenom.com ; assurance maladie de l'employeur
    1,87 %, part du salarié comprise dans la carte d'impôt — vero.fi ; accidents 0,47 % et assurance-vie de groupe
    0,06 % en moyenne — yrityksen-perustaminen.net.
L'impôt est retenu au taux de la carte (verokortti) du salarié, 60 % sans carte.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO

CODE, ANNEE = "FI", 2027
HEURES_MOIS_TEMPS_PLEIN = "173.33"
MINIMUM_HORAIRE = "0"                    # pas de minimum légal : convention collective
CONGES = "30"                            # jours ouvrables (2,5 par mois après un an)

OPTIONS = [
    Option("taux", _("Taux de base de la carte d'impôt (%)"), "decimal", None,
           aide=_("Lu sur la verokortti. Vide : 60 %, comme la loi le prévoit sans carte.")),
    Option("limite", _("Limite annuelle de revenu de la carte (€)"), "decimal", None),
    Option("taux_additionnel", _("Taux additionnel de la carte (%)"), "decimal", None),
    Option("tyel_employeur", _("TyEL, part de l'employeur (%)"), "decimal", "17.66",
           aide=_("17,66 % pour un petit employeur sans contrat (24,96 % − 7,30 %) ; sinon taux de votre assureur.")),
    Option("accident", _("Assurance accidents du travail (%)"), "decimal", "0.47",
           aide=_("Taux moyen : remplacez-le par celui de votre police.")),
    Option("vie_groupe", _("Assurance-vie de groupe (%)"), "decimal", "0.06"),
]

REGLES = {
    "libelle_impot": _("Ennakonpidätys"),
    "libelle_cotisations": _("TyEL et assurance chômage du salarié"),
    "libelle_cotisations_patronales": _("TyEL, sairausvakuutus et autres cotisations de l'employeur"),
    "impot": (_("Ennakonpidätys et sairausvakuutusmaksu (Verohallinto)"),
              _("Déclaration au tulorekisteri dans les cinq jours ; paiement le 12 du mois suivant."),
              "j12_mois_suivant", "mois"),
    "social": (_("Assureur TyEL, Työllisyysrahasto, assureurs"),
               _("TyEL : selon l'assureur, au plus tard le dernier jour du mois suivant ; chômage : par trimestre."),
               "fin_mois_suivant", "mois"),
    "organismes": {"vero": _("Verohallinto – sairausvakuutusmaksu"), "tyel": _("Assureur TyEL"),
                   "chomage": _("Työllisyysrahasto"), "assurance": _("Assurances accidents et vie de groupe")},
    "conseil": _("kirjanpitäjä"),
    "note": _("Paie finlandaise 2027 : impôt selon la carte du salarié, TyEL, assurances chômage, maladie et accidents. "
              "Un dirigeant assuré au YEL n'a pas de cotisations dans la paie ; lomaraha à saisir comme prime."),
}


def calculer(p):
    o = p.o
    if not p.dirigeant:                  # yrittäjä : assurance YEL payée hors de la paie
        p.sal(_g("TyEL"), p.base, "7.30", org="tyel", compte="459000")
        p.sal(_g("Työttömyysvakuutusmaksu"), p.base, "0.74", org="chomage")
        p.pat(_g("TyEL"), p.base, o.tyel_employeur, org="tyel", compte="459000")
        p.pat(_g("Työttömyysvakuutusmaksu"), p.base, "0.26", org="chomage")
        p.pat(_g("Sairausvakuutusmaksu"), p.base, "1.87", org="vero")
        p.pat(_g("Tapaturmavakuutus"), p.base, o.accident, org="assurance", compte="459000")
        p.pat(_g("Ryhmähenkivakuutus"), p.base, o.vie_groupe, org="assurance", compte="459000")
    p.imposable = p.base
    if o.taux is None:
        p.impot(_g("Ennakonpidätys (60 % sans carte d'impôt)"), p.base * D("0.6"), p.base, 60)
        return
    au_dela = ZERO
    if o.limite and o.taux_additionnel is not None:
        cumul = D((p.cumul or {}).get("brut"))
        au_dela = min(max(cumul + p.base - o.limite, ZERO), p.base)
    p.impot(_g("Ennakonpidätys"), (p.base - au_dela) * o.taux / 100, p.base - au_dela, o.taux)
    p.impot(_g("Ennakonpidätys (taux additionnel)"), au_dela * (o.taux_additionnel or ZERO) / 100, au_dela,
            o.taux_additionnel)
