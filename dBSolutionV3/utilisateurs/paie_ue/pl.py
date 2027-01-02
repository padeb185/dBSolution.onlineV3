# -*- coding: utf-8 -*-
"""
Pologne — paie 2027 (umowa o pracę, montants en PLN).

Sources (consultées le 2 janvier 2027) :
  • salaire minimum 4 950 zł par mois, limite de 300 990 zł pour les cotisations retraite et invalidité —
    serwiskadrowego.pl, bur.com.pl ;
  • salarié : emerytalna 9,76 %, rentowa 1,5 %, chorobowa 2,45 %, zdrowotna 9 % ; employeur : 9,76 %, 6,5 %, wypadkowa
    1,67 %, FGŚP 0,1 %, Fundusz Pracy 2,45 % — ceo.com.pl, pitax.pl ;
  • PIT 12 % jusqu'à 120 000 zł, 32 % au-delà, réduction de 300 zł par mois (PIT-2), frais 250 ou 300 zł —
    rcponline.pl, serwiskadrowego.pl.
Contrôle (serwiskadrowego.pl) : 4 950 zł → net 3 703,93 zł, coût 5 963,77 zł ; 10 000 zł → 7 147,39 zł ; exemple avec PPK.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, multiple

CODE, ANNEE = "PL", 2027
HEURES_MOIS_TEMPS_PLEIN = "168"
MINIMUM_HORAIRE = "29.47"                # 4 950 zł pour 168 heures
CONGES = "20"                            # 26 jours après dix ans d'ancienneté
LIMITE_ZUS, SEUIL_PIT = D("300990"), D("120000")

OPTIONS = [
    Option("pit2", _("PIT-2 remis (réduction de 300 zł par mois)"), "bool", True),
    Option("frais", _("Frais professionnels (koszty uzyskania)"), "choix", "250",
           [("250", "250 zł"), ("300", _("300 zł (autre commune)")), ("0", _("Aucun"))]),
    Option("zero_pit", _("Exonération PIT (moins de 26 ans, famille de quatre enfants, retour, senior)"), "bool", False),
    Option("wypadkowa", _("Składka wypadkowa (%)"), "decimal", "1.67"),
    Option("fundusz_pracy", _("Fundusz Pracy et Fundusz Solidarnościowy dus (2,45 %)"), "bool", True),
    Option("ppk_salarie", _("PPK, part du salarié (%)"), "decimal", "0", aide=_("2 % en général, 0 si le salarié a renoncé.")),
    Option("ppk_employeur", _("PPK, part de l'employeur (%)"), "decimal", "0", aide=_("1,5 % en général.")),
]

REGLES = {
    "libelle_impot": _("Zaliczka na PIT"),
    "libelle_cotisations": _("Składki ZUS (pracownik)"),
    "libelle_cotisations_patronales": _("Składki ZUS (pracodawca), FP, FGŚP et PPK"),
    "impot": (_("Zaliczka na PIT (urząd skarbowy)"), _("Paiement au plus tard le 20 du mois suivant ; PIT-4R annuel."),
              "j20_mois_suivant", "mois"),
    "social": (_("ZUS (DRA)"), _("Au plus tard le 15 du mois suivant pour une société, le 20 pour les autres "
                                 "employeurs."), "j15_mois_suivant", "mois"),
    "organismes": {"ppk": _("PPK – établissement financier")},
    "conseil": _("biuro rachunkowe"),
    "note": _("Paie polonaise 2027 en PLN : ZUS, zdrowotna, PIT et PPK. Le passage à 32 % est estimé d'après les paies "
              "déjà enregistrées dans l'année ; contrats umowa zlecenie non gérés."),
}


def calculer(p):
    o = p.o
    cumul = D((p.cumul or {}).get("brut"))
    plafonnee = min(p.base, max(LIMITE_ZUS - cumul, ZERO))
    zus = p.sal(_g("Składka emerytalna"), plafonnee, "9.76", org="zus")
    zus += p.sal(_g("Składka rentowa"), plafonnee, "1.5", org="zus")
    zus += p.sal(_g("Składka chorobowa"), p.base, "2.45", org="zus")
    p.sal(_g("Składka zdrowotna"), p.base - zus, "9", org="zus")
    p.pat(_g("Składka emerytalna"), plafonnee, "9.76", org="zus")
    p.pat(_g("Składka rentowa"), plafonnee, "6.5", org="zus")
    p.pat(_g("Składka wypadkowa"), p.base, o.wypadkowa, org="zus")
    if o.fundusz_pracy:
        p.pat(_g("Fundusz Pracy et Fundusz Solidarnościowy"), p.base, "2.45", org="zus")
    p.pat(_g("FGŚP"), p.base, "0.1", org="zus")
    p.sal(_g("PPK"), p.base, o.ppk_salarie, org="ppk", compte="459000")
    ppk = p.pat(_g("PPK"), p.base, o.ppk_employeur, org="ppk", compte="459000")

    frais = D(o.frais)
    p.imposable = multiple(max(p.base + ppk - zus - frais, ZERO), 1, "proche")      # le PPK de l'employeur est imposable
    if o.zero_pit:
        p.info(_g("Exonération de PIT appliquée"), ZERO)
        return
    revenu_cumule = max(cumul * D("0.8629") - frais * (p.mois - 1), ZERO)
    a_12 = min(p.imposable, max(SEUIL_PIT - revenu_cumule, ZERO))
    impot = a_12 * D("0.12") + (p.imposable - a_12) * D("0.32") - (300 if o.pit2 else 0)
    p.impot(_g("Zaliczka na PIT"), multiple(max(impot, ZERO), 1, "proche"), p.imposable)
