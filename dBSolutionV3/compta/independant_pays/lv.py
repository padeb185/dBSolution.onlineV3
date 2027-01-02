# -*- coding: utf-8 -*-
"""
Lettonie — saimnieciskās darbības veicējs : régime général (IIN et VSAOI) ou mikrouzņēmumu nodoklis.

Sources (consultées le 2 janvier 2027) :
  • VSAOI 31,07 % de 820 € par mois et 10 % du reste, 10 % seulement sous 820 € ; objet maximal 105 300 € ; IIN 25,5 %, 33 % au-delà de 105 300 €
    et 3 % de plus au-delà de 200 000 € ; neapliekamais minimums 6 840 € ; MUN 25 %, 10 % pour les débutants — irskaidrs.lv, fm.gov.lv, mk.gov.lv ;
  • plus de VSAOI minimales pour les indépendants depuis 2026 — vid.gov.lv.
La déduction des VSAOI avant l'IIN est confirmée par les écarts annuels publiés par irskaidrs.lv (reproduits en test).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "LV"
REGIME = _("Saimnieciskās darbības veicējs ou mikrouzņēmumu nodoklis")
LIVRES = _("Saimnieciskās darbības ieņēmumu un izdevumu uzskaites žurnāls (comptabilité simple) ; déclaration annuelle D3, rapport trimestriel des VSAOI.")
SOURCES = [
    ("Ir skaidrs – Pašnodarbinātā nodokļi 2027", "https://irskaidrs.lv/celvedis/nodokli-2027"),
    ("Finanšu ministrija – Izmaiņas 2027", "https://www.fm.gov.lv/lv/izmainas-nodoklu-un-finansu-joma-sakot-ar-2027-gadu"),
]

BAREMES = {2027: [
    Param("alga", _("Salaire minimum mensuel"), "820", "montant"),
    Param("vsaoi", _("VSAOI – taux complet"), "31.07", "%"),
    Param("pensija", _("VSAOI – pension seule"), "10", "%"),
    Param("objekts_max", _("VSAOI – objet annuel maximal"), "105300", "montant"),
    Param("iin1", _("IIN"), "25.5", "%"),
    Param("iin2", _("IIN – taux supérieur"), "33", "%"),
    Param("iin_seuil", _("IIN – seuil du taux supérieur"), "105300", "montant"),
    Param("iin3", _("IIN – supplément des hauts revenus"), "3", "%"),
    Param("iin_seuil2", _("IIN – seuil du supplément"), "200000", "montant"),
    Param("minimums", _("Neapliekamais minimums (par an)"), "6840", "montant"),
    Param("apgadajamie", _("Abattement par personne à charge (par an)"), "3000", "montant"),
    Param("mun", _("Mikrouzņēmumu nodoklis"), "25", "%"),
    Param("mun_ies", _("Mikrouzņēmumu nodoklis – débutants (dès le 1er avril)"), "10", "%"),
    Param("ies_max", _("Débutants – chiffre d'affaires maximal"), "12000", "montant"),
]}

OPTIONS = [
    Option("regime", _("Régime"), "choix", "general", [("general", _("Général (IIN et VSAOI)")), ("mun", _("Mikrouzņēmumu nodoklis")),
                                                        ("iesacejs", _("Mikrouzņēmumu nodoklis – débutant"))]),
    Option("apgadajamie", _("Personnes à charge"), "entier", 0),
]


def seuil(b, o):
    return b.n("ies_max") if o["regime"] == "iesacejs" else None


def estimer(res, o, b, annee, devise):
    c = Calcul()
    recettes, benefice = res["produits"], res["benefice"]
    if o["regime"] != "general":
        deb = o["regime"] == "iesacejs"
        s = c.section(_g("Mikrouzņēmumu nodoklis"))
        c.ligne(s, _g("Chiffre d'affaires"), recettes)
        taux = b.mun_ies if deb else b.mun
        impot = q(recettes * d(taux) / 100)
        c.ligne(s, _g("Impôt (%(t)s %%)") % {"t": pct(taux)}, impot, gras=True)
        if deb and recettes > b.n("ies_max"):
            c.a_verifier.append(_g("Chiffre d'affaires supérieur à %(m)s : le taux des débutants n'est plus possible.") % {"m": mt(b.ies_max, devise)})
        c.notes.append(_g("Les frais ne sont pas déductibles. Les limites du régime et le régime des débutants (clients particuliers, pas de salarié, compte séparé) "
                          "sont à vérifier avant de choisir."))
        return {"calcul": c, "cotisations": ZERO, "impot": impot, "net": q(benefice - impot), "base": recettes, "base_libelle": _g("Chiffre d'affaires")}

    avant = max(benefice, ZERO)
    s = c.section("VSAOI")
    mois = min(avant, b.n("objekts_max")) / 12
    c.ligne(s, _g("Bénéfice moyen par mois"), q(mois))
    alga = b.n("alga")
    if mois >= alga:
        plein = q(alga * b.n("vsaoi") / 100) * 12
        reste = q((mois - alga) * b.n("pensija") / 100) * 12
        c.ligne(s, _g("%(t)s %% de %(m)s × 12") % {"t": pct(b.vsaoi), "m": mt(alga, devise)}, plein)
    else:
        plein, reste = ZERO, q(mois * b.n("pensija") / 100) * 12
    c.ligne(s, _g("Pension seule (%(t)s %% du reste)") % {"t": pct(b.pensija)}, reste)
    cot = plein + reste
    c.ligne(s, _g("Total des VSAOI"), cot, gras=True)

    s = c.section(_g("Iedzīvotāju ienākuma nodoklis (IIN)"))
    apres = max(avant - cot, ZERO)
    c.ligne(s, _g("Bénéfice après VSAOI"), apres)
    abat = min(b.n("minimums") + b.n("apgadajamie") * int(o["apgadajamie"] or 0), apres)
    c.ligne(s, _g("Abattements"), abat, signe="−")
    imposable = apres - abat
    c.ligne(s, _g("Revenu imposable"), imposable, gras=True)
    impot = bareme(imposable, [(b.iin_seuil, b.n("iin1")), (b.iin_seuil2, b.n("iin2")), (None, b.n("iin2") + b.n("iin3"))])
    c.ligne(s, _g("IIN (%(a)s à %(b)s %%)") % {"a": pct(b.iin1), "b": pct(b.n("iin2") + b.n("iin3"))}, impot, gras=True)
    c.notes.append(_g("Bénéfice supposé réparti également sur douze mois. La limite de 80 %% des recettes pour les frais, appliquée depuis 2018, n'est pas contrôlée ici : "
                      "vérifiez si elle est toujours en vigueur. Non calculés : autres revenus, soins et études.") % {})
    return {"calcul": c, "cotisations": cot, "impot": impot, "net": q(benefice - cot - impot), "base": avant, "base_libelle": _g("Bénéfice")}
