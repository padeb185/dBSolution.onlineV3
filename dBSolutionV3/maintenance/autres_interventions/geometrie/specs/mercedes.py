# -*- coding: utf-8 -*-
"""
Mercedes-Benz — valeurs de contrôle de la documentation WIS reprises dans les manuels nord-américains publiés par
workshop-manuals.com (texte) : source secondaire, « à vérifier ».

Particularité Mercedes : carrossage et chasse ne sont PAS des valeurs fixes ; ils dépendent du « niveau du véhicule »
(angle des bras mesuré à l'inclinomètre) et se lisent dans un tableau. Ils ne sont donc pas renseignés comme plages dans
la fiche : le niveau nominal et le tableau de carrossage sont recopiés en remarques. Seuls les pincements, fixes, sont
saisis. La source donne des pincements TOTAUX (deux roues) : divisés par deux ici (pincement PAR ROUE, positif = pincement).
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/mercedesbenz/"
VERIF = ("Source secondaire : valeurs WIS reprises dans un manuel d'atelier Mercedes-Benz nord-américain "
         "(workshop-manuals.com) ; à contrôler dans WIS / Xentry selon les codes d'équipement (suspension, 4MATIC).")
NIVEAU = ("Carrossage et chasse non saisis : ils dépendent du niveau du véhicule mesuré (voir remarques) et se lisent dans le "
          "tableau WIS.")


NIV_FIX = ("Carrossage saisi = valeur du tableau WIS au niveau NOMINAL du véhicule (voir remarques) ; il change avec le niveau "
           "mesuré : relire le tableau si le niveau s'écarte du nominal. Chasse non saisie (tableau niveau avant / arrière).")


def dm(deg, minutes, plus, moins=None):
    """Angle en degrés / minutes (signe porté par deg ou minutes) avec tolérance +plus / -moins minutes."""
    moins = plus if moins is None else moins
    neg = str(deg).startswith("-") or minutes < 0
    v = abs(Decimal(str(deg))) + abs(Decimal(str(minutes))) / 60
    v = -v if neg else v
    q = lambda x: x.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    return (q(v - Decimal(moins) / 60), q(v), q(v + Decimal(plus) / 60))


def mn(minutes):
    return (Decimal(str(minutes)) / 60).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def total(minutes, tol_minutes):
    """Pincement total en minutes → (min, nominal, max) par roue en degrés."""
    n, t = mn(Decimal(str(minutes)) / 2), mn(Decimal(str(tol_minutes)) / 2)
    return (n - t, n, n + t)


def _mb(modele, generation, src, libelle, pav, tol_pav, par, tol_par, remarques, variantes="", exclure="",
        ecart_av=None, ecart_ar=None, ecart_chasse="0.50", verif=(), carr_av=None, carr_ar=None, pinc_ar=None):
    return Spec("Mercedes-Benz", modele, generation, WM + src, libelle=libelle, variantes=variantes, exclure=exclure,
                pincement_av=total(pav, tol_pav), pincement_ar=pinc_ar or (total(par, tol_par) if par is not None else None),
                carrossage_av=carr_av, carrossage_ar=carr_ar,
                ecart_carrossage_av=ecart_av, ecart_carrossage_ar=ecart_ar, ecart_chasse=ecart_chasse,
                remarques=(f"Pincement total avant {pav}' ± {tol_pav}'" + (f", arrière {par}' ± {tol_par}'" if par is not None
                           else "") + " (divisés par deux dans la fiche). " + remarques),
                a_verifier=[VERIF, NIVEAU if carr_av is None else NIV_FIX, *verif])


_4M = "4MATIC|4 ?MATIC"

# --- Classe C W203 (2000-2007) -------------------------------------------------------------------------------------------
W203 = "c_350_(203.056)/v6-3.5l_(272.960)/steering_and_suspension/alignment/system_information/specifications/alignment_specs/"
_W203_CARR = ("Carrossage avant selon niveau avant (tolérance ± 20') : +13,6° → +0°22' ; +10,6° → -0°03' ; +8,6° → -0°16' ; "
              "+6,6° → -0°26' ; +5,6° → -0°30' ; +4,6° → -0°33' ; +3,6° → -0°37' ; +2,6° → -0°38' ; +1,6° → -0°40'. "
              "Carrossage arrière (non réglable, ± 30') selon niveau arrière : 6,9° → -0°24' ; 4,9° → -0°40' ; "
              "3,9° → -0°48' ; 2,9° → -1°00' ; 1,9° → -1°11' ; 0,9° → -1°24'. Écarts gauche / droite maxi : carrossage "
              "avant 24', arrière 30', chasse 30' ; chasse lue dans un tableau niveau avant / niveau arrière (± 30').")
SPECS = [
    _mb("Classe C", "W203", W203, "propulsion", 12, 10, 33, 15, ecart_av="0.40", ecart_ar="0.50",
        remarques="Niveau nominal (berline 203.0/2, suspension acier de série) : avant +4,5° ± 1,6°, arrière +3,3° ± 1,6° "
                  "(sport / AMG : avant +6,9°, arrière +1,5°). " + _W203_CARR,
        verif=("Valeurs de pincement avant indiquées « à partir de 04/2004 » (phase 2) ; phase 1 supposée identique.",)),
    _mb("Classe C", "W203", W203, "4MATIC", 0, 10, 33, 15, ecart_av="0.33", ecart_ar="0.50",
        remarques="Niveau arrière 4MATIC : +2,6° ± 1,6°. Carrossage avant 4MATIC selon niveau (± 20') : +5,1° → -0°04' ; "
                  "+3,9° → -0°10' ; +3,1° → -0°15' ; +2,2° → -0°20' ; +1,9° → -0°22' ; écart gauche / droite maxi 20'.",
        verif=("4MATIC non distinguée dans le référentiel : fiche affichée à côté de la fiche propulsion, à choisir manuellement.",)),
]

# --- Classe E W211 (2002-2009) -------------------------------------------------------------------------------------------
W211 = "e_350_sedan_(211.056)/v6-3.5l_(272.964)/steering_and_suspension/alignment/system_information/specifications/alignment_specs/"
_W211_CARR = ("Carrossage avant selon niveau avant (211.0/2/6 sauf 4MATIC, tolérance +10' / -30') : +10,1° → -0°12' ; "
              "+8,5° → -0°24' ; +6,9° → -0°35' ; +5,2° → -0°45' ; +3,6° → -1°00' ; +2,0° → -1°12' ; +0,3° → -1°30' ; "
              "-1,3° → -1°42' ; -2,9° → -2°00'. Carrossage arrière (non réglable, ± 30') selon niveau arrière : +4,2° → "
              "-0°30' ; +2,1° → -0°52' ; +1,0° → -1°04' ; 0,0° → -1°18' ; -1,1° → -1°30' ; -2,1° → -1°43' ; -3,2° → "
              "-1°58'. Écarts gauche / droite maxi : carrossage avant 20', arrière 30', chasse 30' ; chasse lue dans un "
              "tableau niveau avant + niveau arrière.")
SPECS += [
    _mb("Classe E", "W211", W211, "propulsion", 10, 6, 20, 7, ecart_av="0.33", ecart_ar="0.50",
        remarques="Niveau nominal suspension acier de série : avant +6,5° ± 1,5° (berline) / +6,8° (break), arrière -0,8° "
                  "± 1,0° ; AIRMATIC : avant +3,6°, arrière -1,1° ; sport / AMG : avant +3,9°, arrière -2,7° (berline). "
                  + _W211_CARR),
    _mb("Classe E", "W211", W211, "4MATIC", 10, 10, 25, 7, ecart_av="0.33", ecart_ar="0.50",
        remarques="Pincement arrière donné pour les jantes 16\". Niveau nominal 4MATIC acier : avant +3,0° ± 1,5°, arrière "
                  "+1,8° ± 1,0°. Carrossage avant 4MATIC selon niveau (+10' / -30') : +7,9° → 0°00' ; +6,5° → -0°15' ; "
                  "+5,1° → -0°30' ; +3,7° → -0°43' ; +3,0° → -0°48' ; +2,3° → -0°54' ; +1,6° → -1°00' ; +0,2° → -1°10'.",
        verif=("4MATIC non distinguée dans le référentiel : fiche affichée à côté de la fiche propulsion, à choisir manuellement.",)),
]

# --- Classe S W220 (1998-2005) -------------------------------------------------------------------------------------------
W220 = "s_500_(220.175)/v8-5.0l_(113.960)/steering_and_suspension/alignment/system_information/specifications/alignment_specs/"
SPECS += [
    _mb("Classe S", "W220", W220, "propulsion (AIRMATIC)", 15, 10, 37, 14, ecart_av="0.33", ecart_ar="0.50",
        carr_av=dm("-0", -47, 20),
        pinc_ar=(mn(Decimal(21) / 2), mn(Decimal(37) / 2), mn(Decimal(55) / 2)),
        remarques="Niveau nominal : avant +6,9° ± 1,5°, arrière -0,6° ± 1,0°. Carrossage avant (± 20') : 5,4° → -0°58' ; "
                  "6,4° → -0°50' ; 6,9° → -0°47' ; 7,4° → -0°43' ; 8,4° → -0°34'. Pincement total arrière selon niveau "
                  "arrière (± 14') : +0,1° → 35' ; -0,4° → 36' ; -0,9° → 38' ; -1,4° → 40' ; -1,9° → 41' (plage de la "
                  "fiche : enveloppe sur la tolérance de niveau, nominal interpolé à -0,6°). Carrossage arrière non "
                  "réglable (± 30') : +0,1° → -0°44' ; -0,4° → -0°49' ; -0,9° → -0°55' ; -1,4° → -1°00'. Correction de "
                  "chasse K1 selon l'appareil (Beissbarth 3', FMC 21', Bosch / Hunter 23').",
        verif=("Pincement arrière : enveloppe calculée sur la tolérance de niveau, nominal interpolé.",)),
    _mb("Classe S", "W220", W220, "4MATIC", 15, 10, 38, 14, ecart_av="0.33", ecart_ar="0.50",
        carr_av=dm("-1", 0, 10, 30), carr_ar=dm("-1", 15, 30),
        remarques="Niveau nominal 4MATIC : avant 0,0° ± 1,5°, arrière -0,6° ± 1,0° (valeurs de la fiche à ces niveaux). "
                  "Carrossage avant (+10' / -30') : -1,5° → -1°15' ; -0,5° → -1°05' ; 0,0° → -1°00' ; +0,5° → -0°55' ; "
                  "+1,5° → -0°45'. Arrière selon niveau : -1,6° → pincement 41', carrossage -1°25' ; -0,6° → 38', -1°15' ; "
                  "+0,4° → 36', -1°05'.",
        verif=("4MATIC non distinguée dans le référentiel : fiche affichée à côté de la fiche propulsion, à choisir "
               "manuellement.",)),
]

# --- Classe S W221 (2005-2013) -------------------------------------------------------------------------------------------
W221 = "s_550_(221.171)/v8-5.5l_(273.961)/steering_and_suspension/alignment/system_information/specifications/alignment_specs/"
SPECS += [
    _mb("Classe S", "W221", W221, "propulsion, AIRMATIC / ABC de série", 14, 10, 30, 7, ecart_av="0.33", ecart_ar="0.50",
        carr_av=dm("-1", 0, 20), carr_ar=dm("-1", 52, 30),
        remarques="Niveau nominal : avant +1,9° ± 1,6°, arrière -1,9° ± 1,0° (valeurs de la fiche à ces niveaux). Carrossage "
                  "avant (± 20') : +3,9° → -0°46' ; +2,9° → -0°53' ; +1,9° → -1°00' ; +0,9° → -1°07' ; -0,1° → -1°14'. "
                  "Carrossage arrière (± 30') : +0,1° → -1°24' ; -0,9° → -1°38' ; -1,9° → -1°52' ; -2,9° → -2°07'. "
                  "Version blindée (code Z07) : niveaux +3,2° / -1,0°, pincement arrière 28' ± 7'."),
    _mb("Classe S", "W221", W221, "4MATIC (221.08/18)", 14, 10, 28, 7, ecart_av="0.33", ecart_ar="0.50",
        remarques="Niveau nominal : avant +4,7° ± 1,6°, arrière -0,6° ± 1,0° (garde au sol surélevée, code 482 : +7,8° / "
                  "+1,5°, pincement arrière 24' ± 7'). Carrossage avant (± 20') : +11,0° → 0°00' ; +9,0° → -0°13' ; +7,0° "
                  "→ -0°25' ; +5,0° → -0°38' ; +3,0° → -0°50'. Carrossage arrière (± 30') : -2,0° → -1°56' ; -0,5° → "
                  "-1°35' ; +1,0° → -1°17' ; +2,5° → -1°01'.",
        verif=("4MATIC non distinguée dans le référentiel : fiche affichée à côté de la fiche propulsion, à choisir "
               "manuellement.",)),
]

# --- Classe E W210 (1995-2003) -------------------------------------------------------------------------------------------
W210 = "e_320_sedan_(210.065)/v6-3.2l_(112.941)/steering_and_suspension/alignment/system_information/specifications/alignment_specs/"
SPECS += [
    _mb("Classe E", "W210", W210, "berline et break", 10, 10, 33, 7, ecart_av="0.33", ecart_ar="0.50",
        remarques="Niveau nominal avant : Classic / Elegance 6,0° (-2,1° / +1,4°), Avantgarde / suspension sport 2,1°, "
                  "garde au sol surélevée 8,2°. Niveau arrière (berline) : Classic / Elegance 0,3° ± 1,0° avec correcteur "
                  "d'assiette, 1,2° sans ; Avantgarde -1,3° avec, -0,8° sans. Carrossage avant : tableau en image (exemple "
                  "WIS : niveau 6,5° → -0°28' ± 20'). Carrossage arrière non réglable (± 30') selon hauteur : +20 mm → "
                  "-1°04' ; 0 mm → -1°30' ; -20 mm → -1°59'. Chasse selon niveaux (exemple : 6,5° + -0,6° → 5°29' ± 30')."),
]

# --- Classe M W163 (1997-2005) -------------------------------------------------------------------------------------------
W163 = "ml_320_(163.154)/v6-3.2l_(112.942)/steering_and_suspension/alignment/system_information/specifications/alignment_specs/"
SPECS += [
    _mb("Classe M", "W163", W163, "ML 230 à ML 500 (hors ML 55 AMG)", 20, 10, 20, 7, exclure="55", ecart_av="0.33",
        ecart_ar="0.33",
        carr_av=(Decimal("-1.200"), Decimal("-0.617"), Decimal("-0.050")),
        carr_ar=(Decimal("-1.050"), Decimal("-0.617"), Decimal("-0.200")),
        remarques="Carrossage avant selon niveau avant (± 30') : 5,4° → -0°33' ; 6,2° → -0°37' ; 7,2° → -0°42'. Carrossage "
                  "arrière selon niveau arrière (± 20') : 3,2° → -0°32' ; 5,0° → -0°37' ; 6,2° → -0°43'. La fiche donne "
                  "l'enveloppe du tableau (tolérance comprise), nominal au milieu du tableau. ML 55 AMG : carrossage avant "
                  "-0°24' à -0°31' (niveaux 3,0° à 5,0°).",
        verif=("Carrossages : enveloppe calculée sur l'ensemble du tableau WIS (le niveau nominal n'est pas lisible dans la "
               "source).",)),
]

_AS = "/steering_and_suspension/alignment/system_information/specifications/alignment_specs/"

# --- CLK C209 / A209 (2002-2010) -----------------------------------------------------------------------------------------
C209 = "clk_350_(209.356)/v6-3.5l_(272.960)/steering_and_suspension/alignment/"
SPECS += [
    _mb("CLK", "C209", C209, "coupé et cabriolet, châssis normal ou sport", 12, 10, 33, 14, exclure="Black Series",
        ecart_av="0.40", ecart_ar="0.50", carr_ar=dm("-1", 16, 30),
        remarques="Niveau nominal : avant +4,0° ± 1,6°, arrière +1,5° ± 1,1° (carrossage arrière de la fiche à ce niveau ; "
                  "garde au sol surélevée : +11,2° / +4,5°). Carrossage avant (+16' / -28') : +5,6° → -0°30' ; +4,6° → "
                  "-0°33' ; +3,6° → -0°37' ; +2,6° → -0°38'. Carrossage arrière : +3,0° → -0°59' ; +1,5° → -1°16' ; 0,0° → "
                  "-1°36'. Écarts gauche / droite maxi : carrossage avant 24', arrière 30', pincement arrière 30'. Chasse "
                  "selon niveaux (exemple WIS : 6,3° + 0,4° → 10,40°, ± 30').",
        verif=("Tolérance du carrossage arrière non donnée dans le tableau : ± 30' retenu (valeur habituelle WIS).",
               "CLK 63 AMG Black Series (code P98) : valeurs spécifiques non reprises.")),
]

# --- SLK R171 (2004-2011) ------------------------------------------------------------------------------------------------
R171 = "slk_350_(171.456)/v6-3.5l_(272.963)" + _AS
SPECS += [
    _mb("SLK", "R171", R171, "suspension de série", 12, 10, 33, 15, exclure="AMG", ecart_av="0.40", ecart_ar="0.50",
        carr_av=dm("-1", 29, 20), carr_ar=dm("-1", 7, 30),
        remarques="Niveau nominal : avant +2,7° ± 1,3° (+11 mm), arrière +1,7° ± 0,8° (+17 mm) ; valeurs de la fiche à ces "
                  "niveaux. Carrossage avant quasi constant (-1°24' à -1°30' entre +4,3° et +1,1°) ; carrossage arrière : "
                  "+2,5° → -1°00' ; +0,9° → -1°18'."),
    _mb("SLK", "R171", R171, "suspension sport (code 486) ou AMG", 12, 10, 33, 15, ecart_av="0.40", ecart_ar="0.50",
        carr_av=dm("-1", 30, 20), carr_ar=dm("-1", 20, 30),
        remarques="Niveau nominal : avant +0,8° ± 1,3° (-1 mm), arrière +0,7° ± 0,8° (+7 mm) ; valeurs de la fiche à ces "
                  "niveaux. Carrossage arrière : +1,5° → -1°10' ; -0,1° → -1°30'.",
        verif=("Suspension sport non distinguée dans le référentiel (hors AMG) : à choisir manuellement.",)),
]

# --- SLK R170 (1996-2004) ------------------------------------------------------------------------------------------------
R170 = "slk_320_(170.465)/v6-3.2l_(112.947)" + _AS
SPECS += [
    _mb("SLK", "R170", R170, "jusqu'au 28/02/2000", 20, 10, 33, 7, ecart_av="0.33", ecart_ar="0.50", remarques="Niveau nominal : avant 2,5° (-2,1° / +1,4°), arrière 1,2° ± 1,0°. Carrossage avant : "
        "tableau en image (± 20'). Carrossage arrière non réglable (± 30') : +1,8° → -1°00' ; +0,7° → -1°15' ; -0,4° → "
        "-1°30'."),
]
object.__setattr__(SPECS[-1], "phase", "1")
SPECS += [
    _mb("SLK", "R170", R170, "à partir du 01/03/2000", 20, 10, 33, 7, ecart_av="0.33", ecart_ar="0.50",
        carr_av=dm("-1", 9, 20), carr_ar=dm("-1", 29, 30),
        remarques="Niveau nominal : avant 1,4° (-2,1° / +1,4°), arrière 0,4° ± 0,8° ; valeurs de la fiche à ces niveaux "
                  "(kit de rabaissement AMG : 0,6° / 0,4°). Carrossage avant : +3,0° → -0°54' ; +1,4° → -1°09' ; -0,2° → "
                  "-1°25' ; -1,8° → -1°44'. Carrossage arrière : +1,6° → -1°13' ; +0,4° → -1°29' ; -0,4° → -1°41'."),
]
object.__setattr__(SPECS[-1], "phase", "2")

# --- SL R230 (2001-2012) -------------------------------------------------------------------------------------------------
R230 = "sl_500_(230.475)/v8-5.0l_(113.963)" + _AS
SPECS += [
    _mb("SL", "R230", R230, "avec Active Body Control (code 487)", 12, 10, 12, 15, ecart_av="0.33", ecart_ar="0.50",
        carr_av=dm("-1", 21, 14, 25),
        remarques="Niveau nominal ABC : avant -8,2° ± 1,5°, arrière -2,2° ± 1,0° (carrossage avant de la fiche à ce niveau). "
                  "Carrossage avant (+14' / -25') : -5,9° → -0°58' ; -7,5° → -1°14' ; -8,2° → -1°21' ; -8,9° → -1°28'. "
                  "Carrossage arrière (± 30') : -1,9° → -1°50' ; -2,6° → -2°01'."),
    _mb("SL", "R230", R230, "sans Active Body Control", 12, 10, 12, 15, ecart_av="0.33", ecart_ar="0.50",
        carr_av=dm("-0", -56, 20),
        remarques="Niveau nominal : avant -5,7° ± 1,5°, arrière +0,2° ± 1,0° (carrossage avant de la fiche à ce niveau). "
                  "Carrossage avant (± 20') : -4,5° → -0°44' ; -5,7° → -0°56' ; -6,9° → -1°08'. Carrossage arrière "
                  "(± 30') : +0,2° → 1°24' (signe absent dans la source, négatif probable).",
        verif=("ABC non distingué dans le référentiel : à choisir manuellement.",
               "Carrossage arrière sans ABC publié sans signe : non saisi.")),
]

# --- CL C215 (1999-2006) -------------------------------------------------------------------------------------------------
C215 = "cl_500_(215.375)/v8-5.0l_(113.960)" + _AS
SPECS += [
    _mb("CL", "C215", C215, "coupé (propulsion)", 32, 10, 38, 7, ecart_av="0.33", ecart_ar="0.50",
        carr_av=dm("-1", 6, 20), carr_ar=dm("-1", 11, 30),
        remarques="Niveau nominal : avant 4,5° ± 1,5°, arrière -2,3° ± 1,0° ; valeurs de la fiche (carrossages et "
                  "pincement arrière) à ces niveaux. Carrossage avant : 3,0° → -1°17' ; 6,0° → -0°53'. Arrière selon "
                  "niveau : -1,3° → pincement 35', carrossage -0°59' ; -3,3° → 41', -1°24'."),
]

# --- Classe C W202 (1993-2000) -------------------------------------------------------------------------------------------
W202 = "c_230_(202.023)/l4-2.3l_(111.974)" + _AS
SPECS += [
    _mb("Classe C", "W202", W202, "berline et break", 25, 10, 33, 7, ecart_av="0.33", ecart_ar="0.50",
        remarques="Carrossage avant : tableau en image (exemple WIS : niveau 4,9° / 20 mm → -0°39' ± 20'). Carrossage "
                  "arrière non réglable (± 30') selon hauteur : +20 mm → -1°00' ; +10 mm → -1°15' ; 0 mm → -1°30' ; "
                  "-10 mm → -1°45'. Chasse selon niveaux (exemple : 4,9° + -0,2° → 4°58' ± 30')."),
]

# --- CLS C219 (2004-2010) ------------------------------------------------------------------------------------------------
C219 = "cls_550_(219.372)/v8-5.5l_(273.960)" + _AS
_C219 = ("Carrossage avant (+10' / -30') : +5,2° → -0°45' ; +3,6° → -1°00' ; +2,0° → -1°12' ; +0,3° → -1°30'. Carrossage "
         "arrière non réglable (± 30') : +1,0° → -1°04' ; 0,0° → -1°18' ; -1,1° → -1°30' ; -2,1° → -1°43'.")
SPECS += [
    _mb("CLS", "C219", C219, "suspension acier", 10, 6, 20, 7, ecart_av="0.33", ecart_ar="0.50",
        remarques="Niveau nominal : avant +2,3° ± 1,5°, arrière -0,6° ± 1,0°. " + _C219),
    _mb("CLS", "C219", C219, "AIRMATIC (code 489)", 10, 6, 20, 7, ecart_av="0.33", ecart_ar="0.50",
        carr_av=dm("-1", 0, 10, 30),
        remarques="Niveau nominal : avant +3,6° ± 1,5° (carrossage avant de la fiche à ce niveau), arrière -1,0° ± 1,0°. "
                  + _C219,
        verif=("AIRMATIC non distinguée dans le référentiel : à choisir manuellement.",)),
]

# --- Classe GL X164 (2006-2012) ------------------------------------------------------------------------------------------
X164 = "gl_450_(164.871)/v8-4.6l_(273.923)" + _AS
_X164 = ("Carrossage avant (± 30') : +11,5° → -0°04' ; +10,2° → -0°17' ; +9,0° → -0°31' ; +7,7° → -0°47' ; +6,5° → -1°04' ; "
         "+5,2° → -1°23'. Carrossage arrière (± 30', sans différentiel autobloquant code 430) : +3,0° → -0°55' ; +2,0° → "
         "-1°08' ; +1,0° → -1°23' ; 0,0° → -1°39' ; -1,0° → -1°55' ; -2,0° → -2°12'. Pincement total arrière (± 7') "
         "fonction du niveau arrière : acier 0,30° → 28' ; 0,79° → 27' ; 2,38° → 24' ; 3,07° → 22' ; AIRMATIC -1,51° → "
         "31' ; 1,35° → 25' ; 6,10° → 14'. Écarts gauche / droite maxi : carrossages 20', chasse 30'.")
SPECS += [
    _mb("Classe GL", "X164", X164, "suspension acier", 24, 7, None, None, ecart_av="0.33", ecart_ar="0.33",
        carr_av=dm("-0", -31, 30),
        remarques="Niveau nominal : avant 9,0° ± 1,3° (carrossage avant de la fiche à ce niveau), arrière 1,8° ± 1,0°. "
                  + _X164),
    _mb("Classe GL", "X164", X164, "AIRMATIC", 14, 7, None, None, ecart_av="0.33", ecart_ar="0.33",
        carr_av=dm("-1", 23, 30),
        remarques="Niveau nominal : avant 5,2° ± 1,3° (carrossage avant de la fiche à ce niveau), arrière -1,5° ± 1,0°. "
                  + _X164,
        verif=("Suspension non distinguée dans le référentiel : à choisir manuellement.",)),
]

# --- Classe G W463 (1990-2018) -------------------------------------------------------------------------------------------
W463 = "g_500_(463.249)/v8-5.0l_(113.962)" + _AS
SPECS += [
    Spec("Mercedes-Benz", "Classe G", "W463", WM + W463, libelle="essieux rigides (avant 730.3, arrière 741 / 742)",
         carrossage_av=dm("1", 0, 30), pincement_av=total(0, 15), carrossage_ar=dm("0", 0, 20, 40),
         pincement_ar=total(0, 10), angle_pivot=dm("9", 0, 20),
         remarques="Pincement total avant 0° ± 15', arrière 0° ± 10' (divisés par deux dans la fiche). Carrossage avant "
                   "+1° ± 30', arrière 0° (+20' / -40'), inclinaison de pivot 9° ± 20' : valeurs fixes (essieux rigides). "
                   "Chasse lue sur un abaque selon deux cotes de débattement. Braquage maxi 35°30' ± 30'.",
         a_verifier=[VERIF, "Manuels 2003-2011 : phase 3 (2012-2018) supposée identique."]),
]

# --- Classe R W251 (2006-2013) -------------------------------------------------------------------------------------------
W251 = "r_350_(251.156)/v6-3.5l_(272.967)/steering_and_suspension/alignment/system_information/specifications/alignment_specifications/"
SPECS += [
    _mb("Classe R", "W251", W251, "suspension avant acier", 18, 7, None, None, ecart_av="0.33",
        carr_av=dm("-1", 0, 30),
        remarques="Pincement avant lui aussi fonction du niveau avant (± 7') : +6,50° → 44' ; +4,00° → 30' ; +1,50° → 18' ; "
                  "+0,25° → 13' ; -1,00° → 9'. Niveau nominal : avant +1,50° ± 1,25° (valeurs avant de la fiche à ce "
                  "niveau), arrière -3,63° ± 0,9° ; suspension pneumatique : avant -1,11°, arrière -5,84°. Carrossage avant "
                  "(± 30') : +4,00° → -0°38' ; +2,75° → -0°49' ; +1,50° → -1°00' ; +0,25° → -1°13' ; -1,00° → -1°28'. "
                  "Valeurs arrière non relevées.",
        verif=("Valeurs arrière absentes de la partie lisible de la source.",)),
    # --- W123 300 D (fiche nord-américaine 300D Turbodiesel 123.133, 1984) : valeurs fixes « prêt à rouler », avant seulement
    Spec("Mercedes-Benz", "Classe E", "W123", WM + "300d_(123.133)/l5-3.0l_dsl_turbo_(617.952)/maintenance/alignment/"
         "system_information/specifications/", libelle="300 D / 300 TD (fiche 123.133)", variantes=r"300 T?D",
         remarques="Mesure « prêt à rouler » (hauteur normale, charge passagers simulée). Pincement total avant 0°30' ± 10' "
                   "(roues écartées à l'avant, 90 à 110 Nm selon la source), divisé par deux dans la fiche. Différence de braquage à 20° : "
                   "-1°10' ± 40'. Pas de valeurs arrière dans la source.",
         carrossage_av=dm(0, -10, 10), chasse=dm(8, 45, 30), pincement_av=total(30, 10),
         ecart_carrossage_av="0.33", ecart_chasse="0.50",
         a_verifier=[VERIF, "Fiche de la 300D Turbodiesel 123.133 (1984, États-Unis) appliquée aux 300 D / 300 TD de la série : "
                            "à confirmer pour les autres carrosseries et millésimes."]),
    # --- W126 300 SE (fiche nord-américaine 300SE / 300SEL 126.024 / 126.025, 1988), suspension acier
    Spec("Mercedes-Benz", "Classe S", "W126", WM + "300se_(126.024)/l6-3.0l_(103.981)/maintenance/alignment/system_information/"
         "specifications/", phase="2", libelle="300 SE, suspension acier", variantes=r"^300 SE",
         remarques="Niveau du véhicule : avant +31 mm (-15 / +10), arrière avec correcteur +37 ± 10 mm. Pincement total avant "
                   "0°25' ± 10', arrière 0°25' (-15' / +10'), divisés par deux dans la fiche. Carrossage arrière non réglable, "
                   "selon le niveau arrière (± 30') : +60 mm → +1°15' ; +50 → +0°45' ; +40 → +0°15' ; +30 → -0°15' ; "
                   "+20 → -0°45' ; +10 → -1°15' ; 0 → -1°45'.",
         carrossage_av=dm(0, 0, 20), chasse=dm(10, 15, 30), pincement_av=total(25, 10),
         pincement_ar=(mn(5), mn(12.5), mn(17.5)),
         a_verifier=[VERIF, "Fiche des 300SE / 300SEL nord-américaines (1988) : autres moteurs de la W126 non couverts."]),
]
