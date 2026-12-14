# -*- coding: utf-8 -*-
"""
Luxembourg — indépendant (commerçant, artisan, profession libérale), personne physique.

Sources (consultées en décembre 2026) :
  • CCSS, « Avis aux non-salariés – taux de cotisation au 01.01.2026 » (13 mars 2026) : maladie 5,60 %, majoration
    prestations en espèces 0,50 %, pension 17,00 %, dépendance 1,40 %, accident 0,65 % (× facteur bonus-malus),
    Mutualité des employeurs 0,23 / 0,95 / 1,56 / 2,66 % ; minimum cotisable 2 703,74 € (SSM), maximum 5 × SSM ;
  • salaire social minimum porté à 2 771,33 € au 1er juin 2026 (indexation) — pixie.lu, luxtoday.lu ;
  • abattement dépendance : ¼ du SSM par mois — CCSS, avis aux employeurs du 16 janvier 2026 ;
  • barème de l'impôt sur le revenu à partir de l'année d'imposition 2025 (23 tranches, 0 % à 42 %) —
    impotsdirects.public.lu ; contribution au Fonds pour l'emploi 7 % (9 % au-delà de 150 000 €, 300 000 € en
    classe 2) — luxtoday.lu.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "LU"
REGIME = _("Indépendant – comptabilité simplifiée (recettes et dépenses)")
LIVRES = _("Livre des recettes et des dépenses, inventaire des biens d'investissement (amortissements) ; "
           "commerçants : livres prévus par le Code de commerce. Bénéfice déclaré à l'impôt sur le revenu "
           "(formulaire 100) ; pièces à conserver dix ans.")
SOURCES = [
    ("CCSS – Taux de cotisation des non-salariés au 01.01.2026", "https://ccss.public.lu/dam-assets/publications/2026/ccss-20260313-avis-60-fr-de.pdf"),
    ("ACD – Tarif de base de l'impôt sur le revenu", "https://impotsdirects.public.lu/fr/az/t/tarif_pers.html"),
    ("CCSS – Paramètres sociaux", "https://ccss.public.lu/fr/parametres-sociaux.html"),
]

TRANCHES = [(13230, 0), (15435, 8), (17640, 9), (19845, 10), (22050, 11), (24255, 12), (26550, 14), (28845, 16),
            (31140, 18), (33435, 20), (35730, 22), (38025, 24), (40320, 26), (42615, 28), (44910, 30), (47205, 32),
            (49500, 34), (51795, 36), (54090, 38), (117450, 39), (176160, 40), (234870, 41), (None, 42)]

BAREMES = {2026: [
    Param("maladie", _("Assurance maladie-maternité"), "5.60", "%"),
    Param("especes", _("Majoration pour prestations en espèces"), "0.50", "%"),
    Param("pension", _("Assurance pension"), "17.00", "%"),
    Param("dependance", _("Assurance dépendance"), "1.40", "%"),
    Param("accident", _("Assurance accident (taux de base)"), "0.65", "%"),
    Param("mutualite_1", _("Mutualité des employeurs – classe 1"), "0.23", "%"),
    Param("mutualite_2", _("Mutualité des employeurs – classe 2"), "0.95", "%"),
    Param("mutualite_3", _("Mutualité des employeurs – classe 3"), "1.56", "%"),
    Param("mutualite_4", _("Mutualité des employeurs – classe 4"), "2.66", "%"),
    Param("ssm_1", _("Salaire social minimum (janvier à mai)"), "2703.74", "montant"),
    Param("ssm_2", _("Salaire social minimum (juin à décembre)"), "2771.33", "montant"),
    Param("mois_ssm_1", _("Nombre de mois au premier SSM"), "5"),
    Param("fonds_emploi", _("Contribution au Fonds pour l'emploi"), "7", "%"),
    Param("fonds_emploi_haut", _("Contribution au Fonds pour l'emploi (tranche haute)"), "9", "%"),
    Param("fonds_emploi_seuil", _("Seuil de la tranche haute (classe 1)"), "150000", "montant"),
] + [Param(f"t{i}", _("Fin de tranche %(n)s") % {"n": i + 1}, str(p), "montant")
     for i, (p, _t) in enumerate(TRANCHES) if p is not None]}

OPTIONS = [
    Option("classe", _("Classe d'impôt"), "choix", "1", [("1", _("Classe 1")), ("2", _("Classe 2 (couple imposé collectivement)"))]),
    Option("conjoint", _("Revenu imposable du conjoint (classe 2)"), "decimal", "0"),
    Option("facteur_accident", _("Facteur bonus-malus de l'assurance accident"), "choix", "1.0",
           [("0.85", "0,85"), ("1.0", "1,0"), ("1.1", "1,1"), ("1.3", "1,3"), ("1.5", "1,5")]),
    Option("mutualite", _("Classe de la Mutualité des employeurs (si affilié)"), "choix", "0",
           [("0", _("Non affilié")), ("1", "1"), ("2", "2"), ("3", "3"), ("4", "4")]),
]


def seuil(b, o):
    return None


def _impot(revenu, b):
    tranches = [(b.n(f"t{i}") if p is not None else None, t) for i, (p, t) in enumerate(TRANCHES)]
    return bareme(revenu, tranches)


def estimer(res, o, b, annee, devise):
    c = Calcul()
    benef = res["benefice"]
    m1 = int(d(b.mois_ssm_1))
    ssm_an = b.n("ssm_1") * m1 + b.n("ssm_2") * (12 - m1)
    mini, maxi = q(ssm_an), q(ssm_an * 5)
    s = c.section(_g("Cotisations sociales (CCSS)"))
    assiette = min(max(benef, mini), maxi)
    c.ligne(s, _g("Assiette cotisable (minimum 1 SSM %(m)s, maximum 5 SSM %(x)s)") % {"m": mt(mini, devise), "x": mt(maxi, devise)}, assiette)
    taux_acc = b.n("accident") * d(o["facteur_accident"] or 1)
    lignes = [(_g("Assurance maladie-maternité"), b.n("maladie")),
              (_g("Majoration pour prestations en espèces"), b.n("especes")),
              (_g("Assurance pension"), b.n("pension")),
              (_g("Assurance accident"), taux_acc)]
    if o["mutualite"] and o["mutualite"] != "0":
        lignes.append((_g("Mutualité des employeurs"), b.n("mutualite_" + o["mutualite"])))
    social = ZERO
    for lib, t in lignes:
        v = q(assiette * t / 100)
        social += v
        c.ligne(s, f"{lib} ({pct(t)} %)", v)
    abatt = q(ssm_an / 4)
    dep = q(max(benef - abatt, ZERO) * b.n("dependance") / 100)
    c.ligne(s, _g("Assurance dépendance (%(t)s %% du revenu sans plafond, après abattement de %(a)s)") % {"t": pct(b.dependance), "a": mt(abatt, devise)}, dep)
    social += dep
    c.ligne(s, _g("Total des cotisations sociales"), social, gras=True)

    s = c.section(_g("Impôt sur le revenu"))
    revenu = max(benef - social, ZERO)
    c.ligne(s, _g("Bénéfice"), benef)
    c.ligne(s, _g("Cotisations sociales déductibles"), social, signe="−")
    c.ligne(s, _g("Revenu imposable de l'activité"), revenu, gras=True)
    classe2 = o["classe"] == "2"
    total = revenu + (d(o["conjoint"]) if classe2 else ZERO)
    impot = _impot(total / 2, b) * 2 if classe2 else _impot(total, b)
    c.ligne(s, _g("Impôt selon le barème (classe %(c)s)") % {"c": o["classe"]}, impot)
    seuil_fe = b.n("fonds_emploi_seuil") * (2 if classe2 else 1)
    if total <= seuil_fe:
        fe = q(impot * b.n("fonds_emploi") / 100)
    else:
        impot_seuil = _impot(seuil_fe / 2, b) * 2 if classe2 else _impot(seuil_fe, b)
        fe = q(impot_seuil * b.n("fonds_emploi") / 100 + (impot - impot_seuil) * b.n("fonds_emploi_haut") / 100)
    c.ligne(s, _g("Contribution au Fonds pour l'emploi"), fe)
    impot_tot = impot + fe
    if classe2 and total > 0:
        part = q(impot_tot * revenu / total)
        c.ligne(s, _g("Impôt du ménage"), impot_tot)
        c.ligne(s, _g("Part de l'impôt due à l'activité (au prorata)"), part, gras=True)
    else:
        part = q(impot_tot)
        c.ligne(s, _g("Impôt total"), part, gras=True)
    c.notes.append(_g("Non calculés : classe 1a, crédit d'impôt pour indépendants (CII), abattements et dépenses "
                      "spéciales autres que les cotisations sociales, bonifications pour enfants."))
    c.notes.append(_g("Les cotisations sont d'abord calculées sur un revenu provisoire puis régularisées sur le "
                      "revenu définitif communiqué par l'administration des contributions."))
    return {"calcul": c, "cotisations": social, "impot": part, "net": q(benef - social - part), "base": benef,
            "base_libelle": _g("Bénéfice")}
