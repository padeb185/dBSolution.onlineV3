# -*- coding: utf-8 -*-
"""
Danemark — paie 2027 (montants en DKK).

Sources (consultées le 2 janvier 2027) :
  • AM-bidrag 8 % ; l'A-skat est retenu avec la trækprocent et le månedsfradrag de la carte d'impôt électronique
    (eSkattekort) du salarié, 55 % sans carte ;
  • ATP 891 kr. par trimestre et par temps plein, dont deux tiers à l'employeur ; AUB 571,25 kr., Barsel.dk 575 kr.,
    finansieringsbidrag 55 kr. par trimestre ; échéances des 1er juillet, 1er octobre, 1er janvier et 1er avril —
    virk.dk, arbejd.com.
L'AES (accidents et maladies professionnelles) dépend du code d'activité : à saisir.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, multiple, pct

CODE, ANNEE = "DK", 2027
HEURES_MOIS_TEMPS_PLEIN = "160.33"       # 37 heures par semaine
MINIMUM_HORAIRE = "0"                    # pas de minimum légal : convention collective
CONGES = "25"

OPTIONS = [
    Option("traekprocent", _("Trækprocent de la carte d'impôt (%)"), "decimal", None,
           aide=_("Lue sur l'eSkattekort. Vide : 55 % sans déduction, comme la loi le prévoit sans carte.")),
    Option("fradrag", _("Månedsfradrag de la carte d'impôt (DKK)"), "decimal", "0"),
    Option("pension_salarie", _("Pension, part du salarié (%)"), "decimal", "0"),
    Option("pension_employeur", _("Pension, part de l'employeur (%)"), "decimal", "0"),
    Option("atp", _("Cotisation ATP"), "choix", "1",
           [("1", _("Temps plein (117 heures et plus par mois)")), ("0.6667", _("78 à 116 heures")),
            ("0.3333", _("39 à 77 heures")), ("0", _("Moins de 39 heures"))]),
    Option("aes", _("AES, par mois et par temps plein (DKK, selon l'activité)"), "decimal", "0"),
    Option("feriepenge", _("Feriepenge à réserver (%)"), "decimal", "0",
           aide=_("12,5 pour un salarié sans congé payé (timelønnet) ; 1 de ferietillæg avec congé payé.")),
]

REGLES = {
    "libelle_impot": _("A-skat et AM-bidrag"),
    "libelle_cotisations": _("ATP et pension du salarié"),
    "libelle_cotisations_patronales": _("ATP, Samlet Betaling et pension de l'employeur"),
    "impot": (_("A-skat et AM-bidrag (Skattestyrelsen)"),
              _("Déclaration eIndkomst et paiement au plus tard le 10 du mois suivant (dates propres aux grandes "
                "entreprises)."), "j10_mois_suivant", "mois"),
    "social": (_("Samlet Betaling (ATP, AUB, Barsel.dk, AES)"),
               _("Par trimestre : 1er juillet, 1er octobre, 1er janvier et 1er avril."), "trimestre_plus_3_mois", "trimestre"),
    "organismes": {"atp": _("ATP / Samlet Betaling"), "pension": _("Société de pension")},
    "conseil": _("revisor"),
    "note": _("Paie danoise 2027 en DKK : AM-bidrag, A-skat selon la carte d'impôt du salarié, ATP et Samlet Betaling. "
              "Feriepenge et SH-opsparing : provision indiquée, versement à FerieKonto non géré."),
}


def calculer(p):
    o = p.o
    part = {"1": D("1"), "0.6667": D("2") / 3, "0.3333": D("1") / 3, "0": ZERO}[o.atp]
    atp = ZERO
    if not p.dirigeant:
        atp = p.sal(_g("ATP"), montant=D("99") * part, org="atp")
        p.pat(_g("ATP"), montant=D("198") * part, org="atp")
        p.pat(_g("AUB, Barsel.dk et finansieringsbidrag"), montant=(D("571.25") + 575 + 55) / 3 * part, org="atp")
        p.pat(_g("AES"), montant=(o.aes or ZERO) * part, org="atp")
    pension = p.sal(_g("Pension (part du salarié)"), p.brut, o.pension_salarie, org="pension", compte="459000")
    p.pat(_g("Pension (part de l'employeur)"), p.brut, o.pension_employeur, org="pension", compte="459000")
    base_am = p.base - atp - pension
    am = p.impot(_g("AM-bidrag"), multiple(base_am * D("0.08"), 1, "proche"), base_am, 8)
    carte = o.traekprocent is not None
    taux = o.traekprocent if carte else D("55")
    p.imposable = max(base_am - am - ((o.fradrag or ZERO) if carte else 0), ZERO)
    p.impot(_g("A-skat") if carte else _g("A-skat (55 % sans carte d'impôt)"),
            multiple(p.imposable * taux / 100, 1, "proche"), p.imposable, taux)
    if o.feriepenge:
        p.info(_g("Feriepenge réservés (%(t)s %%)") % {"t": pct(o.feriepenge)}, p.brut * o.feriepenge / 100)
