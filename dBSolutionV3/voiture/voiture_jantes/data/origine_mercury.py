"""
Jantes d'origine — Mercury (lot 1 : Mariner, Milan, Montego, Mountaineer, Grand Marquis).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / mercury »), une page par génération : fixation
(entraxe, alésage, filetage, écrous) et montes marquées « OEM ». Couple de serrage non indiqué par la source.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mercury/"
P = "Mercury"
UNF = '1/2" - 20 UNF'
F_UNF = Fixation(5, "114.3", "70.3", UNF, "ECROUS", None)
F_M12 = Fixation(5, "114.3", "70.3", "M12 x 1,5", "ECROUS", None)

JANTES = [
    # Mariner : génération I (2005-2007) et II (2008-2011) regroupées dans le référentiel
    G(P, "Mariner", "Mariner", F_UNF, libelle="I", variantes=r"^(2\.3|Hybrid 2\.3|3\.0 V6 203)",
      source=K + "mariner/3209/2005-2007/6310", tailles=[
          T("7.5Jx16 ET40", "235/70 R16 104T", variantes=r"^(2\.3|Hybrid 2\.3)"),
          T("7Jx16 ET45", "235/70 R16 104T", variantes=r"^3\.0 V6 203"),
      ]),
    G(P, "Mariner", "Mariner", F_UNF, libelle="II", variantes=r"^(2\.5|Hybrid 2\.5|3\.0 V6 243)",
      source=K + "mariner/3209/2008-2011/6311", tailles=[
          T("7Jx16 ET45", "235/70 R16 104T"),
      ]),
    # Milan (CD3) : fixation M12 x 1,5
    G(P, "Milan", "CD3", F_M12, annees=(2005, 2008), source=K + "milan/3211/2006-2009/6316", tailles=[
        T("6.5Jx16 ET40", "205/60 R16 96T", variantes=r"^2\.3"),
        T("7Jx17 ET44", "215/50 R17 95H"),
        T("7.5Jx17 ET44", "225/50 R17 95V", variantes=r"^3\.0"),
    ]),
    G(P, "Milan", "CD3", F_M12, annees=(2009, None), libelle="phase 2", source=K + "milan/3211/2010-2011/6317",
      remarques="Page source 2010-2011 (restylage) ; le référentiel fait débuter ces versions en 2009.", tailles=[
          T("6.5Jx16 ET40", "205/60 R16 96T", variantes=r"^2\.5"),
          T("7Jx17 ET44", "215/50 R17 95H", variantes=r"^(2\.5|Hybrid)"),
          T("7.5Jx17 ET44", "225/50 R17 94V", variantes=r"^(3\.0|Hybrid)"),
      ]),
    G(P, "Montego", "D3", F_UNF, source=K + "montego/3212/2005-2009/6318", tailles=[
        T("7Jx17 ET52", "215/60 R17 98H"),
        T("7Jx18 ET52", "215/55 R18 97V"),
    ]),
    # Mountaineer : UN105/150 (4.0 V6, 5.0 V8) puis U152 (4.6 V8)
    G(P, "Mountaineer", "Mountaineer", F_UNF, libelle="UN105/150", variantes=r"^(4\.0|5\.0) ",
      source=K + "mountaineer/3214/un105-150-1997-2001/6320",
      remarques="6Jx15 en propulsion, 7Jx16 en 4x4 / AWD (source).", tailles=[
          T("6Jx15 ET12", "225/70 R15 106S"),
          T("7Jx15 ET12", "235/75 R15 108T"),
          T("7Jx16 ET12", "255/70 R16 106T"),
      ]),
    G(P, "Mountaineer", "Mountaineer", F_UNF, libelle="U152", variantes=r"^4\.6 ",
      source=K + "mountaineer/3214/u152-2002-2005/6321", tailles=[
          T("7JJx16 ET44", "245/70 R16 111T"),
          T("7.5JJx17 ET44", "245/65 R17 107T"),
      ]),
    # Grand Marquis (Panther)
    G(P, "Grand Marquis", "Panther", F_UNF, libelle="I", variantes=r"^5\.0 ",
      source=K + "grand-marquis/3206/1979-1991/6302", tailles=[
          T("6Jx14 ET20", "215/75 SR14", variantes=r"^5\.0 V8 131"),
          T("6.5Jx15 ET8.9", "215/70 SR15"),
          T("6.5Jx15 ET11.4", "215/70 SR15"),
      ]),
    G(P, "Grand Marquis", "Panther", F_UNF, libelle="EN53", variantes=r"^4\.6 V8 193",
      source=K + "grand-marquis/3206/en53-1992-1997/6303", tailles=[
          T("6.5Jx15 ET11.4", "215/70 R15"),
          T("6.5Jx15 ET8.9", "215/70 R15"),
      ]),
    G(P, "Grand Marquis", "Panther", F_UNF, libelle="EN114", variantes=r"^4\.6 V8 203",
      source=K + "grand-marquis/3206/en114-1998-2002/6304", tailles=[
          T("7Jx16 ET6", "225/60 R16 98H"),
          T("7Jx16 ET12", "225/60 R16 98T"),
      ]),
    G(P, "Grand Marquis", "Panther", F_UNF, libelle="IV", variantes=r"^4\.6 V8 227",
      source=K + "grand-marquis/3206/2003-2011/6305", tailles=[
          T("7Jx17 ET54", "225/60 R17 99H"),
      ]),
]

# Lot 2 : Marauder, Sable, Cougar, Mystique, Villager, Tracer, Topaz, Capri SA30, Lynx
F5_108 = Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", None)
F4_108 = Fixation(4, "108", "63.4", "M12 x 1,5", "ECROUS", None)
F4_100 = Fixation(4, "100", "57.1", "M12 x 1,5", "ECROUS", None)

JANTES += [
    G(P, "Marauder", "Panther", F_UNF, source=K + "marauder/3208/lll-2003-2004/6309", tailles=[
        T("8Jx18 ET50", "235/50 R18 94V", jante_ar="8Jx18 ET50", pneu_ar="245/55 R18 96V"),
    ]),
    G(P, "Sable", "Sable", F5_108, libelle="I", variantes=r"^(3\.0 V6 142|3\.8 )",
      source=K + "sable/3216/1986-1991/6325", tailles=[
          T("5.5Jx14 ET42", "205/70 SR14 95S"),
          T("6Jx15 ET42", "205/65 SR15 94S"),
      ]),
    G(P, "Sable", "Sable", F5_108, libelle="III", variantes=r"^3\.0 V6 (147|Duratec)",
      source=K + "sable/3216/1996-1999/6327", tailles=[
          T("6Jx15 ET42", "205/65 R15 94T"),
      ]),
    G(P, "Sable", "Sable", Fixation(5, "114.3", "63.4", UNF, "ECROUS", None), libelle="V", variantes=r"^3\.5 ",
      source=K + "sable/3216/2008-2009/6329",
      remarques="Page source 2008-2009 (3.5 Duratec 263 ch) ; le référentiel fait débuter cette version en 2007.", tailles=[
          T("7Jx17 ET52", "215/60 R17 96H"),
          T("7.5Jx18 ET52", "225/55 R18 98V"),
      ]),
    G(P, "Cougar", "1989", F5_108, source=K + "cougar/3205/1989-1997/6300", tailles=[
        T("6Jx15 ET35", "205/70 HR15"),
    ]),
    G(P, "Cougar", "1999", F4_108, source=K + "cougar/3205/1998-2002/6301",
      remarques="XR (2.5 V6 197 ch, absent du référentiel) : 6.5Jx16 ET46, 215/50 R16.", tailles=[
          T("6Jx15 ET45", "205/60 R15"),
      ]),
    G(P, "Mystique", "CDW27", F4_108, source=K + "mystique/3215/cdw27-mk-1994-1997/6323",
      remarques="Mêmes montes MkII 1998-2000 : " + K + "mystique/3215/cdw27-mk-1998-2000/6324.", tailles=[
          T("5.5Jx14 ET47", "185/70 R14 90S"),
          T("6Jx15 ET49.5", "195/60 R15 89T (V6 : 205/60 R15 90T)"),
      ]),
    G(P, "Villager", "Villager", Fixation(5, "114.3", "70.3", "M12 x 1,25", "ECROUS", None),
      source=K + "villager/3219/v40-1993-1998/6335",
      remarques="Mêmes montes V41 1999-2002 (3.3) : " + K + "villager/3219/v41-1999-2002/6336.", tailles=[
          T("5.5Jx15 ET45", "205/75 R15 97T"),
          T("6Jx15 ET45", "205/75 R15 97T"),
      ]),
    G(P, "Tracer", "Tracer", Fixation(4, "114.3", "67.1", "M12 x 1,5", "ECROUS", None), libelle="I", variantes=r"^1\.6 ",
      source=K + "tracer/3218/l-1988-1990/6332",
      remarques="Page source 1988-1990 ; le référentiel fait débuter cette version en 1987.", tailles=[
          T("5Jx13 ET45", "155 R13 84Q / 165/80 R13 84Q"),
      ]),
    G(P, "Tracer", "Tracer", F4_100, libelle="II", variantes=r"^(1\.9|LTS) ",
      source=K + "tracer/3218/ll-1991-1996/6333", tailles=[
          T("5Jx13 ET45", "175/70 SR13 84S"),
          T("5Jx14 ET45", "175/65 R14 83T"),
      ]),
    G(P, "Tracer", "Tracer", F4_100, libelle="III", variantes=r"^2\.0 ",
      source=K + "tracer/3218/lll-1997-1999/6334", tailles=[
          T("5.5Jx14 ET45", "185/65 R14 85S"),
          T("5.5Jx15 ET45", "185/60 R15 85T"),
      ]),
    G(P, "Topaz", "Topaz", F4_108, libelle="I", variantes=r"^2\.3 ",
      source=K + "topaz/3217/1983-1987/6330", tailles=[
          T("5Jx14 ET37.5", "185/70 SR14 81S"),
          T("5.5Jx14 ET37.5", "195/65 R14 80T"),
      ]),
    G(P, "Topaz", "Topaz", F4_108, libelle="II", variantes=r"^XR5 ",
      source=K + "topaz/3217/1988-1994/6331", tailles=[
          T("5.5Jx14 ET45", "185/70 SR14 81S"),
          T("6Jx14 ET39.5", "195/65 R14 80T"),
          T("6Jx15 ET42", "195/60 R15 80T"),
      ]),
    G(P, "Capri", "SA30", Fixation(4, "114.3", "59.6", "M12 x 1,5", "ECROUS", None),
      source=K + "capri/3204/sa30-1991-1994/6293", tailles=[
          T("5.5Jx14 ET45", "185/60 HR14 82H", variantes=r"^1\.6 "),
          T("6Jx15 ET42", "195/50 VR15 82V", variantes=r"^XR2"),
      ]),
    G(P, "Lynx", "Lynx", F4_108, source=K + "lynx/3207/l-1981-1987/6306", tailles=[
        T("4.5Jx13 ET41", "155 R13 82Q", variantes=r"^1\.6 "),
        T("5Jx13 ET41", "165/80 R13 82Q"),
        T("5.5Jx13 ET41", "185/70 R13 82T"),
        T("5.5Jx14 ET41", "185/65 HR14 81H", variantes=r"^1\.9 "),
    ]),
]
