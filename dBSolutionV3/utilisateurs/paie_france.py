"""
Calcul d'une paie mensuelle française (bulletin de paie, régime général) – paramètres 2026.

Brut (+ heures supplémentaires, + avantage en nature voiture)
-> cotisations salariales : vieillesse (plafonnée / déplafonnée), AGIRC-ARRCO T1 / T2 + CEG + CET,
   APEC (cadres), CSG déductible / non déductible, CRDS (98,25 % du brut), Alsace-Moselle 1,30 %
-> net imposable (+ part patronale de la complémentaire santé, heures supplémentaires exonérées)
-> prélèvement à la source (taux personnalisé transmis par la DGFiP, sinon grille du taux neutre)
-> net à payer.
Coût employeur = brut + cotisations patronales (maladie, vieillesse, allocations familiales, AT/MP, FNAL, CSA,
chômage, AGS, AGIRC-ARRCO, prévoyance cadre, formation, apprentissage, dialogue social, versement mobilité)
– réduction générale dégressive unique (RGDU, jusqu'à 3 SMIC).

Dirigeant : président de SAS / SASU (assimilé salarié) – mêmes cotisations, sans assurance chômage ni AGS.
(Le gérant majoritaire de SARL est travailleur non salarié : pas de bulletin de paie.)

⚠ Estimation : ne remplace pas un logiciel de paie conforme DSN ni l'expert-comptable.
Sources 2026 : PMSS 4 005 € (arrêté du 22/12/2025), taux URSSAF et AGIRC-ARRCO au 1er janvier 2026,
RGDU (décret 2025-887 : Tmin 0,02, Tdelta 0,3773 / 0,3813, P = 1,75, SMIC gelé à sa valeur du 1er janvier),
grille du taux neutre (BOI-BAREME-000037, en vigueur au 1er mai 2026).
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
HEURES_MOIS_TEMPS_PLEIN = D("151.67")       # 35 h × 52 / 12
SMIC_HORAIRE = D("12.31")                   # au 1er juin 2026 (12,02 € au 1er janvier)
SMIC_MENSUEL_RGDU = D("1823.03")            # valeur au 1er janvier 2026, gelée pour la RGDU (décret du 12/06/2026)
PMSS = D("4005")                            # plafond mensuel de la Sécurité sociale

# ---- Taux (%), part salariale / part patronale
MALADIE_PAT = D("13")
ALSACE_MOSELLE_SAL = D("1.30")
CSA_PAT = D("0.30")                         # contribution solidarité autonomie
VIEILLESSE_PLAF = (D("6.90"), D("8.55"))
VIEILLESSE_DEPLAF = (D("0.40"), D("2.11"))
ALLOC_FAMILIALES_PAT = D("5.25")
FNAL_MOINS_50 = D("0.10")                   # sur la tranche 1
FNAL_50_ET_PLUS = D("0.50")                 # sur la totalité
CHOMAGE_PAT = D("4.00")                     # jusqu'à 4 PMSS
AGS_PAT = D("0.25")                         # jusqu'à 4 PMSS
AGIRC_T1 = (D("3.15"), D("4.72"))
AGIRC_T2 = (D("8.64"), D("12.95"))
CEG_T1 = (D("0.86"), D("1.29"))
CEG_T2 = (D("1.08"), D("1.62"))
CET = (D("0.14"), D("0.21"))                # sur T1 + T2 si le brut dépasse le PMSS
APEC = (D("0.024"), D("0.036"))             # cadres, jusqu'à 4 PMSS
PREVOYANCE_CADRE_PAT = D("1.50")            # sur la tranche 1 (convention de 1947)
CSG_DEDUCTIBLE = D("6.80")
CSG_NON_DEDUCTIBLE = D("2.40")
CRDS = D("0.50")
ASSIETTE_CSG = D("0.9825")                  # abattement 1,75 % jusqu'à 4 PMSS
FORMATION_MOINS_11 = D("0.55")
FORMATION_11_ET_PLUS = D("1.00")
TAXE_APPRENTISSAGE = D("0.68")
TAXE_APPRENTISSAGE_ALSACE_MOSELLE = D("0.44")
DIALOGUE_SOCIAL = D("0.016")
AT_MP_DEFAUT = D("2.00")                    # taux notifié par la CARSAT (varie selon l'activité)

# ---- Heures supplémentaires : réduction de cotisations salariales et exonération d'impôt (plafond 7 500 €/an)
REDUCTION_SALARIALE_HS = D("11.31")
HS_EXONEREES_PLAFOND_MENSUEL = D("625")       # 7 500 € / 12

# ---- RGDU (réduction générale dégressive unique)
RGDU_TMIN = D("0.0200")
RGDU_TDELTA = {"moins_50": D("0.3773"), "50_et_plus": D("0.3813")}
RGDU_P = 1.75
RGDU_PART_RETRAITE = (AGIRC_T1[1] + CEG_T1[1]) / 100     # part imputée sur l'AGIRC-ARRCO (le reste : URSSAF)

# ---- Avantage en nature voiture (évaluation forfaitaire, véhicule acheté, sans carburant payé)
AVANTAGE_VOITURE_TAUX = D("15")             # % du coût d'achat TTC par an
AVANTAGE_VOITURE_ELEC_ABATTEMENT = D("70")  # % (plafond 4 582 €/an)
AVANTAGE_VOITURE_ELEC_PLAFOND = D("4582")

# ---- Grille du taux neutre (métropole, base mensuelle nette imposable, au 1er mai 2026)
GRILLE_TAUX_NEUTRE = [
    (D("1635"), D("0")), (D("1698"), D("0.5")), (D("1807"), D("1.3")), (D("1928"), D("2.1")),
    (D("2060"), D("2.9")), (D("2170"), D("3.5")), (D("2315"), D("4.1")), (D("2738"), D("5.3")),
    (D("3135"), D("7.5")), (D("3571"), D("9.9")), (D("4019"), D("11.9")), (D("4690"), D("13.8")),
    (D("5624"), D("15.8")), (D("7037"), D("17.9")), (D("8789"), D("20")), (D("12200"), D("24")),
    (D("16523"), D("28")), (D("25937"), D("33")), (D("55558"), D("38")), (None, D("43")),
]

EFFECTIFS = (
    ("moins_11", gettext_noop("Moins de 11 salariés")),
    ("11_49", gettext_noop("11 à 49 salariés")),
    ("50_et_plus", gettext_noop("50 salariés et plus")),
)


def taux_neutre(base_mensuelle):
    base = D(base_mensuelle or 0)
    for plafond, taux in GRILLE_TAUX_NEUTRE:
        if plafond is None or base < plafond:
            return taux
    return GRILLE_TAUX_NEUTRE[-1][1]


def avantage_voiture(voiture):
    """Avantage en nature mensuel (forfait annuel / 12, contribution du salarié déduite)."""
    if not voiture or not voiture.get("valeur_catalogue"):
        return ZERO
    annuel = D(voiture["valeur_catalogue"]) * AVANTAGE_VOITURE_TAUX / 100
    if voiture.get("carburant") == "electrique":
        annuel -= min(annuel * AVANTAGE_VOITURE_ELEC_ABATTEMENT / 100, AVANTAGE_VOITURE_ELEC_PLAFOND)
    return max(ZERO, r2(annuel / 12) - D(voiture.get("contribution_personnelle") or 0))


def coefficient_rgdu(brut, fraction, effectif):
    """Coefficient de la RGDU (calcul mensuel, SMIC proratisé au temps de travail)."""
    smic = SMIC_MENSUEL_RGDU * fraction
    if brut <= 0 or brut >= 3 * smic:
        return ZERO
    tdelta = RGDU_TDELTA["50_et_plus" if effectif == "50_et_plus" else "moins_50"]
    x = max(D("0"), D("0.5") * (3 * smic / brut - 1))
    c = RGDU_TMIN + tdelta * D(str(float(x) ** RGDU_P))
    return min(c, RGDU_TMIN + tdelta).quantize(D("0.0001"), rounding=ROUND_HALF_UP)


# ==================================================================
# CALCUL DE LA PAIE
# ==================================================================
def calculer_paie(brut, statut="employe", cadre=False, effectif="moins_11", taux_at=None, taux_pas=None,
                  taux_versement_mobilite=ZERO, mutuelle_salarie=ZERO, mutuelle_employeur=ZERO,
                  alsace_moselle=False, rgdu=True, regime_travail=D("100"), taux_horaire=ZERO,
                  heures_sup=ZERO, majoration_heures_sup=25, atn_autres=ZERO, voiture=None,
                  date_paie=None, conges_jours_pris=ZERO, conges_jours_droit=None):
    fraction = (D(regime_travail or 100) / 100) if regime_travail else D("1")
    dirigeant = statut == "dirigeant"
    taux_at = D(AT_MP_DEFAUT if taux_at in (None, "") else taux_at)
    mutuelle_salarie = D(mutuelle_salarie or 0)
    mutuelle_employeur = D(mutuelle_employeur or 0)

    # ---- Brut
    brut_base = r2(brut or 0)
    taux_horaire = D(taux_horaire or 0)
    heures_sup = D(heures_sup or 0)
    maj = int(majoration_heures_sup or 0)
    montant_hs = r2(heures_sup * taux_horaire * (1 + D(maj) / 100))
    brut_total = r2(brut_base + montant_hs)

    atn_auto = avantage_voiture(voiture)
    atn_total = r2(atn_auto + D(atn_autres or 0))
    base = r2(brut_total + atn_total)        # assiette des cotisations

    pmss = r2(PMSS * fraction)               # plafond proratisé (temps partiel)
    t1 = min(base, pmss)
    t2 = min(max(base - pmss, ZERO), 7 * pmss)
    plafond_4 = min(base, 4 * pmss)

    lignes = []    # [{code, libelle, base, taux_sal, sal, taux_pat, pat, organisme, deductible}]

    def cot(code, libelle, assiette, taux_sal=ZERO, taux_pat=ZERO, organisme="urssaf", deductible=True):
        assiette = r2(assiette)
        sal = r2(assiette * D(taux_sal) / 100)
        pat = r2(assiette * D(taux_pat) / 100)
        if sal or pat:
            lignes.append({"code": code, "libelle": libelle, "base": assiette, "taux_sal": D(taux_sal), "sal": sal,
                           "taux_pat": D(taux_pat), "pat": pat, "organisme": organisme, "deductible": deductible})

    if base > 0:
        # Santé
        cot("maladie", _("Assurance maladie, maternité, invalidité, décès"), base, ZERO, MALADIE_PAT)
        if alsace_moselle:
            cot("maladie_am", _("Maladie – régime local Alsace-Moselle"), base, ALSACE_MOSELLE_SAL, ZERO)
        cot("csa", _("Contribution solidarité autonomie"), base, ZERO, CSA_PAT)
        cot("at_mp", _("Accidents du travail – maladies professionnelles"), base, ZERO, taux_at)
        # Retraite de base
        cot("vieillesse_plaf", _("Assurance vieillesse plafonnée"), t1, *VIEILLESSE_PLAF)
        cot("vieillesse_deplaf", _("Assurance vieillesse déplafonnée"), base, *VIEILLESSE_DEPLAF)
        # Retraite complémentaire
        cot("agirc_t1", _("Retraite complémentaire AGIRC-ARRCO tranche 1"), t1, *AGIRC_T1, organisme="retraite")
        cot("ceg_t1", _("Contribution d'équilibre général (CEG) tranche 1"), t1, *CEG_T1, organisme="retraite")
        if t2:
            cot("agirc_t2", _("Retraite complémentaire AGIRC-ARRCO tranche 2"), t2, *AGIRC_T2, organisme="retraite")
            cot("ceg_t2", _("Contribution d'équilibre général (CEG) tranche 2"), t2, *CEG_T2, organisme="retraite")
            cot("cet", _("Contribution d'équilibre technique (CET)"), t1 + t2, *CET, organisme="retraite")
        if cadre:
            cot("apec", _("APEC (cadres)"), plafond_4, *APEC, organisme="retraite")
            cot("prevoyance_cadre", _("Prévoyance cadre (décès, 1,50 % tranche 1)"), t1, ZERO, PREVOYANCE_CADRE_PAT,
                organisme="prevoyance")
        # Famille, logement
        cot("alloc_fam", _("Allocations familiales"), base, ZERO, ALLOC_FAMILIALES_PAT)
        if effectif == "50_et_plus":
            cot("fnal", _("FNAL (aide au logement)"), base, ZERO, FNAL_50_ET_PLUS)
        else:
            cot("fnal", _("FNAL (aide au logement)"), t1, ZERO, FNAL_MOINS_50)
        # Chômage (pas pour le dirigeant assimilé salarié)
        if not dirigeant:
            cot("chomage", _("Assurance chômage"), plafond_4, ZERO, CHOMAGE_PAT)
            cot("ags", _("AGS (garantie des salaires)"), plafond_4, ZERO, AGS_PAT)
        # Formation, apprentissage, dialogue social, transport
        cot("formation", _("Contribution à la formation professionnelle"), base, ZERO,
            FORMATION_MOINS_11 if effectif == "moins_11" else FORMATION_11_ET_PLUS)
        cot("apprentissage", _("Taxe d'apprentissage"), base, ZERO,
            TAXE_APPRENTISSAGE_ALSACE_MOSELLE if alsace_moselle else TAXE_APPRENTISSAGE)
        cot("dialogue_social", _("Contribution au dialogue social"), base, ZERO, DIALOGUE_SOCIAL)
        if effectif != "moins_11" and taux_versement_mobilite:
            cot("mobilite", _("Versement mobilité"), base, ZERO, taux_versement_mobilite)

    # ---- Réduction salariale sur les heures supplémentaires (plafonnée aux cotisations vieillesse)
    reduction_hs = r2(min(montant_hs * REDUCTION_SALARIALE_HS / 100,
                          sum((l["sal"] for l in lignes if l["code"].startswith(("vieillesse", "agirc", "ceg"))), ZERO)))

    # ---- CSG / CRDS (assiette : 98,25 % du brut jusqu'à 4 PMSS + part patronale de la complémentaire santé)
    assiette_csg = r2(min(base, 4 * pmss) * ASSIETTE_CSG + max(base - 4 * pmss, ZERO)
                      + mutuelle_employeur) if base > 0 else ZERO
    if assiette_csg:
        cot("csg_ded", _("CSG déductible de l'impôt sur le revenu"), assiette_csg, CSG_DEDUCTIBLE, ZERO, deductible=True)
        cot("csg_nd", _("CSG non déductible"), assiette_csg, CSG_NON_DEDUCTIBLE, ZERO, deductible=False)
        cot("crds", _("CRDS"), assiette_csg, CRDS, ZERO, deductible=False)

    # ---- Complémentaire santé (mutuelle d'entreprise, montants forfaitaires)
    if mutuelle_salarie or mutuelle_employeur:
        lignes.append({"code": "mutuelle", "libelle": _("Complémentaire santé (mutuelle)"), "base": None,
                       "taux_sal": None, "sal": r2(mutuelle_salarie), "taux_pat": None, "pat": r2(mutuelle_employeur),
                       "organisme": "prevoyance", "deductible": False})

    sal_total = r2(sum((l["sal"] for l in lignes), ZERO) - reduction_hs)
    sal_deductible = r2(sum((l["sal"] for l in lignes if l["deductible"]), ZERO) - reduction_hs)

    # ---- RGDU
    coef = coefficient_rgdu(base, fraction, effectif) if (rgdu and not dirigeant) else ZERO
    reduction_generale = r2(base * coef) if coef else ZERO
    pat_avant = r2(sum((l["pat"] for l in lignes), ZERO))
    # la réduction ne peut pas dépasser les cotisations patronales URSSAF + retraite T1 qu'elle couvre
    plafond_rgdu = r2(sum((l["pat"] for l in lignes if l["code"] in (
        "maladie", "csa", "at_mp", "vieillesse_plaf", "vieillesse_deplaf", "alloc_fam", "fnal", "chomage",
        "agirc_t1", "ceg_t1")), ZERO))
    reduction_generale = min(reduction_generale, plafond_rgdu)
    rgdu_retraite = r2(reduction_generale * RGDU_PART_RETRAITE / (RGDU_TMIN + RGDU_TDELTA["moins_50"])) \
        if reduction_generale else ZERO
    rgdu_urssaf = reduction_generale - rgdu_retraite

    # ---- Net imposable et prélèvement à la source
    # Heures supplémentaires exonérées d'impôt sur le revenu (plafond annuel 7 500 € → 625 € par mois)
    hs_exonerees = min(montant_hs, HS_EXONEREES_PLAFOND_MENSUEL)
    # la part salariale de la complémentaire santé (contrat collectif obligatoire) est déductible,
    # la part patronale est imposable
    net_imposable = r2(base - sal_deductible - r2(mutuelle_salarie) + r2(mutuelle_employeur) - hs_exonerees) \
        if base > 0 else ZERO
    taux_pas_applique = D(taux_pas) if taux_pas not in (None, "") else taux_neutre(net_imposable)
    pas = r2(max(net_imposable, ZERO) * taux_pas_applique / 100)

    # ---- Net
    net_avant_impot = r2(brut_total - sal_total)
    net = r2(net_avant_impot - pas)

    # ---- Congés payés (2,5 jours ouvrables par mois : 30 jours ouvrables par an)
    droit = D(conges_jours_droit) if conges_jours_droit not in (None, "") else D("30")
    conges = {"droit": droit, "jours_pris": D(conges_jours_pris or 0), "simple_pecule": ZERO,
              "pecule_ouvrier_annuel": ZERO, "salaire_journalier": ZERO}

    cotisations_patronales = r2(pat_avant - reduction_generale)
    brut_employeur = r2(brut_total + cotisations_patronales)
    taux_patronal = r2(cotisations_patronales / base * 100) if base else ZERO

    par_organisme = {}
    for l in lignes:
        o = par_organisme.setdefault(l["organisme"], {"sal": ZERO, "pat": ZERO})
        o["sal"] += l["sal"]
        o["pat"] += l["pat"]
    if reduction_hs:
        par_organisme.setdefault("urssaf", {"sal": ZERO, "pat": ZERO})["sal"] -= reduction_hs
    if reduction_generale:
        par_organisme.setdefault("urssaf", {"sal": ZERO, "pat": ZERO})["pat"] -= rgdu_urssaf
        par_organisme.setdefault("retraite", {"sal": ZERO, "pat": ZERO})["pat"] -= rgdu_retraite

    return {
        "pays": "FR",
        "fraction": fraction,
        "brut_base": brut_base,
        "montant_heures_sup": montant_hs,
        "brut": brut_total,
        "brut_majore": base,
        "onss_brut": sal_total,
        "bonus_emploi": ZERO,
        "onss": sal_total,
        "atn_voiture": atn_auto,
        "atn_total": atn_total,
        "imposable": net_imposable,
        "reduction_heures_sup": reduction_hs,
        "precompte": pas,
        "taux_precompte": r2(taux_pas_applique),
        "taux_pas_neutre": taux_pas in (None, ""),
        "soli": ZERO,
        "kirchensteuer": ZERO,
        "impots_total": pas,
        "csss": ZERO,
        "double_pecule": None,
        "treizieme_mois": None,
        "conges": conges,
        "net_avant_impot": net_avant_impot,
        "net": net,
        "taux_patronal": taux_patronal,
        "cotisations_patronales": cotisations_patronales,
        "reduction_structurelle": reduction_generale,
        "reduction_generale": reduction_generale,
        "coefficient_rgdu": coef,
        "reduction_groupe_cible": ZERO,
        "cotisations_patronales_nettes": cotisations_patronales,
        "vacances_employeur": ZERO,
        "cotisation_co2": ZERO,
        "brut_employeur": brut_employeur,
        "dirigeant": dirigeant,
        "cadre": cadre,
        "lignes_cotisations": lignes,
        "par_organisme": par_organisme,
        "sv_an": sal_total,
        "sv_ag": cotisations_patronales,
        "mutuelle_salarie": r2(mutuelle_salarie),
        "mutuelle_employeur": r2(mutuelle_employeur),
    }


# ==================================================================
# BULLETIN DE PAIE
# ==================================================================
def lignes_fiche(r, ligne, salaire_brut_heure=None, heures=None, heures_sup=None, majoration=0, devise="€"):
    lignes = [ligne(_("Salaire de base"), base=heures or None, taux=salaire_brut_heure,
                    unite_taux=f"{devise}/h", montant=r["brut_base"], signe="+")]
    if r["montant_heures_sup"]:
        lignes.append(ligne(_("Heures supplémentaires (majoration %(m)s %%)") % {"m": majoration},
                            base=heures_sup, montant=r["montant_heures_sup"], signe="+"))
    lignes.append(ligne(_("Salaire brut"), montant=r["brut"], style="total"))
    if r["atn_voiture"]:
        lignes.append(ligne(_("Avantage en nature – véhicule"), montant=r["atn_voiture"], signe="+"))
    if r["atn_total"] - r["atn_voiture"]:
        lignes.append(ligne(_("Autres avantages en nature"), montant=r["atn_total"] - r["atn_voiture"], signe="+"))
    for l in r["lignes_cotisations"]:
        if l["sal"]:
            lignes.append(ligne(l["libelle"], base=l["base"], taux=l["taux_sal"], montant=l["sal"], signe="-"))
    if r["reduction_heures_sup"]:
        lignes.append(ligne(_("Réduction de cotisations salariales – heures supplémentaires"),
                            base=r["montant_heures_sup"], taux=REDUCTION_SALARIALE_HS,
                            montant=r["reduction_heures_sup"], signe="+"))
    lignes.append(ligne(_("Total des cotisations et contributions salariales"), montant=r["onss"], signe="-",
                        style="sous-total"))
    if r["atn_total"]:
        lignes.append(ligne(_("Avantages en nature (non payés en argent)"), montant=r["atn_total"], signe="-"))
    lignes.append(ligne(_("Net à payer avant impôt sur le revenu"), montant=r["net_avant_impot"], style="total"))
    lignes.append(ligne(_("Net imposable"), montant=r["imposable"], style="info"))
    lignes.append(ligne(
        _("Impôt sur le revenu prélevé à la source (taux non personnalisé)") if r["taux_pas_neutre"]
        else _("Impôt sur le revenu prélevé à la source (taux personnalisé)"),
        base=r["imposable"], taux=r["taux_precompte"], montant=r["precompte"], signe="-"))
    lignes.append(ligne(_("Net payé"), montant=r["net"], style="total"))
    if r["reduction_generale"]:
        lignes.append(ligne(_("Allègement de cotisations employeur (RGDU)"), base=r["brut_majore"],
                            taux=(r["coefficient_rgdu"] * 100).quantize(CENT), montant=r["reduction_generale"],
                            style="info"))
    lignes.append(ligne(_("Total versé par l'employeur"), montant=r["brut_employeur"], style="info"))
    conges = r["conges"]
    if conges["jours_pris"] or conges["droit"]:
        lignes.append(ligne(_("Congés payés : droit annuel (jours ouvrables)"), montant=conges["droit"], style="info",
                            unite="j"))
        lignes.append(ligne(_("Congés payés : jours pris ce mois"), montant=conges["jours_pris"], style="info",
                            unite="j"))
    return lignes


# ==================================================================
# COMPTABILISATION (comptes internes PCMN, convertis en PCG à l'affichage)
#   641 Salaires / 645100 URSSAF / 645300 retraite / 645800 mutuelle-prévoyance
#   421 Rémunérations dues / 431 URSSAF / 437 AGIRC-ARRCO, mutuelle / 442100 prélèvement à la source
# ==================================================================
COMPTES = {
    "620200": gettext_noop("Salaires, appointements"),
    "620300": gettext_noop("Salaires, appointements"),
    "618000": gettext_noop("Rémunération du dirigeant (président de SAS)"),
    "621000": gettext_noop("Cotisations à l'URSSAF"),
    "621100": gettext_noop("Cotisations aux caisses de retraite (AGIRC-ARRCO)"),
    "622000": gettext_noop("Cotisations de prévoyance et complémentaire santé"),
    "453000": gettext_noop("Prélèvement à la source (DGFiP)"),
    "454000": gettext_noop("Sécurité sociale (URSSAF)"),
    "454100": gettext_noop("Caisses de retraite complémentaire (AGIRC-ARRCO)"),
    "459000": gettext_noop("Mutuelle et prévoyance"),
    "455000": gettext_noop("Personnel – rémunérations dues"),
    "550000": gettext_noop("Banque"),
}

ORGANISME_COMPTES = {"urssaf": ("621000", "454000"), "retraite": ("621100", "454100"),
                     "prevoyance": ("622000", "459000")}


def ecritures_paie(statut, brut, par_organisme=None, impots=ZERO, net_salaire=ZERO, date_paiement=None):
    L = []

    def ligne(compte, libelle, debit=ZERO, credit=ZERO, type_="salaire"):
        debit, credit = r2(debit or 0), r2(credit or 0)
        if debit or credit:
            L.append({"compte": compte, "intitule": _(COMPTES[compte]) if compte in COMPTES else "",
                      "libelle": libelle, "debit": debit, "credit": credit, "type": type_})

    par_organisme = par_organisme or {}
    compte_brut = {"dirigeant": "618000"}.get(statut, "620200")
    ligne(compte_brut, _("Salaire brut"), debit=brut)
    noms = {"urssaf": _("URSSAF"), "retraite": _("AGIRC-ARRCO"), "prevoyance": _("mutuelle / prévoyance")}
    for org, (charge, dette) in ORGANISME_COMPTES.items():
        montants = par_organisme.get(org) or {}
        pat, sal = D(str(montants.get("pat") or 0)), D(str(montants.get("sal") or 0))
        ligne(charge, _("Cotisations patronales – %(o)s") % {"o": noms[org]}, debit=pat)
        ligne(dette, _("Cotisations salariales et patronales – %(o)s") % {"o": noms[org]}, credit=pat + sal)
    ligne("453000", _("Prélèvement à la source"), credit=impots)
    ligne("455000", _("Salaire net à payer"), credit=net_salaire)
    if date_paiement and net_salaire:
        ligne("455000", _("Paiement du salaire net"), debit=net_salaire, type_="paiement")
        ligne("550000", _("Paiement du salaire net"), credit=net_salaire, type_="paiement")
    return L
