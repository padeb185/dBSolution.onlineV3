"""
Aides à l'emploi – Belgique (fédéral) et Wallonie de langue française – situation au 01/07/2026.

1. Réduction groupe-cible « Premiers engagements » (fédérale, ONSS) – depuis le 01/07/2026 :
     1er travailleur : max. 2.000 €/trimestre, sans limite de durée (3.100 € avant le 01/07/2026,
                       sans mesure transitoire : 2.000 € pour tous à partir du 3e trimestre 2026) ;
     2e à 5e travailleur : 1.000 €/trimestre pendant 12 trimestres (dans une période de 20 trimestres) ;
     mesure transitoire (droit ouvert avant le 01/07/2026) :
       2e : 1.550 € × 5 trimestres, 1.050 € × 4, 450 € × 4 ;  3e : 1.050 € × 9, 450 € × 4.
   Non cumulable avec une autre réduction groupe-cible (cumulable avec la réduction structurelle).

2. Incitant « Job Plus » (Wallonie, Forem) – engagements à partir du 01/07/2026 :
     prime trimestrielle versée par le Forem à l'employeur : 1.000 €/mois temps plein (+ 200 €/mois si
     l'entreprise occupe moins de 20 ETP), au prorata du temps de travail, minimum mi-temps ;
     durée selon la « porte d'entrée » (durée d'inscription au Forem), l'âge et le diplôme :
       porte 4 mois  : < 25 ans ou ≥ 57 ans et max. CESS → 12 mois (24 mois si max. CESI) ;
       porte 12 mois : tous → 12 mois (24 mois si ≥ 57 ans ou max. CESI) ;
       porte 24 mois : tous → 24 mois (36 mois si ≥ 57 ans ou max. CESI) ;
       aptitude réduite au travail → 36 mois.
     Le travailleur doit résider en Wallonie de langue française ; contrat d'au moins 3 mois, mi-temps minimum.

3. Réduction groupe-cible « Travailleurs âgés » / Impulsion 57+ (Wallonie, ONSS) – plus de nouvelle
   activation depuis le 01/07/2026 ; les droits activés avant continuent au plus tard jusqu'au 31/12/2029 :
     57 ans : 400 €/trimestre ; 58 à 64 ans : 1.000 € ; 65 ans et + : 1.500 € (jusqu'à l'âge légal de la pension) ;
     âge au dernier jour du trimestre ; salaire trimestriel de référence < 13.500 € (depuis le 01/04/2026) ;
     au prorata des prestations, aucune réduction sous 27,5 % d'un temps plein.

4. Anciennes aides wallonnes en cours (Impulsion -25 ans, Impulsion 12 mois+, SESAM, Tremplin 24 mois+, APE…) :
   plus de nouvelle demande depuis le 01/07/2026, montant mensuel saisi selon la décision du Forem,
   au plus tard jusqu'au 31/12/2029.

⚠ Estimation : les droits sont confirmés par l'ONSS (DmfA) et le Forem ; à vérifier avec le secrétariat social.
"""
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP

D = Decimal
ZERO = D("0")


def r2(x):
    return D(x).quantize(D("0.01"), rounding=ROUND_HALF_UP)


DATE_REFORME = date(2026, 7, 1)          # Job Plus, premiers engagements révisés, fin des Impulsions
FIN_TRANSITOIRE = date(2029, 12, 31)     # extinction des anciennes aides wallonnes

# ---- Premiers engagements
PE_PREMIER = D("2000")
PE_PREMIER_AVANT_REFORME = D("3100")
PE_SUIVANTS = D("1000")
PE_SUIVANTS_TRIMESTRES = 12
PE_TRANSITOIRE = {  # rang: [(nombre de trimestres, montant)]
    2: [(5, D("1550")), (4, D("1050")), (4, D("450"))],
    3: [(9, D("1050")), (4, D("450"))],
}

# ---- Job Plus
JOB_PLUS_MENSUEL = D("1000")
JOB_PLUS_MAJORATION_PME = D("200")       # entreprise < 20 ETP
JOB_PLUS_FRACTION_MIN = D("0.5")

# ---- Travailleurs âgés (Wallonie)
AGES_MONTANTS = [(57, 57, D("400")), (58, 64, D("1000")), (65, 200, D("1500"))]
AGES_PLAFOND_TRIMESTRIEL = D("13500")
AGES_PRESTATIONS_MIN = D("0.275")

PORTES = ("4", "12", "24", "aptitude")
DIPLOMES_MAX_CESI = ("aucun", "cesi")
DIPLOMES_MAX_CESS = ("aucun", "cesi", "cess")


def trimestre(d):
    return d.year * 4 + (d.month - 1) // 3


def fin_trimestre(d):
    mois = ((d.month - 1) // 3) * 3 + 3
    return date(d.year, 12, 31) if mois == 12 else date(d.year, mois + 1, 1) - timedelta(days=1)


def age_au(naissance, jour):
    if not naissance:
        return None
    return jour.year - naissance.year - ((jour.month, jour.day) < (naissance.month, naissance.day))


def mois_ecoules(debut, jour):
    return (jour.year - debut.year) * 12 + (jour.month - debut.month)


def _fraction(fraction):
    f = D(fraction or 1)
    return min(max(f, ZERO), D("1"))


# ==================================================================
# 1. Premiers engagements (fédéral)
# ==================================================================
def premiers_engagements(rang, debut, date_paie, fraction=1):
    """Réduction trimestrielle « premiers engagements » (montant temps plein × fraction) et libellé."""
    rang = int(rang or 0)
    if rang < 1 or rang > 5 or not debut or date_paie < debut.replace(day=1):
        return ZERO, ""
    f = _fraction(fraction)
    q = trimestre(date_paie) - trimestre(debut)       # 0 = trimestre de l'engagement
    if rang == 1:
        montant = PE_PREMIER if date_paie >= DATE_REFORME else PE_PREMIER_AVANT_REFORME
        return r2(montant * f), "1"
    if debut < DATE_REFORME:
        if rang not in PE_TRANSITOIRE:
            return ZERO, ""
        cumul = 0
        for nb, montant in PE_TRANSITOIRE[rang]:
            cumul += nb
            if q < cumul:
                return r2(montant * f), str(rang)
        return ZERO, ""
    if q < PE_SUIVANTS_TRIMESTRES:
        return r2(PE_SUIVANTS * f), str(rang)
    return ZERO, ""


# ==================================================================
# 2. Job Plus (Wallonie)
# ==================================================================
def duree_job_plus(porte, age, diplome):
    """Durée (mois) de l'incitant Job Plus, 0 si les conditions d'accès ne sont pas remplies."""
    peu_qualifie = diplome in DIPLOMES_MAX_CESI
    senior = age is not None and age >= 57
    if porte == "aptitude":
        return 36
    if porte == "4":
        if age is None or not (age < 25 or senior) or diplome not in DIPLOMES_MAX_CESS:
            return 0
        return 24 if peu_qualifie else 12
    if porte == "12":
        return 24 if (senior or peu_qualifie) else 12
    if porte == "24":
        return 36 if (senior or peu_qualifie) else 24
    return 0


def job_plus(porte, debut, date_paie, naissance=None, diplome="", moins_20_etp=False, fraction=1):
    """
    Prime Job Plus du mois → dict (mensuel, duree, mois_restants, fin, alerte) ou None.
    Engagement (début de l'aide) à partir du 01/07/2026 uniquement.
    """
    if porte not in PORTES or not debut:
        return None
    age = age_au(naissance, debut)
    duree = duree_job_plus(porte, age, diplome)
    info = {"mensuel": ZERO, "duree": duree, "mois_restants": 0, "fin": None, "alerte": ""}
    if debut < DATE_REFORME:
        info["alerte"] = "avant_reforme"
        return info
    if not duree:
        info["alerte"] = "conditions"
        return info
    ecoule = mois_ecoules(debut, date_paie)
    fin_mois = debut.month - 1 + duree
    info["fin"] = date(debut.year + fin_mois // 12, fin_mois % 12 + 1, 1)
    if ecoule < 0 or ecoule >= duree:
        info["alerte"] = "hors_periode"
        return info
    f = _fraction(fraction)
    if f < JOB_PLUS_FRACTION_MIN:
        info["alerte"] = "mi_temps"
        return info
    base = JOB_PLUS_MENSUEL + (JOB_PLUS_MAJORATION_PME if moins_20_etp else ZERO)
    info["mensuel"] = r2(base * f)
    info["mois_restants"] = duree - ecoule - 1
    return info


# ==================================================================
# 3. Travailleurs âgés (Wallonie) – droits activés avant le 01/07/2026
# ==================================================================
def travailleurs_ages(naissance, date_paie, brut_mensuel_onss, fraction=1, active_avant_reforme=False):
    """Réduction trimestrielle « travailleurs âgés » (Impulsion 57+) et libellé de la tranche d'âge."""
    if not active_avant_reforme or not naissance or date_paie > FIN_TRANSITOIRE:
        return ZERO, ""
    f = _fraction(fraction)
    if f < AGES_PRESTATIONS_MIN:
        return ZERO, ""
    age = age_au(naissance, fin_trimestre(date_paie))
    # Salaire trimestriel de référence (équivalent temps plein)
    if f and D(brut_mensuel_onss or 0) * 3 / f >= AGES_PLAFOND_TRIMESTRIEL:
        return ZERO, ""
    for mini, maxi, montant in AGES_MONTANTS:
        if mini <= age <= maxi:
            return r2(montant * f), f"{mini}+" if maxi >= 200 else (f"{mini}" if mini == maxi else f"{mini}-{maxi}")
    return ZERO, ""


# ==================================================================
# Synthèse du mois
# ==================================================================
def calculer_aides(date_paie, fraction=1, brut_mensuel_onss=ZERO, naissance=None,
                   pe_rang=0, pe_debut=None,
                   ages_active=False,
                   job_plus_porte="", job_plus_debut=None, diplome="", moins_20_etp=False,
                   transitoire_montant=ZERO, transitoire_fin=None,
                   reduction_manuelle=ZERO):
    """
    Aides du mois (montants mensuels) :
      reduction_groupe_cible : réduction ONSS appliquée (la plus favorable : premiers engagements ou travailleurs
                               âgés, non cumulables ; une saisie manuelle > 0 remplace le calcul) ;
      job_plus, aide_transitoire : primes / allocations à recevoir (n'entrent pas dans les cotisations) ;
      total_aides : job_plus + aide_transitoire.
    """
    pe_trim, pe_lib = premiers_engagements(pe_rang, pe_debut, date_paie, fraction)
    ag_trim, ag_lib = travailleurs_ages(naissance, date_paie, brut_mensuel_onss, fraction, ages_active)

    manuelle = D(reduction_manuelle or 0)
    if manuelle > 0:
        rgc, source = manuelle, "manuelle"
    elif pe_trim >= ag_trim and pe_trim > 0:
        rgc, source = r2(pe_trim / 3), f"pe{pe_lib}"
    elif ag_trim > 0:
        rgc, source = r2(ag_trim / 3), f"ages{ag_lib}"
    else:
        rgc, source = ZERO, ""

    jp = job_plus(job_plus_porte, job_plus_debut, date_paie, naissance, diplome, moins_20_etp, fraction)
    jp_mensuel = jp["mensuel"] if jp else ZERO

    trans = ZERO
    if transitoire_montant and date_paie <= FIN_TRANSITOIRE and (not transitoire_fin or date_paie <= transitoire_fin):
        trans = r2(transitoire_montant)

    return {
        "reduction_groupe_cible": r2(rgc),
        "source_rgc": source,
        "premiers_engagements_trimestre": pe_trim,
        "travailleurs_ages_trimestre": ag_trim,
        "job_plus": jp_mensuel,
        "job_plus_info": jp,
        "aide_transitoire": trans,
        "total_aides": r2(jp_mensuel + trans),
    }
