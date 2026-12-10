"""
Calcul d'une paie mensuelle américaine (paycheck, payroll mensuel) – paramètres 2026.

Gross pay (+ overtime 1,5 × FLSA)
-> 401(k) salarié (pré-impôt : réduit l'impôt fédéral et d'État, pas la FICA)
-> Federal income tax withholding : IRS Publication 15-T 2026, « Annual Percentage Method » pour
   les Form W-4 2020 et suivants (statut, Step 2, Step 3 crédits, Step 4a / 4b / 4c)
-> FICA salarié : Social Security 6,2 % (plafond 184 500 $/an) + Medicare 1,45 % (+0,9 % au-delà de 200 000 $)
-> State income tax : taux de retenue saisi (0 % dans les États sans impôt sur le revenu)
-> net pay.
Coût employeur = gross + FICA employeur (6,2 % + 1,45 %) + FUTA (0,6 % sur 7 000 $ par salarié et par an,
après crédit de 5,4 %) + SUTA (taux et plafond de l'État) + abondement 401(k).

Les plafonds annuels (Social Security, FUTA, SUTA, Additional Medicare) sont appliqués avec le cumul des mois
précédents de l'année (paramètre `cumul_annee`).

⚠ Estimation : ne remplace pas un logiciel de paie (Forms 941, 940, W-2, déclarations d'État) ni le CPA.
Sources : IRS Pub. 15 et 15-T (2026), Social Security wage base 2026 (SSA), FLSA.
"""
from decimal import Decimal, ROUND_HALF_UP

from django.utils.translation import gettext as _, gettext_noop

D = Decimal
ZERO = D("0")
CENT = D("0.01")


def r2(x):
    return D(x).quantize(CENT, rounding=ROUND_HALF_UP)


# ==================================================================
# PARAMÈTRES 2026
# ==================================================================
ANNEE_PARAMETRES = 2026
HEURES_MOIS_TEMPS_PLEIN = D("173.33")       # 40 h × 52 / 12
SALAIRE_MINIMUM_FEDERAL = D("7.25")          # $/h (FLSA) – les États fixent souvent un minimum plus élevé
MAJORATION_HS_FLSA = 50                      # au-delà de 40 h / semaine

SS_TAUX = D("6.2")
SS_PLAFOND = D("184500")
MEDICARE_TAUX = D("1.45")
MEDICARE_ADDITIONNEL_TAUX = D("0.9")
MEDICARE_ADDITIONNEL_SEUIL = D("200000")     # seuil de retenue (quel que soit le statut)
FUTA_TAUX = D("0.6")                          # 6,0 % – crédit de 5,4 % (États non « credit reduction »)
FUTA_PLAFOND = D("7000")
SUTA_TAUX_DEFAUT = D("2.7")                   # taux « new employer » fréquent ; varie selon l'État
SUTA_PLAFOND_DEFAUT = D("7000")

# Pub. 15-T 2026, Worksheet 1A, ligne 1g (Form W-4 2020+, Step 2 non coché)
DEDUCTION_1G = {"married": D("12900"), "single": D("8600"), "head": D("8600")}
# STANDARD Withholding Rate Schedules (annuel) : (à partir de, impôt fixe, taux)
BAREMES = {
    "married": [(D("0"), D("0"), D("0")), (D("19300"), D("0"), D("10")), (D("44100"), D("2480"), D("12")),
                (D("120100"), D("11600"), D("22")), (D("230700"), D("35932"), D("24")),
                (D("422850"), D("82048"), D("32")), (D("531750"), D("116896"), D("35")),
                (D("788000"), D("206584"), D("37"))],
    "single": [(D("0"), D("0"), D("0")), (D("7500"), D("0"), D("10")), (D("19900"), D("1240"), D("12")),
               (D("57900"), D("5800"), D("22")), (D("113200"), D("17966"), D("24")),
               (D("209275"), D("41024"), D("32")), (D("263725"), D("58448"), D("35")),
               (D("648100"), D("192979"), D("37"))],
    "head": [(D("0"), D("0"), D("0")), (D("15550"), D("0"), D("10")), (D("33250"), D("1770"), D("12")),
             (D("83000"), D("7740"), D("22")), (D("121250"), D("16155"), D("24")),
             (D("217300"), D("39207"), D("32")), (D("271750"), D("56631"), D("35")),
             (D("656150"), D("191171"), D("37"))],
}

STATUTS_W4 = (
    ("single", gettext_noop("Single or Married filing separately")),
    ("married", gettext_noop("Married filing jointly")),
    ("head", gettext_noop("Head of household")),
)

# États sans impôt sur le revenu des salaires (retenue d'État 0 %)
ETATS_SANS_IMPOT = {"AK", "FL", "NV", "NH", "SD", "TN", "TX", "WA", "WY"}


def _bareme(revenu, statut):
    statut = statut if statut in BAREMES else "single"
    impot = ZERO
    for debut, fixe, taux in BAREMES[statut]:
        if revenu >= debut:
            impot = fixe + (revenu - debut) * taux / 100
    return impot


def retenue_federale(salaire_mensuel_imposable, statut="single", step2=False, credits=ZERO, autres_revenus=ZERO,
                     deductions=ZERO, supplementaire=ZERO):
    """Retenue fédérale mensuelle (Pub. 15-T 2026, Worksheet 1A, période mensuelle : 12 paies par an)."""
    annuel = D(salaire_mensuel_imposable or 0) * 12 + D(autres_revenus or 0) - D(deductions or 0)
    annuel = max(annuel, ZERO)
    if step2:
        # Tables « Form W-4, Step 2, Checkbox » : barème standard appliqué au double, puis divisé par deux
        statut_ = statut if statut in DEDUCTION_1G else "single"
        tentative = _bareme(max(annuel * 2 - DEDUCTION_1G[statut_], ZERO), statut_) / 2
    else:
        tentative = _bareme(max(annuel - DEDUCTION_1G.get(statut, DEDUCTION_1G["single"]), ZERO), statut)
    annuel_retenu = max(tentative - D(credits or 0), ZERO)
    return r2(annuel_retenu / 12 + D(supplementaire or 0))


# ==================================================================
# CALCUL DE LA PAIE
# ==================================================================
def calculer_paie(brut, statut="employe", statut_w4="single", step2=False, credits_w4=ZERO, autres_revenus_w4=ZERO,
                  deductions_w4=ZERO, retenue_supplementaire=ZERO, taux_401k=ZERO, taux_abondement_401k=ZERO,
                  taux_impot_etat=ZERO, taux_suta=None, plafond_suta=None, cumul_annee=None,
                  regime_travail=D("100"), taux_horaire=ZERO, heures_sup=ZERO, majoration_heures_sup=50,
                  atn_autres=ZERO, voiture=None, date_paie=None, conges_jours_pris=ZERO, conges_jours_droit=None):
    """cumul_annee : {"brut": salaires FICA des mois précédents de l'année} pour appliquer les plafonds annuels."""
    fraction = (D(regime_travail or 100) / 100) if regime_travail else D("1")
    dirigeant = statut == "dirigeant"
    cumul = D(str((cumul_annee or {}).get("brut") or 0))
    taux_suta = D(SUTA_TAUX_DEFAUT if taux_suta in (None, "") else taux_suta)
    plafond_suta = D(SUTA_PLAFOND_DEFAUT if plafond_suta in (None, "") else plafond_suta)

    # ---- Gross pay
    brut_base = r2(brut or 0)
    taux_horaire = D(taux_horaire or 0)
    heures_sup = D(heures_sup or 0)
    maj = int(MAJORATION_HS_FLSA if majoration_heures_sup in (None, "") else majoration_heures_sup)
    montant_hs = r2(heures_sup * taux_horaire * (1 + D(maj) / 100))
    brut_total = r2(brut_base + montant_hs)
    atn_total = r2(D(atn_autres or 0))         # fringe benefits imposables (ex. usage personnel du véhicule)
    base_fica = r2(brut_total + atn_total)

    # ---- 401(k)
    k401_sal = r2(brut_total * D(taux_401k or 0) / 100)
    k401_pat = r2(brut_total * D(taux_abondement_401k or 0) / 100)

    # ---- Impôts sur le revenu
    imposable = r2(base_fica - k401_sal)
    federal = retenue_federale(imposable, statut_w4, step2, credits_w4, autres_revenus_w4, deductions_w4,
                               retenue_supplementaire)
    etat = r2(max(imposable, ZERO) * D(taux_impot_etat or 0) / 100)

    # ---- FICA (plafonds annuels avec le cumul de l'année)
    def tranche(plafond):
        return max(min(cumul + base_fica, plafond) - min(cumul, plafond), ZERO)

    assiette_ss = tranche(SS_PLAFOND)
    ss_sal = r2(assiette_ss * SS_TAUX / 100)
    ss_pat = ss_sal
    medicare_sal = r2(base_fica * MEDICARE_TAUX / 100)
    medicare_pat = medicare_sal
    assiette_add = max(cumul + base_fica - max(cumul, MEDICARE_ADDITIONNEL_SEUIL), ZERO)
    medicare_add = r2(assiette_add * MEDICARE_ADDITIONNEL_TAUX / 100)
    fica_sal = r2(ss_sal + medicare_sal + medicare_add)
    fica_pat = r2(ss_pat + medicare_pat)

    # ---- Chômage (employeur uniquement)
    futa = r2(tranche(FUTA_PLAFOND) * FUTA_TAUX / 100)
    suta = r2(tranche(plafond_suta) * taux_suta / 100)

    # ---- Net pay
    net = r2(brut_total - federal - etat - fica_sal - k401_sal)

    # ---- Congés : pas de minimum fédéral (PTO selon contrat / politique de l'entreprise)
    droit = D(conges_jours_droit) if conges_jours_droit not in (None, "") else ZERO
    conges = {"droit": droit, "jours_pris": D(conges_jours_pris or 0), "simple_pecule": ZERO,
              "pecule_ouvrier_annuel": ZERO, "salaire_journalier": ZERO}

    cotisations_patronales = r2(fica_pat + futa + suta + k401_pat)
    brut_employeur = r2(brut_total + cotisations_patronales)

    return {
        "pays": "US",
        "fraction": fraction,
        "brut_base": brut_base,
        "montant_heures_sup": montant_hs,
        "brut": brut_total,
        "brut_majore": base_fica,
        "onss_brut": fica_sal,
        "bonus_emploi": ZERO,
        "onss": fica_sal,
        "atn_voiture": ZERO,
        "atn_total": atn_total,
        "imposable": imposable,
        "reduction_heures_sup": ZERO,
        "precompte": federal,
        "taux_precompte": r2(federal / imposable * 100) if imposable else ZERO,
        "impot_etat": etat,
        "soli": ZERO,
        "kirchensteuer": ZERO,
        "impots_total": r2(federal + etat),
        "csss": ZERO,
        "double_pecule": None,
        "treizieme_mois": None,
        "conges": conges,
        "net": net,
        "taux_patronal": r2(cotisations_patronales / base_fica * 100) if base_fica else ZERO,
        "cotisations_patronales": cotisations_patronales,
        "reduction_structurelle": ZERO,
        "reduction_groupe_cible": ZERO,
        "cotisations_patronales_nettes": cotisations_patronales,
        "vacances_employeur": ZERO,
        "cotisation_co2": ZERO,
        "brut_employeur": brut_employeur,
        "dirigeant": dirigeant,
        "statut_w4": statut_w4,
        "social_security": ss_sal,
        "medicare": medicare_sal,
        "medicare_additionnel": medicare_add,
        "fica_employeur": fica_pat,
        "futa": futa,
        "suta": suta,
        "k401_salarie": k401_sal,
        "k401_employeur": k401_pat,
        "sv_an": fica_sal,
        "sv_ag": fica_pat,
        "par_organisme": {
            "irs": {"impot": federal, "sal": fica_sal, "pat": fica_pat, "futa": futa},
            "etat": {"impot": etat, "suta": suta},
            "k401": {"sal": k401_sal, "pat": k401_pat},
        },
    }


# ==================================================================
# PAYCHECK
# ==================================================================
def lignes_fiche(r, ligne, salaire_brut_heure=None, heures=None, heures_sup=None, majoration=0, devise="$"):
    lignes = [ligne(_("Salaire de base (regular pay)"), base=heures or None, taux=salaire_brut_heure,
                    unite_taux=f"{devise}/h", montant=r["brut_base"], signe="+")]
    if r["montant_heures_sup"]:
        lignes.append(ligne(_("Heures supplémentaires (overtime, majoration %(m)s %%)") % {"m": majoration},
                            base=heures_sup, montant=r["montant_heures_sup"], signe="+"))
    lignes.append(ligne(_("Rémunération brute (gross pay)"), montant=r["brut"], style="total"))
    if r["atn_total"]:
        lignes.append(ligne(_("Avantages imposables (taxable fringe benefits)"), montant=r["atn_total"], style="info"))
    if r["k401_salarie"]:
        lignes.append(ligne(_("401(k) – cotisation salarié (pré-impôt)"), base=r["brut"],
                            montant=r["k401_salarie"], signe="-"))
    lignes.append(ligne(_("Salaire imposable (federal taxable wages)"), montant=r["imposable"], style="info"))
    lignes.append(ligne(_("Federal income tax withholding"), base=r["imposable"], taux=r["taux_precompte"],
                        montant=r["precompte"], signe="-"))
    if r["impot_etat"]:
        lignes.append(ligne(_("State income tax withholding"), base=r["imposable"], montant=r["impot_etat"], signe="-"))
    if r["social_security"]:
        lignes.append(ligne(_("Social Security (OASDI)"), base=r["brut_majore"], taux=SS_TAUX,
                            montant=r["social_security"], signe="-"))
    lignes.append(ligne(_("Medicare"), base=r["brut_majore"], taux=MEDICARE_TAUX, montant=r["medicare"], signe="-"))
    if r["medicare_additionnel"]:
        lignes.append(ligne(_("Additional Medicare tax"), taux=MEDICARE_ADDITIONNEL_TAUX,
                            montant=r["medicare_additionnel"], signe="-"))
    lignes.append(ligne(_("Net à payer (net pay)"), montant=r["net"], style="total"))
    if r["k401_employeur"]:
        lignes.append(ligne(_("401(k) – abondement employeur"), montant=r["k401_employeur"], style="info"))
    conges = r["conges"]
    if conges["jours_pris"] or conges["droit"]:
        lignes.append(ligne(_("PTO : droit annuel"), montant=conges["droit"], style="info", unite="j"))
        lignes.append(ligne(_("PTO : jours pris ce mois"), montant=conges["jours_pris"], style="info", unite="j"))
    return lignes


# ==================================================================
# COMPTABILISATION (comptes internes PCMN, convertis en US GAAP à l'affichage)
#   6000 Salaries / 6010 Officers' Compensation / 6050 Payroll Taxes – Employer / 6070 Employee Benefits
#   2110 Income Tax Withholding / 2120 FICA / 2125 FUTA-SUTA / 2130 401(k) / 2100 Accrued Wages
# ==================================================================
COMPTES = {
    "620200": gettext_noop("Salaries"),
    "620300": gettext_noop("Wages – Hourly"),
    "618000": gettext_noop("Officers' Compensation"),
    "621000": gettext_noop("Payroll Taxes – Employer"),
    "622000": gettext_noop("Employee Benefits – 401(k) match"),
    "453000": gettext_noop("Federal and State Income Tax Withholding"),
    "454000": gettext_noop("FICA Payable"),
    "454100": gettext_noop("Federal and State Unemployment Tax Payable"),
    "459000": gettext_noop("401(k) Contributions Payable"),
    "455000": gettext_noop("Accrued Wages Payable"),
    "550000": gettext_noop("Bank"),
}


def ecritures_paie(statut, brut, par_organisme=None, impots=ZERO, net_salaire=ZERO, date_paiement=None):
    L = []

    def ligne(compte, libelle, debit=ZERO, credit=ZERO, type_="salaire"):
        debit, credit = r2(debit or 0), r2(credit or 0)
        if debit or credit:
            L.append({"compte": compte, "intitule": _(COMPTES[compte]) if compte in COMPTES else "",
                      "libelle": libelle, "debit": debit, "credit": credit, "type": type_})

    o = par_organisme or {}
    irs, etat, k401 = o.get("irs") or {}, o.get("etat") or {}, o.get("k401") or {}
    v = lambda d, k: D(str(d.get(k) or 0))   # noqa: E731
    compte_brut = {"ouvrier": "620300", "dirigeant": "618000"}.get(statut, "620200")
    ligne(compte_brut, _("Gross pay"), debit=brut)
    ligne("621000", _("Employer FICA, FUTA and SUTA"), debit=v(irs, "pat") + v(irs, "futa") + v(etat, "suta"))
    ligne("622000", _("Employer 401(k) match"), debit=v(k401, "pat"))
    ligne("453000", _("Federal and state income tax withheld"), credit=impots)
    ligne("454000", _("FICA – Social Security and Medicare (employee + employer)"), credit=v(irs, "sal") + v(irs, "pat"))
    ligne("454100", _("FUTA and SUTA"), credit=v(irs, "futa") + v(etat, "suta"))
    ligne("459000", _("401(k) contributions (employee + employer)"), credit=v(k401, "sal") + v(k401, "pat"))
    ligne("455000", _("Net pay"), credit=net_salaire)
    if date_paiement and net_salaire:
        ligne("455000", _("Payment of net pay"), debit=net_salaire, type_="paiement")
        ligne("550000", _("Payment of net pay"), credit=net_salaire, type_="paiement")
    return L
