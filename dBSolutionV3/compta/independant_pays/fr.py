# -*- coding: utf-8 -*-
"""
France — micro-entrepreneur (régime micro-fiscal et micro-social simplifié).

Sources (consultées en décembre 2026) :
  • taux de cotisations 2026 : 12,3 % vente (BIC), 21,2 % prestations BIC, 25,6 % BNC (SSI), 23,2 % CIPAV ;
    plafonds de CA 2026 : 203 100 € (vente, hébergement) et 83 600 € (prestations) — l-expert-comptable.com,
    lecoindesentrepreneurs.fr, circulaire CNAV 2025-23 ;
  • taux ACRE 2026 (6,2 / 10,6 / 12,8 / 13,4 %) — economie.gouv.fr, « Micro-entreprises : quel est le montant de
    vos cotisations sociales ? » (06/03/2026) ;
  • versement libératoire 1 / 1,7 / 2,2 % et contribution à la formation professionnelle 0,1 / 0,3 / 0,2 % —
    legisocial.fr « Cotisations sociales auto-entrepreneurs 2026 » ;
  • abattements forfaitaires 71 / 50 / 34 %, minimum 305 € (art. 50-0 et 102 ter du CGI) ;
  • barème de l'impôt sur le revenu (loi n° 2026-103 du 19 février 2026 de finances pour 2026, revenus 2025) :
    11 600 / 29 579 / 84 577 / 181 917 €, 0 / 11 / 30 / 41 / 45 % ; plafond du quotient familial 1 807 € par
    demi-part — service-public.gouv.fr, BOFiP 14954-PGP, moneyvox.fr.
Le barème des revenus 2026 (loi de finances pour 2027) est repris de celui des revenus 2025 tant qu'il n'est pas
publié : à mettre à jour dans la page « Barème ».
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, bareme, d, mt, pct, q, ZERO

CODE = "FR"
REGIME = _("Micro-entrepreneur (régime micro-fiscal et micro-social)")
LIVRES = _("Livre des recettes (chronologique, avec le mode d'encaissement) et, pour la vente de marchandises ou "
           "la fourniture de logement, registre des achats (art. L123-28 du Code de commerce). Pas de bilan ni de "
           "compte de résultat ; factures à conserver dix ans.")
SOURCES = [
    ("Service-Public.fr – Barème de l'impôt sur le revenu", "https://www.service-public.gouv.fr/particuliers/vosdroits/F1419"),
    ("Économie.gouv – Cotisations sociales des micro-entreprises", "https://www.economie.gouv.fr/entreprises/gerer-sa-micro-entreprise/micro-entreprises-quel-est-le-montant-de-vos-cotisations-sociales"),
    ("BOFiP – Indexation du barème (revenus 2025)", "https://bofip.impots.gouv.fr/bofip/14954-PGP.html"),
    ("Legisocial – Cotisations sociales auto-entrepreneurs 2026", "https://www.legisocial.fr/reperes-sociaux/cotisations-sociales-auto-entrepreneurs-2026.html"),
]

ACTIVITES = [("VENTE", _("Vente de marchandises, hébergement (BIC)")),
             ("BIC", _("Prestations de services commerciales ou artisanales (BIC)")),
             ("BNC", _("Professions libérales non réglementées (BNC, SSI)")),
             ("CIPAV", _("Professions libérales réglementées (CIPAV)"))]

BAREMES = {2026: [
    Param("taux_VENTE", _("Cotisations – vente (BIC)"), "12.3", "%"),
    Param("taux_BIC", _("Cotisations – prestations BIC"), "21.2", "%"),
    Param("taux_BNC", _("Cotisations – libéral BNC (SSI)"), "25.6", "%"),
    Param("taux_CIPAV", _("Cotisations – libéral CIPAV"), "23.2", "%"),
    Param("acre_VENTE", _("Taux ACRE – vente"), "6.2", "%"),
    Param("acre_BIC", _("Taux ACRE – prestations BIC"), "10.6", "%"),
    Param("acre_BNC", _("Taux ACRE – libéral BNC"), "12.8", "%"),
    Param("acre_CIPAV", _("Taux ACRE – libéral CIPAV"), "13.4", "%"),
    Param("vl_VENTE", _("Versement libératoire – vente"), "1.0", "%"),
    Param("vl_BIC", _("Versement libératoire – prestations BIC"), "1.7", "%"),
    Param("vl_BNC", _("Versement libératoire – libéral"), "2.2", "%"),
    Param("cfp_commercant", _("Formation professionnelle – commerçant"), "0.1", "%"),
    Param("cfp_artisan", _("Formation professionnelle – artisan"), "0.3", "%"),
    Param("cfp_liberal", _("Formation professionnelle – libéral"), "0.2", "%"),
    Param("abatt_VENTE", _("Abattement forfaitaire – vente"), "71", "%"),
    Param("abatt_BIC", _("Abattement forfaitaire – prestations BIC"), "50", "%"),
    Param("abatt_BNC", _("Abattement forfaitaire – BNC"), "34", "%"),
    Param("abatt_min", _("Abattement minimum"), "305", "montant"),
    Param("seuil_vente", _("Plafond de chiffre d'affaires – vente"), "203100", "montant"),
    Param("seuil_services", _("Plafond de chiffre d'affaires – prestations"), "83600", "montant"),
    Param("ir_t1", _("IR – fin de la tranche à 0 %"), "11600", "montant"),
    Param("ir_t2", _("IR – fin de la tranche à 11 %"), "29579", "montant"),
    Param("ir_t3", _("IR – fin de la tranche à 30 %"), "84577", "montant"),
    Param("ir_t4", _("IR – fin de la tranche à 41 %"), "181917", "montant"),
    Param("qf_plafond", _("Plafond de l'avantage par demi-part"), "1807", "montant"),
]}

OPTIONS = [
    Option("activite", _("Activité"), "choix", "BIC", ACTIVITES),
    Option("artisan", _("Artisan (inscrit au répertoire des métiers)"), "bool", False),
    Option("acre", _("ACRE (taux réduit de début d'activité)"), "bool", False),
    Option("versement_liberatoire", _("Option pour le versement libératoire de l'impôt"), "bool", False,
           aide=_("Possible si le revenu fiscal de référence N-2 ne dépasse pas la limite de la 2e tranche par part.")),
    Option("parts", _("Nombre de parts du foyer fiscal"), "decimal", "1"),
    Option("couple", _("Marié ou pacsé (imposition commune)"), "bool", False),
    Option("autres_revenus", _("Autres revenus nets imposables du foyer"), "decimal", "0"),
]


def seuil(b, o):
    return b.n("seuil_vente") if o["activite"] == "VENTE" else b.n("seuil_services")


def _ir(revenu, parts, b):
    tranches = [(b.ir_t1, 0), (b.ir_t2, 11), (b.ir_t3, 30), (b.ir_t4, 41), (None, 45)]
    parts = max(d(parts), d(1))
    return bareme(d(revenu) / parts, tranches) * parts


def estimer(res, o, b, annee, devise):
    c = Calcul()
    act = o["activite"] or "BIC"
    ca = max(res["produits"], ZERO)
    s = c.section(_g("Cotisations sociales (micro-social, sur le chiffre d'affaires encaissé)"))
    c.ligne(s, _g("Chiffre d'affaires de l'année"), ca)
    taux = b.n(("acre_" if o["acre"] else "taux_") + act)
    cotis = q(ca * taux / 100)
    c.ligne(s, _g("Cotisations et contributions sociales (%(t)s %%)") % {"t": pct(taux)}, cotis, signe="−")
    cle_cfp = "cfp_liberal" if act in ("BNC", "CIPAV") else ("cfp_artisan" if o["artisan"] else "cfp_commercant")
    cfp = q(ca * b.n(cle_cfp) / 100)
    c.ligne(s, _g("Contribution à la formation professionnelle (%(t)s %%)") % {"t": pct(b[cle_cfp])}, cfp, signe="−")
    social = cotis + cfp

    s = c.section(_g("Impôt sur le revenu"))
    if o["versement_liberatoire"]:
        vl = b.n("vl_" + ("BNC" if act in ("BNC", "CIPAV") else act))
        impot = q(ca * vl / 100)
        c.ligne(s, _g("Versement libératoire (%(t)s %% du chiffre d'affaires)") % {"t": pct(vl)}, impot, gras=True)
    else:
        abatt_t = b.n("abatt_" + ("BNC" if act in ("BNC", "CIPAV") else act))
        abatt = max(q(ca * abatt_t / 100), min(b.n("abatt_min"), ca))
        benef = ca - abatt
        c.ligne(s, _g("Abattement forfaitaire pour frais (%(t)s %%, minimum %(m)s)") % {"t": pct(abatt_t), "m": mt(b.abatt_min, devise)}, abatt, signe="−")
        c.ligne(s, _g("Bénéfice imposable de la micro-entreprise"), benef, gras=True)
        revenu = benef + d(o["autres_revenus"])
        if o["autres_revenus"]:
            c.ligne(s, _g("Autres revenus du foyer"), o["autres_revenus"], signe="+")
        parts = max(d(o["parts"]), d(1))
        base = d(2) if o["couple"] else d(1)
        ir_parts = _ir(revenu, parts, b)
        ir_base = _ir(revenu, base, b)
        demi = (parts - base) * 2
        plafonne = ir_base - b.n("qf_plafond") * demi
        ir_foyer = q(max(ir_parts, plafonne, ZERO))
        c.ligne(s, _g("Impôt du foyer selon le barème (%(p)s parts, quotient familial plafonné)") % {"p": pct(parts)}, ir_foyer)
        impot = q(ir_foyer * benef / revenu) if revenu > 0 and o["autres_revenus"] else ir_foyer
        if o["autres_revenus"]:
            c.ligne(s, _g("Part de l'impôt due à la micro-entreprise (au prorata)"), impot, gras=True)
        c.notes.append(_g("La décote, les réductions et crédits d'impôt et les prélèvements sociaux sur les autres "
                          "revenus ne sont pas calculés."))
    if res["charges"]:
        c.notes.append(_g("En micro-entreprise, les charges réelles (%(c)s) ne sont pas déductibles : l'abattement "
                          "forfaitaire les remplace. Si elles dépassent l'abattement, le régime réel peut être plus "
                          "favorable.") % {"c": mt(res["charges"], devise)})
    c.notes.append(_g("Barème de l'impôt sur le revenu : loi de finances pour 2026 (revenus 2025), repris tant que le "
                      "barème des revenus de l'année n'est pas publié."))
    net = q(ca - social - impot - res["charges"])
    return {"calcul": c, "cotisations": social, "impot": impot, "net": net, "base": ca,
            "base_libelle": _g("Chiffre d'affaires")}
