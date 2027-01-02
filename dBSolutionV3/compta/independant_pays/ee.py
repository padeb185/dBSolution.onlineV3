# -*- coding: utf-8 -*-
"""
Estonie — füüsilisest isikust ettevõtja (FIE) ou ettevõtluskonto.

Sources (consultées le 2 janvier 2027) :
  • sotsiaalmaks 33 % du bénéfice divisé par 1,33 ; plafond de dix salaires minimums mensuels, mois par mois ; les étudiants et les retraités
    n'ont pas de minimum — emta.ee ; minimum 2027 de 312,18 € par mois (946 €) — emta.ee ;
  • tulumaks 22 %, maksuvaba tulu 8 400 € — emta.ee, debit.ee ; exemple à 40 000 € — companyforbusiness.ee ;
  • ettevõtluskonto : 20 % des encaissements (22, 24 ou 26 % avec le II sammas), 40 000 € par an au plus — tahelend.ee, debit.ee.
Le plafond 2027 suppose un salaire minimum de 946 € jusqu'en mars et de 997 € ensuite (règlement non publié selon 777.ee).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, q, ZERO

CODE = "EE"
REGIME = _("FIE ou ettevõtluskonto")
LIVRES = _("FIE : comptabilité de caisse ou d'engagement, déclaration E avec la déclaration annuelle A. Ettevõtluskonto : aucun livre, la banque retient l'impôt.")
SOURCES = [
    ("EMTA – Füüsilisest isikust ettevõtja", "https://www.emta.ee/ariklient/registreerimine-ettevotlus/ettevotjale/fuusilisest-isikust-ettevotjale-fie/sotsiaalmaks"),
    ("EMTA – Maksumuudatused 2027", "https://emta.ee/uudised/maksumuudatused-2027-aastal"),
]

BAREMES = {2027: [
    Param("sm", _("Sotsiaalmaks"), "33", "%"),
    Param("sm_min", _("Base mensuelle minimale (kuumäär)"), "946", "montant"),
    Param("sm_max", _("Base annuelle maximale (à confirmer)"), "118110", "montant"),
    Param("tm", _("Tulumaks"), "22", "%"),
    Param("vaba", _("Maksuvaba tulu (par an)"), "8400", "montant"),
    Param("konto", _("Ettevõtluskonto – impôt"), "20", "%"),
    Param("konto_max", _("Ettevõtluskonto – limite annuelle"), "40000", "montant"),
]}

OPTIONS = [
    Option("konto", _("Ettevõtluskonto"), "bool", False),
    Option("sammas", _("II pensionisammas"), "choix", "0", [("0", _("Non")), ("2", "2 %"), ("4", "4 %"), ("6", "6 %")]),
    Option("sans_minimum", _("Pas de sotsiaalmaks minimum (salarié, étudiant, retraité)"), "bool", False),
]


def seuil(b, o):
    return b.n("konto_max") if o["konto"] else None


def estimer(res, o, b, annee, devise):
    c = Calcul()
    recettes, benefice = res["produits"], res["benefice"]
    sammas = d(o["sammas"])
    if o["konto"]:
        s = c.section(_g("Ettevõtluskonto"))
        c.ligne(s, _g("Encaissements"), recettes)
        taux = b.n("konto") + sammas
        impot = q(recettes * taux / 100)
        c.ligne(s, _g("Impôt retenu (%(t)s %%)") % {"t": pct(taux)}, impot, gras=True)
        if recettes > b.n("konto_max"):
            c.a_verifier.append(_g("Encaissements supérieurs à %(m)s : il faut passer au statut de FIE ou à une société.") % {"m": mt(b.konto_max, devise)})
        c.notes.append(_g("Cet impôt unique comprend l'impôt sur le revenu et le sotsiaalmaks. Les frais ne sont pas déductibles, mais ils réduisent le montant qui vous reste."))
        return {"calcul": c, "cotisations": ZERO, "impot": impot, "net": q(benefice - impot), "base": recettes, "base_libelle": _g("Encaissements")}

    avant = max(benefice, ZERO)
    s = c.section(_g("Sotsiaalmaks"))
    c.ligne(s, _g("Bénéfice"), avant)
    base = min(avant / (1 + b.n("sm") / 100), b.n("sm_max"))
    c.ligne(s, _g("Base (bénéfice ÷ 1,33)"), q(base))
    sm = q(base * b.n("sm") / 100)
    mini = ZERO if o["sans_minimum"] else q(b.n("sm_min") * b.n("sm") / 100) * 12
    if sm < mini:
        sm = mini
        c.ligne(s, _g("Sotsiaalmaks minimum (12 × %(m)s)") % {"m": mt(mini / 12, devise)}, sm)
    else:
        c.ligne(s, _g("Sotsiaalmaks (%(t)s %%)") % {"t": pct(b.sm)}, sm)
    pension = q(base * sammas / 100)
    if pension:
        c.ligne(s, _g("Kogumispension (%(t)s %%)") % {"t": o["sammas"]}, pension)
    cot = sm + pension
    c.ligne(s, _g("Total des cotisations"), cot, gras=True)

    s = c.section(_g("Tulumaks"))
    apres = max(avant - cot, ZERO)
    c.ligne(s, _g("Bénéfice après cotisations"), apres)
    vaba = min(b.n("vaba"), apres)
    c.ligne(s, _g("Maksuvaba tulu"), vaba, signe="−")
    impot = q((apres - vaba) * b.n("tm") / 100)
    c.ligne(s, _g("Tulumaks (%(t)s %%)") % {"t": pct(b.tm)}, impot, gras=True)
    c.notes.append(_g("Année complète. Le sotsiaalmaks minimum peut être réduit par celui que verse un employeur. Non calculés : pertes reportées, déduction propre aux "
                      "agriculteurs, autres revenus."))
    return {"calcul": c, "cotisations": cot, "impot": impot, "net": q(benefice - cot - impot), "base": avant, "base_libelle": _g("Bénéfice")}
