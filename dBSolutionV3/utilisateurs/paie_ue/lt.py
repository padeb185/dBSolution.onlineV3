# -*- coding: utf-8 -*-
"""
Lituanie — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • MMA 1 245 € (7,61 € par heure) ; NPD = 747 − 0,49 × (salaire − 1 245) ; VSD 12,52 %, PSD 6,98 %, II pakopa 3 % ; employeur
    1,77 %, 2,49 % pour un contrat à durée déterminée — avizo.lt, versloatlasas.lt, fingida.lt ;
  • GPM 20 %, 25 % et 32 % au-delà de 90 797,40 € et 151 329 € par an (montants calculés sur le projet de budget) —
    bss.biz, fingida.lt.
Contrôle (pigiausikreditai.lt) : 1 245 € → net 902,63 € ; 2 000 € → 1 285,41 € ; 3 000 € → 1 815,00 €.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO

CODE, ANNEE = "LT", 2027
HEURES_MOIS_TEMPS_PLEIN = "163.60"       # 1 245 € / 7,61 €
MINIMUM_HORAIRE = "7.61"
CONGES = "20"
MMA = D("1245")
SEUIL_25, SEUIL_32 = D("90797.40"), D("151329")

OPTIONS = [
    Option("npd", _("NPD appliqué (demande du salarié)"), "bool", True),
    Option("npd_fixe", _("NPD individuel (handicap, par mois)"), "decimal", None),
    Option("pakopa", _("Cotisant au II pensijų pakopa (3 %)"), "bool", False),
    Option("taux_employeur", _("Cotisations de l'employeur (%)"), "decimal", "1.77",
           aide=_("1,77 % ; 2,49 % pour un contrat à durée déterminée ; plus selon le groupe d'accidents du travail.")),
    Option("progressif", _("Retenir 25 et 32 % quand le cumul de l'année dépasse les seuils"), "bool", True),
]

REGLES = {
    "libelle_impot": _("Gyventojų pajamų mokestis (GPM)"),
    "libelle_cotisations": _("Sodra (VSD et PSD) du salarié"),
    "libelle_cotisations_patronales": _("Sodra de l'employeur"),
    "impot": (_("GPM (VMI)"), _("Retenues du 1er au 15 : payées le 15 ; les autres, le dernier jour du mois ; déclaration "
                                "GPM313 le 15 du mois suivant."), "j15_mois_suivant", "mois"),
    "social": (_("Sodra"), _("Déclaration SAM et paiement au plus tard le 15 du mois suivant."), "j15_mois_suivant", "mois"),
    "conseil": _("buhalteris"),
    "note": _("Paie lituanienne 2027 : GPM, NPD, VSD et PSD. Les seuils de 25 et 32 % sont suivis d'après les paies déjà "
              "enregistrées ; ils restent à confirmer, comme le plancher de cotisation (grindys) du temps partiel, non géré."),
}


def npd(brut):
    if brut <= MMA:
        return D("747")
    return max(D("747") - (brut - MMA) * D("0.49"), ZERO)


def calculer(p):
    o = p.o
    cumul = D((p.cumul or {}).get("brut"))
    plafonnee = min(p.base, max(SEUIL_32 - cumul, ZERO))          # plafond VSD : 60 salaires moyens
    p.sal(_g("VSD"), plafonnee, "12.52", org="sodra")
    p.sal(_g("PSD"), p.base, "6.98", org="sodra")
    if o.pakopa:
        p.sal(_g("II pensijų pakopa"), plafonnee, "3", org="sodra")
    p.pat(_g("Sodra"), p.base, o.taux_employeur, org="sodra")
    abattement = (o.npd_fixe if o.npd_fixe is not None else npd(p.base)) if o.npd else ZERO
    p.imposable = max(p.base - abattement, ZERO)
    au_25 = au_32 = ZERO
    if o.progressif:
        au_32 = min(max(cumul + p.base - SEUIL_32, ZERO), p.imposable)
        au_25 = min(max(cumul + p.base - SEUIL_25, ZERO), p.imposable) - au_32
    p.impot("GPM", (p.imposable - au_25 - au_32) * D("0.20"), p.imposable - au_25 - au_32, 20)
    p.impot(_g("GPM (taux de 25 %)"), au_25 * D("0.25"), au_25, 25)
    p.impot(_g("GPM (taux de 32 %)"), au_32 * D("0.32"), au_32, 32)
