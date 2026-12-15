# -*- coding: utf-8 -*-
"""
Italie — ditta individuale / libero professionista : regime forfettario (legge 190/2014, art. 1 commi 54-89) ou
contabilità semplificata (art. 66 TUIR, art. 18 DPR 600/1973) avec IRPEF au barème progressif.

Sources (consultées en décembre 2026) :
  • seuil de 85 000 € de recettes, imposta sostitutiva 15 % (5 % les cinq premières années), coefficients de
    rentabilité par code ATECO (40 % commerce et restauration, 54 % commerce ambulant d'autres produits, 62 %
    intermédiaires du commerce, 67 % autres activités, 78 % professions, 86 % construction) — legge 190/2014,
    allegato 4 ;
  • INPS 2026 artisans et commerçants : revenu minimal 18 808 €, 24 % / 24,48 % (+ 1 point au-delà de 56 224 €),
    contribution maternité 0,62 € par mois, réduction de 35 % pour les forfettari — circulaire INPS du
    9 février 2026, fiscal-focus.it, pmi.it ;
  • Gestione separata 2026 (professionnels sans caisse) : 26,07 % — INPS circolare 8/2026, pmi.it ;
  • IRPEF 2026 (art. 11 TUIR modifié par la legge 199/2025, art. 1 comma 3) : 23 % jusqu'à 28 000 €, 33 % jusqu'à
    50 000 €, 43 % au-delà ; détraction pour revenus d'activité indépendante (art. 13 comma 5 TUIR) : 1 265 € jusqu'à
    5 500 €, puis 500 € + 765 € × (28 000 − R) / 22 500 jusqu'à 28 000 €, 500 € × (50 000 − R) / 22 000 jusqu'à
    50 000 € ; addizionale regionale (1,23 % minimum, majorable par la région) et comunale (jusqu'à 0,8 %) ;
  • contabilità semplificata : recettes jusqu'à 500 000 € (services) ou 800 000 € (autres activités), art. 18
    DPR 600/1973 ; les persone fisiche ne sont plus soumises à l'IRAP depuis 2022 (legge 234/2021).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "IT"
REGIME = _("Regime forfettario (legge 190/2014) ou contabilità semplificata (art. 66 TUIR) selon l'option choisie")
LIVRES = _("Forfettario : pas de tenue de livres comptables obligatoire, numérotation et conservation des factures "
           "émises et reçues (facturation électronique obligatoire), Modello Redditi PF quadro LM. Contabilità "
           "semplificata : registres IVA des achats et des ventes tenant lieu de livres (art. 18 DPR 600/1973), "
           "registre des biens amortissables, Modello Redditi PF quadro RG (entreprise) ou RE (profession). "
           "Pièces à conserver dix ans.")
SOURCES = [
    ("Legge 190/2014 – regime forfettario", "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2014-12-23;190"),
    ("Fiscal Focus – Contributi INPS artigiani e commercianti 2026", "https://www.fiscal-focus.it/news-24/ore-15-18-contributi-inps-artigiani-e-commercianti-2026-aliquote-agevolazioni-e-scadenze,3,181571"),
    ("PMI.it – Regime forfettario 2026", "https://www.pmi.it/professioni/regole-e-compensi/350336/regime-forfettario-cosa-cambia.html"),
    ("Legge 199/2025 (bilancio 2026) – aliquote IRPEF", "https://www.ecnews.it/lavoro/news-del-giorno/legge-bilancio-2026-revisione-aliquote-irpef/"),
    ("TUIR (DPR 917/1986) – art. 11 et 13", "https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917"),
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
    Param("scaglione1", _("IRPEF – fin de la 1re tranche"), "28000", "montant"),
    Param("scaglione2", _("IRPEF – fin de la 2e tranche"), "50000", "montant"),
    Param("irpef1", _("IRPEF – taux de la 1re tranche"), "23", "%"),
    Param("irpef2", _("IRPEF – taux de la 2e tranche"), "33", "%"),
    Param("irpef3", _("IRPEF – taux de la 3e tranche"), "43", "%"),
    Param("addizionale_regionale", _("Addizionale regionale IRPEF"), "1.23", "%"),
    Param("addizionale_comunale", _("Addizionale comunale IRPEF"), "0.8", "%"),
    Param("soglia_semplificata_servizi", _("Contabilità semplificata – plafond (services)"), "500000", "montant"),
    Param("soglia_semplificata_altre", _("Contabilità semplificata – plafond (autres activités)"), "800000", "montant"),
]}

OPTIONS = [
    Option("regime", _("Régime fiscal"), "choix", "FORFETTARIO",
           [("FORFETTARIO", _("Regime forfettario (imposta sostitutiva)")),
            ("SEMPLIFICATO", _("Contabilità semplificata (IRPEF au barème)"))]),
    Option("gestione", _("Caisse de retraite (INPS)"), "choix", "COMMERCIANTI",
           [("ARTIGIANI", _("Artisans")), ("COMMERCIANTI", _("Commerçants")), ("SEPARATA", _("Gestione separata (professionnels sans caisse)"))]),
    Option("coefficiente", _("Coefficient de rentabilité (code ATECO, forfettario)"), "choix", "67", COEFFICIENTS),
    Option("startup", _("Cinq premières années d'activité (taux de 5 %, forfettario)"), "bool", False),
    Option("riduzione", _("Réduction de 35 % des cotisations demandée (forfettario)"), "bool", False),
    Option("servizi", _("Activité de services (plafond de la contabilità semplificata : 500 000 €)"), "bool", True),
    Option("altri_redditi", _("Autres revenus imposables à l'IRPEF (salaires…, contabilità semplificata)"), "decimal", "0"),
]


def seuil(b, o):
    if o.get("regime") == "SEMPLIFICATO":
        return b.n("soglia_semplificata_servizi" if o.get("servizi") else "soglia_semplificata_altre")
    return b.n("soglia")


def contributi_inps(c, s, reddito, o, b, devise, forfettario):
    if o["gestione"] == "SEPARATA":
        contributi = q(reddito * b.n("separata") / 100)
        c.ligne(s, _g("Gestione separata (%(t)s %% du revenu)") % {"t": pct(b.separata)}, contributi)
    else:
        taux = b.n("artigiani" if o["gestione"] == "ARTIGIANI" else "commercianti")
        base = max(reddito, b.n("minimale"))
        ivs = base * taux / 100 + max(base - b.n("seuil_majoration"), ZERO) * b.n("majoration") / 100
        c.ligne(s, _g("Cotisations IVS (%(t)s %% sur au moins %(m)s)") % {"t": pct(taux), "m": mt(b.minimale, devise)}, ivs)
        if forfettario and o["riduzione"]:
            red = ivs * b.n("riduzione") / 100
            c.ligne(s, _g("Réduction forfettari (%(t)s %%)") % {"t": pct(b.riduzione)}, red, signe="−")
            ivs -= red
        contributi = q(ivs + b.n("maternita"))
        c.ligne(s, _g("Contribution maternité"), b.maternita)
    c.ligne(s, _g("Total des cotisations INPS"), contributi, gras=True)
    return contributi


def detrazione_autonomo(reddito):
    """Détraction pour revenus d'activité indépendante / impresa minore (art. 13 comma 5 TUIR)."""
    r = max(d(reddito), ZERO)
    if r <= d("5500"):
        return d("1265")
    if r <= d("28000"):
        return q(d("500") + d("765") * (d("28000") - r) / d("22500"))
    if r <= d("50000"):
        return q(d("500") * (d("50000") - r) / d("22000"))
    return ZERO


def estimer(res, o, b, annee, devise):
    if o.get("regime") == "SEMPLIFICATO":
        return estimer_semplificato(res, o, b, annee, devise)
    return estimer_forfettario(res, o, b, annee, devise)


def estimer_forfettario(res, o, b, annee, devise):
    c = Calcul()
    ricavi = max(res["produits"], ZERO)
    coef = d(o["coefficiente"] or 67)
    s = c.section(_g("Revenu forfaitaire"))
    c.ligne(s, _g("Recettes encaissées"), ricavi)
    reddito = q(ricavi * coef / 100)
    c.ligne(s, _g("Revenu forfaitaire (coefficient %(c)s %%)") % {"c": pct(coef)}, reddito, gras=True)

    s = c.section(_g("Cotisations INPS"))
    contributi = contributi_inps(c, s, reddito, o, b, devise, forfettario=True)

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


def estimer_semplificato(res, o, b, annee, devise):
    c = Calcul()
    reddito = res["benefice"]
    s = c.section(_g("Reddito d'impresa / di lavoro autonomo"))
    c.ligne(s, _g("Ricavi / compensi"), max(res["produits"], ZERO))
    c.ligne(s, _g("Costi deducibili"), res["charges"], signe="−")
    c.ligne(s, _g("Revenu de l'activité"), reddito, gras=True)

    s = c.section(_g("Cotisations INPS"))
    contributi = contributi_inps(c, s, max(reddito, ZERO), o, b, devise, forfettario=False)

    s = c.section(_g("IRPEF et addizionali"))
    altri = d(o["altri_redditi"] or 0)
    complessivo = max(reddito + altri, ZERO)
    imponibile = max(complessivo - contributi, ZERO)
    if altri:
        c.ligne(s, _g("Autres revenus"), altri)
    c.ligne(s, _g("Cotisations INPS déductibles (art. 10 TUIR)"), contributi, signe="−")
    c.ligne(s, _g("Reddito imponibile"), imponibile, gras=True)
    tranches = [(b.scaglione1, b.irpef1), (b.scaglione2, b.irpef2), (None, b.irpef3)]
    lorda = bareme(imponibile, tranches)
    c.ligne(s, _g("IRPEF lorda (%(a)s %% / %(b)s %% / %(c)s %%)")
            % {"a": pct(b.irpef1), "b": pct(b.irpef2), "c": pct(b.irpef3)}, lorda)
    detr = min(detrazione_autonomo(complessivo), lorda) if not altri else ZERO
    if not altri:
        c.ligne(s, _g("Détraction pour revenus d'activité indépendante (art. 13 c. 5 TUIR)"), detr, signe="−")
    else:
        c.notes.append(_g("Autres revenus déclarés : la détraction (lavoro dipendente ou autonomo) n'est pas calculée."))
    netta = max(lorda - detr, ZERO)
    c.ligne(s, _g("IRPEF netta"), netta)
    reg = q(imponibile * b.n("addizionale_regionale") / 100)
    com = q(imponibile * b.n("addizionale_comunale") / 100)
    c.ligne(s, _g("Addizionale regionale (%(t)s %%)") % {"t": pct(b.addizionale_regionale)}, reg)
    c.ligne(s, _g("Addizionale comunale (%(t)s %%)") % {"t": pct(b.addizionale_comunale)}, com)
    totale = netta + reg + com
    if altri and complessivo > 0:
        impot = q(totale * max(reddito, ZERO) / complessivo)
        c.ligne(s, _g("Impôt total"), totale)
        c.ligne(s, _g("Part de l'impôt due à l'activité (au prorata)"), impot, gras=True)
    else:
        impot = q(totale)
        c.ligne(s, _g("Impôt total"), impot, gras=True)
    c.notes.append(_g("Addizionali : taux régional minimal et taux communal maximal par défaut, à adapter dans le "
                      "barème selon la région et la commune. Non calculés : détractions familiales et pour charges "
                      "(19 %), acconti, ritenuta d'acconto de 20 % sur les honoraires des professionnels (à déduire "
                      "du solde), ISA. Les persone fisiche ne paient pas l'IRAP."))
    return {"calcul": c, "cotisations": contributi, "impot": impot,
            "net": q(reddito - contributi - impot), "base": reddito, "base_libelle": _g("Bénéfice")}
