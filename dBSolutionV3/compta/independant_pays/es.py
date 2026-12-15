# -*- coding: utf-8 -*-
"""
Espagne — trabajador autónomo en estimación directa simplificada (IRPF, art. 28 et 30 du Reglamento del IRPF),
cotisations au RETA (Régimen Especial de Trabajadores Autónomos) selon les rendements réels.

Sources (consultées en décembre 2026) :
  • RETA 2026 : tables générale et réduite de 2025 prorogées (RDL 16/2025), base maximale 5 101,20 € par mois,
    tipo total 31,50 % (contingencias comunes 28,30 %, profesionales 1,30 %, cese de actividad 0,90 %, formación
    profesional 0,10 %, MEI 0,90 %) — Orden PJC/297/2026, de 30 de marzo (résumé UPTA) ; déduction pour frais
    génériques de 7 % (3 % pour les autónomos societarios) avant le choix du tramo ; tarifa plana de 80 € par mois
    les 12 premiers mois (seg-social.es) ;
  • provisions et gastos de difícil justificación 2026 : 10 % du rendement net préalable, plafond 3 000 €
    (5 % / 2 000 € auparavant) — Real Decreto-ley 43/2026, de 24 de noviembre (AEAT, « Novedades normativa 2026 ») ;
  • escala estatal de la base liquidable general (art. 63 LIRPF) : 9,5 % jusqu'à 12 450 €, 12 % jusqu'à 20 200 €,
    15 % jusqu'à 35 200 €, 18,5 % jusqu'à 60 000 €, 22,5 % jusqu'à 300 000 €, 24,5 % au-delà ; mínimo personal
    5 550 € (art. 57 LIRPF) ; escala autonómica de référence (barème « tipo » de 19 % à 47 % au total) — AEAT,
    Wolters Kluwer « Tramos IRPF 2026 » ;
  • pagos fraccionados (modelo 130) : 20 % du rendement net cumulé ; 19 % à partir de 2026 si la cifra de negocios
    est inférieure à 250 000 € (RDL 43/2026).
Territoires forales (País Vasco, Navarra) : IRPF propre, non couverts.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "ES"
REGIME = _("Estimación directa simplificada (IRPF, art. 28 et 30 RIRPF) – RETA selon les rendements réels")
LIVRES = _("Libros registro de ventas e ingresos, de compras y gastos et de bienes de inversión (art. 68 RIRPF) ; "
           "pagos fraccionados trimestriels de l'IRPF (modelo 130), déclarations d'IVA (modelos 303 et 390), "
           "déclaration annuelle de la renta (modelo 100). Factures et pièces à conserver quatre ans au moins.")
SOURCES = [
    ("AEAT – Estimación directa simplificada", "https://sede.agenciatributaria.gob.es/Sede/irpf/empresarios-individuales-profesionales/regimenes-determinar-rendimiento-actividad/estimacion-directa-simplificada.html"),
    ("AEAT – Novedades normativa IRPF 2026 (RDL 43/2026)", "https://sede.agenciatributaria.gob.es/Sede/irpf/novedades-impuesto/novedades-normativa-2026.html"),
    ("Seguridad Social – Cotización de los trabajadores autónomos", "https://portal.seg-social.gob.es/wps/portal/importass/importass/tramites/simuladorRETAPublico/inicio/"),
    ("UPTA – Bases y tipos de cotización al RETA 2026 (Orden PJC/297/2026)", "https://upta.es/wp-content/uploads/2026/03/RES-ORDEN-COTIZACION-2026-RETA.pdf"),
    ("Ley 35/2006 del IRPF (art. 57 et 63)", "https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764"),
]

# RETA 2026 : (plafond mensuel des rendements nets ou None, base mínima, base máxima) – tables réduite puis générale
TRAMOS_RETA = [
    ("670", "653.59", "718.94"), ("900", "718.95", "900.00"), ("1166.70", "849.67", "1166.70"),
    ("1300", "950.98", "1300.00"), ("1500", "960.78", "1500.00"), ("1700", "960.78", "1700.00"),
    ("1850", "1143.79", "1850.00"), ("2030", "1209.15", "2030.00"), ("2330", "1274.51", "2330.00"),
    ("2760", "1356.21", "2760.00"), ("3190", "1437.91", "3190.00"), ("3620", "1519.61", "3620.00"),
    ("4050", "1601.31", "4050.00"), ("6000", "1732.03", "5101.20"), (None, "1928.10", "5101.20"),
]

# Limites de l'escala general (estatal ; la référence autonómica utilise les mêmes limites)
LIMITES = ["12450", "20200", "35200", "60000", "300000", None]

BAREMES = {2026: [
    Param("seuil_simplificada", _("Plafond de la cifra de negocios de l'estimación directa simplificada"), "600000", "montant"),
    Param("reta_tipo", _("RETA – tipo de cotización total (MEI compris)"), "31.5", "%"),
    Param("reta_deduccion", _("RETA – déduction pour frais génériques (personne physique)"), "7", "%"),
    Param("reta_deduccion_societario", _("RETA – déduction pour frais génériques (autónomo societario)"), "3", "%"),
    Param("tarifa_plana", _("RETA – tarifa plana mensuelle"), "80", "montant"),
    Param("gdj", _("Provisiones y gastos de difícil justificación"), "10", "%"),
    Param("gdj_tope", _("Plafond des gastos de difícil justificación"), "3000", "montant"),
    Param("minimo_personal", _("Mínimo personal"), "5550", "montant"),
    Param("est1", _("Escala estatal – jusqu'à 12 450 €"), "9.5", "%"),
    Param("est2", _("Escala estatal – 12 450 à 20 200 €"), "12", "%"),
    Param("est3", _("Escala estatal – 20 200 à 35 200 €"), "15", "%"),
    Param("est4", _("Escala estatal – 35 200 à 60 000 €"), "18.5", "%"),
    Param("est5", _("Escala estatal – 60 000 à 300 000 €"), "22.5", "%"),
    Param("est6", _("Escala estatal – au-delà de 300 000 €"), "24.5", "%"),
    Param("aut1", _("Escala autonómica – jusqu'à 12 450 €"), "9.5", "%"),
    Param("aut2", _("Escala autonómica – 12 450 à 20 200 €"), "12", "%"),
    Param("aut3", _("Escala autonómica – 20 200 à 35 200 €"), "15", "%"),
    Param("aut4", _("Escala autonómica – 35 200 à 60 000 €"), "18.5", "%"),
    Param("aut5", _("Escala autonómica – 60 000 à 300 000 €"), "22.5", "%"),
    Param("aut6", _("Escala autonómica – au-delà de 300 000 €"), "22.5", "%"),
    Param("pago_fraccionado", _("Pago fraccionado (modelo 130)"), "20", "%"),
    Param("pago_fraccionado_reducido", _("Pago fraccionado réduit (cifra de negocios < 250 000 €)"), "19", "%"),
    Param("seuil_pago_reducido", _("Seuil du pago fraccionado réduit"), "250000", "montant"),
]}

OPTIONS = [
    Option("tarifa_plana", _("Tarifa plana (12 premiers mois d'activité)"), "bool", False),
    Option("societario", _("Autónomo societario (administrateur ou associé d'une société)"), "bool", False),
    Option("base_reta", _("Base de cotización mensuelle choisie"), "decimal", None,
           aide=_("Vide : base mínima du tramo correspondant aux rendements. Elle doit rester entre la base mínima "
                  "et la base máxima du tramo.")),
    Option("minimo_familiar", _("Mínimos por descendientes, ascendientes ou discapacidad (total annuel)"), "decimal", "0",
           aide=_("Montant qui s'ajoute au mínimo personal (art. 58 à 60 LIRPF), par exemple 2 400 € pour un enfant.")),
    Option("otras_rentas", _("Autres revenus de la base liquidable general (salaires…)"), "decimal", "0"),
]


def seuil(b, o):
    return b.n("seuil_simplificada")


def tramo_reta(mensuel):
    """(n° du tramo, base mínima, base máxima) pour des rendements nets mensuels."""
    for i, (plafond, mini, maxi) in enumerate(TRAMOS_RETA, start=1):
        if plafond is None or mensuel <= d(plafond):
            return i, d(mini), d(maxi)
    return len(TRAMOS_RETA), d(TRAMOS_RETA[-1][1]), d(TRAMOS_RETA[-1][2])


def escala(b, prefixe):
    return [(lim, b.n(f"{prefixe}{i}")) for i, lim in enumerate(LIMITES, start=1)]


def cuota(base, minimo, b, prefixe):
    """Cuota d'une escala : escala(base liquidable) − escala(mínimo personal y familiar), au moins 0."""
    t = escala(b, prefixe)
    return max(bareme(base, t) - bareme(min(minimo, max(base, ZERO)), t), ZERO)


def estimer(res, o, b, annee, devise):
    c = Calcul()
    ingresos = max(res["produits"], ZERO)
    gastos = res["charges"]
    beneficio = res["benefice"]

    s = c.section(_g("Cotisations sociales (RETA)"))
    ded = b.n("reta_deduccion_societario" if o["societario"] else "reta_deduccion")
    rn_reta = max(beneficio * (100 - ded) / 100, ZERO)
    mensuel = q(rn_reta / 12)
    n, mini, maxi = tramo_reta(mensuel)
    c.ligne(s, _g("Rendements nets pour la cotisation (bénéfice − %(t)s %% de frais génériques)") % {"t": pct(ded)}, rn_reta)
    c.ligne(s, _g("Rendements nets mensuels : tramo %(n)s (base de %(a)s à %(m)s)")
            % {"n": n, "a": mt(mini, devise), "m": mt(maxi, devise)}, mensuel)
    if o["tarifa_plana"]:
        cuotas = q(b.n("tarifa_plana") * 12)
        c.ligne(s, _g("Tarifa plana (12 × %(m)s)") % {"m": mt(b.tarifa_plana, devise)}, cuotas, gras=True)
    else:
        base = d(o["base_reta"]) if o["base_reta"] else mini
        if base < mini or base > maxi:
            c.a_verifier.append(_g("La base choisie (%(b)s) sort des limites du tramo %(n)s (%(a)s à %(m)s) : la "
                                   "Seguridad Social régularisera.") % {"b": mt(base, devise), "n": n,
                                                                         "a": mt(mini, devise), "m": mt(maxi, devise)})
        cuotas = q(base * 12 * b.n("reta_tipo") / 100)
        c.ligne(s, _g("Base de cotización mensuelle"), base)
        c.ligne(s, _g("Cuotas RETA (12 × base × %(t)s %%)") % {"t": pct(b.reta_tipo)}, cuotas, gras=True)
    c.notes.append(_g("La Seguridad Social fixe d'abord la cuota sur les rendements prévus, puis la régularise "
                      "l'année suivante sur les rendements définitifs communiqués par l'AEAT."))

    s = c.section(_g("Rendimiento neto de la actividad"))
    c.ligne(s, _g("Ingresos íntegros"), ingresos)
    c.ligne(s, _g("Gastos deducibles"), gastos, signe="−")
    c.ligne(s, _g("Cuotas RETA (gasto deducible)"), cuotas, signe="−")
    previo = beneficio - cuotas
    c.ligne(s, _g("Rendimiento neto previo"), previo)
    gdj = q(min(previo * b.n("gdj") / 100, b.n("gdj_tope"))) if previo > 0 else ZERO
    c.ligne(s, _g("Provisiones y gastos de difícil justificación (%(t)s %%, maximum %(m)s)")
            % {"t": pct(b.gdj), "m": mt(b.gdj_tope, devise)}, gdj, signe="−")
    rn = previo - gdj
    c.ligne(s, _g("Rendimiento neto"), rn, gras=True)

    s = c.section(_g("IRPF"))
    otras = d(o["otras_rentas"] or 0)
    base = max(rn + otras, ZERO)
    minimo = b.n("minimo_personal") + d(o["minimo_familiar"] or 0)
    if otras:
        c.ligne(s, _g("Autres revenus de la base general"), otras)
    c.ligne(s, _g("Base liquidable general"), base, gras=True)
    c.ligne(s, _g("Mínimo personal y familiar (imposé à 0 %)"), minimo)
    estatal = cuota(base, minimo, b, "est")
    autonomica = cuota(base, minimo, b, "aut")
    c.ligne(s, _g("Cuota estatal (9,5 % à 24,5 %)"), estatal)
    c.ligne(s, _g("Cuota autonómica (barème de la comunidad)"), autonomica)
    total = estatal + autonomica
    if otras and base > 0:
        impot = q(total * max(rn, ZERO) / base)
        c.ligne(s, _g("IRPF total"), total)
        c.ligne(s, _g("Part de l'IRPF due à l'activité (au prorata)"), impot, gras=True)
    else:
        impot = q(total)
        c.ligne(s, _g("IRPF total"), impot, gras=True)
    taux_pf = b.n("pago_fraccionado_reducido" if annee >= 2026 and ingresos < b.n("seuil_pago_reducido")
                  else "pago_fraccionado")
    pf = q(max(rn, ZERO) * taux_pf / 100)
    c.ligne(s, _g("Pagos fraccionados de l'année (modelo 130, %(t)s %% du rendement net, à imputer)")
            % {"t": pct(taux_pf)}, pf)
    c.notes.append(_g("Barème autonómico de référence (mêmes taux que l'escala estatal jusqu'à 300 000 €, 22,5 % "
                      "au-delà) : chaque comunidad autónoma fixe le sien (par exemple Madrid plus bas, Cataluña ou "
                      "Comunitat Valenciana plus haut) ; les taux sont modifiables dans le barème. Non calculés : "
                      "déductions autonómicas, réduction pour rendements faibles (art. 32.2 LIRPF), plans de "
                      "pension, retenciones de 15 % (7 % les trois premières années) sur les factures aux "
                      "professionnels."))
    if res["produits"] > b.n("seuil_simplificada"):
        c.a_verifier.append(_g("Cifra de negocios supérieure à %(s)s : estimación directa normal obligatoire "
                               "l'année suivante (pas de gastos de difícil justificación).")
                            % {"s": mt(b.seuil_simplificada, devise)})
    net = q(beneficio - cuotas - impot)
    return {"calcul": c, "cotisations": cuotas, "impot": impot, "net": net, "base": beneficio,
            "base_libelle": _g("Bénéfice")}
