"""
Jantes d'origine — modèles manquants, lot 5 : Peugeot 104, 204, 304 ; Citroën C2 (JM), Ami électrique ;
Mercedes-Benz Classe S W116.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed »), une page par génération.
Seules les montes marquées « OEM » sont reprises. Matière non indiquée. Couple non indiqué par la source.
Peugeot 104 / 204 / 304 et Ami : la source donne la même monte pour toutes les versions ; elle est appliquée à
toutes les versions CarsCosts. Peugeot 104 : déport non indiqué par la source.
Non repris (absents de la source) : Citroën 2CV, Dyane, Méhari, Ami 6 / 8, DS, SM, GS, LNA, Visa, C15, C25,
Acadiane, Type H ; Mercedes-Benz Heckflosse W110 / W111, SL W113, Classe S W108, /8 W115, 600 W100.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/"
TOUTES = r"."
F3X105 = Fixation(3, "105", "63.5", "M12 x 1,25", "ECROUS", None)
F4X108 = Fixation(4, "108", "65.1", "M12 x 1,25", "VIS", None)

JANTES = [
    # ------------------------------------------------------------------ Peugeot
    G("Peugeot", "104", "104", Fixation(3, "115", "69.1", "M12 x 1,25", "ECROUS", None),
      source=K + "peugeot/104/3718/1972-1988/7517", tailles=[
          T("4.5Jx13", "145 SR13 75S", kw=(33, 37, 42, 59), variantes=TOUTES),
      ]),
    G("Peugeot", "204", "204", F3X105, source=K + "peugeot/204/3722/mk1-1965-1977/7522", tailles=[
        T("4.5Jx14 ET23", "145 SR14 78S", kw=(29, 33, 40), variantes=TOUTES),
    ]),
    G("Peugeot", "304", "304", F3X105, source=K + "peugeot/304/3728/04m-1969-1980/7531", tailles=[
        T("4.5Jx14 ET23", "145 SR14 78S ; 145 SR14 88S", kw=(34, 49, 56), variantes=TOUTES),
    ]),
    # ------------------------------------------------------------------ Citroën
    G("Citroën", "C2", "JM", F4X108, source=K + "citroen/c2/908/jm-2003-2009/1798", tailles=[
        T("5.5Jx14 ET24", "165/70 R14 81T", kw=(44, 50, 55, 66)),
        T("6Jx15 ET27", "185/55 R15 82H", kw=(50, 55, 66, 81, 82, 93)),
        T("6.5Jx16 ET26", "195/45 R16 80V", kw=(81, 82, 93)),
    ]),
    G("Citroën", "Ami", "AMI", F4X108, source=K + "citroen/ami/879/2020-now/1733", tailles=[
        T("5.5Jx14 ET34", "155/65 R14 79T", kw=(6,), variantes=r"Électrique"),
    ]),
    # ------------------------------------------------------------------ Mercedes-Benz
    G("Mercedes-Benz", "Classe S", "W116", Fixation(5, "112", "66.6", "M12 x 1,5", "VIS", None),
      source=K + "mercedes-benz/s-class/2088/w116-1972-1980/4227", tailles=[
          T("6Jx14 ET30", "185 R14", kw=(115, 118, 130, 136)),
          T("6.5Jx14 ET30", "205/70 R14 ; 215/70 R14", kw=(143, 147, 151, 160, 165, 210)),
      ]),
]
