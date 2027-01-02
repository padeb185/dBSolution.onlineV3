# -*- coding: utf-8 -*-
"""
Luxembourg — paie 2027.

Sources (consultées le 2 janvier 2027) :
  • salaire social minimum 2 876,60 € par mois au 1er janvier 2027 (loi votée le 8 décembre 2026, + 3,8 %), plafond
    cotisable 5 × SSM = 14 383,01 € — infid-advisory.com, letzbusiness.lu ;
  • assurance maladie 5,85 % en 2027 (2,925 % salarié, 2,925 % employeur) + 0,25 % prestations en espèces de chaque
    côté, pension 8,5 % de chaque côté — lessentiel.lu, letzbusiness.lu, luxembourgeconomy.com (3,175 %) ;
  • dépendance 1,4 % sans plafond, après abattement de ¼ du SSM ; accident 0,65 % × facteur bonus-malus ; santé au
    travail 0,14 % ; Mutualité des employeurs 0,23 / 0,95 / 1,56 / 2,66 % (taux 2026) — esst.lu, kymora.io ;
  • barème 2027 (22 tranches, 0 % jusqu'à 13 565 €), classe 1a (référence 81 390 €), classe 2, Fonds pour l'emploi
    7 % / 9 % — financialservices.lu ;
  • crédits : CIS 600 € par an, CI-CO2 240 € (loi budgétaire 2027, olistone.eu), CISSM 179 € par mois puis 200 € au
    1er juillet 2027 — infid-advisory.com.
Contrôle : 2 876,60 € brut en classe 1 → net 2 597,76 € (financialservices.lu) ; 4 000 € → env. 3 149 € (luxsearch.eu).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, multiple, plafonner

CODE, ANNEE = "LU", 2027
HEURES_MOIS_TEMPS_PLEIN = "173"
SSM = D("2876.60")
MINIMUM_HORAIRE = "16.63"
CONGES = "26"
PLAFOND = D("14383.01") * 12

TRANCHES = [  # (limite supérieure, taux %, déduction) — impôt = revenu × taux − déduction
    (13565, 0, "0"), (15830, 8, "1085.20"), (18095, 9, "1243.50"), (20360, 10, "1424.45"), (22625, 11, "1628.05"),
    (24890, 12, "1854.30"), (27245, 14, "2352.10"), (29600, 16, "2897.00"), (31955, 18, "3489.00"),
    (34310, 20, "4128.10"), (36665, 22, "4814.30"), (39020, 24, "5547.60"), (41375, 26, "6328.00"),
    (43730, 28, "7155.50"), (46085, 30, "8030.10"), (48440, 32, "8951.80"), (50795, 34, "9920.60"),
    (53150, 36, "10936.50"), (55505, 38, "11999.50"), (120449, 39, "12554.55"), (180626, 40, "13759.04"),
    (240803, 41, "15565.30"), (None, 42, "17973.33"),
]
REF_1A, SEUIL_1A, FIN_39 = D("81390"), D("53146"), D("120449")
MUTUALITE = {"1": "0.23", "2": "0.95", "3": "1.56", "4": "2.66"}

OPTIONS = [
    Option("classe", _("Classe d'impôt (fiche de retenue)"), "choix", "1", [("1", "1"), ("1a", "1a"), ("2", "2")]),
    Option("taux_fiche", _("Taux inscrit sur la fiche de retenue (%, sinon vide)"), "decimal", None,
           aide=_("Conjoints imposés au taux commun et non-résidents : le taux de la fiche remplace le barème.")),
    Option("deductions", _("Déductions inscrites sur la fiche de retenue (par mois)"), "decimal", "0"),
    Option("facteur_accident", _("Facteur bonus-malus de l'assurance accident"), "choix", "1.0",
           [("0.85", "0,85"), ("1.0", "1,0"), ("1.1", "1,1"), ("1.3", "1,3"), ("1.5", "1,5")]),
    Option("mutualite", _("Classe de la Mutualité des employeurs"), "choix", "1",
           [("1", "1 (0,23 %)"), ("2", "2 (0,95 %)"), ("3", "3 (1,56 %)"), ("4", "4 (2,66 %)")]),
    Option("stm", _("Affilié au Service de santé au travail multisectoriel (0,14 %)"), "bool", True),
]

REGLES = {
    "libelle_impot": _("Retenue d'impôt sur les salaires"),
    "libelle_cotisations": _("Cotisations sociales (CCSS)"),
    "libelle_cotisations_patronales": _("Cotisations patronales (CCSS)"),
    "impot": (_("Retenue d'impôt sur les salaires (ACD)"),
              _("Déclaration et versement au plus tard le 10 du mois suivant (trimestriels ou annuels pour les "
                "petits montants)."), "j10_mois_suivant", "mois"),
    "social": (_("Cotisations sociales (CCSS)"),
               _("Salaires déclarés au plus tard le 10 du mois suivant ; facture du CCSS payable dans les dix jours "
                 "de sa réception."), "fin_mois_suivant", "mois"),
    "conseil": _("fiduciaire"),
    "note": _("Paie luxembourgeoise 2027 : cotisations CCSS, retenue d'impôt selon la classe 1, 1a ou 2, crédits "
              "d'impôt (CIS, CI-CO2, CISSM). Exonération des heures supplémentaires et chèques-repas non calculés."),
}


def impot_classe1(revenu):
    for limite, taux, deduction in TRANCHES:
        if limite is None or revenu <= limite:
            return max(revenu * taux / 100 - D(deduction), ZERO)


def _classe1a(revenu):
    def ajuste(r):
        return impot_classe1(max(r - max(REF_1A - r, ZERO) / 4, ZERO))
    if revenu <= SEUIL_1A:
        return ajuste(revenu)
    impot = ajuste(SEUIL_1A) + (min(revenu, FIN_39) - SEUIL_1A) * D("0.39")      # marge plafonnée à 39 %
    if revenu > FIN_39:
        impot += impot_classe1(revenu) - impot_classe1(FIN_39)
    return impot


def impot_annuel(revenu, classe):
    """(impôt, majoration pour le Fonds pour l'emploi)."""
    f = {"1": impot_classe1, "1a": _classe1a, "2": lambda r: 2 * impot_classe1(r / 2)}[classe]
    impot, seuil = f(revenu), D("300000") if classe == "2" else D("150000")
    if revenu <= seuil:
        return impot, impot * D("0.07")
    bas = f(seuil)
    return impot, bas * D("0.07") + (impot - bas) * D("0.09")


def credit_salarie(brut_an):
    """(CIS, CI-CO2) annuels."""
    if brut_an < 936 or brut_an >= 80000:
        return ZERO, ZERO
    if brut_an <= 11265:
        return 300 + (brut_an - 936) * D("0.029"), D("240")
    if brut_an <= 40000:
        return D("600"), D("240")
    return 600 - (brut_an - 40000) * D("0.015"), 240 - (brut_an - 40000) * D("0.006")


def credit_ssm(brut_mois, fraction, mois):
    """CISSM du mois, calculé sur le salaire ramené à un temps plein."""
    plein, montant = brut_mois / (fraction or 1), D("200") if mois >= 7 else D("179")
    if plein < 1800 or plein >= 3600:
        return ZERO
    if plein > 3000:
        montant = montant / 600 * (3600 - plein)
    return montant * min(fraction, D("1"))


def calculer(p):
    o = p.o
    a = plafonner(p.mensuel, p.prime, PLAFOND)
    soins = p.sal(_g("Assurance maladie – soins de santé"), a, "2.925", org="ccss")
    especes = p.sal(_g("Assurance maladie – prestations en espèces"), a, "0.25", org="ccss")
    pension = p.sal(_g("Assurance pension"), a, "8.5", org="ccss")
    abattement = SSM / 4 * min(p.fraction, D("1"))
    p.sal(_g("Assurance dépendance"), max(p.base - abattement, ZERO), "1.4", org="ccss")

    p.pat(_g("Assurance maladie"), a, "3.175", org="ccss")
    p.pat(_g("Assurance pension"), a, "8.5", org="ccss")
    p.pat(_g("Assurance accident"), a, D("0.65") * D(o.facteur_accident), org="ccss")
    p.pat(_g("Mutualité des employeurs"), a, MUTUALITE[o.mutualite], org="ccss")
    if o.stm:
        p.pat(_g("Santé au travail"), a, "0.14", org="ccss")

    # Impôt : l'assurance dépendance n'est pas déductible ; forfaits mensuels 45 € (frais d'obtention) et 40 €
    p.imposable = p.base - soins - especes - pension - (o.deductions or ZERO)
    part = (p.mensuel / p.base) if p.base else D("1")
    deductibles = soins + especes + pension
    mensuel = p.mensuel - deductibles * part - (o.deductions or ZERO) - 85
    prime = p.prime - deductibles * (1 - part)
    if o.taux_fiche is not None:
        p.impot(_g("Retenue d'impôt (taux de la fiche)"), max(p.imposable, ZERO) * o.taux_fiche / 100,
                p.imposable, o.taux_fiche)
    else:
        annuel = multiple(max(mensuel, ZERO), 5) * 12
        impot, fonds = impot_annuel(annuel, o.classe)
        impot, fonds = multiple(impot / 12, "0.10"), multiple(multiple(impot / 12, "0.10") * fonds / impot, "0.10") if impot else ZERO
        if p.prime:
            i0, f0 = impot_annuel(multiple(max(mensuel, ZERO) * 12, 50), o.classe)
            i1, f1 = impot_annuel(multiple(max(mensuel, ZERO) * 12 + prime, 50), o.classe)
            impot, fonds = impot + i1 - i0, fonds + f1 - f0
        p.impot(_g("Retenue d'impôt (classe %(c)s)") % {"c": o.classe}, impot, p.imposable)
        p.impot(_g("Contribution au Fonds pour l'emploi"), fonds)
    cis, co2 = credit_salarie(p.mensuel * 12)
    p.impot(_g("Crédit d'impôt salarié (CIS)"), -cis / 12)
    p.impot(_g("Crédit d'impôt CO2 (CI-CO2)"), -co2 / 12)
    p.impot(_g("Crédit d'impôt salaire social minimum (CISSM)"), -credit_ssm(p.mensuel, p.fraction, p.mois))
