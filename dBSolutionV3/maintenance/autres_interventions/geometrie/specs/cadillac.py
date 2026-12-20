# -*- coding: utf-8 -*-
"""
Cadillac — valeurs des manuels GM nord-américains publiés par workshop-manuals.com (texte ou image relevée par lecture
d'écran) : source secondaire, « à vérifier ». Degrés décimaux ; pincement PAR ROUE.
"""
from decimal import Decimal

from . import Spec

WM = "https://workshop-manuals.com/cadillac/"
VERIF = ("Source secondaire : manuel GM nord-américain (workshop-manuals.com) ; à contrôler sur la documentation GM.")
_AL = "/steering_and_suspension/alignment/system_information/specifications/"


def a(nominal, tol):
    n, t = Decimal(str(nominal)), Decimal(str(tol))
    return (n - t, n, n + t)


def tot(nominal, tol):
    return a(Decimal(str(nominal)) / 2, Decimal(str(tol)) / 2)


SPECS = [
    Spec("Cadillac", "Catera", "V-body", WM + "catera/v6-3.0l_vin_r" + _AL + "alignment_specifications/",
         libelle="3.0 V6 (texte, 1997)", carrossage_av=a("-1.5", "0.5"), chasse=a("4.4", "0.5"),
         pincement_av=a("0.05", "0.08"), carrossage_ar=a("-1.9", "0.4"), pincement_ar=a("0.05", "0.08"),
         ecart_carrossage_av="1.0",
         remarques="Pincement par roue avant et arrière +0,05° ± 0,08° (total avant +0,10° ± 0,16°). Chasse et carrossage "
                   "arrière non réglables. Base Opel Omega B.",
         a_verifier=[VERIF]),
    Spec("Cadillac", "DTS", "G-body", WM + "dts/v8-4.6l_vin_y" + _AL + "fastener_tightening_specifications/page_11311/",
         libelle="suspensions FE1 / FE3 / FE7 (tableau 2006 révisé)", carrossage_av=a("0.00", "0.75"),
         chasse=a("5.80", "0.75"), pincement_av=tot("0.20", "0.20"), carrossage_ar=a("-0.05", "0.75"),
         pincement_ar=tot("0.10", "0.20"), poussee=a("0", "0.20"), ecart_carrossage_av="0.75", ecart_chasse="0.75",
         remarques="Pincement total avant 0,20° ± 0,20°, arrière 0,10° ± 0,20° (divisés par deux). Valeurs révisées par le "
                   "bulletin GM 06-03-07-004.",
         a_verifier=[VERIF, "Tableau en image relevé par lecture d'écran."]),
    Spec("Cadillac", "XLR", "Y-body", WM + "xlr/v8-4.6l" + _AL + "fastener_tightening_specifications/page_14574/",
         libelle="roadster 4.6 V8", carrossage_av=a("-0.45", "0.6"), chasse=a("7.7", "0.6"),
         pincement_av=tot("0.10", "0.20"), carrossage_ar=a("-0.45", "0.50"), pincement_ar=tot("-0.05", "0.20"),
         poussee=a("0", "0.20"), ecart_carrossage_av="0.6", ecart_chasse="0.6",
         remarques="Pincement total avant 0,10° ± 0,20°, arrière -0,05° ± 0,20° (divisés par deux).",
         a_verifier=[VERIF, "Tableau en image relevé par lecture d'écran."]),
]

_IMG = "Tableau en image relevé par lecture d'écran."
SPECS += [
    Spec("Cadillac", "CTS", "Sigma", WM + "cts/v6-2.8l" + _AL + "fastener_tightening_specifications/page_17384/",
         libelle="suspension FE1 (tableau 2006)", carrossage_av=a("-0.50", "0.60"), chasse=a("5.10", "0.60"),
         pincement_av=tot("0.20", "0.20"), carrossage_ar=a("-1.00", "0.50"), pincement_ar=tot("0.20", "0.20"),
         poussee=a("0", "0.20"), ecart_carrossage_av="0.60", ecart_carrossage_ar="0.75", ecart_chasse="0.60",
         remarques="Pincement total avant et arrière 0,20° ± 0,20° (divisés par deux) ; pincement arrière individuel ≥ "
                   "-0,05°.",
         a_verifier=[VERIF, _IMG, "Code de suspension (FE1 / FE2-FE4) non distingué dans le référentiel."]),
    Spec("Cadillac", "CTS", "Sigma", WM + "cts/v6-2.8l" + _AL + "fastener_tightening_specifications/page_17384/",
         libelle="suspensions sport FE2 / FE3 / FE4 (tableau 2006)", carrossage_av=a("-0.50", "0.60"),
         chasse=a("5.10", "0.60"), pincement_av=tot("0.20", "0.20"), carrossage_ar=a("-1.50", "0.50"),
         pincement_ar=tot("0.20", "0.20"), poussee=a("0", "0.20"), ecart_carrossage_av="0.60",
         ecart_carrossage_ar="0.75", ecart_chasse="0.60",
         remarques="Pincement total avant et arrière 0,20° ± 0,20° (divisés par deux) ; pincement arrière individuel ≥ 0°.",
         a_verifier=[VERIF, _IMG, "Code de suspension (FE1 / FE2-FE4) non distingué dans le référentiel."]),
    Spec("Cadillac", "SRX", "Sigma", WM + "srx_rwd/v6-3.6l" + _AL + "fastener_tightening_specifications/page_16196/",
         libelle="propulsion (tableau 2007)", carrossage_av=a("-0.50", "0.60"), chasse=a("4.10", "0.60"),
         pincement_av=tot("0.20", "0.20"), carrossage_ar=a("-1.00", "0.50"), pincement_ar=tot("0.20", "0.20"),
         poussee=a("0", "0.20"), ecart_carrossage_av="0.60", ecart_carrossage_ar="0.75", ecart_chasse="0.60",
         remarques="Pincement total avant et arrière 0,20° ± 0,20° (divisés par deux) ; pincement arrière individuel ≥ "
                   "-0,05°.",
         a_verifier=[VERIF, _IMG, "Version AWD : valeurs supposées identiques."]),
    Spec("Cadillac", "SRX", "Theta", WM + "srx_awd/v6-3.0l" + _AL + "trim_height_specifications/page_7133/",
         libelle="(tableau 2010)", carrossage_av=a("-0.6", "0.75"), chasse=a("4.5", "0.75"),
         pincement_av=tot("0.2", "0.2"), carrossage_ar=a("-1.0", "0.75"), pincement_ar=a("0.1", "0.1"),
         poussee=a("0", "0.3"), ecart_carrossage_av="0.75", ecart_chasse="0.75",
         remarques="Pincement total avant 0,2° ± 0,2° (divisé par deux) ; arrière 0,1° ± 0,1° par roue (total 0,2° ± 0,2°).",
         a_verifier=[VERIF, _IMG]),
]

SPECS += [
    Spec("Cadillac", "STS", "Sigma", WM + "sts_rwd/v6-3.6l" + _AL + "fastener_tightening_specifications/page_14438/",
         libelle="propulsion", exclure="AWD", carrossage_av=a("-0.50", "0.60"), chasse=a("5.85", "0.60"),
         pincement_av=tot("0.20", "0.20"), carrossage_ar=a("-0.90", "0.50"), pincement_ar=tot("0.20", "0.20"),
         poussee=a("0", "0.20"), ecart_carrossage_av="0.60", ecart_carrossage_ar="0.75", ecart_chasse="0.60",
         remarques="Pincement total avant et arrière 0,20° ± 0,20° (divisés par deux) ; pincement arrière individuel ≥ 0°.",
         a_verifier=[VERIF, _IMG]),
    Spec("Cadillac", "STS", "Sigma", WM + "sts_rwd/v6-3.6l" + _AL + "fastener_tightening_specifications/page_14438/",
         libelle="AWD", variantes="AWD", carrossage_av=a("-0.50", "0.60"), chasse=a("5.5", "0.60"),
         pincement_av=tot("0.20", "0.20"), carrossage_ar=a("-0.90", "0.50"), pincement_ar=tot("0.20", "0.20"),
         poussee=a("0", "0.20"), ecart_carrossage_av="0.60", ecart_carrossage_ar="0.75", ecart_chasse="0.60",
         remarques="Pincement total avant et arrière 0,20° ± 0,20° (divisés par deux).",
         a_verifier=[VERIF, _IMG]),
    Spec("Cadillac", "Escalade", "GMT900", WM + "escalade_awd/v8-6.2l" + _AL + "fastener_tightening_specifications/"
         "page_11441/", libelle="jantes 18\" (QXK / Y91)", carrossage_av=a("-0.10", "0.60"),
         chasse=(Decimal("2.35"), Decimal("3.40"), Decimal("4.45")), pincement_av=tot("0.10", "0.20"),
         ecart_carrossage_av="0.60", ecart_chasse="0.75",
         remarques="Chasse gauche 3,45° ± 1,00°, droite 3,35° ± 1,00° (la fiche couvre les deux) ; écart de chasse G - D "
                   "+0,10° ± 0,75°. Pincement total avant +0,10° ± 0,20° (divisé par deux). Essieu arrière rigide. Autres "
                   "jantes (17\", 20\") : chasse 3,20° à 3,60° selon les monte, voir la source.",
         a_verifier=[VERIF, _IMG, "Chasse différente à gauche et à droite : fiche couvrant les deux plages."]),
]

_CTS2 = WM + "cts_rwd/v6-3.6l" + _AL + "fastener_tightening_specifications/page_13615/"
_V = r"AWD|CTS-V|\bV\b"
_C2 = dict(pincement_av=tot("0.20", "0.20"), pincement_ar=tot("0.20", "0.20"), poussee=a("0", "0.20"),
           ecart_carrossage_av="0.6", ecart_chasse="0.6")
SPECS += [
    Spec("Cadillac", "CTS", "Sigma II", _CTS2, libelle="propulsion, suspension FE1",
         carrossage_av=a("-0.50", "0.6"), chasse=a("5.60", "0.6"), carrossage_ar=a("-1.00", "0.60"), **_C2,
         remarques="Pincement total avant et arrière 0,20° ± 0,20° (divisés par deux) ; pincement arrière individuel ≥ "
                   "-0,05°.", a_verifier=[VERIF, _IMG, "Code de suspension non distingué dans le référentiel."]),
    Spec("Cadillac", "CTS", "Sigma II", _CTS2, libelle="propulsion, suspensions FE2 / FE3",
         carrossage_av=a("-0.50", "0.6"), chasse=a("5.60", "0.6"), carrossage_ar=a("-1.4", "0.60"), **_C2,
         remarques="Pincement total avant et arrière 0,20° ± 0,20° (divisés par deux) ; pincement arrière individuel ≥ 0°.",
         a_verifier=[VERIF, _IMG, "Code de suspension non distingué dans le référentiel."]),
    Spec("Cadillac", "CTS", "Sigma II", _CTS2, libelle="AWD",
         carrossage_av=a("-0.5", "0.6"), chasse=a("5.40", "0.6"), **_C2,
         remarques="Pincement total avant et arrière 0,20° ± 0,20° (divisés par deux). Carrossage arrière : -1,00° ± 0,60° "
                   "(FE1) ou -1,4° ± 0,60° (FE2 / FE3).",
         a_verifier=[VERIF, _IMG, "Carrossage arrière selon le code de suspension : non saisi."]),
    Spec("Cadillac", "CTS", "Sigma II", _CTS2, libelle="CTS-V (suspension FE4)",
         carrossage_av=a("-0.90", "0.6"), chasse=a("5.80", "0.6"), carrossage_ar=a("-1.4", "0.60"), **_C2,
         remarques="Pincement total avant et arrière 0,20° ± 0,20° (divisés par deux) ; pincement arrière individuel ≥ 0°.",
         a_verifier=[VERIF, _IMG]),
    Spec("Cadillac", "Escalade", "GMT400", WM + "escalade/v8-5.7l_vin_r" + _AL + "wheel_alignment_specifications/",
         libelle="4x4 (« K Truck » < 8 600 lb, texte)", carrossage_av=(Decimal("0.15"), Decimal("0.65"), Decimal("1.15")),
         chasse=(Decimal("2.0"), Decimal("3.0"), Decimal("4.0")),
         pincement_av=(Decimal("0.02"), Decimal("0.12"), Decimal("0.22")), ecart_carrossage_av="0.5", ecart_chasse="0.5",
         remarques="Valeurs du châssis « K Truck » (PTAC < 8 600 lb) : chasse 2,0 à 4,0° (préféré 3,0°), carrossage 0,15 à "
                   "1,15° (préféré 0,65°), pincement total 0,04 à 0,44° (préféré 0,24°, divisé par deux). Écarts gauche / "
                   "droite préférés 0,5°. Essieu arrière rigide.",
         a_verifier=[VERIF, "Tableau générique des 4x4 GM « K » de l'année-modèle 1999."]),
]
