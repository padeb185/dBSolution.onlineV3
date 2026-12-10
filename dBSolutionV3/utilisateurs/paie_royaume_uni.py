"""
Calcul d'une paie mensuelle britannique (payslip, PAYE / RTI) – année fiscale 2026-27 (6 avril 2026 – 5 avril 2027).

Gross pay (+ overtime, + benefit in kind « payrollé »)
-> pension (auto-enrolment : net pay arrangement = avant impôt, ou relief at source = après impôt, 80 %)
-> PAYE income tax selon le tax code (1257L, BR, D0, D1, NT, 0T, K…, préfixe S = barème écossais),
   calcul « Month 1 » (non cumulatif) : l'allocation et les tranches de l'année sont divisées par 12
-> National Insurance Class 1 salarié (catégorie A : 8 % entre PT et UEL, 2 % au-delà ; C : aucune ; X : aucune)
-> remboursement de prêt étudiant (plan 1, 2, 4, 5 : 9 % ; postgraduate : 6 %)
-> net pay.
Coût employeur = gross + employer NI (15 % au-delà du secondary threshold ; 0 % jusqu'à l'UST pour les moins
de 21 ans et les apprentis de moins de 25 ans) + Class 1A sur l'avantage voiture + pension employeur.

Dirigeant (director) : NI calculé ici sur une base mensuelle (HMRC applique une période annuelle aux directors).
L'Employment Allowance (10 500 £/an) n'est pas déduite : elle se réclame dans l'EPS.

⚠ Estimation : ne remplace pas un logiciel de paie reconnu par HMRC (RTI / FPS) ni l'accountant.
Sources : HMRC « Rates and thresholds for employers 2026 to 2027 », The Pensions Regulator (qualifying earnings
2026-27), National Minimum Wage Regulations 2026 (National Living Wage 12,71 £).
"""
import re
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP

from django.utils.translation import gettext as _, gettext_noop

D = Decimal
ZERO = D("0")
CENT = D("0.01")


def r2(x):
    return D(x).quantize(CENT, rounding=ROUND_HALF_UP)


def livre_bas(x):
    return D(x).quantize(D("1"), rounding=ROUND_DOWN)


# ==================================================================
# PARAMÈTRES 2026-27 (mensuels = annuels / 12)
# ==================================================================
ANNEE_PARAMETRES = "2026-27"
HEURES_MOIS_TEMPS_PLEIN = D("162.50")       # 37,5 h × 52 / 12 (pas de durée légale)
NATIONAL_LIVING_WAGE = D("12.71")            # £/h, 21 ans et plus, au 1er avril 2026

PERSONAL_ALLOWANCE = D("12570")
BANDES_RUK = [(D("37700"), D("20")), (D("125140") - PERSONAL_ALLOWANCE, D("40")), (None, D("45"))]
# Écosse : tranches du revenu imposable (au-delà de l'allocation)
BANDES_ECOSSE = [(D("3967"), D("19")), (D("16956"), D("20")), (D("31092"), D("21")), (D("62430"), D("42")),
                 (D("125140") - PERSONAL_ALLOWANCE, D("45")), (None, D("48"))]

# National Insurance (mensuel)
NI_LEL = D("559")
NI_PT = D("1048")
NI_ST = D("417")
NI_UEL = D("4189")
NI_UST = D("4189")                          # upper secondary threshold (moins de 21 ans, apprentis, vétérans)
NI_SALARIE_PRINCIPAL, NI_SALARIE_ADDITIONNEL = D("8"), D("2")
NI_EMPLOYEUR = D("15")
CLASS_1A = D("15")

# Prêts étudiants (seuils mensuels)
PRETS_ETUDIANTS = {
    "1": (D("2241.66"), D("9")), "2": (D("2448.75"), D("9")), "4": (D("2816.25"), D("9")),
    "5": (D("2083.33"), D("9")),
}
PRET_POSTGRAD = (D("1750"), D("6"))

# Auto-enrolment : qualifying earnings (mensuel)
PENSION_QE_BAS = D("520")
PENSION_QE_HAUT = D("4189")
PENSION_SALARIE_DEFAUT, PENSION_EMPLOYEUR_DEFAUT = D("5"), D("3")

CATEGORIES_NI = (
    ("A", gettext_noop("A – standard")),
    ("M", gettext_noop("M – moins de 21 ans (employeur 0 % jusqu'à l'UST)")),
    ("H", gettext_noop("H – apprenti de moins de 25 ans (employeur 0 % jusqu'à l'UST)")),
    ("C", gettext_noop("C – âge de la pension d'État atteint (pas de NI salarié)")),
    ("X", gettext_noop("X – non soumis (moins de 16 ans)")),
)
PLANS_PRET = (
    ("", gettext_noop("Aucun")),
    ("1", gettext_noop("Plan 1")),
    ("2", gettext_noop("Plan 2")),
    ("4", gettext_noop("Plan 4 (Écosse)")),
    ("5", gettext_noop("Plan 5")),
)
MODES_PENSION = (
    ("net_pay", gettext_noop("Net pay arrangement (déduite avant impôt)")),
    ("ras", gettext_noop("Relief at source (déduite après impôt, 80 %)")),
)


# ==================================================================
# TAX CODE
# ==================================================================
def analyser_code(code):
    """
    Tax code → {"ecosse", "allocation_annuelle" (négative pour un code K), "taux_unique" (BR/D0/D1…), "exonere"}.
        1257L → allocation 12 579 £ ; K475 → -4 759 £ ; BR → 20 % sur tout ; NT → pas d'impôt.
    """
    brut = (code or "1257L").upper().replace(" ", "")
    brut = re.sub(r"(W1|M1|X)$", "", brut) if not brut.endswith("NT") else brut
    ecosse = brut.startswith("S")
    if brut[:1] in ("S", "C"):
        brut = brut[1:]
    res = {"ecosse": ecosse, "allocation_annuelle": ZERO, "taux_unique": None, "exonere": False, "code": code or "1257L"}
    uniques_ruk = {"BR": D("20"), "D0": D("40"), "D1": D("45")}
    uniques_ecosse = {"BR": D("20"), "D0": D("21"), "D1": D("42"), "D2": D("45"), "D3": D("48")}
    if brut == "NT":
        res["exonere"] = True
    elif brut in (uniques_ecosse if ecosse else uniques_ruk):
        res["taux_unique"] = (uniques_ecosse if ecosse else uniques_ruk)[brut]
    elif brut == "0T":
        pass
    elif brut.startswith("K") and brut[1:].isdigit():
        res["allocation_annuelle"] = -(D(brut[1:]) * 10 + 9)
    else:
        m = re.match(r"^(\d+)[LMNT]?$", brut)
        if m:
            res["allocation_annuelle"] = D(m.group(1)) * 10 + 9
        else:   # code non reconnu : code d'urgence
            res["allocation_annuelle"] = D("12579")
    return res


def impot_mensuel(remuneration_imposable, code):
    """PAYE du mois, base Month 1 (non cumulative)."""
    c = analyser_code(code)
    paie = D(remuneration_imposable or 0)
    if c["exonere"] or paie <= 0:
        return ZERO, c
    if c["taux_unique"] is not None:
        return r2(livre_bas(paie) * c["taux_unique"] / 100), c
    allocation = c["allocation_annuelle"] / 12
    imposable = livre_bas(max(paie - allocation, ZERO))
    impot = ZERO
    reste = imposable
    precedent = ZERO
    for plafond, taux in (BANDES_ECOSSE if c["ecosse"] else BANDES_RUK):
        if plafond is None:
            tranche = reste
        else:
            plafond_m = plafond / 12
            tranche = min(reste, max(plafond_m - precedent, ZERO))
            precedent = plafond_m
        impot += tranche * taux / 100
        reste -= tranche
        if reste <= 0:
            break
    impot = r2(impot)
    if allocation < 0:   # code K : l'impôt ne peut pas dépasser 50 % de la rémunération
        impot = min(impot, r2(paie / 2))
    return impot, c


# ==================================================================
# CALCUL DE LA PAIE
# ==================================================================
def calculer_paie(brut, statut="employe", tax_code="1257L", categorie_ni="A", plan_pret="", pret_postgrad=False,
                  pension_salarie=None, pension_employeur=None, pension_mode="net_pay", pension_sur_total=False,
                  taux_bik_voiture=None, regime_travail=D("100"), taux_horaire=ZERO, heures_sup=ZERO,
                  majoration_heures_sup=0, atn_autres=ZERO, voiture=None, date_paie=None,
                  conges_jours_pris=ZERO, conges_jours_droit=None):
    fraction = (D(regime_travail or 100) / 100) if regime_travail else D("1")
    dirigeant = statut == "dirigeant"
    categorie_ni = (categorie_ni or "A").upper()
    p_sal = D(PENSION_SALARIE_DEFAUT if pension_salarie in (None, "") else pension_salarie)
    p_pat = D(PENSION_EMPLOYEUR_DEFAUT if pension_employeur in (None, "") else pension_employeur)

    # ---- Gross pay
    brut_base = r2(brut or 0)
    taux_horaire = D(taux_horaire or 0)
    heures_sup = D(heures_sup or 0)
    maj = int(majoration_heures_sup or 0)
    montant_hs = r2(heures_sup * taux_horaire * (1 + D(maj) / 100))
    brut_total = r2(brut_base + montant_hs)

    # ---- Benefit in kind (payrollé) : voiture = prix catalogue × appropriate percentage / 12
    bik_voiture = ZERO
    if voiture and voiture.get("valeur_catalogue"):
        taux_bik = D(taux_bik_voiture if taux_bik_voiture not in (None, "") else
                     ("4" if voiture.get("carburant") == "electrique" else "37"))
        bik_voiture = max(ZERO, r2(D(voiture["valeur_catalogue"]) * taux_bik / 100 / 12)
                          - D(voiture.get("contribution_personnelle") or 0))
    atn_total = r2(bik_voiture + D(atn_autres or 0))

    # ---- Pension (auto-enrolment)
    if pension_sur_total:
        assiette_pension = brut_total
    else:
        assiette_pension = max(min(brut_total, PENSION_QE_HAUT) - PENSION_QE_BAS, ZERO)
    pension_sal_brute = r2(assiette_pension * p_sal / 100)
    pension_pat = r2(assiette_pension * p_pat / 100)
    if pension_mode == "ras":
        pension_sal_retenue = r2(pension_sal_brute * D("0.8"))   # le fonds réclame 20 % à HMRC
        pension_avant_impot = ZERO
    else:
        pension_sal_retenue = pension_sal_brute
        pension_avant_impot = pension_sal_brute

    # ---- PAYE income tax
    remuneration_imposable = r2(brut_total + atn_total - pension_avant_impot)
    paye, code = impot_mensuel(remuneration_imposable, tax_code)

    # ---- National Insurance (sur le gross, sans le BIK ni la pension en net pay arrangement)
    base_ni = brut_total
    ni_sal = ZERO
    if categorie_ni not in ("C", "X") and base_ni > NI_PT:
        ni_sal = r2((min(base_ni, NI_UEL) - NI_PT) * NI_SALARIE_PRINCIPAL / 100
                    + max(base_ni - NI_UEL, ZERO) * NI_SALARIE_ADDITIONNEL / 100)
    ni_pat = ZERO
    if categorie_ni != "X":
        seuil = NI_UST if categorie_ni in ("M", "H") else NI_ST
        ni_pat = r2(max(base_ni - seuil, ZERO) * NI_EMPLOYEUR / 100)
    class_1a = r2(atn_total * CLASS_1A / 100)

    # ---- Prêts étudiants (sur la rémunération NI, arrondi à la livre inférieure)
    pret = ZERO
    if plan_pret in PRETS_ETUDIANTS:
        seuil, taux = PRETS_ETUDIANTS[plan_pret]
        pret += livre_bas(max(base_ni - seuil, ZERO) * taux / 100)
    if pret_postgrad:
        seuil, taux = PRET_POSTGRAD
        pret += livre_bas(max(base_ni - seuil, ZERO) * taux / 100)

    # ---- Net pay
    retenues = r2(paye + ni_sal + pret + pension_sal_retenue)
    net = r2(brut_total - retenues)

    # ---- Congés (Working Time Regulations : 5,6 semaines = 28 jours pour 5 jours / semaine, proratisés)
    droit = D(conges_jours_droit) if conges_jours_droit not in (None, "") else (D("28") * fraction).quantize(D("0.1"))
    conges = {"droit": droit, "jours_pris": D(conges_jours_pris or 0), "simple_pecule": ZERO,
              "pecule_ouvrier_annuel": ZERO, "salaire_journalier": ZERO}

    cotisations_patronales = r2(ni_pat + class_1a + pension_pat)
    brut_employeur = r2(brut_total + cotisations_patronales)
    base_taux = brut_total + atn_total

    return {
        "pays": "GB",
        "fraction": fraction,
        "brut_base": brut_base,
        "montant_heures_sup": montant_hs,
        "brut": brut_total,
        "brut_majore": brut_total,
        "onss_brut": ni_sal,
        "bonus_emploi": ZERO,
        "onss": ni_sal,
        "atn_voiture": bik_voiture,
        "atn_total": atn_total,
        "imposable": remuneration_imposable,
        "reduction_heures_sup": ZERO,
        "precompte": paye,
        "taux_precompte": r2(paye / remuneration_imposable * 100) if remuneration_imposable else ZERO,
        "soli": ZERO,
        "kirchensteuer": ZERO,
        "pret_etudiant": pret,
        "impots_total": r2(paye + pret),
        "csss": ZERO,
        "double_pecule": None,
        "treizieme_mois": None,
        "conges": conges,
        "net": net,
        "taux_patronal": r2(cotisations_patronales / base_taux * 100) if base_taux else ZERO,
        "cotisations_patronales": cotisations_patronales,
        "reduction_structurelle": ZERO,
        "reduction_groupe_cible": ZERO,
        "cotisations_patronales_nettes": cotisations_patronales,
        "vacances_employeur": ZERO,
        "cotisation_co2": ZERO,
        "brut_employeur": brut_employeur,
        "dirigeant": dirigeant,
        "tax_code": code["code"],
        "ecosse": code["ecosse"],
        "categorie_ni": categorie_ni,
        "ni_salarie": ni_sal,
        "ni_employeur": ni_pat,
        "class_1a": class_1a,
        "pension_salarie": pension_sal_retenue,
        "pension_salarie_brute": pension_sal_brute,
        "pension_employeur": pension_pat,
        "pension_mode": pension_mode,
        "assiette_pension": assiette_pension,
        "sv_an": ni_sal,
        "sv_ag": r2(ni_pat + class_1a),
        "par_organisme": {
            "hmrc": {"impot": r2(paye + pret), "sal": ni_sal, "pat": r2(ni_pat + class_1a)},
            "pension": {"sal": pension_sal_retenue, "pat": pension_pat},
        },
    }


# ==================================================================
# PAYSLIP
# ==================================================================
def lignes_fiche(r, ligne, salaire_brut_heure=None, heures=None, heures_sup=None, majoration=0, devise="£"):
    lignes = [ligne(_("Salaire de base (basic pay)"), base=heures or None, taux=salaire_brut_heure,
                    unite_taux=f"{devise}/h", montant=r["brut_base"], signe="+")]
    if r["montant_heures_sup"]:
        lignes.append(ligne(_("Heures supplémentaires (overtime)"), base=heures_sup,
                            montant=r["montant_heures_sup"], signe="+"))
    lignes.append(ligne(_("Rémunération brute (gross pay)"), montant=r["brut"], style="total"))
    if r["pension_mode"] != "ras" and r["pension_salarie"]:
        lignes.append(ligne(_("Pension salarié (net pay arrangement)"), base=r["assiette_pension"],
                            montant=r["pension_salarie"], signe="-"))
    if r["atn_total"]:
        lignes.append(ligne(_("Avantages en nature payrollés (benefits in kind)"), montant=r["atn_total"],
                            style="info"))
    lignes.append(ligne(_("Rémunération imposable (taxable pay)"), montant=r["imposable"], style="info"))
    lignes.append(ligne(_("Income tax PAYE (tax code %(c)s%(e)s)") % {
        "c": r["tax_code"], "e": _(", Écosse") if r["ecosse"] else ""},
        base=r["imposable"], taux=r["taux_precompte"], montant=r["precompte"], signe="-"))
    if r["ni_salarie"]:
        lignes.append(ligne(_("National Insurance (catégorie %(c)s)") % {"c": r["categorie_ni"]},
                            base=r["brut"], montant=r["ni_salarie"], signe="-"))
    if r["pret_etudiant"]:
        lignes.append(ligne(_("Remboursement de prêt étudiant"), montant=r["pret_etudiant"], signe="-"))
    if r["pension_mode"] == "ras" and r["pension_salarie"]:
        lignes.append(ligne(_("Pension salarié (relief at source, 80 %)"), base=r["assiette_pension"],
                            montant=r["pension_salarie"], signe="-"))
    lignes.append(ligne(_("Net à payer (net pay)"), montant=r["net"], style="total"))
    if r["pension_employeur"]:
        lignes.append(ligne(_("Pension employeur"), base=r["assiette_pension"], montant=r["pension_employeur"],
                            style="info"))
    conges = r["conges"]
    if conges["jours_pris"] or conges["droit"]:
        lignes.append(ligne(_("Congés (holiday) : droit annuel"), montant=conges["droit"], style="info", unite="j"))
        lignes.append(ligne(_("Congés (holiday) : jours pris ce mois"), montant=conges["jours_pris"], style="info",
                            unite="j"))
    return lignes


# ==================================================================
# COMPTABILISATION (comptes internes PCMN, convertis en nominal codes UK à l'affichage)
#   7000 Gross Wages / 7001 Directors Salaries / 7006 Employers N.I. / 7007 Employers Pensions
#   2210 P.A.Y.E. / 2211 National Insurance / 2230 Pension Fund / 2220 Net Wages
# ==================================================================
COMPTES = {
    "620200": gettext_noop("Gross Wages"),
    "620300": gettext_noop("Gross Wages"),
    "618000": gettext_noop("Directors Salaries"),
    "621000": gettext_noop("Employers N.I."),
    "622000": gettext_noop("Employers Pensions"),
    "453000": gettext_noop("P.A.Y.E. (HMRC)"),
    "454000": gettext_noop("National Insurance (HMRC)"),
    "459000": gettext_noop("Pension Fund"),
    "455000": gettext_noop("Net Wages"),
    "550000": gettext_noop("Bank Current Account"),
}


def ecritures_paie(statut, brut, par_organisme=None, impots=ZERO, net_salaire=ZERO, date_paiement=None):
    L = []

    def ligne(compte, libelle, debit=ZERO, credit=ZERO, type_="salaire"):
        debit, credit = r2(debit or 0), r2(credit or 0)
        if debit or credit:
            L.append({"compte": compte, "intitule": _(COMPTES[compte]) if compte in COMPTES else "",
                      "libelle": libelle, "debit": debit, "credit": credit, "type": type_})

    o = par_organisme or {}
    hmrc = o.get("hmrc") or {}
    pension = o.get("pension") or {}
    v = lambda d, k: D(str(d.get(k) or 0))   # noqa: E731
    compte_brut = {"dirigeant": "618000"}.get(statut, "620200")
    ligne(compte_brut, _("Gross pay"), debit=brut)
    ligne("621000", _("Employer's National Insurance (Class 1 / 1A)"), debit=v(hmrc, "pat"))
    ligne("622000", _("Employer's pension contribution"), debit=v(pension, "pat"))
    ligne("453000", _("PAYE income tax and student loan"), credit=impots)
    ligne("454000", _("National Insurance (employee + employer)"), credit=v(hmrc, "sal") + v(hmrc, "pat"))
    ligne("459000", _("Pension contributions (employee + employer)"), credit=v(pension, "sal") + v(pension, "pat"))
    ligne("455000", _("Net pay"), credit=net_salaire)
    if date_paiement and net_salaire:
        ligne("455000", _("Payment of net pay"), debit=net_salaire, type_="paiement")
        ligne("550000", _("Payment of net pay"), credit=net_salaire, type_="paiement")
    return L
