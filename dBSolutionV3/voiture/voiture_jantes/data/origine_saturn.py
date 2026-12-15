"""
Jantes d'origine — Saturn (S-Series phase 1, Ion, Sky, Aura, Outlook, Vue phase 2).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / saturn »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple quand indiqué) et montes marquées « OEM ».
Ion : fixation 5x110 propre à la Red Line ; 2.4 non reprise (deux puissances 168 / 173 hp à montes différentes dans la
source, 172 ch au référentiel).
Aura : Green Line (hybride) en 16", 2.4 et 3.5 en 17", XR 3.6 en 18".
Vue phase 2 : V6 3.5 avec deux montes d'origine (16" et 17").
L-Series : 2.2 en 15", V6 3.0 en 16". Vue phase 1 : 16" commune (2.2 : aussi 215/70 R16), 17" en plus sur le V6 3.5.
Non repris : S-Series phase 2, Relay, Astra (pages non consultées).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/saturn/"
P = "Saturn"
F_4100 = Fixation(4, "100", "57.1", "M12 x 1,5", "ECROUS", None)
F_5110 = Fixation(5, "110", "65.1", "M12 x 1,5", "ECROUS", None)
F_VUE = Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", None)
S1 = K + "s-series/4007/1991-1996/8056"
ION = K + "ion/4003/2003-2007/8052"
VUE = K + "vue/4009/2008-2010/8062"
VUE1 = K + "vue/4009/2002-2005/8060"

JANTES = [
    G(P, "S-Series", "S-Series", F_4100, phase="1", variantes=r"^1\.9 \d", source=S1, tailles=[
        T("5Jx14 ET45", "175/70 R14 87T"),
    ]),
    G(P, "S-Series", "S-Series", F_4100, phase="1", variantes=r"DOHC", source=S1, tailles=[
        T("5Jx14 ET45", "185/65 R14 85T"),
        T("6Jx15 ET50", "195/60 HR15 87H"),
    ]),
    G(P, "Ion", "Ion", F_4100, variantes=r"^2\.2", source=ION, tailles=[
        T("5.5Jx14 ET42", "185/70 R14 91H"),
    ]),
    G(P, "Ion", "Ion", F_5110, variantes=r"^Red Line", source=ION, tailles=[
        T("7Jx17 ET42", "215/45 R17 89V"),
    ]),
    G(P, "Sky", "Sky", Fixation(5, "110", "65.1", "M12 x 1,5", "ECROUS", 140), source=K + "sky/4008/gm-kappa-2007-2010/8059",
      tailles=[T("8Jx18 ET55", "245/45 R18 96V")]),
    G(P, "Aura", "Aura", F_5110, source=K + "aura/4001/2007-2010/8050", tailles=[
        T("6.5Jx16 ET41", "215/60 R16 95H", variantes=r"^Green Line"),
        T("7Jx17 ET38", "225/50 R17 94V", variantes=r"^(2\.4|3\.5)"),
        T("7Jx18 ET41", "225/50 R18 92V", variantes=r"^XR"),
    ]),
    G(P, "Outlook", "Outlook", Fixation(6, "132", "78.1", '1/2" - 20 UNF', "ECROUS", None), source=K + "outlook/4005/2006-2010/8054",
      tailles=[T("7.5Jx18 ET50", "255/65 R18 110T")]),
    G(P, "Vue", "Vue", F_VUE, phase="2", exclure=r"Green Line", source=VUE, tailles=[
        T("6.5Jx16 ET46", "235/65 R16 103H", variantes=r"^(2\.4|3\.5)"),
        T("7Jx18 ET45", "235/55 R18 100H", variantes=r"^3\.6"),
    ]),
    G(P, "Vue", "Vue", F_VUE, phase="2", variantes=r"^3\.5", libelle="V6 3.5", source=VUE, tailles=[
        T("7Jx17 ET46", "235/60 R17 102H"),
    ]),
    G(P, "Vue", "Vue", F_VUE, phase="2", variantes=r"^Green Line", source=VUE, tailles=[
        T("7Jx17 ET46", "225/60 R17"),
    ]),
    G(P, "L-Series", "L-Series", F_5110, source=K + "l-series/4004/2000-2005/8053", tailles=[
        T("6Jx15 ET37", "195/65 R15 89T", variantes=r"^2\.2"),
        T("6.5Jx16 ET49", "215/55 R16 91H", variantes=r"^3\.0"),
    ]),
    G(P, "Vue", "Vue", F_VUE, phase="1", source=VUE1, remarques="2.2 : autre pneu d'origine 215/70 R16 104S sur la même jante.",
      tailles=[
          T("6.5Jx16 ET52", "235/65 R16 103H"),
          T("7Jx17 ET45", "235/60 R17 102H", variantes=r"^3\.5"),
      ]),
]
