"""
Jantes d'origine — modèles anciens ajoutés en décembre 2026, suite (Nissan, Honda, Daihatsu, Mitsubishi, Aro, Chrysler, Dodge).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed ») : fixation et montes marquées « OEM » seulement ;
autres pneus d'origine notés en remarque.
Sans monte OEM dans la source (non repris) : Daihatsu Charade G10 / G11, Ford USA F-100 et Ranchero, Dodge D-series / Ram ;
Chrysler Fifth Avenue écartée (fixation 5x100 de la source incohérente avec la plateforme M-body à propulsion).
Absents de la source : Nissan Cherry et Stanza, Bluebird d'avant 1985, Patrol 160, Mitsubishi d'avant 1987, Dodge 600 /
Lancer / Diplomat / Mirada, Chrysler Cordoba / Laser, Ford Econoline d'avant 1992.
Pages Austin, Morris, Hillman, Reliant, Jensen, AC, Sunbeam, ZAZ, Zastava, Yugo et FSO en erreur du serveur ;
Volkswagen Type 147 et Polski Fiat absents de la source.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/"
F_SUNNY = Fixation(4, "100", "59.1", "M12 x 1,25", "ECROUS", None)
F_HONDA = Fixation(4, "100", "56.1", "M12 x 1,5", "ECROUS", None)
F_DAI = Fixation(4, "110", "66.1", "M12 x 1,5", "ECROUS", None)
F_CHR5 = Fixation(5, "100", "60.1", "M12 x 1,5", "ECROUS", None)
NY = [T("5.5Jx14 ET39", "195 SR14 98S")]
R_NY = "Autre monte d'origine : 205/75 SR15 97S sur 6Jx15 ET43."

JANTES = [
    # ---------------------------------------------------------------- Nissan
    G("Nissan", "Sunny", "B11", F_SUNNY, source=K + "nissan/sunny/3473/b11-1981-1986/6955", tailles=[T("5Jx13 ET40", "155 R13 79T")]),
    G("Nissan", "Sunny", "B12", F_SUNNY, source=K + "nissan/sunny/3473/n13-1986-1991/6956",
      remarques="Source : Sunny N13 (gamme européenne 1986-1991).",
      tailles=[T("5Jx13 ET40", "155 R13 79T", variantes=r"^(1\.3|1\.7 D)"), T("5Jx13 ET40", "175/70 R13 82T", variantes=r"^(1\.6 84|GTi)")]),
    G("Nissan", "Laurel", "C31", Fixation(4, "114.3", "73.1", "M12 x 1,25", "ECROUS", 100), source=K + "nissan/laurel/3527/c31-1981-1985/7091",
      tailles=[T("5.5Jx14 ET24", "185/70 SR14 88S")]),
    G("Nissan", "Laurel", "C32", Fixation(4, "114.3", "66.1", "M12 x 1,25", "ECROUS", 100), source=K + "nissan/laurel/3527/c32-1984-1989/7092",
      tailles=[T("5.5JJx14 ET30", "185/70 HR14")]),
    G("Nissan", "Prairie", "M10", Fixation(4, "114.3", "66.1", "M12 x 1,25", "ECROUS", None), source=K + "nissan/prairie/3559/m10-1982-1988/7151",
      remarques="1.8 : autre monte 195/70 R14 sur 6Jx14 ET30.",
      tailles=[T("5Jx14 ET45", "185/70 R14 86T", variantes=r"^1\.5"), T("5Jx13 ET45", "185/70 R13 86T", variantes=r"^1\.8")]),
    # ---------------------------------------------------------------- Honda
    G("Honda", "Civic", "SR", F_HONDA, source=K + "honda/civic/1922/sl-ss-sr-st-vc-wd-1979-1983/3744",
      remarques="1.5 : aussi 155 SR13 sur la même jante.", tailles=[T("4.5Jx13 ET45", "145 SR13")]),
    G("Honda", "Civic", "AG", F_HONDA, source=K + "honda/civic/1922/ag-ah-aj-ak-at-ec-sb-1983-1987/3745",
      remarques="1.5 : fixation par vis selon la source (écrous sur la 1.3).",
      tailles=[T("4.5Jx13 ET38", "155 SR13", variantes=r"^1\.3"), T("4.5Jx13 ET38", "165/70 SR13", variantes=r"^1\.5")]),
    G("Honda", "Civic", "ED", F_HONDA, source=K + "honda/civic/1922/ed-ee-ef-sh-1987-1991/3746",
      remarques="Autre monte d'origine (1.5 et 1.6) : 175/65 HR14 82H sur 5Jx14 ET45 ; 1.4 absente de la source.",
      tailles=[T("5Jx13 ET45", "175/70 SR13 82S", variantes=r"^1\.5"), T("4.5Jx13 ET45", "165 SR13", variantes=r"^1\.6")]),
    G("Honda", "CRX", "AS", F_HONDA, source=K + "honda/cr-x/1983/1983-1987/3971", tailles=[T("5Jx13 ET45", "165/70 SR13 78S")]),
    G("Honda", "Accord", "SY", F_HONDA, source=K + "honda/accord/1914/sy-sz-1981-1983/3698",
      remarques="Source : 1.8 de 75 ch ; même jante pour toute la génération.", tailles=[T("5Jx13 ET45", "185/70 SR13")]),
    G("Honda", "Accord", "CA", F_HONDA, source=K + "honda/accord/1914/ca-1986-1989/3700", remarques="Autre pneu d'origine : 165 SR13 sur 5Jx13 ET45.",
      tailles=[T("5Jx13 ET45", "185/70 SR13", variantes=r"^2\.0 106"), T("5.5Jx14 ET45", "195/60 HR14 85H", variantes=r"^2\.0i")]),
    G("Honda", "Prelude", "SN", F_HONDA, source=K + "honda/prelude/2021/sn-1978-1982/4042",
      remarques="Source : 1.8 (Japon) ; autre pneu d'origine 175/70 SR13 sur la même jante.", tailles=[T("5Jx13 ET45", "155 SR13")]),
    G("Honda", "Prelude", "AB", F_HONDA, source=K + "honda/prelude/2021/ab-ba1-bb-1982-1987/4043", remarques="1.8 : aussi 165 SR13.",
      tailles=[T("5Jx13 ET45", "185/70 HR13", variantes=r"^1\.8"), T("5.5JJx14 ET45", "195/60 HR14 85H", variantes=r"^2\.0i")]),
    G("Honda", "Prelude", "BA", Fixation(4, "100", "64.1", "M12 x 1,5", "ECROUS", 110), source=K + "honda/prelude/2021/ba3-ba4-ba5-ba7-1987-1992/4044",
      tailles=[T("5Jx13 ET45", "185/70 SR13 85S", variantes=r"^2\.0 113"), T("5.5Jx14 ET45", "195/60 HR14 85H", variantes=r"^2\.0i")]),
    G("Honda", "City", "AA", F_HONDA, source=K + "honda/city/1921/aa-vf-fa-1981-1986/3733",
      remarques="City Turbo (Japon) : 165/70 HR12 sur 4.5Jx12 ET38.", tailles=[T("4Jx12 ET39", "145 SR12")]),
    # ---------------------------------------------------------------- Daihatsu, Mitsubishi
    G("Daihatsu", "Cuore", "L55", F_DAI, source=K + "daihatsu/cuore/1022/l5560-1980-1985/2052",
      remarques="Version 0.5 (27 ch) : 135 R12 68N sur 4Jx12 ET35.", tailles=[T("4.5Jx13 ET45", "165/65 R13 68N")]),
    G("Daihatsu", "Cuore", "L80", F_DAI, source=K + "daihatsu/cuore/1022/l8081-1986-1990/2053", tailles=[T("4Jx12 ET50", "145/70 SR12 69S")]),
    G("Mitsubishi", "L300", "P10-P20", Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None), source=K + "mitsubishi/l300/3310/1987-2013/6513",
      remarques="2.0 : aussi LT185 R14 sur la même jante.", tailles=[T("5.5Jx14 ET40", "LT195 R14")]),
    G("Aro", "24", "24", Fixation(5, "139.7", "111", "M14 x 1,5", "ECROUS", None), source=K + "aro/24/73/320-240-1978-2006/122",
      remarques="Autre monte d'origine : 235/70 R16 sur 6.5Jx16 ET30.", tailles=[T("6Jx15 ET33", "235/75 SR15")]),
    # ---------------------------------------------------------------- Chrysler, Dodge
    G("Chrysler", "LeBaron", "K-body", Fixation(4, "100", "57.1", "M12 x 1,5", "ECROUS", None), source=K + "chrysler/lebaron/870/k-body-1982-1988/1700",
      tailles=[T("5.5Jx14 ET40", "185/70 R14 92T")]),
    G("Chrysler", "New Yorker", "E-body", F_CHR5, source=K + "chrysler/new-yorker/872/e-body-1982-1988/1704", remarques=R_NY, tailles=NY),
    G("Chrysler", "New Yorker", "C-body", F_CHR5, source=K + "chrysler/new-yorker/872/c-body-1989-1993/1705", remarques=R_NY, tailles=NY),
    G("Dodge", "Caravan", "S", Fixation(5, "100", "57.1", "M12 x 1,5", "ECROUS", None), source=K + "dodge/caravan/1085/s-1984-1990/2169",
      remarques="Premiers 2.2 et 2.6 en 4x100 ; 2.5, 2.5 Turbo et V6 : aussi 205/65 R15 sur 6Jx15 ET40 ; versions AWD en 5x114.3.",
      tailles=[T("5.5Jx14 ET40", "195/75 R14 98Q")]),
    G("Dodge", "Monaco", "C-body", Fixation(5, "114.3", "70.3", '1/2"-20 UNF', "ECROUS", 88), variantes=r"^6\.6",
      source=K + "dodge/monaco/1097/c-body-iii-1974-1976/2199", remarques="Source : Monaco 1974-1976 (V8 5.2 à 7.2).",
      tailles=[T("5.5JJx15 ET25.4", "205/75 R15")]),
]
