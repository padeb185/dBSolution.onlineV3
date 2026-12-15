# -*- coding: utf-8 -*-
"""
Allemagne — Einzelunternehmer / Freiberufler : Einnahmen-Überschuss-Rechnung (EÜR, § 4 Abs. 3 EStG).

Sources (consultées en décembre 2026) :
  • Einkommensteuertarif 2026, § 32a EStG (Grundfreibetrag 12 348 €, formules des zones) — gesetze-im-internet.de,
    buzer.de (Steuerfortentwicklungsgesetz, art. 2), finanzamt.nrw.de ;
  • Solidaritätszuschlag 2026 : Freigrenze 20 350 € / 40 700 €, Milderungszone 11,9 % — haufe.de, tk.de ;
  • GKV 2026 : 14,6 % (14,0 % sans indemnités journalières), Zusatzbeitrag moyen 2,9 %, BBG 69 750 € / an —
    bundesgesundheitsministerium.de ; Pflegeversicherung 3,6 % (4,2 % sans enfant) — R+V « Sozialversicherungs-
    größen 2026 » ; Mindestbemessungsgrundlage 2026 = 1/90 × Bezugsgröße 3 955 € × 30 = 1 318,33 € / mois ;
  • Gewerbesteuer : Freibetrag 24 500 €, Steuermesszahl 3,5 % (§ 11 GewStG), imputation 4,0 × Messbetrag
    (§ 35 EStG) ;
  • Buchführungspflicht (§ 141 AO) au-delà de 800 000 € de chiffre d'affaires ou 80 000 € de bénéfice ;
  • Freibeträge für Kinder 2026 : 4 878 € par parent (3 414 € Kinderfreibetrag + 1 464 € BEA), 9 756 € par enfant
    en Zusammenveranlagung ; Kindergeld 259 € par mois (§ 32 al. 6 EStG, § 66 EStG) — BMF Monatsbericht
    février 2026, lto.de ; Günstigerprüfung (§ 31 EStG).
"""
from django.utils.translation import gettext as _g, gettext_lazy as _

from .base import Calcul, Option, Param, d, mt, pct, plancher, q, ZERO

CODE = "DE"
REGIME = _("Einnahmen-Überschuss-Rechnung (EÜR, § 4 Abs. 3 EStG)")
LIVRES = _("Enregistrement chronologique des recettes et des dépenses (encaissements / décaissements), "
           "Anlagenverzeichnis des biens amortissables, formulaire Anlage EÜR joint à la déclaration "
           "d'impôt sur le revenu ; pièces à conserver 8 à 10 ans (GoBD).")
SOURCES = [
    ("§ 32a EStG – Einkommensteuertarif", "https://www.gesetze-im-internet.de/estg/__32a.html"),
    ("BMG – Beiträge und Tarife 2026", "https://www.bundesgesundheitsministerium.de/beitraege-und-tarife.html"),
    ("§ 11 GewStG – Steuermesszahl und Freibetrag", "https://www.gesetze-im-internet.de/gewstg/__11.html"),
    ("§ 35 EStG – Steuerermäßigung bei Einkünften aus Gewerbebetrieb", "https://www.gesetze-im-internet.de/estg/__35.html"),
    ("§ 141 AO – Buchführungspflicht", "https://www.gesetze-im-internet.de/ao_1977/__141.html"),
]

BAREMES = {2026: [
    Param("grundfreibetrag", _("Grundfreibetrag"), "12348", "montant"),
    Param("zone2", _("Fin de la 1re zone de progression"), "17799", "montant"),
    Param("a2", _("Coefficient zone 2 (y²)"), "914.51"),
    Param("b2", _("Coefficient zone 2 (y)"), "1400"),
    Param("zone3", _("Fin de la 2e zone de progression"), "69878", "montant"),
    Param("a3", _("Coefficient zone 3 (z²)"), "173.10"),
    Param("b3", _("Coefficient zone 3 (z)"), "2397"),
    Param("c3", _("Constante zone 3"), "1034.87"),
    Param("zone4", _("Fin de la zone à 42 %"), "277825", "montant"),
    Param("k4", _("Constante zone à 42 %"), "11135.63"),
    Param("k5", _("Constante zone à 45 %"), "19246.67"),
    Param("soli", _("Solidaritätszuschlag"), "5.5", "%"),
    Param("soli_freigrenze", _("Freigrenze du Soli (Einzelveranlagung)"), "20350", "montant"),
    Param("soli_milderung", _("Milderungszone du Soli"), "11.9", "%"),
    Param("kv", _("Assurance maladie – taux général"), "14.6", "%"),
    Param("kv_ermaessigt", _("Assurance maladie – taux réduit (sans Krankengeld)"), "14.0", "%"),
    Param("pv", _("Pflegeversicherung"), "3.6", "%"),
    Param("pv_kinderlos", _("Pflegeversicherung sans enfant (23 ans et plus)"), "4.2", "%"),
    Param("bbg", _("Beitragsbemessungsgrenze KV / PV (annuelle)"), "69750", "montant"),
    Param("mindest_monat", _("Mindestbemessungsgrundlage KV / PV (mensuelle)"), "1318.33", "montant"),
    Param("gewst_freibetrag", _("Gewerbesteuer – Freibetrag"), "24500", "montant"),
    Param("gewst_messzahl", _("Gewerbesteuer – Steuermesszahl"), "3.5", "%"),
    Param("gewst_anrechnung", _("Imputation sur l'impôt sur le revenu (× Messbetrag)"), "4.0"),
    Param("seuil_umsatz", _("Buchführungspflicht – chiffre d'affaires"), "800000", "montant"),
    Param("seuil_gewinn", _("Buchführungspflicht – bénéfice"), "80000", "montant"),
    Param("kinderfreibetrag", _("Freibeträge für Kinder par enfant (couple ; moitié par parent seul)"), "9756", "montant"),
    Param("kindergeld", _("Kindergeld mensuel par enfant"), "259", "montant"),
]}

OPTIONS = [
    Option("zusammen", _("Zusammenveranlagung (couple marié, Splittingtarif)"), "bool", False),
    Option("partner_zve", _("Revenu imposable du conjoint"), "decimal", "0"),
    Option("kv_art", _("Assurance maladie"), "choix", "GKV_KG",
           [("GKV_KG", _("Gesetzlich, avec Krankengeld")), ("GKV", _("Gesetzlich, sans Krankengeld")),
            ("PKV", _("Privée"))]),
    Option("zusatzbeitrag", _("Zusatzbeitrag de la caisse (%)"), "decimal", "2.9"),
    Option("kinderlos", _("Sans enfant (23 ans et plus)"), "bool", False),
    Option("pkv_monat", _("Prime mensuelle de l'assurance privée (maladie et dépendance)"), "decimal", "0"),
    Option("rente_jahr", _("Cotisations de retraite payées dans l'année"), "decimal", "0",
           aide=_("Rentenversicherung (obligatoire ou volontaire), Rürup…")),
    Option("gewerbe", _("Activité commerciale (Gewerbetreibender, pas Freiberufler)"), "bool", True),
    Option("hebesatz", _("Hebesatz de la commune (%)"), "decimal", None,
           aide=_("Par exemple 400 %. Vide : taxe professionnelle non calculée.")),
    Option("kirchensteuer", _("Kirchensteuer (%)"), "choix", "0", [("0", _("Aucune")), ("8", "8 %"), ("9", "9 %")]),
    Option("kinder", _("Enfants ouvrant droit au Kindergeld"), "entier", 0),
]


def seuil(b, o):
    return b.n("seuil_umsatz")


def est_grundtarif(zve, b):
    x = plancher(max(d(zve), ZERO))
    if x <= b.n("grundfreibetrag"):
        return ZERO
    if x <= b.n("zone2"):
        y = (x - b.n("grundfreibetrag")) / 10000
        v = (b.n("a2") * y + b.n("b2")) * y
    elif x <= b.n("zone3"):
        z = (x - b.n("zone2")) / 10000
        v = (b.n("a3") * z + b.n("b3")) * z + b.n("c3")
    elif x <= b.n("zone4"):
        v = d("0.42") * x - b.n("k4")
    else:
        v = d("0.45") * x - b.n("k5")
    return plancher(v)


def estimer(res, o, b, annee, devise):
    c = Calcul()
    gewinn = res["benefice"]
    if gewinn > b.n("seuil_gewinn"):
        c.a_verifier.append(_g("Bénéfice supérieur à %(s)s : obligation de tenir une comptabilité en partie double "
                               "(§ 141 AO) dès que l'administration la notifie.") % {"s": mt(b.seuil_gewinn, devise)})
    s = c.section(_g("Assurances sociales"))
    sozial = ZERO
    if o["kv_art"] == "PKV":
        sozial = q(d(o["pkv_monat"]) * 12)
        c.ligne(s, _g("Assurance maladie et dépendance privées (12 × prime mensuelle)"), sozial)
    else:
        mindest = b.n("mindest_monat") * 12
        basis = min(max(gewinn, mindest), b.n("bbg"))
        taux_kv = b.n("kv" if o["kv_art"] == "GKV_KG" else "kv_ermaessigt") + d(o["zusatzbeitrag"] or 0)
        taux_pv = b.n("pv_kinderlos" if o["kinderlos"] else "pv")
        kv, pv = q(basis * taux_kv / 100), q(basis * taux_pv / 100)
        c.ligne(s, _g("Base des cotisations (minimum %(m)s, plafond %(p)s)") % {"m": mt(mindest, devise), "p": mt(b.bbg, devise)}, basis)
        c.ligne(s, _g("Krankenversicherung (%(t)s %%, Zusatzbeitrag compris)") % {"t": pct(taux_kv)}, kv)
        c.ligne(s, _g("Pflegeversicherung (%(t)s %%)") % {"t": pct(taux_pv)}, pv)
        sozial = kv + pv
        c.notes.append(_g("Cotisations calculées sur le bénéfice de l'année ; la caisse les fixe d'abord sur le "
                          "dernier avis d'imposition puis régularise."))
    rente = q(o["rente_jahr"])
    if rente:
        c.ligne(s, _g("Cotisations de retraite"), rente)
    sozial += rente
    c.ligne(s, _g("Total des assurances sociales"), sozial, gras=True)

    s = c.section(_g("Gewerbesteuer"))
    gewst = messbetrag = ZERO
    if o["gewerbe"] and o["hebesatz"] is not None:
        ertrag = max(plancher(gewinn, 100) - b.n("gewst_freibetrag"), ZERO)
        messbetrag = q(ertrag * b.n("gewst_messzahl") / 100)
        gewst = q(messbetrag * d(o["hebesatz"]) / 100)
        c.ligne(s, _g("Gewerbeertrag après Freibetrag (%(f)s)") % {"f": mt(b.gewst_freibetrag, devise)}, ertrag)
        c.ligne(s, _g("Steuermessbetrag (%(t)s %%)") % {"t": pct(b.gewst_messzahl)}, messbetrag)
        c.ligne(s, _g("Gewerbesteuer (Hebesatz %(h)s %%)") % {"h": pct(o["hebesatz"])}, gewst, gras=True)
        c.notes.append(_g("Gewerbesteuer : réintégrations et déductions (§§ 8 et 9 GewStG) non prises en compte."))
    elif o["gewerbe"]:
        c.ligne(s, _g("Hebesatz de la commune non renseigné : Gewerbesteuer non calculée"), None)
    else:
        c.ligne(s, _g("Freiberufler : pas de Gewerbesteuer"), ZERO)

    s = c.section(_g("Einkommensteuer"))
    zve = max(gewinn - sozial, ZERO)
    c.ligne(s, _g("Bénéfice (Gewinn)"), gewinn)
    c.ligne(s, _g("Vorsorgeaufwendungen déduites (assurances sociales)"), sozial, signe="−")
    kinder = int(o.get("kinder") or 0)
    fb = b.n("kinderfreibetrag") * kinder * (1 if o["zusammen"] else d("0.5"))
    kindergeld = b.n("kindergeld") * 12 * kinder

    def tarif(x):
        return est_grundtarif(x / 2, b) * 2 if o["zusammen"] else est_grundtarif(x, b)

    total = zve + (d(o["partner_zve"]) if o["zusammen"] else ZERO)
    c.ligne(s, _g("Revenu imposable du couple (zvE)") if o["zusammen"] else _g("Revenu imposable (zvE)"), total, gras=True)
    est = tarif(total)
    soli_basis = est
    if kinder:
        est_fb = tarif(max(total - fb, ZERO))
        soli_basis = est_fb
        if est - est_fb > kindergeld:
            c.ligne(s, _g("Einkommensteuer sans Freibeträge für Kinder"), est)
            c.ligne(s, _g("Freibeträge für Kinder plus favorables que le Kindergeld (%(f)s)") % {"f": mt(fb, devise)},
                    est - est_fb - kindergeld, signe="−")
            est = est_fb + kindergeld
        else:
            c.notes.append(_g("Günstigerprüfung : le Kindergeld (%(k)s par an) est plus favorable que les Freibeträge "
                              "für Kinder ; il n'est pas compté dans le revenu de l'activité.") % {"k": mt(kindergeld, devise)})
    c.ligne(s, _g("Einkommensteuer (Splittingtarif)") if o["zusammen"] else _g("Einkommensteuer (Grundtarif)"), est)
    freigrenze = b.n("soli_freigrenze") * (2 if o["zusammen"] else 1)
    erm = ZERO
    if messbetrag:
        erm = min(q(messbetrag * b.n("gewst_anrechnung")), gewst, est)
        c.ligne(s, _g("Imputation de la Gewerbesteuer (§ 35 EStG)"), erm, signe="−")
    est_netto = est - erm
    soli = ZERO
    soli_netto = max(soli_basis - erm, ZERO)
    if soli_netto > freigrenze:
        soli = q(min(soli_netto * b.n("soli") / 100, (soli_netto - freigrenze) * b.n("soli_milderung") / 100))
    c.ligne(s, _g("Solidaritätszuschlag"), soli)
    kist = q(soli_netto * d(o["kirchensteuer"] or 0) / 100)
    if kist:
        c.ligne(s, _g("Kirchensteuer (%(t)s %%)") % {"t": o["kirchensteuer"]}, kist)
    impot_total = est_netto + soli + kist
    if o["zusammen"] and total > 0:
        impot = q(impot_total * zve / total)
        c.ligne(s, _g("Impôt du couple"), impot_total)
        c.ligne(s, _g("Part de l'impôt due à l'activité (au prorata)"), impot, gras=True)
    else:
        impot = q(impot_total)
        c.ligne(s, _g("Impôt sur le revenu total"), impot, gras=True)
    c.notes.append(_g("Non calculés : Sonderausgaben autres que les assurances, plafonds des "
                      "Vorsorgeaufwendungen, Investitionsabzugsbetrag. Les assurances sociales sont déduites en "
                      "totalité (assurance de base)."))
    impot_tot = impot + gewst
    net = q(gewinn - sozial - impot_tot)
    return {"calcul": c, "cotisations": sozial, "impot": impot_tot, "net": net, "base": gewinn,
            "base_libelle": _g("Bénéfice")}
