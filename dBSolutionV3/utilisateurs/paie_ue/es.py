# -*- coding: utf-8 -*-
"""
Espagne — paie 2027 (Régimen General).

Sources (consultées le 2 janvier 2027) :
  • base maximale 5 341,20 € et minimale 1 500,30 € par mois, MEI 1 % (0,83 / 0,17), contingences communes 23,60 /
    4,70 %, chômage 5,50 / 1,55 % (temporaire 6,70 / 1,60 %), FOGASA 0,20 %, formation 0,60 / 0,10 %, solidarité
    1,38 / 1,50 / 1,75 % — edisa.com, calculadoralaboral.es, berenguerassessors.com, guiafiscal.es (projet d'arrêté de
    cotisation : à confirmer à la publication au BOE) ;
  • accidents du travail : CNAE 9531, réparation de véhicules à moteur, 4,45 % ; bureau 1,50 % — gestoriapastor.org ;
  • salaire minimum 1 286 € × 14 (Real Decreto 1013/2026) ; rebaisse de retenue 1 033,58 € (RDL 38/2026) —
    autonomospymes.com ; algorithme de retenue — sede.agenciatributaria.gob.es (ALGORITMO_2027), numio.es.
Contrôle : 20 000 € par an → 7,03 % ; 30 000 € → 16,41 % (14,79 % avec deux enfants) ; 18 004 € → 0 % (numio.es).
"""
from decimal import ROUND_DOWN

from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import D, Option, ZERO, bareme, r2

CODE, ANNEE = "ES", 2027
HEURES_MOIS_TEMPS_PLEIN = "173.33"
MINIMUM_HORAIRE = "7.42"                 # 1 286 € par mois, en 14 payes
CONGES = "22"
BASE_MAX, BASE_MIN = D("5341.20"), D("1500.30")
ESCALA = [(12450, 19), (20200, 24), (35200, 30), (60000, 37), (300000, 45), (None, 47)]
# art. 81 RIRPF : rémunération sans retenue, par situation et nombre d'enfants (0, 1, 2 et plus)
LIMITES = {"1": (ZERO, D("17644"), D("18694")), "2": (D("17197"), D("18130"), D("19262")),
           "3": (D("15876"), D("16342"), D("16867"))}
SOLIDARITE = [(D("0.10"), D("1.15"), D("0.23")), (D("0.50"), D("1.25"), D("0.25")), (None, D("1.46"), D("0.29"))]

OPTIONS = [
    Option("pagas", _("Nombre de payes par an"), "choix", "14",
           [("14", _("14 (deux pagas extras)")), ("12", _("12 (payes extras comprises)"))]),
    Option("contrat", _("Contrat"), "choix", "indefinido",
           [("indefinido", _("À durée indéterminée")), ("temporal", _("Temporaire"))]),
    Option("taux_at", _("Accidents du travail (%, tarif CNAE)"), "decimal", "4.45",
           aide=_("4,45 % réparation de véhicules (CNAE 9531) ; 1,50 % personnel de bureau.")),
    Option("situation", _("Situation familiale (modèle 145)"), "choix", "3",
           [("3", _("3 – autres cas")), ("1", _("1 – seul avec enfants à charge")),
            ("2", _("2 – conjoint avec moins de 1 500 € de revenus"))]),
    Option("enfants_3ans", _("Dont enfants de moins de 3 ans"), "entier", 0),
    Option("taux_voluntario", _("Taux de retenue demandé par le salarié (%, s'il est plus élevé)"), "decimal", None),
]

REGLES = {
    "libelle_impot": _("Retención IRPF"),
    "libelle_cotisations": _("Seguridad Social (trabajador)"),
    "libelle_cotisations_patronales": _("Seguridad Social (empresa)"),
    "impot": (_("Retenciones IRPF (AEAT, modelo 111)"),
              _("Modelo 111 trimestriel : au plus tard le 20 du mois qui suit le trimestre (mensuel pour les grandes "
                "entreprises)."), "trimestre_j20", "trimestre"),
    "social": (_("Seguridad Social (TGSS, sistema RED)"),
               _("Cotisations du mois payables au plus tard le dernier jour du mois suivant."),
               "fin_mois_suivant", "mois"),
    "conseil": _("gestoría"),
    "note": _("Paie espagnole 2027 : cotisations du Régimen General (bases du projet d'arrêté), MEI, solidarité et "
              "retenue IRPF selon l'algorithme de l'AEAT. Supplément de cotisation des heures extraordinaires, "
              "Navarre et Pays basque non gérés."),
}


def reduction_travail(rendement):
    if rendement <= 14852:
        return D("7302")
    if rendement <= D("17673.52"):
        return 7302 - (rendement - 14852) * D("1.75")
    if rendement <= D("19747.50"):
        return D("2364.34") - (rendement - D("17673.52")) * D("1.14")
    return ZERO


def minimum_familial(enfants, moins_3, situation):
    montant = sum([D("2400"), D("2700"), D("4000")][:enfants], ZERO) + max(enfants - 3, 0) * D("4500")
    montant += min(moins_3, enfants) * D("2800")
    return 5550 + (montant if situation == "1" else montant / 2)       # partagé entre les parents, sauf situation 1


def taux_retenue(annuel, cotisations, enfants=0, moins_3=0, situation="3", temporaire=False):
    """Type de retenue (algorithme AEAT), tronqué à deux décimales."""
    limite = LIMITES[situation][min(enfants, 2)]
    if annuel <= 0 or (limite and annuel <= limite):
        return ZERO
    rendement = annuel - cotisations
    base = max(rendement - 2000 - reduction_travail(rendement) - (600 if enfants > 2 else 0), ZERO)
    minimum = minimum_familial(enfants, moins_3, situation)
    cuota = max(bareme(base, ESCALA) - bareme(min(minimum, base), ESCALA), ZERO)
    if annuel < D("23171.89"):
        cuota -= D("1033.58") - max(annuel - 18004, ZERO) * D("0.2")
    if annuel <= 35200:
        cuota = min(cuota, (annuel - limite) * D("0.43"))
    taux = (max(cuota, ZERO) / annuel * 100).quantize(D("0.01"), rounding=ROUND_DOWN)
    return max(taux, D("2")) if temporaire else taux


def calculer(p):
    o = p.o
    pagas = int(o.pagas)
    temporaire = o.contrat == "temporal"
    # Base mensuelle : pagas extras proratisées (la paga extra versée n'est pas cotisée une seconde fois)
    reelle = p.salaire * pagas / 12 + p.atn + (p.prime if pagas == 12 else ZERO)
    base = r2(min(max(reelle, BASE_MIN * min(p.fraction, D("1"))), BASE_MAX))
    cot = p.sal(_g("Contingencias comunes"), base, "4.70", org="tgss")
    cot += p.sal(_g("MEI"), base, "0.17", org="tgss")
    p.pat(_g("Contingencias comunes"), base, "23.60", org="tgss")
    p.pat(_g("MEI"), base, "0.83", org="tgss")
    if not p.dirigeant:                  # administrateur assimilé : ni chômage ni FOGASA
        cot += p.sal(_g("Desempleo"), base, "1.60" if temporaire else "1.55", org="tgss")
        p.pat(_g("Desempleo"), base, "6.70" if temporaire else "5.50", org="tgss")
        p.pat(_g("FOGASA"), base, "0.20", org="tgss")
    cot += p.sal(_g("Formación profesional"), base, "0.10", org="tgss")
    p.pat(_g("Formación profesional"), base, "0.60", org="tgss")
    p.pat(_g("Accidentes de trabajo (AT/EP)"), base, o.taux_at, org="tgss")
    exces, bas = reelle - BASE_MAX, ZERO
    for limite, pat, sal in SOLIDARITE:
        haut = exces if limite is None else min(exces, BASE_MAX * limite)
        if haut > bas:
            cot += p.sal(_g("Cotización de solidaridad"), haut - bas, sal, org="tgss")
            p.pat(_g("Cotización de solidaridad"), haut - bas, pat, org="tgss")
            bas = haut
    annuel = p.salaire * pagas + p.atn * 12 + (p.prime if pagas == 12 else ZERO)
    taux = taux_retenue(annuel, cot * 12, p.enfants, o.enfants_3ans, o.situation, temporaire)
    taux = max(taux, o.taux_voluntario or ZERO)
    p.imposable = p.base
    p.impot(_g("Retención IRPF"), p.base * taux / 100, p.base, taux)
