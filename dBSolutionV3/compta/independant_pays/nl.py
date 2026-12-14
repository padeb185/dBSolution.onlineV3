# -*- coding: utf-8 -*-
"""
Pays-Bas — eenmanszaak / zzp'er : winst uit onderneming (box 1).

Sources (consultées en décembre 2026) :
  • tarifs box 1 2026 (sous l'âge AOW) : 35,75 % jusqu'à 38 883 €, 37,56 % jusqu'à 78 426 €, 49,50 % au-delà —
    rijksoverheid.nl, belastingdienst.nl ;
  • zelfstandigenaftrek 1 200 €, startersaftrek 2 123 €, mkb-winstvrijstelling 12,7 %, déduction limitée à 37,56 %
    — kvk.nl « Belastingtarieven 2026 », pwc.nl ;
  • algemene heffingskorting 3 115 €, réduite de 6,398 % au-delà de 29 736 € ; arbeidskorting 2026 : 8,324 % jusqu'à
    11 965 €, + 31,009 % jusqu'à 25 845 €, + 1,95 % jusqu'à 45 592 € (maximum 5 685 €), − 6,51 % au-delà —
    belastingdienst.nl « Fiscale informatie 2026 », Staatscourant 2025-40487, grantthornton.nl ;
  • inkomensafhankelijke bijdrage Zvw 2026 : 4,85 % jusqu'à 79 409 € — belastingdienst.nl.
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "NL"
REGIME = _("Eenmanszaak – winst uit onderneming (box 1)")
LIVRES = _("Administration des recettes et des dépenses avec les pièces, registre des immobilisations, "
           "déclarations de TVA ; pas de comptes annuels publiés. Pièces à conserver sept ans (art. 52 AWR).")
SOURCES = [
    ("Belastingdienst – Heffingskortingen 2026", "https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/heffingskortingen"),
    ("Belastingdienst – Inkomensafhankelijke bijdrage Zvw 2026", "https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/inkomensafhankelijke_bijdrage_zorgverzekeringswet"),
    ("KVK – Belastingtarieven 2026", "https://www.kvk.nl/geldzaken/belastingtarieven-2026/"),
    ("Rijksoverheid – Tarieven box 1", "https://www.rijksoverheid.nl/onderwerpen/inkomstenbelasting/soorten-inkomstenbelasting"),
]

BAREMES = {2026: [
    Param("schijf1", _("Fin de la 1re tranche"), "38883", "montant"),
    Param("tarief1", _("Taux de la 1re tranche"), "35.75", "%"),
    Param("schijf2", _("Fin de la 2e tranche"), "78426", "montant"),
    Param("tarief2", _("Taux de la 2e tranche"), "37.56", "%"),
    Param("tarief3", _("Taux de la 3e tranche"), "49.50", "%"),
    Param("zelfstandigenaftrek", _("Zelfstandigenaftrek"), "1200", "montant"),
    Param("startersaftrek", _("Startersaftrek"), "2123", "montant"),
    Param("mkb", _("MKB-winstvrijstelling"), "12.7", "%"),
    Param("ahk_max", _("Algemene heffingskorting maximale"), "3115", "montant"),
    Param("ahk_start", _("Début de la réduction de l'AHK"), "29736", "montant"),
    Param("ahk_pct", _("Taux de réduction de l'AHK"), "6.398", "%"),
    Param("ak_g1", _("Arbeidskorting – 1er seuil"), "11965", "montant"),
    Param("ak_p1", _("Arbeidskorting – taux jusqu'au 1er seuil"), "8.324", "%"),
    Param("ak_g2", _("Arbeidskorting – 2e seuil"), "25845", "montant"),
    Param("ak_p2", _("Arbeidskorting – taux jusqu'au 2e seuil"), "31.009", "%"),
    Param("ak_g3", _("Arbeidskorting – 3e seuil"), "45592", "montant"),
    Param("ak_p3", _("Arbeidskorting – taux jusqu'au 3e seuil"), "1.95", "%"),
    Param("ak_max", _("Arbeidskorting maximale"), "5685", "montant"),
    Param("ak_afbouw", _("Arbeidskorting – taux de réduction"), "6.51", "%"),
    Param("zvw", _("Bijdrage Zvw"), "4.85", "%"),
    Param("zvw_max", _("Maximumbijdrage-inkomen Zvw"), "79409", "montant"),
]}

OPTIONS = [
    Option("urencriterium", _("Urencriterium rempli (au moins 1 225 heures)"), "bool", True),
    Option("starter", _("Starter (startersaftrek)"), "bool", False),
    Option("ander_inkomen", _("Autre revenu de travail et logement (box 1)"), "decimal", "0"),
]


def seuil(b, o):
    return None


def arbeidskorting(inkomen, b):
    x = max(d(inkomen), ZERO)
    if x <= b.n("ak_g1"):
        return q(x * b.n("ak_p1") / 100)
    k1 = b.n("ak_g1") * b.n("ak_p1") / 100
    if x <= b.n("ak_g2"):
        return q(k1 + (x - b.n("ak_g1")) * b.n("ak_p2") / 100)
    k2 = k1 + (b.n("ak_g2") - b.n("ak_g1")) * b.n("ak_p2") / 100
    if x <= b.n("ak_g3"):
        return q(min(k2 + (x - b.n("ak_g2")) * b.n("ak_p3") / 100, b.n("ak_max")))
    return q(max(b.n("ak_max") - (x - b.n("ak_g3")) * b.n("ak_afbouw") / 100, ZERO))


def heffingskorting(inkomen, b):
    x = max(d(inkomen), ZERO)
    if x <= b.n("ahk_start"):
        return b.n("ahk_max")
    return q(max(b.n("ahk_max") - (x - b.n("ahk_start")) * b.n("ahk_pct") / 100, ZERO))


def estimer(res, o, b, annee, devise):
    c = Calcul()
    winst = res["benefice"]
    s = c.section(_g("Bénéfice imposable"))
    c.ligne(s, _g("Winst uit onderneming"), winst)
    aftrek = ZERO
    if o["urencriterium"]:
        aftrek = b.n("zelfstandigenaftrek") + (b.n("startersaftrek") if o["starter"] else ZERO)
        aftrek = min(aftrek, max(winst, ZERO))
        c.ligne(s, _g("Ondernemersaftrek (zelfstandigenaftrek%(s)s)") % {"s": _g(" et startersaftrek") if o["starter"] else ""}, aftrek, signe="−")
    na = winst - aftrek
    mkb = q(max(na, ZERO) * b.n("mkb") / 100)
    c.ligne(s, _g("MKB-winstvrijstelling (%(t)s %%)") % {"t": pct(b.mkb)}, mkb, signe="−")
    belastbaar = q(max(na - mkb, ZERO))
    c.ligne(s, _g("Belastbare winst"), belastbaar, gras=True)

    s = c.section(_g("Inkomstenbelasting et cotisations nationales (box 1)"))
    ander = d(o["ander_inkomen"])
    inkomen = belastbaar + ander
    tranches = [(b.schijf1, b.tarief1), (b.schijf2, b.tarief2), (None, b.tarief3)]
    bruto = bareme(inkomen, tranches)
    if ander:
        c.ligne(s, _g("Autre revenu box 1"), ander, signe="+")
    c.ligne(s, _g("Impôt selon les tranches (%(a)s / %(b)s / %(c)s %%)") % {"a": pct(b.tarief1), "b": pct(b.tarief2), "c": pct(b.tarief3)}, bruto)
    # Aftrekbeperking : ondernemersaftrek et MKB ne rapportent pas plus que le taux de la 2e tranche
    boven = max(inkomen - b.n("schijf2"), ZERO)
    beperking = q(min(aftrek + mkb, boven) * (b.n("tarief3") - b.n("tarief2")) / 100)
    if beperking:
        c.ligne(s, _g("Limitation de la déduction au taux de %(t)s %%") % {"t": pct(b.tarief2)}, beperking, signe="+")
    ahk = heffingskorting(inkomen, b)
    ak = arbeidskorting(winst + ander, b)
    c.ligne(s, _g("Algemene heffingskorting"), ahk, signe="−")
    c.ligne(s, _g("Arbeidskorting"), ak, signe="−")
    ib_tot = max(bruto + beperking - ahk - ak, ZERO)
    ib = q(ib_tot * belastbaar / inkomen) if ander and inkomen > 0 else q(ib_tot)
    c.ligne(s, _g("Impôt dû sur le revenu de l'activité"), ib, gras=True)

    s = c.section(_g("Zorgverzekeringswet"))
    zvw = q(min(belastbaar, b.n("zvw_max")) * b.n("zvw") / 100)
    c.ligne(s, _g("Bijdrage Zvw (%(t)s %% jusqu'à %(m)s)") % {"t": pct(b.zvw), "m": mt(b.zvw_max, devise)}, zvw, gras=True)
    c.notes.append(_g("La prime de base de l'assurance maladie (zorgverzekering) et les assurances volontaires "
                      "(AOV, pension) ne sont pas comprises. Aftrekbeperking estimée simplement."))
    return {"calcul": c, "cotisations": zvw, "impot": ib, "net": q(winst - zvw - ib), "base": winst,
            "base_libelle": _g("Bénéfice")}
