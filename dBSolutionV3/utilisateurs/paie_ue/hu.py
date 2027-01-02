# -*- coding: utf-8 -*-
"""
Hongrie — paie 2027 (munkaviszony, montants en HUF).

Sources (consultées le 2 janvier 2027) :
  • minimálbér 347 000 Ft (1 995 Ft par heure), garantált bérminimum 396 000 Ft (2 276 Ft) — berkalkulator.com ;
  • szja 15 %, tb-járulék 18,5 %, szocho 13 % ; adójóváírás : 6 % du salaire jusqu'au minimálbér, dégressif jusqu'à
    694 000 Ft — szamolunk.hu, adozona.hu, allaskisokos.hu ;
  • családi kedvezmény : 20 000 Ft (un enfant), 40 000 Ft par enfant (deux), 66 000 Ft par enfant (trois et plus) —
    megaport.hu ; exonération des moins de 25 ans jusqu'à 115 242 Ft par mois — berszoft.hu.
Contrôle : 347 000 Ft → net 251 575 Ft ; 500 000 Ft → 344 140 Ft ; 500 000 Ft et deux enfants → 412 498 Ft ou plus.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, multiple

CODE, ANNEE = "HU", 2027
HEURES_MOIS_TEMPS_PLEIN = "174"
MINIMUM_HORAIRE = "1995"
CONGES = "20"                            # jours de base, plus selon l'âge et les enfants
MINIMALBER = D("347000")

OPTIONS = [
    Option("jovairas", _("Adójóváírás demandé (déclaration du salarié)"), "bool", True),
    Option("enfants_partages", _("Part du családi kedvezmény prise par ce salarié (%)"), "decimal", "100"),
    Option("moins_25", _("Moins de 25 ans (exonération d'szja)"), "bool", False),
    Option("autres", _("Autres réductions d'szja (mères, premier mariage, handicap, par mois)"), "decimal", "0"),
    Option("szocho_reduit", _("Szocho à payer par l'employeur (%)"), "decimal", "13",
           aide=_("13 % ; plus faible avec un avantage à l'embauche.")),
]

REGLES = {
    "libelle_impot": _("Személyi jövedelemadó (szja)"),
    "libelle_cotisations": _("Társadalombiztosítási járulék (tb)"),
    "libelle_cotisations_patronales": _("Szociális hozzájárulási adó (szocho)"),
    "impot": (_("Szja (NAV)"), _("Déclaration 08 et paiement au plus tard le 12 du mois suivant."), "j12_mois_suivant", "mois"),
    "social": (_("Tb-járulék et szocho (NAV)"), _("Déclaration 08 et paiement au plus tard le 12 du mois suivant."),
               "j12_mois_suivant", "mois"),
    "conseil": _("könyvelő"),
    "note": _("Paie hongroise 2027 en HUF : szja avec l'adójóváírás, tb-járulék, szocho et családi kedvezmény. Le "
              "garantált bérminimum (2 276 Ft par heure) s'applique aux emplois qualifiés : vérifiez le taux horaire."),
}


def adojovairas(salaire):
    """6 % jusqu'au minimálbér, puis dégressif jusqu'à deux fois ce montant."""
    return max(min(salaire, 2 * MINIMALBER - salaire), ZERO) * D("0.06")


def familial(enfants):
    return ZERO if not enfants else D("20000") if enfants == 1 else D("40000") * 2 if enfants == 2 else D("66000") * enfants


def calculer(p):
    o = p.o
    f = lambda x: multiple(x, 1, "proche")      # noqa: E731
    p.imposable = p.base
    szja = f(p.base * D("0.15"))
    reste = szja
    lignes = []
    if o.moins_25:
        lignes.append((_g("Exonération des moins de 25 ans"), D("115242")))
    lignes.append((_g("Autres réductions d'szja"), o.autres or ZERO))
    lignes.append((_g("Családi kedvezmény"), f(familial(p.enfants) * (o.enfants_partages or ZERO) / 100)))
    p.impot(_g("Szja"), szja, p.base, 15)
    non_impute = ZERO
    if o.jovairas:                       # l'adójóváírás réduit d'abord l'impôt calculé
        v = min(f(adojovairas(p.brut)), reste)
        reste -= v
        p.impot(_g("Adójóváírás"), -v)
    for libelle, montant in lignes:
        v = min(montant, reste)
        reste -= v
        p.impot(libelle, -v)
        non_impute = montant - v         # seul le családi kedvezmény (dernier) passe sur la tb
    tb = f(p.base * D("0.185"))
    p.sal(_g("Tb-járulék"), p.base, "18.5", tb, org="nav")
    if p.enfants and non_impute:
        p.sal(_g("Családi járulékkedvezmény"), montant=-min(non_impute, tb), org="nav")
    p.pat(_g("Szocho"), p.base, o.szocho_reduit, f(p.base * (o.szocho_reduit or ZERO) / 100), org="nav")
