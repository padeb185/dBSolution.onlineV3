"""
Jantes d'origine — Rover (lot 1 : 200, 400, 600, 800, 25, 45, 75, Streetwise, CityRover).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / rover »), une page par génération : fixation
(entraxe, alésage, filetage, écrous / vis) et montes marquées « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/rover/"
P = "Rover"
F4_100 = Fixation(4, "100", "56.1", "M12 x 1,5", "ECROUS", None)
F4_100_110 = Fixation(4, "100", "56.1", "M12 x 1,5", "ECROUS", 110)
F4_114 = Fixation(4, "114.3", "64.1", "M12 x 1,5", "ECROUS", None)

JANTES = [
    G(P, "200", "SD3", F4_100, source=K + "200/3981/xh-1985-1989/8017", tailles=[
        T("5.5Jx14 ET45", "185/70 HR14 88H"),
    ]),
    G(P, "200", "R8", F4_100, variantes=r"^(214 16V|216|218 TD|220 Turbo)", source=K + "200/3981/xw-1989-1999/8018",
      remarques="214 1.4 75 ch et 220 GTi absents de la page source.", tailles=[
          T("5.5Jx14 ET45", "185/70 HR14 88H"),
      ]),
    G(P, "200", "R3", F4_100, variantes=r"^(211|214 16V|216|218|220 SDi)", source=K + "200/3981/rf-1995-2000/8019",
      remarques="214 1.4 75 ch et 220 D 86 ch absents de la page source.", tailles=[
          T("5Jx14 ET45", "175/65 R14 82T"),
      ]),
    G(P, "400", "R8", F4_100, source=K + "400/3983/xw-1990-1998/8022", tailles=[
        T("5Jx14 ET45", "175/65 R14 82T"),
    ]),
    G(P, "400", "HH-R", F4_100_110, exclure=r"^420 D ", source=K + "400/3983/rt-1995-2000/8023",
      remarques="420 D 86 ch absent de la page source.", tailles=[
          T("5Jx14 ET45", "175/65 R14 82T"),
      ]),
    G(P, "600", "RH", F4_114, source=K + "600/3985/1993-1999/8026", tailles=[
        T("5.5Jx15 ET50", "185/65 R15 88H"),
    ]),
    G(P, "800", "XX", F4_114, source=K + "800/3987/1986-1991/8029", tailles=[
        T("5.5Jx15 ET50", "195/65 VR15 91V"),
    ]),
    G(P, "800", "R17", F4_114, source=K + "800/3987/1992-1999/8030", tailles=[
        T("5.5Jx15 ET50", "195/65 R15 91V"),
    ]),
    G(P, "25", "R3", F4_100, exclure=r"^1\.1 ", source=K + "25/3982/1999-2004/8020",
      remarques="1.1 75 ch absent de la page source.", tailles=[
          T("5.5Jx14 ET45", "175/65 R14 82T"),
      ]),
    G(P, "45", "HH-R", F4_100, exclure=r"^2\.0 iDT 113", source=K + "45/3984/2000-2004/8024",
      remarques="2.0 iDT 113 ch absent de la page source.", tailles=[
          T("5.5Jx14 ET45", "175/70 R14 84T"),
      ]),
    G(P, "75", "R40", Fixation(5, "100", "56.1", "M14 x 1,5", "VIS", None), exclure=r"^4\.6 ",
      source=K + "75/3986/1999-2003/8027",
      remarques="Même monte sur le restylage 2004-2005 : " + K + "75/3986/2004-2005/8028. 4.6 V8 absent de la source.",
      tailles=[
          T("6Jx15 ET50", "195/65 R15 91V"),
      ]),
    G(P, "Streetwise", "R3", F4_100, source=K + "streetwise/3991/2003-2005/8034", tailles=[
        T("6Jx15 ET45", "195/60 R15 88T"),
    ]),
    G(P, "CityRover", "Indica", Fixation(4, "108", "65.1", "M12 x 1,5", "ECROUS", None),
      source=K + "city-rover/3988/2003-2005/8031", tailles=[
          T("5Jx14 ET38", "175/70 R14 84T"),
      ]),
]
