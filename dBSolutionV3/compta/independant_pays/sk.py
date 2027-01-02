# -*- coding: utf-8 -*-
"""
Slovaquie — SZČO (živnostník).

Sources (consultées le 2 janvier 2027) :
  • sociálne poistenie 33,15 %, base mensuelle de 972 € à 17 820 € ; mikroodvod 139,61 € ; zdravotné poistenie 16 %, base minimale
    810 € ; base = bénéfice avant cotisations / 1,486 — podnikajte.sk, jaspis.sk, finsider.sk ;
  • impôt 15 % si les recettes ne dépassent pas 100 000 €, sinon 19, 25, 30 et 35 % — podnikajte.sk ; nezdaniteľná časť 6 199,62 €, réduite
    au-delà de 27 101,20 € de base — slowakei.ahk.de, bezucto.sk (exemple à 36 000 €) ;
  • paušálne výdavky 60 %, 20 000 € au plus — finsider.sk ; exemple à 48 000 € — uctujto.sk.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "SK"
REGIME = _("SZČO – daňová evidencia ou paušálne výdavky")
LIVRES = _("Daňová evidencia ou jednoduché účtovníctvo ; avec le forfait de frais, recettes, stocks et créances. Pièces à conserver dix ans.")
SOURCES = [
    ("Podnikajte.sk – Odvody SZČO od 1.1.2027", "https://www.podnikajte.sk/socialne-a-zdravotne-odvody/odvody-szco-zivnostnikov-od-1-1-2027"),
    ("Podnikajte.sk – Sadzby dane 2027", "https://www.podnikajte.sk/dan-z-prijmov/sadzby-dane-z-prijmov-fyzickych-osob-v-roku-2027"),
    ("Účtuj to – Živnosť alebo s. r. o. 2027", "https://www.uctujto.sk/zivnost-alebo-sro-2027-dane-odvody-dochodok/"),
]

BAREMES = {2027: [
    Param("social", _("Sociálne poistenie"), "33.15", "%"),
    Param("social_min", _("Social – base mensuelle minimale"), "972", "montant"),
    Param("social_max", _("Social – base mensuelle maximale"), "17820", "montant"),
    Param("mikro", _("Mikroodvod (par mois)"), "139.61", "montant"),
    Param("sante", _("Zdravotné poistenie"), "16", "%"),
    Param("sante_min", _("Santé – base mensuelle minimale"), "810", "montant"),
    Param("koeficient", _("Coefficient de la base"), "1.486"),
    Param("ncz", _("Nezdaniteľná časť"), "6199.62", "montant"),
    Param("ncz_seuil", _("Nezdaniteľná časť – début de la réduction"), "27101.20", "montant"),
    Param("seuil15", _("Recettes maximales pour le taux de 15 %"), "100000", "montant"),
    Param("taux15", _("Impôt – taux réduit"), "15", "%"),
    Param("t1", _("Impôt – limite de la tranche à 19 %"), "45700.06", "montant"),
    Param("t2", _("Impôt – limite de la tranche à 25 %"), "62704.73", "montant"),
    Param("t3", _("Impôt – limite de la tranche à 30 %"), "77938.08", "montant"),
    Param("forfait_max", _("Forfait de frais – maximum"), "20000", "montant"),
]}

OPTIONS = [
    Option("forfait", _("Forfait de frais de 60 % (paušálne výdavky)"), "bool", False),
    Option("sociale", _("Assurance sociale"), "choix", "NORMAL",
           [("NORMAL", _("Cotisation normale")), ("MIKRO", _("Mikroodvod (petits revenus)")), ("AUCUNE", _("Pas encore affilié (début d'activité)"))]),
    Option("salarie", _("Aussi salarié (pas de minimum pour la santé)"), "bool", False),
]


def seuil(b, o):
    return None


def nezdanitelna(base, b):
    """Réduite d'un tiers du dépassement."""
    return max(q(b.n("ncz") - max(d(base) - b.n("ncz_seuil"), ZERO) / 3), ZERO)


def estimer(res, o, b, annee, devise):
    c = Calcul()
    recettes, benefice = res["produits"], res["benefice"]
    s = c.section(_g("Bénéfice avant cotisations"))
    if o["forfait"]:
        frais = min(q(recettes * d("0.6")), b.n("forfait_max"))
        avant = max(recettes - frais, ZERO)
        c.ligne(s, _g("Recettes"), recettes)
        c.ligne(s, _g("Forfait de frais (60 %%, maximum %(m)s)") % {"m": mt(b.forfait_max, devise)}, frais, signe="−")
    else:
        avant = max(benefice, ZERO)
    c.ligne(s, _g("Bénéfice avant cotisations"), avant, gras=True)

    s = c.section(_g("Cotisations sociales"))
    mois = q(avant / b.n("koeficient") / 12)
    c.ligne(s, _g("Base mensuelle (bénéfice / %(k)s / 12)") % {"k": pct(b.koeficient)}, mois)
    if o["sociale"] == "NORMAL":
        social = q(min(max(mois, b.n("social_min")), b.n("social_max")) * b.n("social") / 100) * 12
        c.ligne(s, _g("Sociálne poistenie (%(t)s %%)") % {"t": pct(b.social)}, social)
    elif o["sociale"] == "MIKRO":
        social = b.n("mikro") * 12
        c.ligne(s, _g("Mikroodvod (12 × %(m)s)") % {"m": mt(b.mikro, devise)}, social)
    else:
        social = ZERO
    sante = q((mois if o["salarie"] else max(mois, b.n("sante_min"))) * b.n("sante") / 100) * 12
    c.ligne(s, _g("Zdravotné poistenie (%(t)s %%)") % {"t": pct(b.sante)}, sante)
    cot = social + sante
    c.ligne(s, _g("Total des cotisations"), cot, gras=True)

    s = c.section(_g("Daň z príjmov"))
    base = max(avant - cot, ZERO)
    c.ligne(s, _g("Základ dane (bénéfice − cotisations)"), base)
    ncz = min(nezdanitelna(base, b), base)
    c.ligne(s, _g("Nezdaniteľná časť"), ncz, signe="−")
    imposable = base - ncz
    c.ligne(s, _g("Revenu imposable"), imposable, gras=True)
    if recettes <= b.n("seuil15"):
        impot = q(imposable * b.n("taux15") / 100)
        libelle = _g("Impôt (%(t)s %%)") % {"t": pct(b.taux15)}
    else:
        impot = bareme(imposable, [(b.t1, 19), (b.t2, 25), (b.t3, 30), (None, 35)])
        libelle = _g("Impôt (19, 25, 30 et 35 %)")
    c.ligne(s, libelle, impot, gras=True)
    c.notes.append(_g("Cotisations calculées sur le bénéfice de l'année et supposées payées dans l'année ; en réalité, la cotisation sociale suit la "
                      "déclaration de l'année précédente. Non calculés : daňový bonus pour enfants, abattement du conjoint, transakčná daň."))
    return {"calcul": c, "cotisations": q(cot), "impot": impot, "net": q(benefice - cot - impot), "base": avant,
            "base_libelle": _g("Bénéfice avant cotisations")}
