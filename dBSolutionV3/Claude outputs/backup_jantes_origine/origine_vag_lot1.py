"""
Jantes d'origine — groupe Volkswagen (lot 1 : Golf, Polo, Passat).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed »), une page par génération
(marché européen) : fixation (entraxe, alésage, filetage, couple) et couples jante / pneu marqués
« OEM ». La matière n'est pas indiquée par la source (« Non précisée »).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/volkswagen/"


def vag(trous=5, entraxe="112", filetage="M14 x 1,5", couple=None):
    return Fixation(trous, entraxe, "57.1", filetage, "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ GOLF
    G("Volkswagen", "Golf", "Mk3", vag(4, "100", "M12 x 1,5", 110), exclure=r"GTI 2\.0 16v|VR6",
      source=K + "golf/4704/mk3-a3-1h-1e-1v-1991-1998/9698", tailles=[
          T("6Jx14 ET43", "185/60 R14 82H", kw=(44, 55, 66, 85)),
          T("6Jx15 ET45", "195/50 R15 82V", kw=(44, 55, 66, 85)),
      ]),
    G("Volkswagen", "Golf", "Mk3", vag(5, "100", "M14 x 1,5", 110), variantes=r"GTI 2\.0 16v|VR6",
      libelle="GTI 16v / VR6", source=K + "golf/4704/mk3-a3-1h-1e-1v-1991-1998/9698", tailles=[
          T("6Jx15 ET38", "195/50 R15 82V", kw=(110,)),
          T("6.5Jx15 ET43", "205/50 R15 86V", kw=(128, 140)),
      ]),
    G("Volkswagen", "Golf", "Mk4", vag(5, "100", couple=120), source=K + "golf/4704/mk4-a4-1j-1997-2006/9699", tailles=[
        T("6Jx14 ET38", "175/80 R14", hp=(74, 99, 101)),
        T("6Jx15 ET38", "195/65 R15", hp=(74, 109, 99, 101, 148, 123, 67, 89)),
        T("6.5Jx16 ET42", "205/55 R16", hp=(148, 177, 123, 168)),
        T("7Jx17 ET38", "225/45 ZR17", hp=(113, 201)),
        T("7.5Jx18 ET38", "225/40 ZR18", hp=(237,)),
    ]),
    G("Volkswagen", "Golf", "Mk5", vag(couple=120), source=K + "golf/4704/mk5-a5-1k-2003-2009/9700", tailles=[
        T("6.5Jx15 ET50", "195/65 R15 91V", hp=(89, 138, 74)),
        T("6.5Jx16 ET50", "205/55 R16 91H / 91V", hp=(113, 101, 103, 138)),
        T("7Jx17 ET54", "225/45 R17 91V / ZR17 91W", hp=(168, 148)),
        T("7.5Jx17 ET51", "225/45 ZR17 91W", hp=(197,)),
        T("7.5Jx18 ET51", "225/40 ZR18 92Y", hp=(227, 250)),
    ]),
    G("Volkswagen", "Golf", "Mk6", vag(couple=120), source=K + "golf/4704/mk6-a6-5k-2008-2014/9701", tailles=[
        T("6Jx15 ET47", "195/65 R15 91T", hp=(103, 84, 121, 79, 101, 138, 109)),
        T("6.5Jx16 ET50", "205/55 R16 91V", hp=(158,)),
        T("7.5Jx17 ET51", "225/45 ZR17 91W / R17 91V", hp=(208, 232)),
        T("7Jx17 ET54", "225/45 R17 91V", hp=(168,)),
    ]),
    G("Volkswagen", "Golf", "Mk7", vag(couple=120), annees=(2012, 2016),
      source=K + "golf/4704/mk7-5g-2012-2017/9702", tailles=[
          T("6Jx15 ET43", "195/65 R15 91H", kw=(85, 81, 77, 63, 103, 90)),
          T("6.5Jx16 ET46", "205/55 R16 91H / 91V", kw=(81, 77, 63, 103, 90, 80, 85, 110, 92)),
          T("7Jx17 ET49", "225/45 R17 91H / 91V", kw=(77, 63, 81, 103, 90, 110, 92)),
          T("7.5Jx18 ET51", "225/40 R18 92V", kw=(162,), variantes=r"^GTI 2\.0"),
      ]),
    G("Volkswagen", "Golf", "Mk7", vag(couple=120), annees=(2017, 2020), libelle="phase 2",
      source=K + "golf/4704/mk7-5g-2017-2020/9703", tailles=[
          T("6Jx15 ET43", "195/65 R15 91H", kw=(81, 63, 85)),
          T("6.5Jx16 ET46", "205/55 R16 91V / 91H", kw=(81, 92, 150, 96, 110, 85)),
          T("7Jx17 ET49", "225/45 R17 91V", kw=(81, 92, 150, 96, 110)),
          T("7.5Jx17 ET49", "225/45 R17 91V", kw=(135,)),
          T("7.5Jx18 ET51", "225/40 ZR18 92Y", kw=(228, 221)),
      ]),
    G("Volkswagen", "Golf", "Mk8", vag(couple=140), annees=(2019, 2023),
      source=K + "golf/4704/mk8-cd1-2019-2024/9704", tailles=[
          T("6Jx16 ET43", "195/65 R16 91H", kw=(81,)),
          T("7Jx16 ET48", "205/55 R16 91V", kw=(81, 66, 110, 150, 96, 85)),
          T("7.5Jx17 ET51", "225/45 ZR17 91W", kw=(81, 110, 180, 150, 96, 147)),
          T("7.5Jx18 ET51", "225/40 ZR18 92Y", kw=(180, 235, 221)),
      ]),
    G("Volkswagen", "Golf", "Mk8", vag(), annees=(2024, 2030), libelle="phase 2",
      source=K + "golf/4704/mk8-cd1-2024-now/9705", tailles=[
          T("6Jx15 ET43", "195/65 R15 91H", kw=(85,)),
          T("7Jx16 ET48", "205/55 R16 91V", kw=(110, 85)),
          T("7.5Jx17 ET51", "225/45 ZR17 91W", kw=(110, 85)),
      ]),
    # ------------------------------------------------------------------ POLO
    G("Volkswagen", "Polo", "6N", vag(4, "100", "M12 x 1,5"), annees=(1994, 1998),
      source=K + "polo/4734/mk3-6n-6kv-1994-1999/9817", tailles=[
          T("4.5Jx13 ET35", "155/70 R13 75T", kw=(33,)),
          T("5.5Jx13 ET43", "175/65 R13 80T", kw=(33, 40, 44, 55, 47)),
          T("6Jx14 ET43", "185/55 R14 80H", kw=(37,)),
          T("6Jx15 ET43", "195/45 R15 78V", kw=(88,)),
      ]),
    G("Volkswagen", "Polo", "6N", vag(4, "100", "M12 x 1,5"), annees=(1999, 2001), libelle="phase 2",
      source=K + "polo/4734/mk3-6n-6kv-1999-2001/9818", tailles=[
          T("5.5Jx13 ET43", "175/65 R13 80T", kw=(44, 74, 47)),
          T("6Jx14 ET43", "185/55 R14 80H", kw=(37, 55)),
          T("6Jx15 ET43", "195/45 R15 78V", kw=(92,)),
      ]),
    G("Volkswagen", "Polo", "9N", vag(5, "100"), annees=(2001, 2004),
      source=K + "polo/4734/mk4-6q-9n-2001-2005/9819", tailles=[
          T("5Jx14 ET35", "165/70 R14 81T", kw=(40, 47, 55, 74)),
          T("6Jx14 ET43", "185/60 R14 82T", kw=(40, 47, 55, 74)),
      ]),
    G("Volkswagen", "Polo", "9N", vag(5, "100"), annees=(2005, 2009), libelle="phase 2",
      source=K + "polo/4734/mk4-6q-9n-2005-2009/9820", tailles=[
          T("5Jx14 ET35", "165/70 R14 81T", kw=(40, 47, 51, 44, 59, 55, 74)),
          T("6Jx14 ET43", "185/60 R14 82T", kw=(40, 47, 51, 44, 59, 55, 74), variantes=r"^1\.[69]"),
          T("6Jx15 ET43", "185/55 R15 82T / 86T ; 195/55 R15 85V", variantes=r"^1\.[69]|GTI"),
      ]),
    G("Volkswagen", "Polo", "6R", vag(5, "100"), source=K + "polo/4734/mk5-6r-6c-61-2009-2015/9821", tailles=[
        T("5Jx14 ET35", "175/70 R14 84T", kw=(44, 51, 55, 77, 66, 63, 60)),
        T("6Jx15 ET40", "185/60 R15 84H", kw=(77,)),
        T("7Jx17 ET46", "215/40 R17 87V", kw=(132,)),
    ]),
    G("Volkswagen", "Polo", "6C", vag(5, "100", couple=125), source=K + "polo/4734/mk5-6r-6c-61-2014-2020/9822", tailles=[
        T("5.5Jx15 ET38", "185/60 R15 84H", hp=(109,)),
        T("6Jx15 ET38", "185/60 R15 84H", hp=(109, 103)),
        T("6Jx16 ET38", "195/55 R16 91V", hp=(148,)),
        T("7Jx16 ET46", "215/45 R16 86V", hp=(148,)),
        T("7.5Jx17 ET44", "215/40 ZR17 87Y", hp=(189,)),
    ]),
    G("Volkswagen", "Polo", "AW", vag(5, "100"), annees=(2017, 2020),
      source=K + "polo/4734/mk6-aw-bz-2017-2023/9823", tailles=[
          T("5Jx14 ET38", "185/70 R14 88T", kw=(48, 55, 59, 66, 81, 70)),
          T("5.5Jx15 ET40", "185/65 R15 88T", kw=(48, 55, 59, 66, 81, 70, 110)),
          T("7.5Jx17 ET51", "215/45 ZR17 91W", kw=(147,), variantes=r"^GTI"),
      ]),
    G("Volkswagen", "Polo", "AW", vag(5, "100"), annees=(2021, 2030), libelle="phase 2",
      source=K + "polo/4734/mk6-aw-bz-2021-now/9824", tailles=[
          T("5.5Jx15 ET40", "185/65 R15 88H", kw=(59, 66, 70, 81)),
          T("7.5Jx17 ET51", "215/45 ZR17 91W", kw=(147,), variantes=r"^GTI"),
      ]),
    # ------------------------------------------------------------------ PASSAT
    G("Volkswagen", "Passat", "B5", vag(), annees=(1996, 1999), source=K + "passat/4729/b5-1996-2000/9785", tailles=[
        T("6Jx15 ET45", "195/65 R15 91H / 91V / 91T", kw=(74, 92, 66, 81, 85, 110)),
        T("7Jx15 ET45", "205/60 R15 91V / 94T", kw=(74, 92, 110, 66, 81, 85)),
        T("7Jx16 ET45", "205/55 ZR16 91W / 94W", kw=(110, 142)),
    ]),
    G("Volkswagen", "Passat", "B5", vag(), annees=(2000, 2005), libelle="B5.5", source=K + "passat/4729/b5-2000-2005/9786",
      tailles=[
          T("6Jx15 ET37", "195/65 R15 94T / 91T / 91V / 91H", kw=(75, 96, 100, 85)),
          T("7Jx15 ET37", "205/60 R15 94H / 91V", kw=(75, 110, 100, 96)),
          T("7Jx16 ET37", "205/55 R16 94H", kw=(110, 96, 100, 132), variantes=r"V5"),
          T("7Jx17 ET37", "225/45 ZR17 91Y ; 225/45 R17 93V", kw=(110, 96, 100, 132), variantes=r"V5|2\.8 V6"),
          T("7.5Jx17 ET45", "225/45 ZR17 91Y", kw=(202,)),
      ]),
    G("Volkswagen", "Passat", "B6", vag(couple=120), source=K + "passat/4729/b6-2005-2010/9787", tailles=[
        T("6.5Jx16 ET42", "205/55 R16 91H / 91V / 94V ; 215/55 R16 93H ; 205/55 ZR16 91W",
          kw=(90, 110, 118, 85, 75, 77, 103, 125, 147)),
        T("7Jx16 ET45", "205/55 R16 91H", kw=(77,)),
        T("7.5Jx17 ET47", "235/45 R17 94H / 94V ; 235/45 ZR17 94W", kw=(90, 118, 110, 147, 184)),
        T("8Jx18 ET44", "235/40 ZR18 95Y", kw=(220,)),
        T("8Jx19 ET44", "235/35 ZR19 91Y", kw=(220,)),
    ]),
    G("Volkswagen", "Passat", "B7", vag(), source=K + "passat/4729/b7-2010-2015/9788", tailles=[
        T("6.5Jx16 ET42", "205/55 R16 91H / 91V / 94V", kw=(90, 118, 77, 110, 125)),
        T("7Jx16 ET45", "215/55 ZR16 97W / 93W", kw=(112, 125, 155)),
        T("8Jx18 ET44", "235/40 ZR18 95Y", kw=(220,)),
        T("8Jx19 ET44", "235/35 ZR19 91Y", kw=(220,)),
    ]),
    G("Volkswagen", "Passat", "B8", vag(couple=140), annees=(2014, 2018), source=K + "passat/4729/b8-2014-2019/9790",
      tailles=[
          T("6.5Jx16 ET41", "215/60 R16 95V", kw=(110, 92, 88, 132, 140)),
          T("7Jx17 ET40", "215/55 ZR17 94W", kw=(160, 162, 206, 200, 176)),
      ]),
    G("Volkswagen", "Passat", "B8", vag(couple=140), annees=(2019, 2024), libelle="phase 2",
      source=K + "passat/4729/b8-2019-2024/9792", tailles=[
          T("6.5Jx16 ET41", "215/60 R16 95V", kw=(110, 88, 90)),
          T("7Jx17 ET40", "215/55 ZR17 94W", kw=(160, 110, 88, 140, 176, 147, 90, 162)),
          T("8Jx18 ET44", "235/45 ZR18 94W", kw=(162, 206)),
          T("8Jx19 ET44", "235/40 ZR19 96W", kw=(206,)),
      ]),
    G("Volkswagen", "Passat", "B9", vag(), source=K + "passat/4729/b9-2024-now/9795",
      remarques="Déport non indiqué par la source.", tailles=[
          T("7Jx16", "215/60 R16 95V", kw=(110, 90)),
          T("7.5Jx17", "215/55 R17 94V", kw=(195, 215, 142)),
      ]),
]
