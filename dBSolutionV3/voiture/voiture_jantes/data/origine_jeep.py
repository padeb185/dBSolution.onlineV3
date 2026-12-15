"""
Jantes d'origine — Jeep (lot 1 : Renegade, Compass MP, Avenger, Cherokee KL, Grand Cherokee WK2).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / jeep »), une page par génération : fixation
(entraxe, alésage, filetage, vis / écrous, couple) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/jeep/"
P = "Jeep"
F110_120 = Fixation(5, "110", "65.1", "M12 x 1,25", "VIS", 120)
F110_135 = Fixation(5, "110", "65.1", "M12 x 1,25", "VIS", 135)

JANTES = [
    G(P, "Renegade", "BU", F110_120, annees=(2014, 2017), source=K + "renegade/2475/bu-2014-2022/5013",
      remarques="16\" et 17\" selon finition (Trailhawk : 17\" seul) ; restylage 2018 : " + K + "renegade/2475/bu-2018-now/5014.", tailles=[
          T("6.5Jx16 ET40", "215/65 R16 98H"),
          T("6.5Jx17 ET40", "215/60 R17 96H"),
      ]),
    G(P, "Compass", "MP", F110_135, annees=(2017, 2020), source=K + "compass/2467/mp-2017-2021/4993",
      remarques="Restylage 2021 : " + K + "compass/2467/mp-2021-now/4994.", tailles=[
          T("6.5Jx16 ET40", "215/65 R16 98H", variantes=r"^(1\.4 MultiAir 140|1\.6)"),
          T("6.5Jx17 ET40", "215/60 R17 96H", variantes=r"^(1\.4 MultiAir 140|1\.6|2\.0 Multijet 4x4 140)"),
          T("7Jx17 ET40", "225/60 R17 99H"),
          T("7Jx18 ET40", "225/55 R18 98V", variantes=r"^(1\.4 MultiAir 4x4|1\.6|2\.0)"),
          T("7.5Jx19 ET40", "235/45 R19 95V", variantes=r"4x4 170$"),
      ]),
    G(P, "Avenger", "Avenger", Fixation(4, "108", "65.1", "M12 x 1,25", "VIS", None), source=K + "avenger/2464/fh1-2023-now/4982", tailles=[
        T("6.5Jx16 ET32", "215/65 R16 98H"),
        T("6.5Jx17 ET32", "215/60 R17 96H"),
        T("7Jx18 ET35", "215/55 R18 95H"),
    ]),
    G(P, "Cherokee", "KL", F110_135, source=K + "cherokee/2465/kl-2014-2018/4987",
      remarques="Source : diesels 2.0/2.2 et 3.2 V6 européens ; 2.4 et 2.0T : 17\" / 18\" supposés (À vérifier). "
                "Restylage : " + K + "cherokee/2465/kl-2018-2024/4988.", tailles=[
          T("7Jx17 ET41", "225/60 R17 99T", variantes=r"^2\."),
          T("7Jx18 ET41", "225/55 R18 98H"),
          T("7.5Jx17 ET31", "245/65 R17", variantes=r"^3\.2"),
      ]),
    G(P, "Grand Cherokee", "WK2", Fixation(5, "127", "71.5", "M14 x 1,5", "ECROUS", 150), annees=(2010, 2013),
      source=K + "grand-cherokee/2469/wk2-2010-2013/5001",
      remarques="Restylages : " + K + "grand-cherokee/2469/wk2-2013-2018/5002, wk2-2018-2023/5003.", tailles=[
          T("8Jx18 ET56.4", "265/60 R18 110H", variantes=r"^3\.6"),
          T("8Jx20 ET56.4", "265/50 R20 107V", variantes=r"^5\.7"),
          T("10Jx20 ET50.08", "295/45 ZR20 110W", variantes=r"^SRT"),
      ]),
]

# ---------------------------------------------------------------------- lot 2
JANTES += [
    G(P, "Renegade", "BU", F110_120, annees=(2018, None), libelle="phase 2", source=K + "renegade/2475/bu-2018-now/5014", tailles=[
        T("6.5Jx16 ET40", "215/65 R16 98H", variantes=r"^(1\.0|1\.3 T4|1\.6|2\.0|e-Hybrid)"),
        T("6.5Jx17 ET40", "215/60 R17 96H", variantes=r"^(?!4xe 1\.3 PHEV 240)"),
        T("7Jx17 ET40", "235/55 R17 99H (ou 215/60 R17 96H)", variantes=r"^4xe"),
        T("7.5Jx19 ET40", "235/45 R19 95V", variantes=r"^4xe 1\.3 PHEV 240"),
    ]),
    G(P, "Compass", "MP", F110_135, annees=(2021, None), libelle="phase 2", source=K + "compass/2467/mp-2021-now/4994", tailles=[
        T("6.5Jx16 ET40", "215/65 R16 98H", variantes=r"^(1\.3 T4|1\.6)"),
        T("6.5Jx17 ET40", "215/60 R17 96H", variantes=r"^(1\.3 T4|1\.6)"),
        T("7Jx17 ET40", "225/60 R17 99H"),
        T("7Jx18 ET40", "225/55 R18 98V", variantes=r"^(1\.6|4xe|e-Hybrid)"),
        T("7.5Jx19 ET40", "235/45 R19 95V", variantes=r"240$"),
    ]),
    G(P, "Grand Cherokee", "WK2", Fixation(5, "127", "71.5", "M14 x 1,5", "ECROUS", 176), annees=(2014, None), libelle="phase 2",
      source=K + "grand-cherokee/2469/wk2-2013-2018/5002", remarques="Trackhawk non listé par la source.", tailles=[
          T("8Jx18 ET56.4", "265/60 R18 110H", variantes=r"^(3\.6|3\.0)"),
          T("8Jx20 ET56.4", "265/50 R20 111V", variantes=r"^5\.7"),
          T("10Jx20 ET50", "295/45 ZR20 110W", variantes=r"^SRT"),
      ]),
    G(P, "Grand Cherokee", "WK", Fixation(5, "127", "71.5", "1/2\" - 20 UNF", "ECROUS", None), source=K + "grand-cherokee/2469/wk-wh-2005-2010/5000", tailles=[
        T("7.5Jx17 ET50", "245/65 R17 105S", variantes=r"^(3\.|4\.7|5\.7)"),
        T("9Jx20 ET35", "255/45 R20", jante_ar="10Jx20 ET50", pneu_ar="275/45 R20", variantes=r"^SRT8"),
    ]),
    G(P, "Cherokee", "KJ", Fixation(5, "114.3", "71.5", "1/2\" - 20 UNF", "ECROUS", None), source=K + "cherokee/2465/kj-2001-2008/4985", tailles=[
        T("7JJx16 ET41.3", "235/70 R16", variantes=r"^(2\.4|2\.8)"),
        T("7.5JJx17 ET33.2", "235/65 R17"),
    ]),
]

# ---------------------------------------------------------------------- lot 3
F127_UNF = Fixation(5, "127", "71.5", "1/2\" - 20 UNF", "ECROUS", None)
F114_UNF = Fixation(5, "114.3", "71.5", "1/2\" - 20 UNF", "ECROUS", None)
JANTES += [
    G(P, "Grand Cherokee", "WL", Fixation(5, "127", "71.5", "M14 x 1,5", "ECROUS", 176), source=K + "grand-cherokee/2469/wl-2022-now/5004",
      remarques="Source : 4xe seul ; autres moteurs non listés.", tailles=[
          T("8Jx18 ET50", "265/60 R18 110H", variantes=r"4xe"),
          T("8.5Jx20 ET50", "265/50 R20 111V", variantes=r"4xe"),
      ]),
    G(P, "Grand Cherokee", "WJ", F127_UNF, source=K + "grand-cherokee/2469/wj-wg-1999-2005/4999", tailles=[
        T("7Jx16 ET50.8", "245/70 R16 (ou 225/75 R16)", variantes=r"^(4\.0|4\.7 V8 238)"),
        T("7.5Jx17 ET50.8", "235/65 R17", variantes=r"^4\.7"),
    ]),
    G(P, "Cherokee", "KK", Fixation(5, "114.3", "71.5", "1/2\" - 20 UNF", "ECROUS", 130), source=K + "cherokee/2465/kk-2008-2013/4986", tailles=[
        T("7Jx17 ET40", "235/65 R17 103H"),
    ]),
    G(P, "Compass", "MK", Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", 135), source=K + "compass/2467/mk-2006-2010/4991", tailles=[
        T("6.5Jx17 ET39", "215/60 R17 95H"),
        T("7Jx18 ET39", "215/55 R18 95H"),
    ]),
    G(P, "Wrangler", "JK", F127_UNF, source=K + "wrangler/2478/jk-2007-2018/5022", tailles=[
        T("7JJx16 ET44.45", "245/75 R16 104S", variantes=r"^3\.8"),
        T("7.5JJx17 ET44.45", "255/75 R17 104S (3.6 : 245/75 R17)"),
        T("7.5JJx18 ET44.45", "255/70 R18 104T"),
    ]),
    G(P, "Wrangler", "JL", Fixation(5, "127", "71.5", "M14 x 1,5", "ECROUS", None), source=K + "wrangler/2478/jl-2018-2024/5023",
      remarques="3.6 V6 et Rubicon 392 non listés par la source : 17\"/18\" de la 2.0T supposés pour la 3.6 (À vérifier).", tailles=[
          T("7.5Jx17 ET44.45", "245/75 R17 121/118S", variantes=r"^(3\.6|2\.0T|3\.0)"),
          T("7.5Jx18 ET44.45", "255/70 R18 117/114S", variantes=r"^(3\.6|2\.0T|3\.0)"),
          T("7.5Jx17 ET37.17", "LT285/70 R17 121/118S", variantes=r"^4xe"),
          T("8Jx20 ET44.45", "275/55 R20 113T", variantes=r"^4xe"),
      ]),
    G(P, "Wrangler", "TJ", F114_UNF, source=K + "wrangler/2478/tj-1997-2007/5021",
      remarques="4.0 I6 non listé par la source.", tailles=[
          T("7Jx15 ET31.75", "215/75 R15", variantes=r"^(2\.4|2\.5)"),
      ]),
]
