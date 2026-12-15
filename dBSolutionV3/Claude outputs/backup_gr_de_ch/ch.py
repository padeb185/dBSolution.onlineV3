# -*- coding: utf-8 -*-
"""
Suisse — indépendant (raison individuelle) : AVS/AI/APG et impôt fédéral direct.

Sources (consultées en décembre 2026) :
  • OFAS, « Montants valables dès le 1er janvier 2026 » : cotisation minimale AVS/AI/APG 530 CHF, barème dégressif
    de 10 100 à 60 500 CHF, taux maximal 10,0 % ; pilier 3a : 7 258 CHF avec 2e pilier, 20 % du revenu et au plus
    36 288 CHF sans 2e pilier — bsv.admin.ch, PwC « Assurances sociales 2026 » ;
  • barème dégressif 2026 (17 échelons de 5,371 % à 9,321 %) — art. 21 RAVS, norman.finance, magicheidi.ch ;
  • impôt fédéral direct 2026 (art. 36 LIFD), barèmes des personnes seules et des personnes mariées, réduction de
    263 CHF par enfant, déduction pour enfant 6 800 CHF, pour couple marié 2 800 CHF — AFC, lettre-circulaire
    2-215-D-2025.
Les impôts cantonaux et communaux dépendent du domicile : ils se saisissent sous forme de taux moyen estimé.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, plancher, q, ZERO

CODE = "CH"
REGIME = _("Raison individuelle – comptabilité simplifiée (recettes, dépenses et patrimoine)")
LIVRES = _("Comptabilité simplifiée des recettes et des dépenses et de la situation patrimoniale (art. 957 al. 2 "
           "CO) si le chiffre d'affaires est inférieur à 500 000 CHF ; au-delà, comptabilité commerciale complète. "
           "Pièces à conserver dix ans.")
SOURCES = [
    ("OFAS – Montants valables dès le 1er janvier 2026", "https://www.bsv.admin.ch/dam/fr/sd-web/sAgdISSXenMT/f_Betr%C3%A4ge%202026.pdf"),
    ("AFC – Barèmes 2026 de l'impôt fédéral direct", "https://www.estv.admin.ch/dam/de/sd-web/vFK3ntWLQ4s4/2-215-D-2025-d.pdf"),
    ("OFAS – Cotisations AVS/AI/APG", "https://www.bsv.admin.ch/fr/cotisations-apercu"),
]

# Barème dégressif AVS/AI/APG 2026 : (revenu d'au moins, taux %)
DEGRESSIF = [(10100, "5.371"), (17600, "5.494"), (23000, "5.617"), (25500, "5.741"), (28000, "5.864"),
             (30500, "5.987"), (33000, "6.235"), (35500, "6.481"), (38000, "6.728"), (40500, "6.976"),
             (43000, "7.222"), (45500, "7.469"), (48000, "7.840"), (50500, "8.209"), (53000, "8.580"),
             (55500, "8.951"), (58000, "9.321")]
# IFD 2026 : (revenu, impôt à ce revenu, CHF par 100 CHF au-delà)
IFD_SEUL = [(15200, "0", "0.77"), (33200, "138.60", "0.88"), (43500, "229.20", "2.64"), (58000, "612.00", "2.97"),
            (76200, "1152.50", "5.94"), (82100, "1502.95", "6.60"), (108900, "3271.75", "8.80"),
            (141500, "6140.55", "11.00"), (185100, "10936.55", "13.20")]
IFD_MARIE = [(29700, "0", "1.00"), (53400, "237.00", "2.00"), (61300, "395.00", "3.00"), (79100, "929.00", "4.00"),
             (94900, "1561.00", "5.00"), (108700, "2251.00", "6.00"), (120600, "2965.00", "7.00"),
             (130500, "3658.00", "8.00"), (138400, "4290.00", "9.00"), (144300, "4821.00", "10.00"),
             (148300, "5221.00", "11.00"), (150400, "5452.00", "12.00"), (152400, "5692.00", "13.00")]

BAREMES = {2026: [
    Param("avs_max", _("AVS/AI/APG – taux maximal"), "10.0", "%"),
    Param("avs_min", _("AVS/AI/APG – cotisation minimale"), "530", "montant"),
    Param("avs_bas", _("Limite inférieure du barème dégressif"), "10100", "montant"),
    Param("avs_haut", _("Limite supérieure du barème dégressif"), "60500", "montant"),
    Param("p3a_avec_lpp", _("Pilier 3a – maximum avec 2e pilier"), "7258", "montant"),
    Param("p3a_sans_lpp", _("Pilier 3a – maximum sans 2e pilier"), "36288", "montant"),
    Param("p3a_pct", _("Pilier 3a – part du revenu sans 2e pilier"), "20", "%"),
    Param("ifd_flat", _("IFD – taux unique des revenus élevés"), "11.5", "%"),
    Param("ifd_flat_seul", _("IFD – début du taux unique (personne seule)"), "794000", "montant"),
    Param("ifd_flat_marie", _("IFD – début du taux unique (couple marié)"), "941400", "montant"),
    Param("ifd_enfant", _("IFD – réduction d'impôt par enfant"), "263", "montant"),
    Param("deduction_enfant", _("IFD – déduction par enfant"), "6800", "montant"),
    Param("deduction_couple", _("IFD – déduction pour couple marié"), "2800", "montant"),
]}

OPTIONS = [
    Option("marie", _("Marié ou en partenariat enregistré"), "bool", False),
    Option("enfants", _("Enfants à charge"), "entier", 0),
    Option("revenu_conjoint", _("Revenu imposable du conjoint"), "decimal", "0"),
    Option("frais_admin", _("Frais d'administration de la caisse de compensation (% des cotisations)"), "decimal", "0"),
    Option("lpp", _("Affilié à une institution de prévoyance (2e pilier)"), "bool", False),
    Option("pilier3a", _("Versement au pilier 3a"), "decimal", "0"),
    Option("taux_cantonal", _("Impôts cantonal et communal : taux moyen estimé (%)"), "decimal", "0",
           aide=_("Taux moyen sur le revenu imposable, selon le canton et la commune de domicile.")),
]


def seuil(b, o):
    return d("500000")


def taux_avs(revenu, b):
    r = plancher(revenu, 100)
    if r >= b.n("avs_haut"):
        return b.n("avs_max")
    taux = None
    for depuis, t in DEGRESSIF:
        if r >= depuis:
            taux = d(t)
    return taux


def ifd(revenu, marie, b):
    r = plancher(max(d(revenu), ZERO), 100)
    if r >= b.n("ifd_flat_marie" if marie else "ifd_flat_seul"):
        return q(r * b.n("ifd_flat") / 100)
    table = IFD_MARIE if marie else IFD_SEUL
    impot = ZERO
    if r > table[0][0]:
        for seuil_r, base, taux in table:
            if r > seuil_r:
                impot = d(base) + (r - seuil_r) / 100 * d(taux)
    return q(impot if impot >= 25 else ZERO)


def estimer(res, o, b, annee, devise):
    c = Calcul()
    benef = res["benefice"]
    s = c.section(_g("AVS / AI / APG"))
    t = taux_avs(benef, b)
    if t is None:
        avs = b.n("avs_min")
        c.ligne(s, _g("Cotisation minimale (revenu inférieur à %(m)s)") % {"m": mt(b.avs_bas, devise)}, avs)
    else:
        avs = q(plancher(benef, 100) * t / 100)
        c.ligne(s, _g("Cotisations AVS/AI/APG (%(t)s %%, barème dégressif sous %(h)s)") % {"t": pct(t), "h": mt(b.avs_haut, devise)}, avs)
    frais = q(avs * d(o["frais_admin"] or 0) / 100)
    if frais:
        c.ligne(s, _g("Frais d'administration (%(t)s %%)") % {"t": pct(o["frais_admin"])}, frais)
    social = avs + frais
    c.ligne(s, _g("Total des cotisations sociales"), social, gras=True)
    c.notes.append(_g("Le revenu déterminant AVS est fixé par la caisse de compensation sur la base de la taxation "
                      "fiscale (intérêt du capital propre déduit) ; les acomptes sont ensuite régularisés."))

    s = c.section(_g("Impôt fédéral direct"))
    plafond = b.n("p3a_avec_lpp") if o["lpp"] else min(q(max(benef, ZERO) * b.n("p3a_pct") / 100), b.n("p3a_sans_lpp"))
    p3a = min(d(o["pilier3a"]), plafond)
    revenu = max(benef - social - p3a, ZERO)
    c.ligne(s, _g("Bénéfice"), benef)
    c.ligne(s, _g("Cotisations sociales"), social, signe="−")
    if p3a:
        c.ligne(s, _g("Pilier 3a (maximum %(m)s)") % {"m": mt(plafond, devise)}, p3a, signe="−")
    total = revenu + (d(o["revenu_conjoint"]) if o["marie"] else ZERO)
    if o["marie"] and o["revenu_conjoint"]:
        c.ligne(s, _g("Revenu du conjoint"), o["revenu_conjoint"], signe="+")
    deductions = b.n("deduction_enfant") * int(o["enfants"] or 0) + (b.n("deduction_couple") if o["marie"] else ZERO)
    if deductions:
        c.ligne(s, _g("Déductions sociales (enfants, couple marié)"), deductions, signe="−")
    imposable = max(total - deductions, ZERO)
    c.ligne(s, _g("Revenu imposable"), imposable, gras=True)
    marie_ou_enfants = o["marie"] or int(o["enfants"] or 0) > 0
    brut = ifd(imposable, marie_ou_enfants, b)
    c.ligne(s, _g("Impôt selon le barème (%(b)s)") % {"b": _g("couples et familles") if marie_ou_enfants else _g("personnes seules")}, brut)
    red = min(b.n("ifd_enfant") * int(o["enfants"] or 0), brut)
    if red:
        c.ligne(s, _g("Réduction pour enfants"), red, signe="−")
    impot_ifd = brut - red
    cant = q(imposable * d(o["taux_cantonal"] or 0) / 100)
    c.ligne(s, _g("Impôt fédéral direct"), impot_ifd, gras=True)
    s = c.section(_g("Impôts cantonal et communal"))
    if cant:
        c.ligne(s, _g("Estimation au taux moyen saisi (%(t)s %%)") % {"t": pct(o["taux_cantonal"])}, cant, gras=True)
    else:
        c.ligne(s, _g("Taux moyen non renseigné : non calculés"), None)
    impot = impot_ifd + cant
    if o["marie"] and o["revenu_conjoint"] and total > 0:
        impot = q(impot * revenu / total)
        c.ligne(s, _g("Part des impôts due à l'activité (au prorata)"), impot, gras=True)
    c.notes.append(_g("Non calculés : 2e pilier (rachats), primes d'assurance et intérêts d'épargne, frais de garde, "
                      "impôt sur la fortune."))
    return {"calcul": c, "cotisations": social, "impot": impot, "net": q(benef - social - impot), "base": benef,
            "base_libelle": _g("Bénéfice")}
