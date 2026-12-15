# -*- coding: utf-8 -*-
"""
Porsche — Porsche ne publie pas ses valeurs de géométrie : elles figurent dans le manuel d'atelier PIWIS
(« 4400TW / 4495TW Adjustment values for suspension alignment »), auquel renvoient les bulletins Porsche déposés
auprès de la NHTSA. Les fiches ci-dessous reprennent donc des valeurs Porsche RECOPIÉES par des sources secondaires
(livret de caractéristiques techniques, notice, manuel d'atelier cités par des clubs ou des préparateurs) : toutes
sont marquées « À vérifier ». Valeurs Porsche en minutes d'angle converties en degrés décimaux ; pincement « total »
non pressé divisé par deux pour obtenir la valeur par roue.
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec, plage

NHTSA_4400TW = "https://static.nhtsa.gov/odi/tsbs/2022/MC-10209869-0001.pdf"
P_993 = "https://p-car.com/susfaq/alignment.html"
P_996_CARRERA = "https://www.porscheclubgb.com/legacy/clientftp/Register/996/tec_alignment_c2_c4.pdf"
P_996_TURBO = "https://rennlist.com/forums/996-turbo-forum/726632-help-understanding-some-alignment-values.html"
P_996_GT3 = "https://rennlist.com/forums/996-gt2-gt3-forum/226157-specs-for-stock-gt3-alignment.html"
P_GT4_991 = "https://rennlist.com/forums/gt4-spyder/881995-owner-s-manual-alignment-specs-extreme-toe-in.html"
P_997_GT3 = "https://rennlist.com/forums/997-gt2-gt3-forum/350426-997-gt3-lowered-ride-height.html"
P_981 = "https://www.planet-9.com/threads/heres-the-factory-alignment-spec-cs-981.95248"
P_964 = "https://www.pistonheads.com/gassing/topic.asp?h=0&f=48&t=356496"
P_911_G = "https://www.pca.org/tech/911-carrera-suspension-settings"
P_CAYENNE_92A = "https://rennlist.com/forums/cayenne-958-2011-2018/1293698-help-with-alignment-issue-2.html"
P_718_PASM20 = "https://www.porscheclubgb.com/forum/threads/cayman-gts-track-focused-modifications.163078/"
P_GT4RS = "https://csmperformance.com/blogs/setup-guides/porsche-981-718-setup-guide-alignment-for-gt4-gt4-rs-spyder-csm"

VERIF = ("Source secondaire reproduisant des valeurs Porsche : à contrôler sur le manuel d'atelier Porsche "
         "(PIWIS « 4495TW Adjustment values for suspension alignment », voir " + NHTSA_4400TW + ").")


def mn(degres=0, minutes=0):
    """Degrés + minutes d'angle → degrés décimaux (3 décimales)."""
    signe = -1 if (degres < 0 or (degres == 0 and minutes < 0)) else 1
    v = abs(Decimal(degres)) + abs(Decimal(minutes)) / 60
    return (signe * v).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal, tol_moins, tol_plus=None):
    """Plage Porsche : nominal − tol_moins … nominal + tol_plus (en degrés décimaux)."""
    tol_plus = tol_moins if tol_plus is None else tol_plus
    return plage(nominal - tol_moins, nominal + tol_plus, nominal)


def demi(x):
    return (x / 2).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def P(modele, generation, phases, source, libelle, remarques="", autres=(), **kw):
    return [Spec("Porsche", modele, generation, source, phase=ph, libelle=libelle, remarques=remarques,
                 a_verifier=[VERIF, *autres], **kw) for ph in phases]


# Pincements totaux usuels
TOTAL_5_5 = a(demi(mn(0, 5)), demi(mn(0, 5)))       # +5' ± 5' total
TOTAL_8_2 = a(demi(mn(0, 8)), demi(mn(0, 2)))       # +8' ± 2' total
TOTAL_2_2 = a(demi(mn(0, 2)), demi(mn(0, 2)))       # +2' ± 2' total

SPECS = [
    # ---------------------------------------------------------------- 911 (993) — livret technique Porsche 94/95
    *P("911", "993", ("1",), P_993, "série / Sport (abaissée)", exclure=r"Turbo|GT2|RS",
       remarques="Chasse visée 5°20'. Carrossage avant identique en série et en Sport.",
       carrossage_av=a(mn(0, -20), mn(0, 10)), chasse=a(mn(5, 20), mn(0, 30), mn(0, 15)),
       pincement_av=TOTAL_5_5, carrossage_ar=a(mn(-1, -10), mn(0, 15)), pincement_ar=a(mn(0, 10), mn(0, 5)),
       ecart_carrossage_av=mn(0, 10), ecart_chasse=mn(0, 15), ecart_carrossage_ar=mn(0, 20)),
    *P("911", "993", ("1",), P_993, "Carrera RS (M002 / M003)", variantes=r"Carrera RS",
       remarques="Pincement arrière visé : +15' par roue.",
       carrossage_av=a(mn(-1, 0), mn(0, 10)), chasse=a(mn(5, 20), mn(0, 30), mn(0, 15)),
       pincement_av=TOTAL_5_5, carrossage_ar=a(mn(-1, -20), mn(0, 10)), pincement_ar=a(mn(0, 10), mn(0, 5)),
       ecart_carrossage_av=mn(0, 10), ecart_chasse=mn(0, 15), ecart_carrossage_ar=mn(0, 20)),

    # ---------------------------------------------------------------- 911 (996)
    *P("911", "996", ("1", "2"), P_996_CARRERA, "Carrera 2 / 4, châssis standard (USA et RoW)",
       exclure=r"GT|Turbo",
       remarques="Châssis Sport (−15'), abaissé de 30 mm (−15') et Sport X74 (−30') : carrossage avant différent.",
       autres=("Document Porsche hébergé par le Porsche Club GB, aujourd'hui hors ligne.",),
       carrossage_av=a(Decimal("0"), mn(0, 15)), chasse=a(mn(8, 0), mn(0, 30)), pincement_av=TOTAL_5_5,
       carrossage_ar=a(mn(-1, -10), mn(0, 15)), pincement_ar=a(mn(0, 10), mn(0, 5)),
       ecart_carrossage_av=mn(0, 20), ecart_chasse=mn(0, 40), ecart_pincement_ar=mn(0, 10)),
    *P("911", "996", ("1", "2"), P_996_TURBO, "Turbo (RoW)", variantes=r"^Turbo",
       remarques="Turbo USA : carrossage avant 0° ± 15' ; Turbo X73 : −45' ± 15', arrière −1°40' ± 15'.",
       carrossage_av=a(mn(0, -30), mn(0, 15)), chasse=a(mn(8, 0), mn(0, 30)), pincement_av=TOTAL_5_5,
       carrossage_ar=a(mn(-1, -25), mn(0, 15)), pincement_ar=a(mn(0, 10), mn(0, 5)),
       ecart_carrossage_av=mn(0, 20), ecart_chasse=mn(0, 40), ecart_pincement_ar=mn(0, 10)),
    *P("911", "996", ("1", "2"), P_996_TURBO, "GT2", variantes=r"^GT2",
       autres=("Tolérance du carrossage arrière (−1°50') illisible dans la source : non reprise.",),
       carrossage_av=a(mn(-1, 0), mn(0, 5)), chasse=a(mn(8, 0), mn(0, 30)), pincement_av=TOTAL_8_2,
       pincement_ar=a(mn(0, 13), mn(0, 2)),
       ecart_carrossage_av=mn(0, 10), ecart_chasse=mn(0, 40), ecart_pincement_ar=mn(0, 5)),
    *P("911", "996", ("2",), P_996_GT3, "GT3 (millésime 2004)", variantes=r"^GT3 \d",
       remarques="Hauteur d'essieu : avant 115 à 120 mm, arrière 128 à 133 mm.",
       carrossage_av=a(mn(-1, 0), mn(0, 5)), chasse=a(mn(8, 0), mn(0, 30)), pincement_av=TOTAL_8_2,
       carrossage_ar=a(mn(-1, -50), mn(0, 5)), pincement_ar=a(mn(0, 13), mn(0, 2)),
       ecart_carrossage_av=mn(0, 10), ecart_chasse=mn(0, 40), ecart_carrossage_ar=mn(0, 10),
       ecart_pincement_ar=mn(0, 5)),
    *P("911", "996", ("2",), P_996_GT3, "GT3 RS (millésime 2004)", variantes=r"^GT3 RS",
       autres=("Tolérance du carrossage arrière (−1°50') tronquée dans la source : non reprise.",),
       carrossage_av=a(mn(0, -50), mn(0, 5)), chasse=a(mn(8, 0), mn(0, 30)), pincement_av=TOTAL_2_2,
       pincement_ar=a(mn(0, 13), mn(0, 2)),
       ecart_carrossage_av=mn(0, 10), ecart_chasse=mn(0, 40), ecart_pincement_ar=mn(0, 5)),

    # ---------------------------------------------------------------- 911 (991) GT3 — notice
    *P("911", "991", ("1", "2"), P_GT4_991, "GT3 (notice)", variantes=r"^GT3 \d",
       remarques="Valeurs de la notice : identiques à la Cayman GT4 (981) sauf tolérance de carrossage arrière.",
       carrossage_av=a(mn(-1, -30), mn(0, 3)), pincement_av=TOTAL_2_2,
       carrossage_ar=a(mn(-1, -30), mn(0, 3)), pincement_ar=a(mn(0, 10), mn(0, 2))),

    # ---------------------------------------------------------------- Cayman GT4 (981) — notice
    *P("Cayman", "981c", ("1",), P_GT4_991, "Cayman GT4 (notice)", variantes=r"GT4",
       carrossage_av=a(mn(-1, -30), mn(0, 3)), pincement_av=TOTAL_2_2,
       carrossage_ar=a(mn(-1, -30), mn(0, 5)), pincement_ar=a(mn(0, 10), mn(0, 2))),

    # ---------------------------------------------------------------- 718 GT4 RS / Spyder RS — manuel d'atelier
    *[s for modele, gen, regex in (("718 Cayman", "982c", r"GT4 RS"), ("718 Boxster", "982", r"Spyder RS"))
      for s in P(modele, gen, ("1",), P_GT4RS, "GT4 RS / Spyder RS", variantes=regex,
                 remarques="Mesure à 2,0 bar avant et 2,3 bar arrière ; écart de chasse G/D max. 15'. "
                           "Pack Weissach (allègement, aérodynamique) : mêmes valeurs.",
                 autres=("Une citation de la notice donne d'autres valeurs (avant −1,3° ± 0,3°, arrière −1,45° ± 0,5°) : "
                         "à départager sur le manuel d'atelier.",),
                 carrossage_av=a(mn(-1, -30), mn(0, 3)), pincement_av=TOTAL_2_2,
                 carrossage_ar=a(mn(-1, -45), mn(0, 5)), pincement_ar=a(mn(0, 10), mn(0, 2)),
                 ecart_chasse=mn(0, 15))],
    # ---------------------------------------------------------------- 911 G (Carrera 3.2) — livret WKD 423 020 (PCA)
    *P("911", "G", ("3",), P_911_G, "Carrera 3.2", variantes=r"^Carrera",
       remarques="Hauteur avant 108 mm, arrière 16 mm (repère Porsche) ; chasse identique à la 911 SC.",
       autres=("Signes de tolérance perdus dans la source ; livret couvrant 1984-1987 seulement ; "
               "pincement avant non pressé supposé total, pincement arrière supposé par roue.",),
       carrossage_av=a(Decimal("0"), mn(0, 10)), chasse=a(mn(6, 5), mn(0, 15)),
       pincement_av=a(demi(mn(0, 15)), demi(mn(0, 5))),
       carrossage_ar=a(mn(-1, 0), mn(0, 10)), pincement_ar=a(mn(0, 10), mn(0, 10))),
    *P("911", "G", ("3",), P_911_G, "Turbo 3.3 (930)", variantes=r"Turbo",
       remarques="Hauteur avant 99 mm, arrière 12 mm (repère Porsche).",
       autres=("Signes de tolérance perdus dans la source ; livret couvrant 1984-1987 seulement ; "
               "pincement avant non pressé supposé total, pincement arrière supposé par roue.",),
       carrossage_av=a(Decimal("0"), mn(0, 10)), chasse=a(mn(6, 5), mn(0, 15)),
       pincement_av=a(demi(mn(0, 15)), demi(mn(0, 5))),
       carrossage_ar=a(mn(0, -30), mn(0, 10)), pincement_ar=a(mn(0, 10), mn(0, 10))),

    # ---------------------------------------------------------------- 911 (964) Carrera 2 / 4 — livret technique (avant)
    *P("911", "964", ("1",), P_964, "Carrera 2 / 4 (essieu avant)", exclure=r"Turbo|RS",
       remarques="Hauteur avant 125 ± 5 mm, jantes 17\" de série, réservoir plein.",
       autres=("Valeurs arrière non retenues : sources secondaires contradictoires.",
               "Pincement avant +25' ± 5' supposé total."),
       carrossage_av=a(mn(-1, 0), mn(0, 10)), chasse=a(mn(4, 25), mn(0, 30), mn(0, 15)),
       pincement_av=a(demi(mn(0, 25)), demi(mn(0, 5))), ecart_chasse=mn(0, 15)),

    # ---------------------------------------------------------------- 911 (997) GT3 / GT3 RS — WM 4400TW
    *P("911", "997", ("1",), P_997_GT3, "GT3 / GT3 RS (RoW/USA)", variantes=r"^GT3",
       remarques="Hauteur avant 108 mm (+5/−0), arrière 133 mm (+5/−0) ; carrossage arrière modifié "
                 "rétroactivement (ancienne valeur −2° ± 5').",
       carrossage_av=a(mn(-1, -20), mn(0, 5)), chasse=a(mn(8, 0), mn(0, 30)),
       pincement_av=a(demi(mn(0, 6)), demi(mn(0, 2))),
       carrossage_ar=a(mn(-1, -40), mn(0, 5)), pincement_ar=a(mn(0, 13), mn(0, 2)),
       ecart_carrossage_av=mn(0, 10), ecart_chasse=mn(0, 40), ecart_carrossage_ar=mn(0, 10),
       ecart_pincement_ar=mn(0, 5)),

    # ---------------------------------------------------------------- Boxster / Cayman (981) — WM 4X00IN
    *[s for modele, gen in (("Boxster", "981"), ("Cayman", "981c"))
      for s in P(modele, gen, ("1",), P_981, "châssis standard", exclure=r"GTS|GT4|Spyder",
                 remarques="PASM : carrossage avant −30' ± 15', arrière −1°30' ± 15' (pincements identiques).",
                 carrossage_av=a(mn(0, -20), mn(0, 15)), pincement_av=a(demi(mn(0, 2)), demi(mn(0, 5))),
                 carrossage_ar=a(mn(-1, -20), mn(0, 15)), pincement_ar=a(mn(0, 8), mn(0, 5)),
                 ecart_carrossage_av=mn(0, 20), ecart_carrossage_ar=mn(0, 20))],

    # ---------------------------------------------------------------- Cayenne (92A) — WM 4495TW (essieu avant)
    *P("Cayenne", "92A", ("1", "2"), P_CAYENNE_92A, "essieu avant",
       remarques="Hauteur au niveau normal : 452 ± 10 mm avant, 451 ± 10 mm arrière (centre de roue → bord d'aile).",
       autres=("Seules les valeurs avant sont citées ; version et suspension non précisées.",),
       carrossage_av=a(mn(0, -15), mn(0, 20)), pincement_av=a(mn(0, 5), mn(0, 2), mn(0, 3)),
       ecart_pincement_av=mn(0, 5)),
    # ---------------------------------------------------------------- 718 (982) — châssis PASM Sport −20 mm
    # De série sur les 718 T et GTS 4.0 ; en option sur 718, S et GTS 2.5 (fiche proposée en second choix).
    *[s for modele, gen in (("718 Boxster", "982"), ("718 Cayman", "982c"))
      for regex, libelle in ((r" T |GTS 4\.0", "châssis PASM Sport −20 mm (de série)"),
                             (r"^718 (Boxster|Cayman)( S| GTS)? \d", "si châssis PASM Sport −20 mm (option)"))
      for s in P(modele, gen, ("1",), P_718_PASM20, libelle, variantes=regex, exclure=r" T |GTS 4\.0"
                 if "option" in libelle else "",
                 remarques="Valeurs relevées en degrés décimaux ; châssis de série (sans PASM −20 mm) non documenté.",
                 carrossage_av=plage(Decimal("-1.05"), Decimal("-0.35")),
                 chasse=plage(Decimal("7.50"), Decimal("8.50")),
                 pincement_av=plage(Decimal("-0.02"), Decimal("0.04")),
                 carrossage_ar=plage(Decimal("-2.05"), Decimal("-1.35")),
                 pincement_ar=plage(Decimal("0.03"), Decimal("0.13")))],
]
