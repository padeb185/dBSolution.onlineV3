# -*- coding: utf-8 -*-
"""
Lettonie — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • VSAOI 10,50 % (salarié) et 23,59 % (employeur), 9,25 % et 20,77 % pour un pensionné ; neapliekamais minimums 570 € par
    mois ; IIN 25,5 % et 33 % ; salaire minimum 820 € — erekini.eu, pats.lv, biznesakods.lv (seuil 105 300 € par an) ;
  • abattement de 250 € par personne à charge ; riska nodeva 0,36 € par mois — pats.lv ;
  • un projet de loi maintiendrait le minimum à 550 € : non adopté, appliquer 570 € — excellent.lv.
Contrôle (erekini.eu) : 1 500 € → net 1 145,51 € ; 820 € → 692,11 €.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO

CODE, ANNEE = "LV", 2027
HEURES_MOIS_TEMPS_PLEIN = "168"
MINIMUM_HORAIRE = "4.88"                 # 820 € / 168 heures
CONGES = "20"
SEUIL_33 = D("105300") / 12

OPTIONS = [
    Option("gramatina", _("Algas nodokļa grāmatiņa remise (abattements appliqués)"), "bool", True),
    Option("pensionnaire", _("Salarié pensionné (vieillesse)"), "bool", False,
           aide=_("VSAOI 9,25 % et 20,77 %. L'abattement des pensionnés diffère : indiquez-le ci-dessous.")),
    Option("minimums", _("Neapliekamais minimums (par mois)"), "decimal", "570"),
    Option("atvieglojumi", _("Autres abattements (handicap…, par mois)"), "decimal", "0"),
]

REGLES = {
    "libelle_impot": _("Iedzīvotāju ienākuma nodoklis (IIN)"),
    "libelle_cotisations": _("VSAOI (darba ņēmējs)"),
    "libelle_cotisations_patronales": _("VSAOI (darba devējs) et riska nodeva"),
    "impot": (_("IIN (VID)"), _("Rapport mensuel et paiement au compte fiscal unique le 23 du mois suivant."),
              "j23_mois_suivant", "mois"),
    "social": (_("VSAOI (VID)"), _("Paiement au compte fiscal unique le 23 du mois suivant."), "j23_mois_suivant", "mois"),
    "conseil": _("grāmatvedis"),
    "note": _("Paie lettone 2027 : VSAOI, IIN, abattement de 570 € et de 250 € par personne à charge. VSAOI minimales du temps "
              "partiel et répartition du solidaritātes nodoklis au-delà de 105 300 € non gérées."),
}


def calculer(p):
    o = p.o
    sal, pat = ("9.25", "20.77") if o.pensionnaire else ("10.50", "23.59")
    vsaoi = p.sal(_g("VSAOI"), p.base, sal, org="vid")
    p.pat(_g("VSAOI"), p.base, pat, org="vid")
    p.pat(_g("Uzņēmējdarbības riska nodeva"), montant=D("0.36"), org="vid")
    abattements = ((o.minimums or ZERO) + 250 * p.enfants + (o.atvieglojumi or ZERO)) if o.gramatina else ZERO
    p.imposable = max(p.base - vsaoi - abattements, ZERO)
    bas = min(p.imposable, SEUIL_33)
    p.impot(_g("IIN"), bas * D("0.255"), bas, "25.5")
    p.impot(_g("IIN (taux supérieur)"), (p.imposable - bas) * D("0.33"), p.imposable - bas, 33)
