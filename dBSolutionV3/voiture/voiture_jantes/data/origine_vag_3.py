"""
Jantes d'origine — groupe Volkswagen, lot 3 : Skoda Fabia ; Seat Ibiza ; Audi A3.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed »), une page par génération
(marché européen) : fixation et couples jante / pneu marqués « OEM ». Matière non indiquée.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/"


def vag(trous=5, entraxe="112", couple=None, filetage="M14 x 1,5"):
    return Fixation(trous, entraxe, "57.1", filetage, "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ SKODA FABIA
    G("Skoda", "Fabia", "6Y", vag(5, "100", 120), source=K + "skoda/fabia/4051/mk1-6y-1999-2007/8127", tailles=[
        T("5Jx13 ET35", "155/80 R13 79S", kw=(37, 40, 47, 50, 55, 59)),
        T("5Jx14 ET35", "165/70 R14 81S / 81T", kw=(37, 40, 47, 50, 55, 59)),
        T("6Jx14 ET37", "165/70 R14 81T ; 185/60 R14 82H", kw=(74, 85, 88)),
        T("6Jx15 ET43", "195/50 R15 82V", kw=(96,)),
        T("6.5Jx16 ET43", "195/45 R16 84V", kw=(96,)),
    ]),
    G("Skoda", "Fabia", "5J", vag(5, "100"), source=K + "skoda/fabia/4051/mk2-5j-2007-2014/8128", tailles=[
        T("5Jx14 ET35", "165/70 R14 85T", kw=(51, 44, 55, 63, 59, 66)),
        T("6Jx14 ET37", "185/60 R14 82T / 82H", kw=(51, 44, 55, 63, 59, 66, 77)),
        T("6Jx15 ET43", "195/55 R15 85H", kw=(77, 63)),
        T("6.5Jx16 ET43", "205/45 R16 83V", kw=(132,)),
        T("7Jx17 ET48", "205/40 ZR17 84W", kw=(132,)),
    ]),
    G("Skoda", "Fabia", "NJ", vag(5, "100", 120), source=K + "skoda/fabia/4051/mk3-nj-2015-2022/8129", tailles=[
        T("5Jx14 ET35", "175/70 R14 85T", kw=(55, 44)),
        T("6Jx15 ET38", "185/60 R15 84T / 84H", kw=(55, 44, 70, 81, 66)),
        T("7Jx16 ET46", "215/45 R16 86V / 85V", kw=(81, 77)),
        T("7Jx17 ET46", "215/40 R17 87V", kw=(77,)),
    ]),
    G("Skoda", "Fabia", "PJ", vag(5, "100", 120), source=K + "skoda/fabia/4051/mk4-pj-2021-now/8131", tailles=[
        T("5.5Jx15 ET40", "185/65 R15 88H", kw=(59, 48, 70, 81, 85)),
        T("6Jx16 ET45", "195/55 R16 91V", kw=(81, 85, 110)),
        T("7Jx17 ET51", "215/45 ZR17 91W", kw=(110,)),
    ]),
    # ------------------------------------------------------------------ SEAT IBIZA
    G("SEAT", "Ibiza", "6K", vag(4, "100", 110, "M12 x 1,5"), annees=(1993, 1998),
      remarques="Filetage M14 x 1,5 sur la 1.6i 55 kW.", source=K + "seat/ibiza/4020/mk2-6k-1993-1999/8081", tailles=[
          T("5Jx13 ET35", "155/80 R13 76Q / 78R ; 175/70 R13 78R", kw=(33, 37, 44, 50, 47)),
          T("5Jx13 ET38", "175/70 R13 77S / 79T", kw=(55, 66)),
          T("5.5Jx13 ET38", "175/70 R13 79S", kw=(55,)),
          T("6Jx14 ET38", "185/60 R14 78H", kw=(74,)),
          T("5.5Jx14 ET38", "185/60 R14 78H / 79S / 79H", kw=(74, 85, 55, 81, 66)),
          T("6Jx15 ET38", "185/55 R15 80V", kw=(110,)),
          T("6Jx16 ET38", "195/45 R16 80V", kw=(115,)),
      ]),
    G("SEAT", "Ibiza", "6K", vag(4, "100", 110, "M12 x 1,5"), annees=(1999, 2002), libelle="phase 2",
      remarques="Filetage M14 x 1,5 sur les 1.4 MPI et 1.6 MPI 55 kW.",
      source=K + "seat/ibiza/4020/mk2-6k-1999-2002/8082", tailles=[
          T("5Jx13 ET35", "155/80 R13 76Q / 77T / 79T", kw=(37, 44, 50)),
          T("5Jx13 ET38", "175/70 R13 77S", kw=(55,)),
          T("5.5Jx13 ET38", "175/70 R13 77T / 80T", kw=(51, 55, 74)),
          T("6Jx14 ET38", "185/60 R14 80H", kw=(66, 81)),
          T("6Jx16 ET38", "195/45 R16 80V", kw=(115,)),
          T("7Jx16 ET35", "205/45 ZR16 83W", kw=(132,)),
      ]),
    G("SEAT", "Ibiza", "6L", vag(5, "100", 120), source=K + "seat/ibiza/4020/mk3-6l-2002-2008/8083", tailles=[
        T("5Jx13 ET35", "155/80 R13 79T", kw=(40,)),
        T("5Jx14 ET35", "165/70 R14 81T", kw=(40, 44, 47, 51, 55)),
        T("6Jx14 ET43", "185/60 R14 82H", kw=(59, 63, 74)),
        T("6Jx15 ET43", "185/55 R15 82V / 86H / 86T / 82T / 82H ; 195/55 R15 85V", kw=(77, 110, 96, 85, 74)),
        T("6.5Jx16 ET43", "205/45 ZR16 83W", kw=(110, 118)),
    ]),
    G("SEAT", "Ibiza", "6J", vag(5, "100"), annees=(2008, 2012), source=K + "seat/ibiza/4020/mk4-6j-2008-2012/8084",
      tailles=[
          T("5Jx14 ET35", "175/70 R14 84R / 84S / 84T", kw=(44, 51, 55, 59, 63, 66, 77)),
          T("6Jx15 ET38", "185/60 R15 84H / 88H / 88V ; 175/65 R15 88V", kw=(77, 85, 110, 105, 103)),
          T("7Jx16 ET43", "215/45 R16 86V / 86H", kw=(132,)),
      ]),
    G("SEAT", "Ibiza", "6J", vag(5, "100"), annees=(2013, 2017), libelle="phase 2",
      source=K + "seat/ibiza/4020/mk4-6j-6p-2013-2016/8085", tailles=[
          T("5Jx14 ET35", "175/70 R14 84T / 84R / 84S", kw=(55, 70, 66, 44, 51)),
          T("6Jx15 ET38", "185/60 R15 84H / 88V / 88H ; 175/65 R15 88V", kw=(81, 77, 63, 103, 110)),
          T("6Jx16 ET40", "195/50 R16 84T", kw=(141,)),
          T("7Jx17 ET43", "215/40 R17 87H / 87V", kw=(132,)),
          T("7.5Jx17 ET44", "215/40 ZR17 87Y", kw=(141,)),
      ]),
    G("SEAT", "Ibiza", "KJ", vag(5, "100", 120), annees=(2017, 2020), source=K + "seat/ibiza/4020/mk5-6f-kj1-2017-2021/8086",
      tailles=[
          T("5Jx14 ET38", "185/70 R14 88H", kw=(48, 55, 59)),
          T("5.5Jx15 ET40", "185/65 R15 88H", kw=(66, 70, 81, 85)),
          T("6.5Jx16 ET47", "195/55 R16 91V", kw=(110,)),
      ]),
    G("SEAT", "Ibiza", "KJ", vag(5, "100", 120), annees=(2021, 2030), libelle="phase 2",
      source=K + "seat/ibiza/4020/mk5-6f-kj1-2021-now/8087", tailles=[
          T("5.5Jx15 ET40", "185/65 R15 88H", kw=(59, 66, 70, 81, 85)),
          T("6.5Jx16 ET47", "195/55 R16 91V", kw=(110,)),
      ]),
    # ------------------------------------------------------------------ AUDI A3
    G("Audi", "A3", "8L", vag(5, "100", 120), source=K + "audi/a3/106/8l-1996-2003/165",
      remarques="La jante 7Jx16 ET44,5 des 1.8T (110 / 132 kW) n'est pas reprise (déport non entier).", tailles=[
          T("6Jx15 ET38", "195/65 R15 91H / 91V", kw=(66, 74, 75, 81, 92, 96, 110)),
      ]),
    G("Audi", "A3", "8P", vag(couple=120), annees=(2003, 2003), source=K + "audi/a3/106/8p-2003-2005/166", tailles=[
        T("6.5Jx16 ET50", "205/55 R16 91H / 91V", kw=(84, 75, 77, 110, 103, 100)),
        T("7.5Jx17 ET56", "225/45 R17 91H ; 225/45 ZR17 91Y", kw=(84, 75, 77, 110, 103, 100)),
    ]),
    G("Audi", "A3", "8P", vag(couple=120), annees=(2004, 2007), libelle="2004-2008",
      source=K + "audi/a3/106/8p-2004-2008/167", tailles=[
          T("6.5Jx16 ET50", "205/55 R16 91V / 91H ; 205/55 ZR16 91W", kw=(92, 118, 110, 103, 100, 125, 120, 84, 75, 77, 147)),
          T("7.5Jx17 ET56", "225/45 R17 91V / 91H ; 225/45 ZR17 91W / 91Y",
            kw=(92, 84, 75, 77, 118, 110, 103, 100, 125, 120, 147, 184)),
      ]),
    G("Audi", "A3", "8P", vag(couple=120), annees=(2008, 2009), libelle="2008-2010",
      source=K + "audi/a3/106/8p-2008-2010/168", tailles=[
          T("6Jx15 ET47", "195/65 R15 91H", kw=(66, 77)),
          T("6.5Jx16 ET50", "205/55 R16 91V / 91H ; 205/55 ZR16 91W", kw=(92, 118, 100, 103, 125, 66, 77, 75, 147)),
          T("7.5Jx17 ET56", "225/45 R17 91V / 91H ; 225/45 ZR17 91W / 91Y",
            kw=(92, 77, 75, 118, 100, 103, 125, 147, 184)),
      ]),
    G("Audi", "A3", "8V", vag(couple=120), annees=(2012, 2015), source=K + "audi/a3/106/8v-2012-2016/170",
      remarques="ET46 / ET48 / ET51 : 3 portes et Sportback ; ET40 / ET43 : berline et cabriolet.", tailles=[
          T("6.5Jx16 ET46", "205/55 ZR16 91W", kw=(77, 81, 90, 92, 100, 103, 105, 110, 132, 135, 150)),
          T("7Jx16 ET48", "205/55 ZR16 91W", kw=(77, 81, 90, 92, 100, 103, 105, 110, 132, 135, 150)),
          T("7Jx16 ET40", "205/55 ZR16 91W", kw=(77, 81, 85, 90, 92, 100, 103, 105, 110, 132, 135)),
          T("7.5Jx17 ET51", "225/45 ZR17 91Y / 91W", kw=(77, 81, 90, 92, 100, 103, 105, 110, 132, 135, 150)),
          T("7.5Jx17 ET43", "225/45 ZR17 91Y", kw=(77, 81, 85, 90, 92, 100, 103, 105, 110, 132, 135)),
      ]),
    G("Audi", "A3", "8V", vag(couple=120), annees=(2016, 2020), libelle="phase 2", source=K + "audi/a3/106/8v-2016-2020/171",
      remarques="ET46 / ET51 : 3 portes et Sportback ; ET40 / ET43 : berline et cabriolet.", tailles=[
          T("6.5Jx16 ET46", "205/55 ZR16 91W", kw=(81, 85, 96, 110, 150)),
          T("7Jx16 ET40", "205/55 ZR16 91W", kw=(81, 85, 110)),
          T("7.5Jx17 ET51", "225/45 ZR17 91Y", kw=(81, 85, 96, 110, 135, 140, 150)),
          T("7.5Jx17 ET43", "225/45 ZR17 91Y", kw=(81, 85, 110, 135, 140)),
      ]),
    G("Audi", "A3", "8Y", vag(couple=140), annees=(2020, 2023), source=K + "audi/a3/106/8y-2020-2024/172", tailles=[
        T("7Jx16 ET40", "205/55 R16 91V", kw=(85, 81, 96, 110)),
        T("7.5Jx16 ET43", "205/55 R16 94V", kw=(150,)),
        T("8Jx17 ET46", "225/45 ZR17 91Y", kw=(147, 140, 180)),
        T("8Jx18 ET46", "225/40 ZR18 92Y", kw=(147,)),
    ]),
    G("Audi", "A3", "8Y", vag(couple=140), annees=(2024, 2030), libelle="phase 2", source=K + "audi/a3/106/8y-2024-now/173",
      tailles=[
          T("7Jx16 ET40", "205/55 R16 91V", kw=(85, 110)),
          T("7.5Jx16 ET43", "205/55 R16 94V", kw=(150,)),
          T("8Jx17 ET46", "225/45 ZR17 91Y", kw=(200,)),
      ]),
]
