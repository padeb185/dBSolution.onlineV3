# -*- coding: utf-8 -*-
"""
Portugal (continent) — trabalhador independente (recibos verdes) ou empresário em nome individual, IRS catégorie B.

Sources (consultées le 2 janvier 2027) :
  • IRS 2027, budget approuvé le 24/11/2026 : neuf tranches de 12,2 % à 48 % — rankia.pt, especialistadoirs.pt ; taxa adicional de
    solidariedade 2,5 % puis 5 % — pwc.pt, premier seuil 2027 (89 995 €) : literaciafinanceira.pt ;
  • regime simplificado : coefficients 0,75 (professions de l'article 151), 0,35 (autres services), 0,15 (ventes) ; règle des 15 % de
    dépenses justifiées ; part des cotisations au-delà de 10 % des recettes déductible — pwc.pt, btocnet.com, academiafinancas.com ;
    dedução específica 2027 de 4 743,03 € (8,54 × IAS) — literaciafinanceira.pt ;
  • segurança social : 21,4 % de 70 % des services ou 20 % des ventes, base mensuelle plafonnée à 12 IAS (IAS 2027 : 555,39 €),
    minimum 20 € par mois — seg-social.pt, checkmate.pt ; 25,2 % pour un empresário em nome individual (taux usuel, à vérifier).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "PT"
REGIME = _("Trabalhador independente – regime simplificado ou contabilidade organizada")
LIVRES = _("Faturas-recibos émis sur le Portal das Finanças ; registre des recettes et des dépenses, dépenses affectées à l'activité dans "
           "e-Fatura ; déclaration trimestrielle à la segurança social.")
SOURCES = [
    ("Rankia – IRS 2027, tabela de escalões", "https://www.rankia.pt/fiscalidade/orcamento-do-estado-irs/"),
    ("PwC – Guia fiscal, IRS", "https://www.pwc.pt/pt/pwcinforfisco/guia-fiscal/2026/irs.html"),
    ("Segurança Social – Guia prático dos trabalhadores independentes", "https://sisscontent.seg-social.pt/documents/10152/14965/1009+Trabalhador+independente+-+novo+regime/87b6e00c-523d-4718-8a88-942ea804c18a"),
]

TAUX_IRS = ("12.2", "15.2", "20.7", "23.6", "30.6", "34.6", "43.1", "44.6", "48")
LIMITES_2027 = ("8666", "13075", "18530", "23985", "30538", "44762", "48373", "89995")
BAREMES = {2027: [
    *[Param(f"irs{i}", _("IRS – limite de la tranche %(n)s (%(t)s %%)") % {"n": i, "t": t.replace(".", ",")}, l, "montant")
      for i, (l, t) in enumerate(zip(LIMITES_2027, TAUX_IRS), 1)],
    Param("solidarite1", _("Taxa adicional de solidariedade – seuil à 2,5 %"), "89995", "montant"),
    Param("solidarite2", _("Taxa adicional de solidariedade – seuil à 5 %"), "250000", "montant"),
    Param("deducao", _("Dedução específica (règle des 15 %)"), "4743.03", "montant"),
    Param("ias", _("Indexante dos apoios sociais (mois)"), "555.39", "montant"),
    Param("ss", _("Segurança social – trabalhador independente"), "21.4", "%"),
    Param("ss_eni", _("Segurança social – empresário em nome individual"), "25.2", "%"),
    Param("ss_min", _("Segurança social – minimum mensuel"), "20", "montant"),
    Param("limite", _("Limite du regime simplificado"), "200000", "montant"),
]}

ACTIVITES = {"ART151": ("0.75", "0.70", True), "SERVICES": ("0.35", "0.70", True), "VENTES": ("0.15", "0.20", False)}
OPTIONS = [
    Option("activite", _("Activité"), "choix", "SERVICES",
           [("ART151", _("Profession de l'article 151 (coefficient 0,75)")), ("SERVICES", _("Autres prestations de services (0,35)")),
            ("VENTES", _("Ventes de biens, restauration, hôtellerie (0,15)"))]),
    Option("organizada", _("Contabilidade organizada (frais réels)"), "bool", False),
    Option("eni", _("Empresário em nome individual (segurança social à 25,2 %)"), "bool", False),
    Option("premiere_annee", _("Première activité : exonération de segurança social (12 mois)"), "bool", False),
    Option("couple", _("Imposition commune du couple (quotient 2)"), "bool", False),
    Option("autres_revenus", _("Autres revenus nets imposables du foyer"), "decimal", "0"),
]


def seuil(b, o):
    return None if o["organizada"] else b.n("limite")


def irs(coletavel, b, parts=1):
    """Coleta avec la taxa adicional de solidariedade, avant déductions."""
    r = d(coletavel) / parts
    tranches = [(b[f"irs{i}"], t) for i, t in enumerate(TAUX_IRS[:-1], 1)] + [(None, TAUX_IRS[-1])]
    return q((bareme(r, tranches) + bareme(r, [(b.solidarite1, 0), (b.solidarite2, "2.5"), (None, 5)])) * parts)


def estimer(res, o, b, annee, devise):
    c = Calcul()
    recettes, benefice = res["produits"], res["benefice"]
    coef_irs, coef_ss, justifier = ACTIVITES[o["activite"]]

    s = c.section(_g("Segurança social"))
    taux = b.ss_eni if o["eni"] else b.ss
    if o["premiere_annee"]:
        cot = ZERO
        c.ligne(s, _g("Exonération des douze premiers mois"), ZERO)
    else:
        if o["organizada"]:
            releve = max(benefice, ZERO)
            c.ligne(s, _g("Rendimento relevante : bénéfice de la comptabilité"), releve)
        else:
            releve = recettes * d(coef_ss)
            c.ligne(s, _g("Rendimento relevante (%(t)s %% des recettes)") % {"t": pct(d(coef_ss) * 100)}, releve)
        base = min(releve / 12, b.n("ias") * 12)
        cot = q(max(base * d(taux) / 100, b.n("ss_min")) * 12)
        c.ligne(s, _g("Contribution (%(t)s %%, base mensuelle plafonnée à %(m)s)") % {"t": pct(taux), "m": mt(b.n("ias") * 12, devise)}, cot, gras=True)

    s = c.section(_g("IRS – rendimento da categoria B"))
    if o["organizada"]:
        net_b = max(benefice - cot, ZERO)
        c.ligne(s, _g("Bénéfice"), benefice)
        c.ligne(s, _g("Segurança social"), cot, signe="−")
    else:
        net_b = recettes * d(coef_irs)
        c.ligne(s, _g("Recettes × coefficient %(c)s") % {"c": coef_irs.replace(".", ",")}, net_b)
        deductible = max(cot - recettes / 10, ZERO)
        if deductible:
            c.ligne(s, _g("Segurança social au-delà de 10 % des recettes"), deductible, signe="−")
        net_b -= deductible
        if justifier:
            forfait = max(b.n("deducao"), cot - deductible)
            manque = max(recettes * d("0.15") - forfait - res["charges"], ZERO)
            if manque:
                c.ligne(s, _g("Dépenses non justifiées (15 %% des recettes − %(f)s − frais comptabilisés)") % {"f": mt(forfait, devise)}, manque, signe="+")
            net_b += manque
        net_b = max(net_b, ZERO)
    c.ligne(s, _g("Rendimento tributável de l'activité"), net_b, gras=True)
    autres = max(d(o["autres_revenus"]), ZERO)
    if autres:
        c.ligne(s, _g("Autres revenus"), autres, signe="+")
    total = net_b + autres
    parts = 2 if o["couple"] else 1
    coleta = irs(total, b, parts)
    c.ligne(s, _g("Coleta (barème 2027, %(n)s part(s))") % {"n": parts}, coleta, gras=not autres)
    impot = q(coleta * net_b / total) if autres and total else coleta
    if autres:
        c.ligne(s, _g("Part due à l'activité (au prorata)"), impot, gras=True)
    if recettes > b.n("limite") and not o["organizada"]:
        c.a_verifier.append(_g("Recettes supérieures à %(s)s : la contabilidade organizada devient obligatoire l'année suivante selon les règles "
                               "de dépassement.") % {"s": mt(b.limite, devise)})
    c.notes.append(_g("Non calculés : mínimo de existência (13 580 €), deduções à coleta (famille, santé…), IRS Jovem, retenues à la source et "
                      "barèmes de Madère et des Açores. La segurança social suit en réalité les recettes des trois mois précédents."))
    return {"calcul": c, "cotisations": cot, "impot": impot, "net": q(benefice - cot - impot), "base": net_b,
            "base_libelle": _g("Rendimento tributável")}
