# -*- coding: utf-8 -*-
"""
Italie — regime forfettario (legge 190/2014, art. 1 commi 54-89).

Sources (consultées en décembre 2026) :
  • seuil de 85 000 € de recettes, imposta sostitutiva 15 % (5 % les cinq premières années), coefficients de
    rentabilité par code ATECO (40 % commerce et restauration, 54 % commerce ambulant d'autres produits, 62 %
    intermédiaires du commerce, 67 % autres activités, 78 % professions, 86 % construction) — legge 190/2014,
    allegato 4 ;
  • INPS 2026 artisans et commerçants : revenu minimal 18 808 €, 24 % / 24,48 % (+ 1 point au-delà de 56 224 €),
    contribution maternité 0,62 € par mois, réduction de 35 % pour les forfettari — circulaire INPS du
    9 février 2026, fiscal-focus.it, pmi.it ;
  • Gestione separata 2026 (professionnels sans caisse) : 26,07 % — INPS circolare 8/2026, pmi.it.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, q, ZERO

CODE = "IT"
REGIME = _("Regime forfettario (legge 190/2014)")
LIVRES = _("Pas de tenue de livres comptables obligatoire : numérotation et conservation des factures émises et "
           "reçues (facturation électronique obligatoire), déclaration annuelle (Modello Redditi PF, quadro LM). "
           "Pièces à conserver dix ans.")
SOURCES = [
    ("Legge 190/2014 – regime forfettario", "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190"),
    ("Fiscal Focus – Contributi INPS artigiani e commercianti 2026", "https://www.fiscal-focus.it/news-24/ore-15-18-contributi-inps-artigiani-e-commercianti-2026-aliquote-agevolazioni-e-scadenze,3,181571"),
    ("PMI.it – Regime forfettario 2026", "https://www.pmi.it/professioni/regole-e-compensi/350336/regime-forfettario-cosa-cambia.html"),
]

COEFFICIENTS = [("40", _("40 % – industries alimentaires, commerce (y compris ambulant alimentaire), hébergement et restauration")),
                ("54", _("54 % – commerce ambulant d'autres produits")),
                ("62", _("62 % – intermédiaires du commerce")),
                ("67", _("67 % – autres activités économiques")),
                ("78", _("78 % – activités professionnelles, scientifiques, techniques, santé, enseignement")),
                ("86", _("86 % – construction et immobilier"))]

BAREMES = {2026: [
    Param("soglia", _("Seuil de recettes du forfettario"), "85000", "montant"),
    Param("sostitutiva", _("Imposta sostitutiva"), "15", "%"),
    Param("sostitutiva_startup", _("Imposta sostitutiva – cinq premières années"), "5", "%"),
    Param("minimale", _("INPS – revenu minimal"), "18808", "montant"),
    Param("artigiani", _("INPS – taux artisans"), "24", "%"),
    Param("commercianti", _("INPS – taux commerçants"), "24.48", "%"),
    Param("seuil_majoration", _("INPS – seuil du point supplémentaire"), "56224", "montant"),
    Param("majoration", _("INPS – point supplémentaire"), "1", "%"),
    Param("maternita", _("INPS – contribution maternité annuelle"), "7.44", "montant"),
    Param("riduzione", _("Réduction des cotisations des forfettari"), "35", "%"),
    Param("separata", _("Gestione separata"), "26.07", "%"),
]}

OPTIONS = [
    Option("gestione", _("Caisse de retraite (INPS)"), "choix", "COMMERCIANTI",
           [("ARTIGIANI", _("Artisans")), ("COMMERCIANTI", _("Commerçants")), ("SEPARATA", _("Gestione separata (professionnels sans caisse)"))]),
    Option("coefficiente", _("Coefficient de rentabilité (code ATECO)"), "choix", "67", COEFFICIENTS),
    Option("startup", _("Cinq premières années d'activité (taux de 5 %)"), "bool", False),
    Option("riduzione", _("Réduction de 35 % des cotisations demandée"), "bool", False),
]


def seuil(b, o):
    return b.n("soglia")


def estimer(res, o, b, annee, devise):
    c = Calcul()
    ricavi = max(res["produits"], ZERO)
    coef = d(o["coefficiente"] or 67)
    s = c.section(_g("Revenu forfaitaire"))
    c.ligne(s, _g("Recettes encaissées"), ricavi)
    reddito = q(ricavi * coef / 100)
    c.ligne(s, _g("Revenu forfaitaire (coefficient %(c)s %%)") % {"c": pct(coef)}, reddito, gras=True)

    s = c.section(_g("Cotisations INPS"))
    if o["gestione"] == "SEPARATA":
        contributi = q(reddito * b.n("separata") / 100)
        c.ligne(s, _g("Gestione separata (%(t)s %% du revenu forfaitaire)") % {"t": pct(b.separata)}, contributi)
    else:
        taux = b.n("artigiani" if o["gestione"] == "ARTIGIANI" else "commercianti")
        base = max(reddito, b.n("minimale"))
        ivs = base * taux / 100 + max(base - b.n("seuil_majoration"), ZERO) * b.n("majoration") / 100
        c.ligne(s, _g("Cotisations IVS (%(t)s %% sur au moins %(m)s)") % {"t": pct(taux), "m": mt(b.minimale, devise)}, ivs)
        if o["riduzione"]:
            red = ivs * b.n("riduzione") / 100
            c.ligne(s, _g("Réduction forfettari (%(t)s %%)") % {"t": pct(b.riduzione)}, red, signe="−")
            ivs -= red
        contributi = q(ivs + b.n("maternita"))
        c.ligne(s, _g("Contribution maternité"), b.maternita)
    c.ligne(s, _g("Total des cotisations INPS"), contributi, gras=True)

    s = c.section(_g("Imposta sostitutiva"))
    imponibile = max(reddito - contributi, ZERO)
    c.ligne(s, _g("Cotisations déductibles"), contributi, signe="−")
    c.ligne(s, _g("Revenu imposable"), imponibile, gras=True)
    taux = b.n("sostitutiva_startup" if o["startup"] else "sostitutiva")
    impot = q(imponibile * taux / 100)
    c.ligne(s, _g("Imposta sostitutiva (%(t)s %%)") % {"t": pct(taux)}, impot, gras=True)
    c.notes.append(_g("Les cotisations sont déduites l'année où elles sont payées ; l'estimation suppose qu'elles le "
                      "sont dans l'année. Les charges réelles (%(c)s) ne sont pas déductibles : le coefficient les "
                      "remplace.") % {"c": mt(res["charges"], devise)})
    return {"calcul": c, "cotisations": contributi, "impot": impot,
            "net": q(ricavi - res["charges"] - contributi - impot), "base": ricavi, "base_libelle": _g("Recettes")}
