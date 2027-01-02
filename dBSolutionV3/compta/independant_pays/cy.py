# -*- coding: utf-8 -*-
"""
Chypre — travailleur indépendant (αυτοτελώς εργαζόμενος).

Sources (consultées le 2 janvier 2027) :
  • impôt 2027 de 0 à 35 % (22 000 € exonérés), assurance sociale 16,6 %, plafond 1 404 € par semaine, GeSY 4 % jusqu'à 180 000 €,
    cotisations déductibles jusqu'à un cinquième du revenu imposable — dilosi.tax ;
  • assiette : minimum de la catégorie professionnelle (350,88 € à 1 040,94 € par semaine en 2027), ressources humaines 0,5 % — dilosi.tax ;
    coefficients des catégories — eufreelancertools.com (table SIS 2026) ; la base hebdomadaire de 2027 (233,92 €) est déduite des minimums publiés.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "CY"
REGIME = _("Αυτοτελώς εργαζόμενος (indépendant)")
LIVRES = _("Livres et pièces justificatives tenus à jour ; audit ou revue des comptes au-delà de 120 000 € de recettes.")
SOURCES = [
    ("Dilosi – Cyprus tax rates 2025, 2026, 2027", "https://dilosi.tax/rates/"),
    ("Dilosi – Self-employed in Cyprus", "https://dilosi.tax/guides/self-employed/"),
    ("EU Freelancer Tools – catégories", "https://eufreelancertools.com/guides/cyprus-social-insurance-self-employed-2026/"),
]
SEMAINES = 52

BAREMES = {2027: [
    Param("base_hebdo", _("Base hebdomadaire de l'assurance sociale"), "233.92", "montant"),
    Param("max_hebdo", _("Plafond hebdomadaire"), "1404", "montant"),
    Param("si", _("Assurance sociale"), "16.6", "%"),
    Param("gesy", _("GeSY (santé)"), "4", "%"),
    Param("gesy_max", _("GeSY – plafond annuel"), "180000", "montant"),
    Param("hrda", _("Développement des ressources humaines"), "0.5", "%"),
    Param("t0", _("Impôt – tranche exonérée jusqu'à"), "22000", "montant"),
    Param("t1", _("Limite de la tranche à 20 %"), "32000", "montant"),
    Param("t2", _("Limite de la tranche à 25 %"), "42000", "montant"),
    Param("t3", _("Limite de la tranche à 30 % (35 % au-delà)"), "72000", "montant"),
    Param("deduction", _("Cotisations déductibles – part maximale du revenu"), "20", "%"),
]}

OPTIONS = [
    Option("categorie", _("Catégorie professionnelle"), "choix", "2.20", [
        ("1.50", _("Agriculteurs, pêcheurs, vendeurs de rue")),
        ("1.65", _("Bouchers, boulangers, pâtissiers")),
        ("2.05", _("Commerçants, coiffeurs, esthéticiennes, nettoyage")),
        ("2.15", _("Conducteurs, techniciens, employés ; enseignants jusqu'à 10 ans")),
        ("2.20", _("Professions libérales jusqu'à 10 ans, informatique, non classés")),
        ("2.70", _("Construction")),
        ("4.30", _("Enseignants au-delà de 10 ans")),
        ("4.45", _("Professions libérales au-delà de 10 ans, dirigeants, grossistes, agents immobiliers"))]),
    Option("revenu_assure", _("Revenu assuré par semaine"), "decimal", None, aide=_("Vide : minimum de la catégorie.")),
]


def seuil(b, o):
    return None


def estimer(res, o, b, annee, devise):
    c = Calcul()
    benefice = res["benefice"]
    avant = max(benefice, ZERO)
    s = c.section(_g("Cotisations sociales"))
    hebdo = d(o["revenu_assure"]) if o["revenu_assure"] is not None else q(b.n("base_hebdo") * d(o["categorie"]))
    hebdo = min(hebdo, b.n("max_hebdo"))
    assure = hebdo * SEMAINES
    c.ligne(s, _g("Revenu assuré (52 × %(m)s)") % {"m": mt(hebdo, devise)}, assure)
    si = q(assure * b.n("si") / 100)
    c.ligne(s, _g("Assurance sociale (%(t)s %%)") % {"t": pct(b.si)}, si)
    base_g = min(max(assure, avant), b.n("gesy_max"))
    gesy = q(base_g * b.n("gesy") / 100)
    c.ligne(s, _g("GeSY (%(t)s %% de %(m)s)") % {"t": pct(b.gesy), "m": mt(base_g, devise)}, gesy)
    hrda = q(assure * b.n("hrda") / 100)
    c.ligne(s, _g("Ressources humaines (%(t)s %%)") % {"t": pct(b.hrda)}, hrda)
    cot = si + gesy + hrda
    c.ligne(s, _g("Total des cotisations"), cot, gras=True)

    s = c.section(_g("Impôt sur le revenu"))
    c.ligne(s, _g("Bénéfice"), avant)
    ded = min(si + gesy, q(avant * b.n("deduction") / 100))
    c.ligne(s, _g("Assurance sociale et GeSY déductibles (maximum %(t)s %% du bénéfice)") % {"t": pct(b.deduction)}, ded, signe="−")
    imposable = avant - ded
    c.ligne(s, _g("Revenu imposable"), imposable, gras=True)
    impot = bareme(imposable, [(b.t0, 0), (b.t1, 20), (b.t2, 25), (b.t3, 30), (None, 35)])
    c.ligne(s, _g("Impôt (0 à 35 %)"), impot, gras=True)
    if avant < assure:
        c.a_verifier.append(_g("Bénéfice inférieur au revenu assuré : vous pouvez demander à cotiser sur le revenu réel (formulaire ΥΚΑ 1-017)."))
    c.notes.append(_g("La limite d'un cinquième est appliquée ici au bénéfice avant cotisations. Non calculés : abattements familiaux et liés au logement, assurance-vie, "
                      "autres revenus."))
    return {"calcul": c, "cotisations": cot, "impot": impot, "net": q(benefice - cot - impot), "base": avant, "base_libelle": _g("Bénéfice")}
