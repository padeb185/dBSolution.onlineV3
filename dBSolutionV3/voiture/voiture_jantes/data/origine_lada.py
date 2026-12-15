"""
Jantes d'origine — Lada (Samara 2108 / 2109 / 21099, Niva 2121 / 2131, Kalina, Priora, Granta, Largus, Vesta, X-Ray).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / lada »), une page par génération : fixation
(entraxe, alésage, filetage, vis / écrous) et montes marquées « OEM ». Couple absent de la source sauf Priora.
Non repris : 2101 à 2107, 110 / 111 / 112, Urban Niva, Granta Cross, Vesta Cross, X-Ray Cross (pages non consultées).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/lada/"
P = "Lada"
F4_98 = Fixation(4, "98", "58.6", "M12 x 1,25", "VIS", None)
F4_98_5 = Fixation(4, "98", "58.5", "M12 x 1,25", "VIS", None)
F4_100 = Fixation(4, "100", "60.1", "M12 x 1,5", "VIS", None)
F_NIVA = Fixation(5, "139.7", "98.1", "M12 x 1,25", "ECROUS", None)

SAMARA = [
    T("4.5Jx13 ET35", "165/70 R13 79S", hp=(54, 63, 67, 70, 71)),
    T("5Jx13 ET35", "175/70 R13 82T"),
]
GRANTA = [
    T("5Jx13 ET35", "175/70 R13 82T", hp=(86,)),
    T("5Jx14 ET35", "175/65 R14 82T"),
    T("5.5Jx14 ET35", "185/60 R14 82H", hp=(97, 105)),
]
R_SAMARA = "Montes de la page 1984-2000 (210x) ; page 2001-2013 (211x, samara/2742/211x-2001-2013/5500) non consultée."

JANTES = [
    G(P, "Samara 3 portes", "2108", F4_98_5, source=K + "samara/2742/210x-1984-2000/5499", remarques=R_SAMARA, tailles=SAMARA),
    G(P, "Samara 5 portes", "2109", F4_98_5, source=K + "samara/2742/210x-1984-2000/5499", remarques=R_SAMARA, tailles=SAMARA),
    G(P, "Samara Berline", "21099", F4_98_5, source=K + "samara/2742/210x-1984-2000/5499", remarques=R_SAMARA, tailles=SAMARA),
    G(P, "Niva (2121)", "2121", F_NIVA, source=K + "4x4/2730/2121x-2131x-1994-2014/5480",
      remarques="Autre pneu d'origine : 185/75 R16. Pages 1977-1994 (5479) et 2014-2021 (5481) non consultées.", tailles=[
          T("5Jx16 ET58", "175/80 R16 88Q"),
      ]),
    G(P, "Niva 5 portes", "2131", F_NIVA, source=K + "4x4/2730/2121x-2131x-1994-2014/5480",
      remarques="Autre pneu d'origine : 185/75 R16.", tailles=[
          T("5Jx16 ET58", "175/80 R16 88Q"),
      ]),
    G(P, "Kalina", "Kalina", F4_98, source=K + "kalina/2734/111x-2004-2012/5485",
      remarques="Montes de la Kalina I ; page Kalina II 2013-2018 (219x, 5486) non consultée.", tailles=[
          T("5Jx13 ET35", "175/70 R13 82S", hp=(80, 88)),
          T("5.5Jx14 ET35", "175/65 R14 82T", hp=(80, 86, 88, 97)),
          T("6Jx15 ET35", "185/55 R15 82V", hp=(97,)),
      ]),
    G(P, "Priora", "Priora", Fixation(4, "98", "58.5", "M12 x 1,25", "VIS", 82), source=K + "priora/2740/217x-2007-2013/5496",
      remarques="Page du restylage 2014 (217x-2014-2018/5497) non consultée.", tailles=[
          T("5.5Jx14 ET35", "175/65 R14 82H"),
          T("6Jx14 ET35", "185/60 R14 82H"),
      ]),
    G(P, "Granta", "Granta", F4_98, source=K + "granta/2703/2190x-2011-2018/5442",
      remarques="Page du restylage 2018 (2190x-2018-now/5443) non consultée.", tailles=GRANTA),
    G(P, "Granta Liftback", "Granta", F4_98, source=K + "granta/2703/2190x-2011-2018/5442",
      remarques="Montes de la page Granta 2011-2018.", tailles=GRANTA),
    G(P, "Largus", "Largus", F4_100, source=K + "largus/2706/b0-2012-2018/5447", tailles=[
        T("6Jx15 ET50", "185/65 R15 92H"),
    ]),
    G(P, "Vesta", "Vesta", F4_100, source=K + "vesta/2711/b-c-2015-2022/5456", tailles=[
        T("6Jx15 ET50", "185/65 R15 88H"),
        T("6Jx16 ET50", "195/55 R16 91H"),
    ]),
    G(P, "X-Ray", "X-Ray", F4_100, source=K + "xray/2745/b0-2016-2022/5503", remarques="Autre pneu d'origine : 195/65 R15 91H.",
      tailles=[
          T("6Jx15 ET40", "185/65 R15 92H"),
      ]),
]
