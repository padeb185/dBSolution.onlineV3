"""
Calcul d'une paie mensuelle belge (secteur privé) – paramètres 2026 et 2027.

Brut (+ heures supplémentaires) -> brut majoré (108 % ouvriers) -> ONSS
travailleur 13,07 % – bonus à l'emploi (proratisé temps partiel)
-> imposable (+ avantages en nature) -> précompte professionnel
(formule-clé annexe III) -> cotisation spéciale de sécurité sociale
-> net.  Double pécule de vacances (employés) et prime de fin d'année
(13e mois) calculés à part ; informations congés payés (droit, solde, simple pécule).
Coût employeur = brut + cotisations patronales – réduction structurelle
– réduction groupe-cible + cotisations / provision vacances
+ cotisation de solidarité CO2.

⚠ Estimation : ne remplace pas le calcul d'un secrétariat social agréé.
Les barèmes dépendent du mois de la paie : PERIODES contient les valeurs qui changent à chaque date (1er janvier,
mars, avril, juillet, août, septembre, novembre 2026, puis janvier 2027) ; les constantes servent pour le reste.
"""
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

D = Decimal
ZERO = D("0")
CENT = D("0.01")


def r2(x):
    return D(x).quantize(CENT, rounding=ROUND_HALF_UP)


# ==================================================================
# PARAMÈTRES DE BASE (valeurs non reprises dans PERIODES ; paies antérieures à 2026)
# ==================================================================
ANNEE_PARAMETRES = 2026
HEURES_MOIS_TEMPS_PLEIN = D("164.67")        # 38 h × 52 / 12

TAUX_ONSS_TRAVAILLEUR = D("13.07")           # %
COEF_BRUT_MAJORE_OUVRIER = D("1.08")
TAUX_PATRONAL_DEFAUT = D("25.00")            # % taux facial secteur marchand

# ---- Bonus à l'emploi social (01/07/2026, montants temps plein)
BONUS_EMPLOI = {  # statut: (max A, pente A, max B, pente B)
    "employe": (D("127.54"), D("0.2739"), D("171.99"), D("0.2699")),
    "ouvrier": (D("137.74"), D("0.2958"), D("185.75"), D("0.2915")),
}
BONUS_A_S1, BONUS_A_S2 = D("2937.93"), D("3403.62")
BONUS_B_S1, BONUS_B_S2 = D("2300.62"), D("2937.93")
BONUS_FISCAL_A, BONUS_FISCAL_B = D("0.3314"), D("0.5254")

# ---- Précompte professionnel – formule-clé
FRAIS_PRO_TAUX = D("0.30")
FRAIS_PRO_MAX = D("6070.00")
BAREME = [  # (seuil, impôt cumulé au seuil, taux)
    (D("0.00"), D("0.00"), D("0.2675")),
    (D("16710.00"), D("4469.93"), D("0.4280")),
    (D("29500.00"), D("9944.05"), D("0.4815")),
    (D("51050.00"), D("20320.38"), D("0.5350")),
]
REDUCTION_QUOTITE_EXEMPTEE = D("2987.98")
REDUCTION_QUOTITE_EXEMPTEE_COUPLE = D("5975.96")
QUOTIENT_CONJUGAL_TAUX = D("0.30")
QUOTIENT_CONJUGAL_MAX = D("13790.00")

REDUCTION_ENFANTS = {0: D("0"), 1: D("52"), 2: D("138"), 3: D("367"), 4: D("635"),
                     5: D("925"), 6: D("1216"), 7: D("1510"), 8: D("1833")}
REDUCTION_ENFANT_SUPPLEMENTAIRE = D("322")
REDUCTION_PARENT_ISOLE = D("52")
REDUCTION_BENEFICIAIRE_HANDICAPE = D("52")
REDUCTION_CONJOINT_HANDICAPE = D("52")

# Heures supplémentaires : réduction de précompte (sur la rémunération
# de base des heures sup), max 180 h / an
REDUCTION_PP_HEURES_SUP = {20: D("0.6681"), 50: D("0.5775"), 100: D("0.5775")}
HEURES_SUP_MAX_AN = 180

# ---- Dirigeant d'entreprise (administrateur, gérant) – pas d'ONSS salarié
#   Précompte : même barème, frais forfaitaires 3 % plafonnés (à vérifier chaque année) ;
#   cotisations sociales d'indépendant (caisse d'assurances sociales) déductibles.
FRAIS_PRO_DIRIGEANT_TAUX = D("0.03")
FRAIS_PRO_DIRIGEANT_MAX = D("3200.00")
COTISATIONS_INDEPENDANT = [  # (revenu annuel jusqu'à, taux) – estimation, à vérifier avec la caisse
    (D("76638.43"), D("0.205")),
    (D("112944.47"), D("0.1416")),
]

# ---- Cotisation spéciale de sécurité sociale (retenue mensuelle)
CSSS_SEUIL_1 = D("1095.09")
CSSS_SEUIL_2 = D("1945.38")
CSSS_SEUIL_3 = D("2190.18")
CSSS_SEUIL_4 = D("6038.82")
CSSS_FORFAIT_DEUX_REVENUS = D("9.30")
CSSS_MAX_ISOLE = D("60.94")
CSSS_MAX_DEUX_REVENUS = D("51.64")

# ---- Pécule de vacances
DOUBLE_PECULE_TAUX = D("0.92")               # employés : 92 % du brut mensuel
DOUBLE_PECULE_PART_ONSS = D("0.85")          # ONSS 13,07 % sur 85 %
PRECOMPTE_PECULE = [  # (rémunération annuelle brute jusqu'à, taux)
    (D("10675.00"), D("0.0000")),
    (D("13660.00"), D("0.1917")),
    (D("17375.00"), D("0.2120")),
    (D("20840.00"), D("0.2625")),
    (D("23580.00"), D("0.3130")),
    (D("26340.00"), D("0.3433")),
    (D("31830.00"), D("0.3634")),
    (D("34640.00"), D("0.3937")),
    (D("45860.00"), D("0.4239")),
    (D("59900.00"), D("0.4744")),
    (None, D("0.5350")),
]
COTISATION_VACANCES_OUVRIER = D("15.84")     # % (5,57 trim. + 10,27 annuelle) sur 108 %
COTISATION_VACANCES_TRIMESTRIELLE = D("5.57")  # payée avec l'ONSS du trimestre
COTISATION_VACANCES_ANNUELLE = D("10.27")      # avis de l'ONSS (ou de la caisse de vacances) en avril N+1

# ---- Congés payés (vacances annuelles)
CONGES_JOURS_TEMPS_PLEIN = D("20")           # régime 5 jours / semaine, année complète
SALAIRE_JOURNALIER_COEF = D("3") / D("65")   # salaire journalier = mensuel × 3 / 65 (5 jours / semaine)
PECULE_OUVRIER_TAUX = D("15.38")             # % du brut à 108 % de l'exercice (payé par la caisse de vacances)

# ---- Prime de fin d'année (13e mois)
#   CP 200 : un salaire mensuel brut, au prorata des mois prestés / assimilés (année civile) ;
#   CP 112 : taux horaire au 1er décembre × horaire hebdomadaire × 52 / 12, période du 01/12 au 30/11,
#            payée au plus tard le 20 décembre (min. 3 mois d'ancienneté).
#   Précompte : barème des allocations exceptionnelles (mêmes taux que le pécule de vacances).

# ---- Réduction structurelle (catégorie 1, à partir du 01/07/2026, par trimestre)
STRUCT_F = D("0")
STRUCT_ALPHA, STRUCT_S0 = D("0.14"), D("11687.74")
STRUCT_DELTA, STRUCT_S2 = D("0.16"), D("9738.14")

# ---- Voiture de société
ATN_CO2_REFERENCE = {"essence": 70, "lpg": 70, "cng": 70, "diesel": 58}
ATN_POURCENTAGE_BASE = D("5.5")
ATN_POURCENTAGE_MIN, ATN_POURCENTAGE_MAX = D("4"), D("18")
ATN_MINIMUM_ANNUEL = D("1690.00")
ATN_COEF_AGE = [(12, D("1.00")), (24, D("0.94")), (36, D("0.88")),
                (48, D("0.82")), (60, D("0.76")), (None, D("0.70"))]
CO2_INDEX = D("185.85") / D("114.08")
CO2_FORFAIT = {"essence": 768, "diesel": 600, "lpg": 990, "cng": 990}
CO2_MINIMUM = D("33.93")
CO2_COEF_APRES_07_2023 = D("4.00")

# ==================================================================
# BARÈMES DES COMMISSIONS PARITAIRES
# ==================================================================
# CP 112 (garages, ouvriers) – minimums horaires au 01/02/2026
CP112_TAUX_HORAIRES = {
    "A1": D("16.46"), "A2": D("17.20"), "A2_1": D("18.06"), "B1": D("18.92"),
    "B2": D("19.95"), "C1": D("20.98"), "C2": D("22.02"), "D1": D("23.05"), "D2": D("24.08"),
}

# CP 200 (employés) – minimums mensuels au 01/01/2026, par classe et expérience (0–26 ans)
_CP200_I = {
    "A": "2242.81 2249.57 2256.28 2263.06 2269.90 2276.51 2283.27 2289.96 2297.16 2315.80 2334.52 2350.42 2366.19 2382.16 2397.80 2413.37 2428.84 2444.35 2459.89",
    "B": "2336.25 2349.64 2363.08 2376.61 2394.83 2413.37 2427.38 2462.42 2497.56 2532.54 2567.80 2597.46 2626.81 2656.48 2685.87 2715.45 2725.03 2734.55 2744.25 2753.78 2763.42 2773.18 2782.63 2792.25 2801.86 2811.39 2820.99",
    "C": "2369.31 2369.31 2422.73 2469.70 2516.65 2563.76 2610.73 2657.89 2705.05 2752.17 2799.16 2846.25 2893.29 2930.44 2967.49 3004.68 3041.73 3078.85 3089.44 3100.07 3110.73 3121.59 3132.28 3143.19 3153.91 3164.86 3175.61",
    "D": "2555.73 2572.63 2589.26 2606.19 2671.93 2730.41 2788.83 2847.10 2905.53 2963.62 3022.34 3080.46 3139.00 3197.28 3255.71 3304.78 3353.79 3402.80 3451.91 3500.99 3518.35 3535.83 3553.29 3570.59 3587.83 3605.11 3622.42",
}
# Barème II : employé depuis au moins 1 an dans l'entreprise (expérience 1–26)
_CP200_II = {
    "A": "2310.30 2317.19 2324.14 2330.81 2337.66 2344.46 2351.35 2358.93 2378.04 2397.33 2413.71 2429.89 2446.31 2462.42 2478.44 2494.33 2510.24 2526.16",
    "B": "2413.09 2426.87 2440.76 2459.32 2478.44 2492.88 2528.90 2565.14 2601.10 2637.36 2667.83 2698.00 2728.54 2758.86 2789.20 2799.07 2808.85 2818.89 2828.76 2838.66 2848.50 2858.33 2868.34 2878.15 2887.96 2897.83",
    "C": "2433.25 2488.16 2536.36 2584.73 2633.22 2681.47 2730.03 2778.60 2827.02 2875.48 2923.83 2972.20 3010.43 3048.53 3086.76 3124.96 3163.20 3174.02 3184.94 3195.97 3207.12 3218.09 3229.43 3240.49 3251.76 3262.72",
    "D": "2642.08 2659.13 2676.55 2744.52 2804.72 2864.69 2924.79 2984.80 3044.74 3105.00 3164.92 3225.06 3285.11 3345.24 3395.69 3446.06 3496.57 3547.01 3597.56 3615.45 3633.38 3651.35 3669.27 3686.98 3704.65 3722.55",
}
CP200_BAREME_I = {k: [D(x) for x in v.split()] for k, v in _CP200_I.items()}
CP200_BAREME_II = {k: [D(x) for x in v.split()] for k, v in _CP200_II.items()}

# Revenu minimum mensuel moyen garanti (CP 100 / minimum national) – 01/07/2026
RMMMG = D("2233.61")


# ==================================================================
# PARAMÈTRES 2027 (paies à partir de janvier 2027)
# ==================================================================
# Sources : annexe III de l'AR/CIR 92 et formule-clé au 01/01/2027 (AR du 10/12/2026, M.B. 18/12/2026) ;
# CP 200 : indexation de 4,35 % au 01/01/2027 ; ONSS : cotisation de solidarité CO2 et cotisation spéciale ;
# SPF Finances : CO2 de référence 2027.
INDEXATION_CP200_2027 = D("1.0435")


def _indexer(bareme, coef):
    return {k: [r2(x * coef) for x in v] for k, v in bareme.items()}


# Cotisation spéciale de sécurité sociale, barème en vigueur depuis le 01/04/2022
CSSS_2026 = {
    "isole": ([(D("1945.38"), ZERO, D("0.0422"), ZERO), (D("2190.18"), D("10.33"), D("0.011"), ZERO),
               (D("3737.00"), D("27.35"), D("0.0338"), ZERO), (D("4100.00"), D("39.61"), D("0.011"), ZERO)],
              D("60.94")),
    "marie_un_revenu": ([(D("1945.38"), ZERO, D("0.059"), ZERO), (D("2190.18"), D("14.44"), D("0.011"), ZERO)],
                        D("60.94")),
    "marie_deux_revenus": ([(D("1095.09"), D("5.15"), ZERO, ZERO), (D("1945.38"), ZERO, D("0.059"), D("5.15")),
                            (D("2190.18"), D("14.44"), D("0.011"), ZERO)], D("51.64")),
}

PARAMETRES_2027 = {
    "ANNEE_PARAMETRES": 2027,
    # ---- Précompte professionnel – formule-clé
    "FRAIS_PRO_MAX": D("6300.00"),
    "FRAIS_PRO_DIRIGEANT_MAX": D("3320.00"),
    "BAREME": [
        (D("0.00"), D("0.00"), D("0.2675")),
        (D("17340.00"), D("4638.45"), D("0.4280")),
        (D("30610.00"), D("10318.01"), D("0.4815")),
        (D("52970.00"), D("21084.35"), D("0.5350")),
    ],
    "REDUCTION_QUOTITE_EXEMPTEE": D("3234.08"),             # 12 090 € × 26,75 %
    "REDUCTION_QUOTITE_EXEMPTEE_COUPLE": D("6468.16"),
    "QUOTIENT_CONJUGAL_MAX": D("10110.00"),                 # 12 120 € si les deux conjoints ont 66 ans (non géré)
    "REDUCTION_ENFANTS": {0: D("0"), 1: D("61"), 2: D("138"), 3: D("361"), 4: D("621"),
                          5: D("905"), 6: D("1188"), 7: D("1472"), 8: D("1782")},
    "REDUCTION_ENFANT_SUPPLEMENTAIRE": D("316"),
    "REDUCTION_PARENT_ISOLE": D("53"),
    "REDUCTION_BENEFICIAIRE_HANDICAPE": D("57"),
    "REDUCTION_CONJOINT_HANDICAPE": D("57"),
    "BONUS_FISCAL_B": D("0.63"),
    # le bonus fiscal se calcule sur le bonus social réellement accordé (limité à l'ONSS, volet B réduit d'abord)
    "BONUS_FISCAL_LIMITE": True,
    # ---- Pécule de vacances (colonne 2) et allocations exceptionnelles (colonne 3 : 13e mois, bonus)
    #      selon la rémunération annuelle normale après ONSS
    "PRECOMPTE_PECULE": [
        (D("11075.00"), D("0.0000")), (D("14175.00"), D("0.1917")), (D("18030.00"), D("0.2120")),
        (D("21620.00"), D("0.2625")), (D("24470.00"), D("0.3130")), (D("27330.00"), D("0.3433")),
        (D("33030.00"), D("0.3634")), (D("35940.00"), D("0.3937")), (D("47590.00"), D("0.4239")),
        (D("62150.00"), D("0.4744")), (None, D("0.5350")),
    ],
    "PRECOMPTE_EXCEPTIONNEL": [
        (D("11075.00"), D("0.0000")), (D("14175.00"), D("0.2322")), (D("18030.00"), D("0.2523")),
        (D("21620.00"), D("0.3028")), (D("24470.00"), D("0.3533")), (D("27330.00"), D("0.3836")),
        (D("33030.00"), D("0.4038")), (D("35940.00"), D("0.4341")), (D("47590.00"), D("0.4644")),
        (D("62150.00"), D("0.5148")), (None, D("0.5350")),
    ],
    "EXCEPTIONNEL_APRES_ONSS": True,
    # ---- Cotisation spéciale de sécurité sociale (retenue mensuelle ; réforme prévue en 2028)
    #      situation : [(au-delà de, montant fixe, taux sur la part au-delà, minimum)], maximum
    "CSSS": CSSS_2026,
    # ---- Voiture de société
    "ATN_CO2_REFERENCE": {"essence": 66, "lpg": 66, "cng": 66, "diesel": 55},
    "CO2_INDEX": D("1.6942"),                               # 193,27 / 114,08
    "CO2_MINIMUM": D("35.29"),                              # voiture commandée avant le 01/07/2023
    "CO2_MINIMUM_APRES_07_2023": D("48.40"),
    "CO2_COEF_APRES_07_2023": D("5.50"),
    # ---- Dirigeant : plafonds officiels 2026, en attendant la note de cotisations 2027
    "COTISATIONS_INDEPENDANT": [(D("75024.54"), D("0.205")), (D("110562.42"), D("0.1416"))],
    # ---- Salaires minimums
    "CP200_BAREME_I": _indexer(CP200_BAREME_I, INDEXATION_CP200_2027),
    "CP200_BAREME_II": _indexer(CP200_BAREME_II, INDEXATION_CP200_2027),
    "RMMMG": D("2278.28"),                                  # 2 233,61 € + 2 % (indice-pivot dépassé en décembre 2026)
}
# Pas encore publiés au 02/01/2027, valeurs 2026 conservées (à ajouter dans PARAMETRES_2027 dès leur parution) :
# BONUS_EMPLOI et BONUS_*_S* (ONSS), STRUCT_* (arrêté royal en projet), ATN_MINIMUM_ANNUEL,
# COTISATIONS_INDEPENDANT, CP112_TAUX_HORAIRES (indexation au 01/02/2027).

# ==================================================================
# PARAMÈTRES 2026, MOIS PAR MOIS
# ==================================================================
# Sources : annexe III AR/CIR 92 (AR du 11/12/2025, du 24/07/2026 et du 27/09/2026) ; ONSS (bonus à l'emploi,
# réduction structurelle, cotisation spéciale, cotisation CO2) ; note de cotisations 2026 des indépendants.
PARAMETRES_2026 = {                                         # à partir du 01/01/2026
    "BONUS_FISCAL_LIMITE": True,
    "EXCEPTIONNEL_APRES_ONSS": True,
    "PRECOMPTE_EXCEPTIONNEL": [
        (D("10675.00"), D("0.0000")), (D("13660.00"), D("0.2322")), (D("17375.00"), D("0.2523")),
        (D("20840.00"), D("0.3028")), (D("23580.00"), D("0.3533")), (D("26340.00"), D("0.3836")),
        (D("31830.00"), D("0.4038")), (D("34640.00"), D("0.4341")), (D("45860.00"), D("0.4644")),
        (D("59900.00"), D("0.5148")), (None, D("0.5350")),
    ],
    "CSSS": CSSS_2026,
    "CO2_MINIMUM_APRES_07_2023": D("42.34"),
    "COTISATIONS_INDEPENDANT": [(D("75024.54"), D("0.205")), (D("110562.42"), D("0.1416"))],
    "RMMMG": D("2154.11"),
    "STRUCT_S0": D("11458.57"), "STRUCT_DELTA": D("0.15"), "STRUCT_S2": D("9547.20"),
    "BONUS_EMPLOI": {"employe": (D("123.00"), D("0.2807"), D("165.87"), D("0.2699")),
                     "ouvrier": (D("132.84"), D("0.3032"), D("179.14"), D("0.2915"))},
    "BONUS_A_S1": D("2833.36"), "BONUS_A_S2": D("3271.48"),
    "BONUS_B_S1": D("2218.73"), "BONUS_B_S2": D("2833.36"),
}
PARAMETRES_2026_03 = {
    "BONUS_EMPLOI": {"employe": (D("123.00"), D("0.2442"), D("165.87"), D("0.2699")),
                     "ouvrier": (D("132.84"), D("0.2638"), D("179.14"), D("0.2915"))},
    "BONUS_A_S2": D("3336.98"),
}
PARAMETRES_2026_04 = {
    "RMMMG": D("2189.81"),
    "STRUCT_DELTA": D("0.16"),
    "BONUS_EMPLOI": {"employe": (D("125.04"), D("0.2738"), D("168.62"), D("0.2699")),
                     "ouvrier": (D("135.04"), D("0.2957"), D("182.11"), D("0.2915"))},
    "BONUS_A_S1": D("2880.32"), "BONUS_B_S1": D("2255.50"), "BONUS_B_S2": D("2880.32"),
}
PARAMETRES_2026_07 = {
    "RMMMG": D("2233.61"),
    "STRUCT_S0": D("11687.74"), "STRUCT_S2": D("9738.14"),
    "BONUS_EMPLOI": {"employe": (D("127.54"), D("0.3196"), D("171.99"), D("0.2699")),
                     "ouvrier": (D("137.74"), D("0.3452"), D("185.75"), D("0.2915"))},
    "BONUS_A_S1": D("2937.93"), "BONUS_B_S1": D("2300.62"), "BONUS_B_S2": D("2937.93"),
}
PARAMETRES_2026_08 = {"BONUS_FISCAL_B": D("0.63")}
PARAMETRES_2026_09 = {
    "BONUS_EMPLOI": {"employe": (D("127.54"), D("0.2739"), D("171.99"), D("0.2699")),
                     "ouvrier": (D("137.74"), D("0.2958"), D("185.75"), D("0.2915"))},
    "BONUS_A_S2": D("3403.62"),
}
PARAMETRES_2026_11 = {                                      # réforme de l'impôt des personnes physiques
    "REDUCTION_QUOTITE_EXEMPTEE": D("3089.63"),             # 11 550 € × 26,75 %
    "REDUCTION_QUOTITE_EXEMPTEE_COUPLE": D("6179.26"),
    "QUOTIENT_CONJUGAL_MAX": D("11780.00"),                 # 12 790 € si les deux conjoints ont 66 ans (non géré)
    "REDUCTION_ENFANTS": {0: D("0"), 1: D("57"), 2: D("137"), 3: D("362"), 4: D("624"),
                          5: D("907"), 6: D("1191"), 7: D("1476"), 8: D("1791")},
    "REDUCTION_ENFANT_SUPPLEMENTAIRE": D("315"),
    "REDUCTION_PARENT_ISOLE": D("53"),
    "REDUCTION_BENEFICIAIRE_HANDICAPE": D("54"),
    "REDUCTION_CONJOINT_HANDICAPE": D("53"),
}

# (date d'entrée en vigueur, valeurs qui changent), dans l'ordre chronologique : chaque période complète la précédente
PERIODES = [
    (date(2026, 1, 1), PARAMETRES_2026),
    (date(2026, 3, 1), PARAMETRES_2026_03),
    (date(2026, 4, 1), PARAMETRES_2026_04),
    (date(2026, 7, 1), PARAMETRES_2026_07),
    (date(2026, 8, 1), PARAMETRES_2026_08),
    (date(2026, 9, 1), PARAMETRES_2026_09),
    (date(2026, 11, 1), PARAMETRES_2026_11),
    (date(2027, 1, 1), PARAMETRES_2027),
]


class _Parametres:
    """Paramètres à une date : valeurs des périodes déjà commencées, sinon constantes du module."""

    def __init__(self, jour):
        self._valeurs = {}
        for depuis, valeurs in PERIODES:
            if jour >= depuis:
                self._valeurs.update(valeurs)

    def __getattr__(self, nom):
        if nom.startswith("_"):
            raise AttributeError(nom)
        return self._valeurs[nom] if nom in self._valeurs else globals().get(nom)


def parametres(quand=None):
    """Paramètres de la paie belge à une date, ou en fin d'année pour une année (int) ; aujourd'hui par défaut."""
    if quand is None:
        quand = date.today()
    elif not hasattr(quand, "year"):
        quand = date(int(quand), 12, 31)
    return _Parametres(quand)


def minimum_cp(commission_paritaire, categorie="", classe="", experience=0, bareme_ii=False, annee=None):
    """Retourne (taux horaire minimum, salaire mensuel minimum) temps plein."""
    p = parametres(annee)
    if commission_paritaire == "CP112":
        taux = p.CP112_TAUX_HORAIRES.get(categorie)
        return (taux, r2(taux * HEURES_MOIS_TEMPS_PLEIN)) if taux else (None, None)

    if commission_paritaire == "CP200" and classe:
        exp = max(0, int(experience or 0))
        if bareme_ii and exp >= 1:
            ligne = p.CP200_BAREME_II.get(classe, [])
            idx = exp - 1
        else:
            ligne = p.CP200_BAREME_I.get(classe, [])
            idx = exp
        if not ligne:
            return None, None
        mensuel = ligne[min(idx, len(ligne) - 1)]
        return r2(mensuel / HEURES_MOIS_TEMPS_PLEIN), mensuel

    if commission_paritaire == "RMMMG":
        return r2(p.RMMMG / HEURES_MOIS_TEMPS_PLEIN), p.RMMMG

    return None, None


# ==================================================================
# CALCULS
# ==================================================================
def bonus_emploi(salaire_temps_plein, statut, fraction=D("1"), annee=None):
    """Bonus à l'emploi social mensuel (volet A, volet B), proratisé."""
    p = parametres(annee)
    max_a, pente_a, max_b, pente_b = p.BONUS_EMPLOI.get(statut, p.BONUS_EMPLOI["employe"])
    s = D(salaire_temps_plein)

    if s <= p.BONUS_A_S1:
        a = max_a
    elif s <= p.BONUS_A_S2:
        a = max(ZERO, max_a - pente_a * (s - p.BONUS_A_S1))
    else:
        a = ZERO

    if s <= p.BONUS_B_S1:
        b = max_b
    elif s <= p.BONUS_B_S2:
        b = max(ZERO, max_b - pente_b * (s - p.BONUS_B_S1))
    else:
        b = ZERO

    return r2(a * fraction), r2(b * fraction)


def impot_bareme(revenu_annuel, annee=None):
    p = parametres(annee)
    revenu = max(ZERO, D(revenu_annuel))
    impot = ZERO
    for seuil, cumul, taux in p.BAREME:
        if revenu >= seuil:
            impot = cumul + (revenu - seuil) * taux
    return impot


def reduction_enfants(nombre, annee=None):
    p = parametres(annee)
    n = max(0, int(nombre or 0))
    if n <= 8:
        return p.REDUCTION_ENFANTS[n]
    return p.REDUCTION_ENFANTS[8] + (n - 8) * p.REDUCTION_ENFANT_SUPPLEMENTAIRE


def precompte_professionnel(imposable_mensuel, situation_familiale,
                            nombre_enfants=0, nombre_enfants_handicapes=0,
                            parent_isole=False, beneficiaire_handicape=False,
                            conjoint_handicape=False, bonus_a=ZERO, bonus_b=ZERO,
                            reduction_heures_sup=ZERO, frais_taux=None, frais_max=None, annee=None):
    p = parametres(annee)
    annuel = D(imposable_mensuel) * 12
    frais = min(annuel * (p.FRAIS_PRO_TAUX if frais_taux is None else frais_taux),
                p.FRAIS_PRO_MAX if frais_max is None else frais_max)
    net_annuel = annuel - frais

    un_revenu = situation_familiale == "marie_un_revenu"
    if un_revenu:
        part_conjoint = min(net_annuel * p.QUOTIENT_CONJUGAL_TAUX, p.QUOTIENT_CONJUGAL_MAX)
        impot = impot_bareme(net_annuel - part_conjoint, annee) + impot_bareme(part_conjoint, annee)
        impot -= p.REDUCTION_QUOTITE_EXEMPTEE_COUPLE
    else:
        impot = impot_bareme(net_annuel, annee) - p.REDUCTION_QUOTITE_EXEMPTEE

    mensuel = max(ZERO, impot) / 12

    enfants = int(nombre_enfants or 0) + int(nombre_enfants_handicapes or 0)
    reductions = reduction_enfants(enfants, annee)
    if parent_isole and enfants > 0 and not un_revenu:
        reductions += p.REDUCTION_PARENT_ISOLE
    if beneficiaire_handicape:
        reductions += p.REDUCTION_BENEFICIAIRE_HANDICAPE
    if conjoint_handicape and un_revenu:
        reductions += p.REDUCTION_CONJOINT_HANDICAPE

    reductions += D(bonus_a) * p.BONUS_FISCAL_A + D(bonus_b) * p.BONUS_FISCAL_B
    reductions += D(reduction_heures_sup)

    return r2(max(ZERO, mensuel - reductions))


def cotisation_speciale_securite_sociale(brut_onss, situation_familiale, annee=None):
    """Retenue mensuelle CSSS (base : brut soumis ONSS, 108 % ouvriers)."""
    s = D(brut_onss)
    baremes = parametres(annee).CSSS
    if baremes:
        tranches, maximum = baremes.get(situation_familiale) or baremes["isole"]
        montant = ZERO
        for seuil, fixe, taux, minimum in tranches:
            if s > seuil:
                montant = max(fixe + (s - seuil) * taux, minimum)
        return r2(min(montant, maximum))

    deux_revenus = situation_familiale == "marie_deux_revenus"

    if s <= CSSS_SEUIL_1:
        return ZERO
    if s <= CSSS_SEUIL_2:
        return CSSS_FORFAIT_DEUX_REVENUS if deux_revenus else ZERO
    if s <= CSSS_SEUIL_3:
        montant = (s - CSSS_SEUIL_2) * D("0.076")
        if deux_revenus:
            montant = max(montant, CSSS_FORFAIT_DEUX_REVENUS)
        return r2(montant)
    if s <= CSSS_SEUIL_4:
        montant = D("18.60") + (s - CSSS_SEUIL_3) * D("0.011")
        return r2(min(montant, CSSS_MAX_DEUX_REVENUS if deux_revenus else CSSS_MAX_ISOLE))
    return CSSS_MAX_DEUX_REVENUS if deux_revenus else CSSS_MAX_ISOLE


def double_pecule_employe(brut_mensuel_temps_plein, fraction=D("1"), annee=None):
    """Double pécule de vacances d'un employé (92 % du brut mensuel)."""
    brut_mensuel = D(brut_mensuel_temps_plein) * fraction
    brut = r2(brut_mensuel * DOUBLE_PECULE_TAUX)
    onss = r2(brut_mensuel * DOUBLE_PECULE_PART_ONSS * TAUX_ONSS_TRAVAILLEUR / 100)
    taux = taux_precompte_exceptionnel(brut_mensuel, annee, pecule=True)
    precompte = r2((brut - onss) * taux)
    return {"brut": brut, "onss": onss, "precompte": precompte, "net": r2(brut - onss - precompte)}


def taux_precompte_exceptionnel(brut_mensuel_normal, annee=None, statut="employe", pecule=False):
    """
    Taux du précompte des allocations exceptionnelles selon la rémunération annuelle normale.
    pecule=True : colonne « pécule de vacances » ; sinon 13e mois, primes et bonus (taux plus élevés).
    Avant 2026 : ancien calcul conservé (taux du pécule pour tout, sur le brut avant ONSS).
    """
    p = parametres(annee)
    annuel = D(brut_mensuel_normal or 0) * 12
    if p.EXCEPTIONNEL_APRES_ONSS and statut != "dirigeant":
        majoration = COEF_BRUT_MAJORE_OUVRIER if statut == "ouvrier" else D("1")
        annuel = annuel * (1 - majoration * TAUX_ONSS_TRAVAILLEUR / 100)
    grille = p.PRECOMPTE_PECULE if pecule else (p.PRECOMPTE_EXCEPTIONNEL or p.PRECOMPTE_PECULE)
    for plafond, t in grille:
        if plafond is None or annuel <= plafond:
            return t
    return grille[-1][1]


def prime_fin_annee(montant_reference, mois_prestes=12, statut="employe", brut_mensuel_normal=None, annee=None):
    """
    Prime de fin d'année (13e mois) : référence × mois prestés / 12.
    ONSS 13,07 % (sur 108 % pour un ouvrier, sans bonus à l'emploi), précompte des allocations exceptionnelles.
    """
    mois = max(0, min(12, int(mois_prestes or 0)))
    brut = r2(D(montant_reference or 0) * mois / 12)
    if brut <= 0:
        return None
    base_onss = r2(brut * COEF_BRUT_MAJORE_OUVRIER) if statut == "ouvrier" else brut
    onss = r2(base_onss * TAUX_ONSS_TRAVAILLEUR / 100)
    taux = taux_precompte_exceptionnel(brut_mensuel_normal if brut_mensuel_normal is not None else montant_reference,
                                       annee, statut)
    precompte = r2((brut - onss) * taux)
    return {
        "reference": r2(montant_reference or 0),
        "mois": mois,
        "brut": brut,
        "base_onss": base_onss,
        "onss": onss,
        "taux_precompte": r2(taux * 100),
        "precompte": precompte,
        "net": r2(brut - onss - precompte),
    }


def conges_payes(statut, brut_mensuel, jours_pris=0, jours_droit=None, fraction=D("1"), brut_majore=None):
    """
    Informations congés payés du mois :
      - employé : simple pécule = salaire maintenu des jours pris (compris dans le salaire du mois) ;
      - ouvrier : jours payés par la caisse de vacances (pécule simple + double ≈ 15,38 % du brut à 108 %
        de l'année précédente) — estimation annuelle sur la base du mois.
    """
    jours = D(jours_pris or 0)
    journalier = r2(D(brut_mensuel or 0) * SALAIRE_JOURNALIER_COEF)
    droit = D(jours_droit) if jours_droit not in (None, "") else r2(CONGES_JOURS_TEMPS_PLEIN * D(fraction or 1))
    info = {"droit": droit, "jours_pris": jours, "salaire_journalier": journalier,
            "simple_pecule": ZERO, "pecule_ouvrier_annuel": ZERO}
    if statut == "ouvrier":
        base = D(brut_majore if brut_majore is not None else D(brut_mensuel or 0) * COEF_BRUT_MAJORE_OUVRIER)
        info["pecule_ouvrier_annuel"] = r2(base * 12 * PECULE_OUVRIER_TAUX / 100)
    else:
        info["simple_pecule"] = r2(journalier * jours)
    return info


def reduction_structurelle(brut_onss_mensuel, fraction=D("1"), annee=None):
    """Réduction structurelle mensuelle (catégorie 1)."""
    p = parametres(annee)
    if fraction <= 0:
        return ZERO
    s = D(brut_onss_mensuel) * 3 / fraction           # salaire trimestriel temps plein
    r = p.STRUCT_F
    if s < p.STRUCT_S0:
        r += p.STRUCT_ALPHA * (p.STRUCT_S0 - s)
    if s < p.STRUCT_S2:
        r += p.STRUCT_DELTA * (p.STRUCT_S2 - s)
    return r2(max(ZERO, r) * fraction / 3)


def mois_entre(debut, fin):
    return (fin.year - debut.year) * 12 + (fin.month - debut.month)


def atn_voiture(valeur_catalogue, co2, carburant, date_immatriculation, date_paie):
    """Avantage de toute nature mensuel pour une voiture de société."""
    if not valeur_catalogue:
        return ZERO
    p = parametres(date_paie)
    if carburant == "electrique":
        pourcentage = ATN_POURCENTAGE_MIN
    else:
        ref = p.ATN_CO2_REFERENCE.get(carburant, p.ATN_CO2_REFERENCE["essence"])
        pourcentage = ATN_POURCENTAGE_BASE + D("0.1") * (int(co2 or 0) - ref)
        pourcentage = min(max(pourcentage, ATN_POURCENTAGE_MIN), ATN_POURCENTAGE_MAX)

    coef = D("1.00")
    if date_immatriculation:
        age = mois_entre(date_immatriculation, date_paie) + 1
        for limite, c in ATN_COEF_AGE:
            if limite is None or age <= limite:
                coef = c
                break

    annuel = D(valeur_catalogue) * coef * D(6) / D(7) * pourcentage / 100
    return r2(max(annuel, p.ATN_MINIMUM_ANNUEL) / 12)


def cotisation_co2(co2, carburant, commandee_apres_07_2023=False, annee=None):
    """Cotisation de solidarité CO2 mensuelle (à charge de l'employeur)."""
    p = parametres(annee)
    minimum = p.CO2_MINIMUM
    if commandee_apres_07_2023 and carburant != "electrique":
        minimum = p.CO2_MINIMUM_APRES_07_2023 or minimum
    if carburant == "electrique":
        montant = minimum
    else:
        forfait = CO2_FORFAIT.get(carburant, 768)
        montant = (D(int(co2 or 0)) * 9 - forfait) / 12 * p.CO2_INDEX
        if commandee_apres_07_2023:
            montant *= p.CO2_COEF_APRES_07_2023
    return r2(max(montant, minimum))


def calculer_paie(brut, statut="employe", taux_patronal=None, situation_familiale="isole",
                  nombre_enfants=0, nombre_enfants_handicapes=0, parent_isole=False,
                  beneficiaire_handicape=False, conjoint_handicape=False,
                  regime_travail=D("100"), taux_horaire=ZERO,
                  heures_sup=ZERO, majoration_heures_sup=50,
                  atn_autres=ZERO, voiture=None, date_paie=None,
                  double_pecule=False, reduction_groupe_cible=ZERO,
                  treizieme_mois=None, conges_jours_pris=ZERO, conges_jours_droit=None):
    fraction = (D(regime_travail or 100) / 100) if regime_travail else D("1")
    date_paie = date_paie or date.today()
    annee = date_paie                              # les barèmes changent en cours d'année
    p = parametres(annee)

    # ---- Brut
    brut_base = r2(brut or 0)
    taux_horaire = D(taux_horaire or 0)
    heures_sup = D(heures_sup or 0)
    maj = int(majoration_heures_sup or 50)
    base_heures_sup = r2(heures_sup * taux_horaire)
    montant_heures_sup = r2(base_heures_sup * (1 + D(maj) / 100))
    brut_total = r2(brut_base + montant_heures_sup)
    brut_majore = r2(brut_total * COEF_BRUT_MAJORE_OUVRIER) if statut == "ouvrier" else brut_total

    # ---- ONSS travailleur et bonus à l'emploi (proratisé)
    onss_brut = r2(brut_majore * TAUX_ONSS_TRAVAILLEUR / 100)
    bonus_a, bonus_b = (bonus_emploi(brut_total / fraction, statut, fraction, annee)
                        if brut_total > 0 else (ZERO, ZERO))
    bonus = min(onss_brut, bonus_a + bonus_b)
    onss = r2(onss_brut - bonus)
    if p.BONUS_FISCAL_LIMITE:                      # dépassement : retiré du volet B, puis du volet A
        bonus_a = min(bonus_a, bonus)
        bonus_b = bonus - bonus_a

    # ---- Avantages en nature
    atn_auto = ZERO
    co2 = ZERO
    if voiture:
        atn_auto = atn_voiture(voiture.get("valeur_catalogue"), voiture.get("co2"),
                               voiture.get("carburant"), voiture.get("date_immatriculation"), date_paie)
        atn_auto = max(ZERO, atn_auto - D(voiture.get("contribution_personnelle") or 0))
        co2 = cotisation_co2(voiture.get("co2"), voiture.get("carburant"),
                             voiture.get("commandee_apres_07_2023"), annee)
    atn_total = r2(atn_auto + D(atn_autres or 0))

    # ---- Précompte
    imposable = r2(brut_total - onss + atn_total)
    reduction_hs = ZERO
    if base_heures_sup > 0:
        reduction_hs = r2(base_heures_sup * REDUCTION_PP_HEURES_SUP.get(maj, D("0.5775")))
    precompte = precompte_professionnel(
        imposable, situation_familiale, nombre_enfants, nombre_enfants_handicapes,
        parent_isole, beneficiaire_handicape, conjoint_handicape, bonus_a, bonus_b, reduction_hs,
        annee=annee,
    )

    # ---- Cotisation spéciale de sécurité sociale
    csss = cotisation_speciale_securite_sociale(brut_majore, situation_familiale, annee)

    # ---- Net (les avantages en nature ne sont pas payés en argent)
    net = r2(brut_total - onss - precompte - csss)

    # ---- Double pécule de vacances (employés)
    pecule = None
    if double_pecule and statut == "employe" and brut_base > 0:
        pecule = double_pecule_employe(brut_base / fraction, fraction, annee)
        net = r2(net + pecule["net"])

    # ---- Prime de fin d'année (13e mois) : treizieme_mois = {"reference": montant, "mois": n} ou None
    prime = None
    if treizieme_mois:
        prime = prime_fin_annee(treizieme_mois.get("reference"), treizieme_mois.get("mois", 12),
                                statut, brut_mensuel_normal=brut_base / fraction if fraction else brut_base,
                                annee=annee)
        if prime:
            net = r2(net + prime["net"])

    # ---- Congés payés (informations)
    conges = conges_payes(statut, brut_base, conges_jours_pris, conges_jours_droit, fraction, brut_majore)

    # ---- Employeur
    taux_patronal = D(taux_patronal) if taux_patronal not in (None, "") else TAUX_PATRONAL_DEFAUT
    cotisations_patronales = r2(brut_majore * taux_patronal / 100)
    red_struct = min(cotisations_patronales, reduction_structurelle(brut_majore, fraction, annee))
    red_gc = min(cotisations_patronales - red_struct, D(reduction_groupe_cible or 0))
    cotisations_nettes = r2(cotisations_patronales - red_struct - red_gc)

    if statut == "ouvrier":
        vacances = r2(brut_majore * COTISATION_VACANCES_OUVRIER / 100)
    else:
        # provision mensuelle du double pécule
        vacances = r2(brut_base * DOUBLE_PECULE_TAUX / 12)

    # Prime de fin d'année : cotisations patronales (+ cotisations vacances ouvriers) sur la prime
    prime_patronal = prime_vacances = ZERO
    if prime:
        prime_patronal = r2(prime["base_onss"] * taux_patronal / 100)
        if statut == "ouvrier":
            prime_vacances = r2(prime["base_onss"] * COTISATION_VACANCES_OUVRIER / 100)
        prime["cotisations_patronales"] = prime_patronal
        prime["cotisations_vacances"] = prime_vacances
        cotisations_nettes = r2(cotisations_nettes + prime_patronal)
        vacances = r2(vacances + prime_vacances)
        brut_total_employeur = r2(brut_total + prime["brut"])
    else:
        brut_total_employeur = brut_total

    brut_employeur = r2(brut_total_employeur + cotisations_nettes + vacances + co2)

    return {
        "fraction": fraction,
        "brut_base": brut_base,
        "montant_heures_sup": montant_heures_sup,
        "brut": brut_total,
        "brut_majore": brut_majore,
        "onss_brut": onss_brut,
        "bonus_emploi": r2(bonus),
        "onss": onss,
        "atn_voiture": atn_auto,
        "atn_total": atn_total,
        "imposable": imposable,
        "reduction_heures_sup": reduction_hs,
        "precompte": precompte,
        "taux_precompte": r2(precompte / imposable * 100) if imposable else ZERO,
        "csss": csss,
        "double_pecule": pecule,
        "treizieme_mois": prime,
        "conges": conges,
        "net": net,
        "taux_patronal": taux_patronal,
        "cotisations_patronales": cotisations_patronales,
        "reduction_structurelle": red_struct,
        "reduction_groupe_cible": r2(red_gc),
        "cotisations_patronales_nettes": cotisations_nettes,
        "vacances_employeur": vacances,
        "cotisation_co2": co2,
        "brut_employeur": brut_employeur,
    }


def cotisations_sociales_independant(revenu_annuel, annee=None):
    """Cotisations sociales annuelles d'un indépendant à titre principal (estimation, sans minimum)."""
    p = parametres(annee)
    reste, bas, total = D(revenu_annuel or 0), ZERO, ZERO
    for plafond, taux in p.COTISATIONS_INDEPENDANT:
        tranche = max(ZERO, min(reste, plafond) - bas)
        total += tranche * taux
        bas = plafond
    return r2(total)


def calculer_paie_dirigeant(remuneration_annuelle, brut_mensuel=None, situation_familiale="isole",
                            nombre_enfants=0, nombre_enfants_handicapes=0, parent_isole=False,
                            beneficiaire_handicape=False, conjoint_handicape=False,
                            atn_autres=ZERO, voiture=None, date_paie=None,
                            bonus=None, cotisations_prises_en_charge=False):
    """
    Rémunération d'un dirigeant d'entreprise : rémunération brute annuelle répartie en 12 mois,
    sans ONSS salarié ni cotisations patronales ; précompte avec frais forfaitaires dirigeants ;
    bonus lié au chiffre d'affaires (imposable, précompte au taux des allocations exceptionnelles).
    bonus = {"chiffre_affaires": CA annuel, "taux": % du CA, "payer": bool} ou None.
    """
    date_paie = date_paie or date.today()
    annee = date_paie                              # les barèmes changent en cours d'année
    p = parametres(annee)
    annuel = D(remuneration_annuelle or 0)
    brut = r2(annuel / 12) if annuel else r2(brut_mensuel or 0)
    annuel = annuel or brut * 12

    atn_auto = co2 = ZERO
    if voiture:
        atn_auto = atn_voiture(voiture.get("valeur_catalogue"), voiture.get("co2"),
                               voiture.get("carburant"), voiture.get("date_immatriculation"), date_paie)
        atn_auto = max(ZERO, atn_auto - D(voiture.get("contribution_personnelle") or 0))
        co2 = cotisation_co2(voiture.get("co2"), voiture.get("carburant"), voiture.get("commandee_apres_07_2023"), annee)
    atn_total = r2(atn_auto + D(atn_autres or 0))

    # Bonus sur le chiffre d'affaires annuel
    prime = None
    if bonus and bonus.get("taux"):
        ca = D(bonus.get("chiffre_affaires") or 0)
        montant = r2(ca * D(bonus["taux"]) / 100)
        prime = {"chiffre_affaires": r2(ca), "taux": D(bonus["taux"]), "brut_annuel": montant,
                 "paye": bool(bonus.get("payer")), "brut": ZERO, "precompte": ZERO, "net": ZERO,
                 "taux_precompte": r2(taux_precompte_exceptionnel(brut, annee, "dirigeant") * 100)}
        if prime["paye"] and montant > 0:
            prime["brut"] = montant
            prime["precompte"] = r2(montant * taux_precompte_exceptionnel(brut, annee, "dirigeant"))
            prime["net"] = r2(montant - prime["precompte"])

    # Cotisations sociales d'indépendant (sur la rémunération annuelle + bonus)
    base_cotisations = annuel + (prime["brut_annuel"] if prime else ZERO)
    cotisations_annuelles = cotisations_sociales_independant(base_cotisations, annee)
    cotisations = r2(cotisations_annuelles / 12)

    # Précompte : cotisations sociales déductibles ; prises en charge par la société = avantage imposable
    # (ajouté puis déduit : sans effet sur la base).
    imposable = r2(brut + atn_total - (ZERO if cotisations_prises_en_charge else cotisations))
    imposable = max(ZERO, imposable)
    precompte = precompte_professionnel(
        imposable, situation_familiale, nombre_enfants, nombre_enfants_handicapes, parent_isole,
        beneficiaire_handicape, conjoint_handicape,
        frais_taux=FRAIS_PRO_DIRIGEANT_TAUX, frais_max=p.FRAIS_PRO_DIRIGEANT_MAX,
        annee=annee,
    )
    net = r2(brut - precompte + (prime["net"] if prime else ZERO))
    prises = cotisations if cotisations_prises_en_charge else ZERO
    brut_employeur = r2(brut + (prime["brut"] if prime else ZERO) + prises + co2)
    zero_conges = {"droit": ZERO, "jours_pris": ZERO, "salaire_journalier": ZERO,
                   "simple_pecule": ZERO, "pecule_ouvrier_annuel": ZERO}
    return {
        "fraction": D("1"), "brut_base": brut, "montant_heures_sup": ZERO, "brut": brut, "brut_majore": brut,
        "onss_brut": ZERO, "bonus_emploi": ZERO, "onss": ZERO,
        "atn_voiture": atn_auto, "atn_total": atn_total, "imposable": imposable, "reduction_heures_sup": ZERO,
        "precompte": precompte, "taux_precompte": r2(precompte / imposable * 100) if imposable else ZERO,
        "csss": ZERO, "double_pecule": None, "treizieme_mois": None, "conges": zero_conges, "net": net,
        "taux_patronal": ZERO, "cotisations_patronales": ZERO, "reduction_structurelle": ZERO,
        "reduction_groupe_cible": ZERO, "cotisations_patronales_nettes": ZERO, "vacances_employeur": ZERO,
        "cotisation_co2": co2, "brut_employeur": brut_employeur,
        "remuneration_annuelle": r2(annuel), "bonus": prime,
        "cotisations_sociales": cotisations, "cotisations_sociales_annuelles": cotisations_annuelles,
        "cotisations_prises_en_charge": bool(cotisations_prises_en_charge),
        "net_apres_cotisations": r2(net - (ZERO if cotisations_prises_en_charge else cotisations)),
    }


# ==================================================================
# COMPTABILISATION (PCMN – plan comptable minimum normalisé belge)
# ==================================================================
from django.utils.translation import gettext as _, gettext_noop

COMPTES = {
    "620200": gettext_noop("Rémunérations et avantages sociaux directs – employés"),
    "620300": gettext_noop("Rémunérations et avantages sociaux directs – ouvriers"),
    "618000": gettext_noop("Rémunérations et avantages sociaux directs des administrateurs et gérants"),
    "621000": gettext_noop("Cotisations patronales d'assurances sociales"),
    "625000": gettext_noop("Provisions pour pécules de vacances (dotations)"),
    "453000": gettext_noop("Précomptes retenus"),
    "454000": gettext_noop("Office National de Sécurité Sociale"),
    "454100": gettext_noop("ONSS – cotisation annuelle vacances ouvriers (caisse de vacances)"),
    "455000": gettext_noop("Rémunérations"),
    "456000": gettext_noop("Pécules de vacances"),
    "459000": gettext_noop("Autres dettes sociales – caisse d'assurances sociales (dirigeant)"),
    "550000": gettext_noop("Banque – compte courant"),
    "416000": gettext_noop("Créances diverses – aides à l'emploi à recevoir (Forem)"),
    "740000": gettext_noop("Subsides d'exploitation et montants compensatoires"),
}


def repartition_vacances_ouvrier(cotisations_vacances):
    """Cotisation vacances ouvrier (15,84 %) → (part trimestrielle 5,57 %, part annuelle 10,27 %)."""
    total = D(cotisations_vacances or 0)
    trimestrielle = r2(total * COTISATION_VACANCES_TRIMESTRIELLE / COTISATION_VACANCES_OUVRIER)
    return trimestrielle, r2(total - trimestrielle)


def ecritures_paie(statut, brut, cotisations_patronales=ZERO, cotisation_co2=ZERO,
                   cotisations_vacances=ZERO, onss=ZERO, csss=ZERO, precompte=ZERO,
                   net_salaire=ZERO, double_pecule=None, date_paiement=None, treizieme_mois=None,
                   bonus_dirigeant=None, cotisations_independant=ZERO, aides_emploi=ZERO):
    """
    Écriture de salaire (journal des opérations diverses) + paiement.
    Retourne une liste de lignes {compte, libelle, debit, credit, type}.
    """
    L = []

    def ligne(compte, libelle, debit=ZERO, credit=ZERO, type_="salaire"):
        debit, credit = r2(debit or 0), r2(credit or 0)
        if debit or credit:
            L.append({"compte": compte, "intitule": _(COMPTES[compte]) if compte in COMPTES else "",
                      "libelle": libelle, "debit": debit, "credit": credit, "type": type_})

    compte_brut = {"ouvrier": "620300", "dirigeant": "618000"}.get(statut, "620200")

    # ---- Charges
    ligne(compte_brut, _("Salaire brut"), debit=brut)
    ligne("621000", _("Cotisations patronales ONSS (après réductions)"), debit=cotisations_patronales)
    ligne("621000", _("Cotisation de solidarité CO2 (voiture de société)"), debit=cotisation_co2)
    if statut == "dirigeant":
        # Cotisations sociales d'indépendant prises en charge par la société (caisse d'assurances sociales)
        ligne("618000", _("Cotisations sociales du dirigeant prises en charge"), debit=cotisations_independant)
        ligne("459000", _("Cotisations sociales du dirigeant – caisse d'assurances sociales"),
              credit=cotisations_independant)
    elif statut == "ouvrier":
        ligne("621000", _("Cotisations vacances annuelles ouvriers"), debit=cotisations_vacances)
    else:
        ligne("625000", _("Provision double pécule de vacances"), debit=cotisations_vacances)

    # ---- Dettes
    ligne("454000", _("ONSS travailleur (13,07 % – bonus à l'emploi)"), credit=onss)
    ligne("454000", _("Cotisation spéciale de sécurité sociale"), credit=csss)
    ligne("454000", _("Cotisations patronales ONSS"), credit=cotisations_patronales)
    ligne("454000", _("Cotisation de solidarité CO2"), credit=cotisation_co2)
    if statut == "ouvrier":
        trimestrielle, annuelle = repartition_vacances_ouvrier(cotisations_vacances)
        ligne("454000", _("Cotisation vacances ouvriers – part trimestrielle (5,57 %)"), credit=trimestrielle)
        ligne("454100", _("Cotisation vacances ouvriers – part annuelle (10,27 %), payable en avril de l'année suivante"),
              credit=annuelle)
    else:
        ligne("456000", _("Provision double pécule de vacances"), credit=cotisations_vacances)
    ligne("453000", _("Précompte professionnel"), credit=precompte)
    ligne("455000", _("Salaire net à payer"), credit=net_salaire)

    # ---- Double pécule payé ce mois (employés) : utilisation de la provision
    if double_pecule and double_pecule.get("brut"):
        ligne("456000", _("Double pécule de vacances brut"), debit=double_pecule["brut"], type_="pecule")
        ligne("454000", _("Retenue ONSS double pécule"), credit=double_pecule.get("onss"), type_="pecule")
        ligne("453000", _("Précompte double pécule"), credit=double_pecule.get("precompte"), type_="pecule")
        ligne("455000", _("Double pécule net à payer"), credit=double_pecule.get("net"), type_="pecule")

    # ---- Bonus du dirigeant sur le chiffre d'affaires
    if bonus_dirigeant and bonus_dirigeant.get("brut"):
        ligne(compte_brut, _("Bonus du dirigeant sur le chiffre d'affaires"), debit=bonus_dirigeant["brut"], type_="prime")
        ligne("453000", _("Précompte sur le bonus du dirigeant"), credit=bonus_dirigeant.get("precompte"), type_="prime")
        ligne("455000", _("Bonus du dirigeant net à payer"), credit=bonus_dirigeant.get("net"), type_="prime")

    # ---- Prime de fin d'année (13e mois) : charge de rémunération, retenues et net à payer
    if treizieme_mois and treizieme_mois.get("brut"):
        ligne(compte_brut, _("Prime de fin d'année (13e mois) brute"), debit=treizieme_mois["brut"], type_="prime")
        ligne("454000", _("Retenue ONSS prime de fin d'année"), credit=treizieme_mois.get("onss"), type_="prime")
        ligne("453000", _("Précompte prime de fin d'année"), credit=treizieme_mois.get("precompte"), type_="prime")
        ligne("455000", _("Prime de fin d'année nette à payer"), credit=treizieme_mois.get("net"), type_="prime")

    # ---- Aides à l'emploi à recevoir (Job Plus, anciennes aides wallonnes) : subside d'exploitation
    ligne("416000", _("Aides à l'emploi à recevoir (Job Plus / Forem)"), debit=aides_emploi, type_="aide")
    ligne("740000", _("Aides à l'emploi (subside d'exploitation)"), credit=aides_emploi, type_="aide")

    # ---- Paiement du net
    if date_paiement:
        total_net = (D(net_salaire or 0) + D((double_pecule or {}).get("net") or 0)
                     + D((treizieme_mois or {}).get("net") or 0) + D((bonus_dirigeant or {}).get("net") or 0))
        ligne("455000", _("Paiement du salaire net"), debit=total_net, type_="paiement")
        ligne("550000", _("Paiement du salaire net"), credit=total_net, type_="paiement")

    return L
