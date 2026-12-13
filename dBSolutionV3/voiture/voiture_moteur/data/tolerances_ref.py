# -*- coding: utf-8 -*-
"""
Tolérances constructeur de métrologie LIVRÉES avec l'application (référentiel sourcé).

Chaque entrée reprend les valeurs publiées par un manuel de réparation pour un moteur précis.
Aucune valeur n'est estimée ou calculée : un champ absent du manuel reste vide (la cote n'est alors pas contrôlée).

Les tolérances de l'application sont au centième de millimètre : une valeur publiée au millième est
arrondie VERS L'INTÉRIEUR de la plage (mini arrondi au centième supérieur, maxi au centième inférieur),
pour ne jamais accepter une cote hors tolérance (ex. jeu piston 0,164 – 0,196 → 0,17 – 0,19).

Priorité (tolerances.py) : référentiel livré < règles générales du constructeur saisies < tolérances du code
moteur saisies. Les données saisies dans l'application remplacent donc toujours celles-ci, champ par champ.

« Chemise : diamètre maxi » = cote maxi d'une chemise NEUVE (classes d'alésage du manuel) : les manuels cités
ne donnent pas de cote d'usure, la chemise est donc jugée par rapport à sa cote de fabrication.

Sources :
  FORD = manuels d'atelier Ford (workshop-manuals.com), chapitre 303-01 « Specifications » du véhicule cité ;
  RENAULT = manuel de réparation Renault Mégane I, moteur F (renaultbook.ru) ;
  MAZDA = manuel d'atelier Mazda RX-7 1983, moteur rotatif 12A (manualslib n°847472, p. 92 et 95).
Moteur rotatif (Wankel) : « maneton » = portée de rotor de l'arbre excentrique, « coussinets de bielle » = coussinet
de rotor ; le jeu « coussinet de rotor / portée » est donc contrôlé par jeu_maneton.
"""
import re
from decimal import ROUND_CEILING, ROUND_FLOOR, Decimal

FORD = {"ford"}
RENAULT = {"renault"}
MAZDA = {"mazda"}
WM = "Manuel d'atelier Ford (workshop-manuals.com) "

# motoristes, motif (code moteur), famille, source, valeurs {champ sans « tol_ » : "valeur publiée"}
REFERENCES = [
    # --- Ford Duratec-16V (Sigma) — Fiesta 2002.25, 303-01A
    (FORD, r"^(DURATEC|SIGMA)-1\.25-", "Duratec-16V (Sigma) 1.25", WM + "Fiesta 2002.25, 303-01A", {
        "chemise_diametre_min": "71.900", "chemise_diametre_max": "71.930",
        "segment_feu_min": "0.17", "segment_feu_max": "0.27",
        "segment_etancheite_min": "0.70", "segment_etancheite_max": "0.90",
        "segment_racleur_min": "0.20", "segment_racleur_max": "0.90",
    }),
    (FORD, r"^SIGMA-1\.4-", "Duratec-16V (Sigma) 1.4", WM + "Fiesta 2002.25, 303-01A", {
        "chemise_diametre_min": "76.000", "chemise_diametre_max": "76.030",
        "segment_feu_min": "0.17", "segment_feu_max": "0.27",
        "segment_etancheite_min": "0.70", "segment_etancheite_max": "0.90",
        "segment_racleur_min": "0.20", "segment_racleur_max": "0.90",
    }),
    # 1.6 sans Ti-VCT, versions de série (les Ti-VCT, Formula Ford et kits R2 ne sont pas couverts par ce manuel)
    (FORD, r"^SIGMA-1\.6-(95|100|103)ch$", "Duratec-16V (Sigma) 1.6", WM + "Fiesta 2002.25, 303-01A", {
        "chemise_diametre_min": "79.000", "chemise_diametre_max": "79.030",
        "segment_feu_min": "0.18", "segment_feu_max": "0.28",
        "segment_etancheite_min": "0.70", "segment_etancheite_max": "0.90",
        "segment_racleur_min": "0.20", "segment_racleur_max": "0.90",
    }),
    # --- Ford Duratorq-TDCi (DV) 1.4 — Fiesta 2002.25 (F6JA/F6JB/F6JC, 68 ch), 303-01B
    (FORD, r"^DV4-1\.4-(68|70)ch$", "Duratorq-TDCi (DV4) 1.4", WM + "Fiesta 2002.25, 303-01B (F6JA/B/C)", {
        "chemise_diametre_min": "73.700", "chemise_diametre_max": "73.716",
        "jeu_piston_min": "0.164", "jeu_piston_max": "0.196",
        "segment_feu_min": "0.200", "segment_feu_max": "0.350",
        "segment_etancheite_min": "0.200", "segment_etancheite_max": "0.400",
        "segment_racleur_min": "0.800", "segment_racleur_max": "1.000",
        "tourillon_diametre_min": "49.962", "tourillon_diametre_max": "49.981",
        "maneton_diametre_min": "44.975", "maneton_diametre_max": "44.991",
        "jeu_tourillon_min": "0.017", "jeu_tourillon_max": "0.043",
        "jeu_maneton_min": "0.024", "jeu_maneton_max": "0.070",
    }),
    # --- Ford Duratorq-TDCi (DV) 1.6 16V — Fiesta 2002.25 (HHJA/HHJB, 90 ch) ; même moteur Focus 2004.75 (G8DA, 110 ch)
    (FORD, r"^DV6-1\.6-(90|110)ch$", "Duratorq-TDCi (DV6) 1.6", WM + "Fiesta 2002.25, 303-01E (HHJA/HHJB)", {
        "chemise_diametre_min": "75.000", "chemise_diametre_max": "75.018",
        "jeu_piston_min": "0.164", "jeu_piston_max": "0.196",
        "segment_feu_min": "0.200", "segment_feu_max": "0.350",
        "segment_etancheite_min": "0.200", "segment_etancheite_max": "0.400",
        "segment_racleur_min": "0.800", "segment_racleur_max": "1.000",
        "tourillon_diametre_min": "49.962", "tourillon_diametre_max": "49.981",
        "jeu_tourillon_min": "0.017", "jeu_tourillon_max": "0.043",
        "jeu_maneton_min": "0.024", "jeu_maneton_max": "0.070",
    }),
    # --- Ford Duratorq-TDCi (Lynx) 1.8 — Focus 2004.75 (KKDA, 115 ch), 303-01G
    (FORD, r"^DURATORQ-1\.8-115ch$", "Duratorq-TDCi (Lynx) 1.8", WM + "Focus 2004.75, 303-01G (KKDA)", {
        "chemise_diametre_min": "82.500", "chemise_diametre_max": "82.530",
        "segment_feu_min": "0.310", "segment_feu_max": "0.500",
        "segment_etancheite_min": "0.310", "segment_etancheite_max": "0.500",
        "segment_racleur_min": "0.250", "segment_racleur_max": "0.580",
        "tourillon_diametre_min": "53.970", "tourillon_diametre_max": "53.990",
        "maneton_diametre_min": "48.970", "maneton_diametre_max": "48.990",
        "jeu_maneton_min": "0.016", "jeu_maneton_max": "0.074",
    }),
    # --- Ford Duratorq-TDCi (DW) 2.0 — Mondeo 2007.5 (QXBA 140 ch / AZBA 130 ch), 303-01F
    (FORD, r"^DW10-2\.0-(136|140)ch$", "Duratorq-TDCi (DW10) 2.0", WM + "Mondeo 2007.5, 303-01F (QXBA/AZBA)", {
        "chemise_diametre_min": "85.000", "chemise_diametre_max": "85.018",
        "jeu_piston_min": "0.056", "jeu_piston_max": "0.103",
        "segment_feu_min": "0.200", "segment_feu_max": "0.350",
        "segment_etancheite_min": "0.800", "segment_etancheite_max": "1.000",
        "segment_racleur_min": "0.250", "segment_racleur_max": "0.500",
        "tourillon_diametre_min": "59.975", "tourillon_diametre_max": "60.000",
        "maneton_diametre_min": "49.980", "maneton_diametre_max": "50.000",
        "jeu_tourillon_min": "0.022", "jeu_tourillon_max": "0.072",
        "jeu_maneton_min": "0.023", "jeu_maneton_max": "0.072",
    }),
    # --- Ford Duratorq-TDCi (Puma) 3.2 5 cyl. — Transit 2006.5 (SAFA), 303-01D
    #     tourillons 1 à 5 (le tourillon 6 mesure 69,950 – 69,970 mm)
    (FORD, r"^(FORD-)?DURATORQ-3\.2-", "Duratorq-TDCi (Puma) 3.2", WM + "Transit 2006.5, 303-01D (SAFA)", {
        "chemise_diametre_min": "89.900", "chemise_diametre_max": "89.930",
        "jeu_piston_min": "0.05", "jeu_piston_max": "0.07",
        "segment_feu_min": "0.25", "segment_feu_max": "0.40",
        "segment_etancheite_min": "0.50", "segment_etancheite_max": "0.75",
        "segment_racleur_min": "0.25", "segment_racleur_max": "0.50",
        "tourillon_diametre_min": "64.950", "tourillon_diametre_max": "64.970",
        "maneton_diametre_min": "52.980", "maneton_diametre_max": "53.000",
        "jeu_tourillon_min": "0.024", "jeu_tourillon_max": "0.072",
        "jeu_maneton_min": "0.026", "jeu_maneton_max": "0.084",
    }),
    # --- Ford Zetec-E (Zeta) — Mondeo 1997 (moteurs construits jusqu'à 05/1998 : L1J / RKB / NGA), 303-01A
    (FORD, r"^ZETEC-1\.6-(75|90|100)ch$", "Zetec-E 1.6", WM + "Mondeo 1997, 303-01A (L1J)", {
        "chemise_diametre_min": "76.000", "chemise_diametre_max": "76.030",
        "jeu_piston_min": "0.040", "jeu_piston_max": "0.060",
        "segment_feu_min": "0.30", "segment_feu_max": "0.50",
        "segment_etancheite_min": "0.30", "segment_etancheite_max": "0.50",
        "segment_racleur_min": "0.25", "segment_racleur_max": "1.00",
        "tourillon_diametre_min": "57.980", "tourillon_diametre_max": "58.000",
        "maneton_diametre_min": "46.89", "maneton_diametre_max": "46.91",
        "jeu_tourillon_min": "0.011", "jeu_tourillon_max": "0.058",
        "jeu_maneton_min": "0.016", "jeu_maneton_max": "0.046",
    }),
    (FORD, r"^ZETEC-1\.8-(105|114|115)ch$", "Zetec-E 1.8", WM + "Mondeo 1997, 303-01A (RKB)", {
        "chemise_diametre_min": "80.600", "chemise_diametre_max": "80.630",
        "jeu_piston_min": "0.040", "jeu_piston_max": "0.060",
        "segment_feu_min": "0.30", "segment_feu_max": "0.50",
        "segment_etancheite_min": "0.30", "segment_etancheite_max": "0.50",
        "segment_racleur_min": "0.38", "segment_racleur_max": "1.14",
        "tourillon_diametre_min": "57.980", "tourillon_diametre_max": "58.000",
        "maneton_diametre_min": "46.89", "maneton_diametre_max": "46.91",
        "jeu_tourillon_min": "0.011", "jeu_tourillon_max": "0.058",
        "jeu_maneton_min": "0.016", "jeu_maneton_max": "0.046",
    }),
    (FORD, r"^ZETEC-2\.0-(116|127|131|132|136)ch$", "Zetec-E 2.0", WM + "Mondeo 1997, 303-01A (NGA)", {
        "chemise_diametre_min": "84.800", "chemise_diametre_max": "84.830",
        "jeu_piston_min": "0.010", "jeu_piston_max": "0.030",
        "segment_feu_min": "0.30", "segment_feu_max": "0.50",
        "segment_etancheite_min": "0.30", "segment_etancheite_max": "0.50",
        "segment_racleur_min": "0.40", "segment_racleur_max": "1.40",
        "tourillon_diametre_min": "57.980", "tourillon_diametre_max": "58.000",
        "maneton_diametre_min": "46.89", "maneton_diametre_max": "46.91",
        "jeu_tourillon_min": "0.011", "jeu_tourillon_max": "0.058",
        "jeu_maneton_min": "0.016", "jeu_maneton_max": "0.046",
    }),
    # --- Ford Duratec-HE (MI4) — Focus 2004.75, 303-01C : seules les classes d'alésage sont publiées
    (FORD, r"^DURATEC-HE-1\.8-(110|125)ch$", "Duratec-HE 1.8", WM + "Focus 2004.75, 303-01C (QQDB/Q7DA)", {
        "chemise_diametre_min": "83.000", "chemise_diametre_max": "83.030",
    }),
    (FORD, r"^DURATEC-HE-2\.0-(145|150)ch$", "Duratec-HE 2.0", WM + "Focus 2004.75, 303-01C (AODA/AODB)", {
        "chemise_diametre_min": "87.500", "chemise_diametre_max": "87.530",
    }),
    # --- Ford Endura-DE 1.8 D atmosphérique — Fiesta 1996 (RTK/RTJ, 60 ch), 303-01D
    #     classes d'alésage A et B (C à F = réalésages) ; jeux à la coupe des segments de compression non repris
    #     (valeur publiée ambiguë)
    (FORD, r"^D-1\.8-60ch$", "Endura-DE 1.8 D", WM + "Fiesta 1996, 303-01D (RTK/RTJ)", {
        "chemise_diametre_min": "82.500", "chemise_diametre_max": "82.530",
        "jeu_piston_min": "0.025", "jeu_piston_max": "0.055",
        "segment_racleur_min": "0.250", "segment_racleur_max": "0.580",
        "tourillon_diametre_min": "53.970", "tourillon_diametre_max": "53.990",
        "maneton_diametre_min": "48.970", "maneton_diametre_max": "48.990",
        "jeu_tourillon_min": "0.025", "jeu_tourillon_max": "0.085",
    }),
    # --- Renault E7J 1.4 (chemises humides) et K7M 1.6 8V (chemises sèches) — Mégane I
    #     jeux à la coupe des segments « préréglés » (non publiés) ; tourillons K7M non repris (valeur publiée incohérente)
    (RENAULT, r"^E7J-\d+ch$", "Renault E7J 1.4",
     "Manuel de réparation Renault Mégane I, moteurs 1.4 / 1.6 (renaultbook.ru)", {
        "chemise_diametre_min": "75.80", "chemise_diametre_max": "75.83",
        "jeu_piston_min": "0.045", "jeu_piston_max": "0.065",
        "tourillon_diametre_min": "54.785", "tourillon_diametre_max": "54.805",
        "maneton_diametre_min": "43.960", "maneton_diametre_max": "43.980",
        "jeu_tourillon_min": "0.020", "jeu_tourillon_max": "0.058",
        "jeu_maneton_min": "0.014", "jeu_maneton_max": "0.053",
    }),
    (RENAULT, r"^K7M-\d+ch$", "Renault K7M 1.6 8V",
     "Manuel de réparation Renault Mégane I, moteurs 1.4 / 1.6 (renaultbook.ru)", {
        "chemise_diametre_min": "79.50", "chemise_diametre_max": "79.53",
        "jeu_piston_min": "0.045", "jeu_piston_max": "0.065",
        "maneton_diametre_min": "43.960", "maneton_diametre_max": "43.980",
        "jeu_tourillon_min": "0.020", "jeu_tourillon_max": "0.058",
        "jeu_maneton_min": "0.014", "jeu_maneton_max": "0.053",
    }),
    # --- Renault F3R 2.0 (Mégane I) — kits course non couverts
    (RENAULT, r"^(F3R-\d+ch|RENAULT-F3R-2\.0-\d+ch)$", "Renault F3R 2.0",
     "Manuel de réparation Renault Mégane I, moteur F3R (renaultbook.ru)", {
        "chemise_diametre_min": "82.70", "chemise_diametre_max": "82.73",
        "jeu_piston_min": "0.035", "jeu_piston_max": "0.065",
        "tourillon_diametre_min": "54.785", "tourillon_diametre_max": "54.805",
        "jeu_tourillon_min": "0.020", "jeu_tourillon_max": "0.058",
        "jeu_maneton_min": "0.025", "jeu_maneton_max": "0.050",
    }),
    # --- Renault F7R 2.0 16V (Mégane I Coupé / Clio Williams) — kits course non couverts
    (RENAULT, r"^F7R-\d+ch$", "Renault F7R 2.0 16V",
     "Manuel de réparation Renault Mégane I, moteur F7R (renaultbook.ru)", {
        "chemise_diametre_min": "82.70", "chemise_diametre_max": "82.73",
        "jeu_piston_min": "0.035", "jeu_piston_max": "0.055",
        "tourillon_diametre_min": "54.785", "tourillon_diametre_max": "54.805",
        "jeu_tourillon_min": "0.020", "jeu_tourillon_max": "0.058",
        "jeu_maneton_min": "0.025", "jeu_maneton_max": "0.050",
    }),
    # --- Mazda 12A (moteur rotatif) — RX-7 1983 : jeu latéral rotor / flasques 0,12 – 0,18 mm (p. 92) ;
    #     jeu coussinet de rotor / portée 0,04 – 0,08 mm, remplacement au-delà de 0,10 mm (p. 95) → limite d'usure retenue
    (MAZDA, r"^R-12A-", "Mazda 12A (rotatif)", "Manuel d'atelier Mazda RX-7 1983 (manualslib 847472), p. 92 et 95", {
        "jeu_lateral_rotor_min": "0.12", "jeu_lateral_rotor_max": "0.18",
        "jeu_maneton_min": "0.04", "jeu_maneton_max": "0.10",
    }),
]

_REGLES = [(m, re.compile(motif, re.I), famille, source, valeurs) for m, motif, famille, source, valeurs in REFERENCES]
CENTIEME = Decimal("0.01")


def au_centieme(champ, valeur):
    """Arrondi vers l'intérieur de la plage : mini → centième supérieur, maxi → centième inférieur."""
    d = Decimal(str(valeur))
    return d.quantize(CENTIEME, rounding=ROUND_CEILING if champ.endswith("_min") else ROUND_FLOOR)


class ToleranceLivree:
    """Référence du référentiel livré (même interface d'affichage qu'un ToleranceMoteur, sans pk)."""
    pk = None
    est_livree = True

    def __init__(self, famille, source, valeurs):
        self.famille, self.source = famille, source
        self.valeurs = {f"tol_{c}": au_centieme(c, v) for c, v in valeurs.items()}

    def __str__(self):
        return self.famille


def reference_livree(motoriste, code_moteur):
    """ToleranceLivree du moteur (motoriste + code moteur) ou None."""
    marque = " ".join(str(motoriste or "").split()).casefold()
    code = str(code_moteur or "").strip()
    if not marque or not code:
        return None
    for motoristes, motif, famille, source, valeurs in _REGLES:
        if marque in motoristes and motif.search(code):
            return ToleranceLivree(famille, source, valeurs)
    return None
