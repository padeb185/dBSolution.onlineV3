# -*- coding: utf-8 -*-
"""
Grèce — ελεύθερος επαγγελματίας / ατομική επιχείρηση : livres simplifiés (απλογραφικά βιβλία).

Sources (consultées en décembre 2026) :
  • barème 2026 (loi 5246/2025) : 9 % jusqu'à 10 000 €, 20 % jusqu'à 20 000 €, 26 % jusqu'à 30 000 €, 34 % jusqu'à
    40 000 €, 39 % jusqu'à 60 000 €, 44 % au-delà ; taux réduits avec enfants à charge sur les tranches de
    10 000 à 30 000 € (18 / 16 / 9 % et 24 / 22 / 20 % pour 1 / 2 / 3 enfants) ; jeunes : 0 % jusqu'à 20 000 € avant
    25 ans, 9 % de 10 000 à 20 000 € de 26 à 30 ans — KPMG Greece (20/11/2025), aaptaxlaw.com, jobbers.io ;
  • cotisations EFKA 2026 des indépendants (montants mensuels des 6 catégories et de la catégorie spéciale) —
    PwC Greece, Legal flash, février 2026 ;
  • revenu minimum présumé (ελάχιστο τεκμαρτό εισόδημα, ν. 5073/2023, modifié par ν. 5355/2026 à partir des revenus
    2026) : non applicable les trois premières années d'activité ; montant calculé par l'AADE, saisi en option ;
  • προκαταβολή de 55 % de l'impôt (50 % à partir de l'année fiscale 2027, ν. 5355/2026), réduite de moitié les
    trois premières années ; τέλος επιτηδεύματος supprimé pour les indépendants depuis 2025 — KPMG Greece
    (30/11/2026), cnn.gr, in.gr.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "GR"
REGIME = _("Ελεύθερος επαγγελματίας – livres simplifiés (απλογραφικά βιβλία)")
LIVRES = _("Livres simplifiés (recettes et dépenses, απλογραφικά βιβλία) selon les normes comptables grecques "
           "(loi 4308/2014), transmission des factures à myDATA, déclaration E1 avec E3. Pièces à conserver cinq "
           "ans au moins.")
SOURCES = [
    ("KPMG Greece – Tax updates (nouveau barème 2026)", "https://kpmg.com/gr/en/insights/2025/11/tax-updates-20112025.html"),
    ("PwC Greece – Cotisations des indépendants 2026", "https://www.pwc.com/gr/en/Legal%20flash_New%20cap%20on%20remuneration%20subject%20to%20social%20security%20contributions_EN%20(1).pdf"),
    ("AAP Tax Law – Greece tax rates 2026", "https://www.aaptaxlaw.com/World-Taxes/greece-tax-rates-income-tax-scale-corporate-tax-vat-withholding-tax.html"),
    ("KPMG Greece – Tax updates ν. 5355/2026", "https://assets.kpmg.com/content/dam/kpmgsites/gr/pdf/2026/11/gr-tax-updates-30112026-en.pdf"),
]

CATEGORIES = [("1", "1η"), ("2", "2η"), ("3", "3η"), ("4", "4η"), ("5", "5η"), ("6", "6η"), ("S", _("Spéciale"))]
EFKA_2026 = {"1": "250.77", "2": "300.93", "3": "360.63", "4": "433.47", "5": "519.45", "6": "675.87", "S": "150.46"}

BAREMES = {2026: [
    Param("t1", _("Fin de la tranche à 9 %"), "10000", "montant"),
    Param("t2", _("Fin de la 2e tranche"), "20000", "montant"),
    Param("t3", _("Fin de la 3e tranche"), "30000", "montant"),
    Param("t4", _("Fin de la tranche à 34 %"), "40000", "montant"),
    Param("t5", _("Fin de la tranche à 39 %"), "60000", "montant"),
    Param("r1", _("Taux de la 1re tranche"), "9", "%"),
    Param("r2", _("Taux de la 2e tranche"), "20", "%"),
    Param("r3", _("Taux de la 3e tranche"), "26", "%"),
    Param("r4", _("Taux de la 4e tranche"), "34", "%"),
    Param("r5", _("Taux de la 5e tranche"), "39", "%"),
    Param("r6", _("Taux de la dernière tranche"), "44", "%"),
    Param("r2_1", _("2e tranche – 1 enfant"), "18", "%"),
    Param("r2_2", _("2e tranche – 2 enfants"), "16", "%"),
    Param("r2_3", _("2e tranche – 3 enfants"), "9", "%"),
    Param("r3_1", _("3e tranche – 1 enfant"), "24", "%"),
    Param("r3_2", _("3e tranche – 2 enfants"), "22", "%"),
    Param("r3_3", _("3e tranche – 3 enfants"), "20", "%"),
    Param("prokatavoli", _("Προκαταβολή – part de l'impôt"), "55", "%"),
    Param("prokatavoli_2027", _("Προκαταβολή à partir de l'année fiscale 2027"), "50", "%"),
] + [Param(f"efka_{k}", _("EFKA – catégorie %(c)s (par mois)") % {"c": k}, v, "montant") for k, v in EFKA_2026.items()]}

OPTIONS = [
    Option("categorie", _("Catégorie d'assurance EFKA"), "choix", "1", CATEGORIES),
    Option("mois", _("Mois d'assurance dans l'année"), "entier", 12),
    Option("enfants", _("Enfants à charge"), "entier", 0),
    Option("age", _("Âge"), "choix", "AUTRE", [("M25", _("Jusqu'à 25 ans")), ("26_30", _("26 à 30 ans")), ("AUTRE", _("Plus de 30 ans"))]),
    Option("debut", _("Trois premières années d'activité"), "bool", False,
           aide=_("Pas de revenu minimum présumé et προκαταβολή réduite de moitié.")),
    Option("tekmarto", _("Revenu minimum présumé (ελάχιστο τεκμαρτό εισόδημα) calculé par l'AADE"), "decimal", None,
           aide=_("Vide : non appliqué. S'il dépasse le revenu imposable, l'impôt est calculé sur ce montant.")),
]


def seuil(b, o):
    return None


def estimer(res, o, b, annee, devise):
    c = Calcul()
    benef = res["benefice"]
    s = c.section(_g("Cotisations EFKA"))
    mois = max(min(int(o["mois"] or 12), 12), 0)
    cat = o["categorie"] or "1"
    efka = q(b.n(f"efka_{cat}") * mois)
    c.ligne(s, _g("Catégorie %(c)s : %(m)s par mois × %(n)s mois (retraite et santé)") % {"c": cat, "m": mt(b[f"efka_{cat}"], devise), "n": mois}, efka, gras=True)

    s = c.section(_g("Impôt sur le revenu"))
    revenu = max(benef - efka, ZERO)
    c.ligne(s, _g("Bénéfice"), benef)
    c.ligne(s, _g("Cotisations EFKA déductibles"), efka, signe="−")
    c.ligne(s, _g("Revenu imposable"), revenu, gras=True)
    tekmarto = d(o.get("tekmarto")) if o.get("tekmarto") not in (None, "") else ZERO
    if tekmarto and not o.get("debut") and tekmarto > revenu:
        revenu = q(tekmarto)
        c.ligne(s, _g("Revenu minimum présumé retenu (supérieur au revenu déclaré)"), revenu, gras=True)
        c.a_verifier.append(_g("Revenu minimum présumé appliqué : il peut être contesté (preuves, cas de réduction "
                               "ou d'exonération prévus par le ν. 5073/2023 et le ν. 5355/2026)."))
    n = int(o["enfants"] or 0)
    k = min(n, 3)
    r1, r2, r3 = b.n("r1"), b.n(f"r2_{k}") if k else b.n("r2"), b.n(f"r3_{k}") if k else b.n("r3")
    if o["age"] == "M25":
        r1 = r2 = ZERO
    elif o["age"] == "26_30":
        r2 = min(r2, b.n("r1"))
    tranches = [(b.t1, r1), (b.t2, r2), (b.t3, r3), (b.t4, b.r4), (b.t5, b.r5), (None, b.r6)]
    impot = bareme(revenu, tranches)
    c.ligne(s, _g("Impôt selon le barème (%(a)s / %(b)s / %(c)s / %(d)s / %(e)s / %(f)s %%)") % {
        "a": pct(r1), "b": pct(r2), "c": pct(r3), "d": pct(b.r4), "e": pct(b.r5), "f": pct(b.r6)}, impot, gras=True)
    if n > 3:
        c.a_verifier.append(_g("Quatre enfants ou plus : taux réduits supplémentaires non appliqués (taux de trois "
                               "enfants retenus)."))
    taux_pk = b.n("prokatavoli_2027" if annee >= 2027 else "prokatavoli")
    if o.get("debut"):
        taux_pk = taux_pk / 2
    prokatavoli = q(impot * taux_pk / 100)
    c.ligne(s, _g("Προκαταβολή pour l'année suivante (%(t)s %% de l'impôt, due avec lui)") % {"t": pct(taux_pk)}, prokatavoli)
    c.notes.append(_g("La προκαταβολή est une avance sur l'impôt de l'année suivante : elle n'est pas comprise dans le "
                      "net. Non calculés : réductions d'impôt accordées sous conditions aux indépendants à partir de 2026, "
                      "cotisations complémentaires des professions réglementées. Pas de τέλος επιτηδεύματος depuis 2025."))
    return {"calcul": c, "cotisations": efka, "impot": impot, "net": q(benef - efka - impot), "base": benef,
            "base_libelle": _g("Bénéfice")}
