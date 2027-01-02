# -*- coding: utf-8 -*-
"""
Italie — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • IRPEF 2027 : 23 % jusqu'à 28 000 €, 33 % jusqu'à 55 000 €, 43 % au-delà (legge di bilancio 2027, pour 2027
    seulement) — informazionefiscale.it, fiscomania.com ;
  • détraction pour travail salarié 1 955 € / 1 910 + 1 190 × … / 1 910 × …, + 65 € entre 25 000 et 35 000 € ; somme
    exonérée 7,1 / 5,3 / 4,8 % jusqu'à 20 000 € ; détraction de 1 000 € entre 20 000 et 32 000 €, dégressive
    jusqu'à 40 000 € ; trattamento integrativo 1 200 € jusqu'à 15 000 € — commercialistatelematico.net, cifrel.it ;
  • INPS du salarié 9,19 %, + 1 % au-delà de 56 224 € par an (seuil 2026) — calconetto.com ; employeur artisan de
    cinq salariés au plus : 27,38 % (ouvriers) et 25,16 % (employés), FSBA compris (taux 2026) — simuleo.eu,
    ecnews.it (36,12 et 33,90 % au total).
Contrôle : RAL 30 000 €, INPS 9,76 %, 14 mensualités → IRPEF annuelle 3 167 € (stipendee.it).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, bareme, r2

CODE, ANNEE = "IT", 2027
HEURES_MOIS_TEMPS_PLEIN = "173"
MINIMUM_HORAIRE = "0"                    # pas de minimum légal : minimum du CCNL
CONGES = "20"
SCAGLIONI = [(28000, 23), (55000, 33), (None, 43)]
SEUIL_1PC = D("56224") / 12

OPTIONS = [
    Option("mensilita", _("Nombre de mensualités (CCNL)"), "choix", "13", [("12", "12"), ("13", "13"), ("14", "14")]),
    Option("inps_salarie", _("INPS à charge du salarié (%)"), "decimal", "9.19",
           aide=_("9,19 % ; plus élevé selon la taille de l'entreprise (CIGS, FIS) ou le fonds bilatéral.")),
    Option("inps_employeur", _("INPS à charge de l'employeur (%)"), "decimal", None,
           aide=_("Vide : artisan de cinq salariés au plus (27,38 % ouvrier, 25,16 % employé, taux 2026).")),
    Option("inail", _("Prime INAIL (%, selon votre position assurantielle)"), "decimal", "0"),
    Option("detrazione", _("Appliquer la détraction pour travail salarié et les aides au cuneo fiscale"), "bool", True),
    Option("detrazioni_famiglia", _("Détractions pour charges de famille (par an)"), "decimal", "0"),
    Option("addizionali", _("Addizionale regionale et comunale à retenir ce mois"), "decimal", "0",
           aide=_("Impôts locaux de l'année précédente, retenus en général en onze mensualités.")),
]

REGLES = {
    "libelle_impot": _("IRPEF"),
    "libelle_cotisations": _("Contributi INPS (lavoratore)"),
    "libelle_cotisations_patronales": _("Contributi INPS et INAIL (azienda)"),
    "impot": (_("IRPEF et addizionali (F24)"), _("Modèle F24 au plus tard le 16 du mois suivant."),
              "j16_mois_suivant", "mois"),
    "social": (_("INPS (F24)"), _("Modèle F24 au plus tard le 16 du mois suivant ; UniEmens à la fin de ce mois. "
                                  "INAIL : autoliquidation annuelle."), "j16_mois_suivant", "mois"),
    "organismes": {"inail": _("INAIL")},
    "conseil": _("consulente del lavoro"),
    "note": _("Paie italienne 2027 : IRPEF, détractions, cuneo fiscale et trattamento integrativo, INPS. Le taux "
              "INPS de l'employeur dépend du classement de l'entreprise (taux 2026 par défaut) ; allègements à "
              "l'embauche, impôts de 5 et 15 % sur les hausses conventionnelles et les majorations non calculés."),
}


def detraction_travail(r):
    if r <= 15000:
        d = D("1955")
    elif r <= 28000:
        d = 1910 + 1190 * (28000 - r) / 13000
    elif r <= 50000:
        d = 1910 * (50000 - r) / 22000
    else:
        d = ZERO
    return d + (65 if 25000 < r <= 35000 else 0)


def detraction_cuneo(r):
    if 20000 < r <= 32000:
        return D("1000")
    return 1000 * (40000 - r) / 8000 if 32000 < r <= 40000 else ZERO


def somme_exoneree(r, revenu_travail):
    taux = D("7.1") if r <= 8500 else D("5.3") if r <= 15000 else D("4.8") if r <= 20000 else ZERO
    return revenu_travail * taux / 100


def calculer(p):
    o = p.o
    inps = o.inps_salarie or ZERO
    sal = p.sal(_g("INPS"), p.base, inps, org="inps")
    sal += p.sal(_g("INPS – contribution additionnelle"), max(p.mensuel - SEUIL_1PC, ZERO), "1", org="inps")
    taux_pat = o.inps_employeur
    if taux_pat is None:
        taux_pat = D("27.38") if p.statut == "ouvrier" else D("25.16")
    p.pat(_g("INPS"), p.base, taux_pat, org="inps")
    p.pat(_g("INAIL"), p.base, o.inail, org="inail")

    p.imposable = p.base - sal
    mensuel = p.mensuel - sal * (p.mensuel / p.base if p.base else 1)
    prime = p.imposable - mensuel
    extras = mensuel * (int(o.mensilita) - 12)             # 13e / 14e mois de l'année
    revenu = mensuel * 12 + max(extras, prime)
    brut_12 = bareme(mensuel * 12, SCAGLIONI)
    impot = brut_12 / 12
    marge = ZERO
    if prime:
        assiette = max(extras, prime)
        marge = (bareme(mensuel * 12 + assiette, SCAGLIONI) - brut_12) * prime / assiette
    detractions = (o.detrazioni_famiglia or ZERO)
    if o.detrazione:
        detractions += detraction_travail(revenu) + detraction_cuneo(revenu)
    p.impot(_g("IRPEF après détractions (%(d)s € de détractions)") % {"d": r2(detractions / 12)},
            max(impot - detractions / 12, ZERO), mensuel)
    p.impot(_g("IRPEF sur la mensualité supplémentaire ou la prime"), marge, prime)
    if o.detrazione:
        p.impot(_g("Somme exonérée (cuneo fiscale)"), -somme_exoneree(revenu, p.imposable))
        if revenu <= 15000 and bareme(revenu, SCAGLIONI) > detraction_travail(revenu) - 75:
            p.impot(_g("Trattamento integrativo"), D("-100"))
    p.impot(_g("Addizionale regionale et comunale"), o.addizionali or ZERO)
    tfr = p.brut / D("13.5") - p.brut * D("0.005")
    p.info(_g("TFR acquis ce mois (provision de l'employeur)"), tfr)
