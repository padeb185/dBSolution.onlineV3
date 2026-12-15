"""
Jantes d'origine — Pontiac (lot 1 : G6, G8, Solstice, Vibe E130, Torrent).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / pontiac »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple si indiqué) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/pontiac/"
P = "Pontiac"
F5_110 = Fixation(5, "110", "65.1", "M12 x 1,5", "ECROUS", None)

JANTES = [
    G(P, "G6", "Epsilon", F5_110, source=K + "g6/3786/2004-2009/7621",
      remarques="Rapprochement par moteur (GT 17\", GTP 18\") ; GXP 3.6 : 18\" de la 3.6 GTP de la source (À vérifier).", tailles=[
          T("7Jx16 ET42", "215/60 R16 94S", variantes=r"^(2\.4|3\.5)"),
          T("7Jx17 ET42", "225/50 R17 93V", variantes=r"^(3\.5|3\.9)"),
          T("7Jx18 ET42", "225/50 R18 94V", variantes=r"^(GXP|3\.9)"),
      ]),
    G(P, "G8", "Zeta", Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 170), source=K + "g8/3787/2008-2009/7623", tailles=[
        T("8Jx18 ET48", "245/45 R18 96V", variantes=r"^(3\.6|GT)"),
        T("8Jx19 ET48", "245/40 ZR19 94W", variantes=r"^GXP"),
    ]),
    G(P, "Solstice", "Kappa", Fixation(5, "110", "65.1", "M12 x 1,5", "ECROUS", 140), source=K + "solstice/3798/gm-kappa-2006-2010/7652",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("8Jx18 ET55", "245/45 R18 96V"),
      ]),
    G(P, "Vibe", "E130", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", None), source=K + "vibe/3804/zze-2002-2008/7663", tailles=[
        T("6.5Jx16 ET39", "205/55 R16 91V", variantes=r"^1\.8"),
        T("7Jx17 ET45", "215/50 R17 89V", variantes=r"^GT"),
    ]),
    G(P, "Torrent", "Theta", Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", None), source=K + "torrent/3802/gmt191-2005-2009/7660", tailles=[
        T("6.5Jx16 ET46", "235/65 R16 101S", variantes=r"^3\.4"),
        T("7Jx18 ET46", "235/55 ZR18 97W", variantes=r"^3\.6"),
    ]),
]

# ---------------------------------------------------------------------- lot 2
F5_115 = Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", None)
JANTES += [
    G(P, "Vibe", "E140", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", None), variantes=r"^1\.8",
      source=K + "vibe/3804/aze-2009-2010/7664", tailles=[
          T("6.5Jx16 ET39", "205/55 R16 91H"),
      ]),
    G(P, "Vibe", "E140", Fixation(5, "114.3", "60.1", "M12 x 1,5", "ECROUS", None), libelle="2.4", variantes=r"^2\.4",
      source=K + "vibe/3804/aze-2009-2010/7664", remarques="GT : 7Jx18 ET39 selon la source.", tailles=[
          T("6.5Jx16 ET39", "205/55 R16 91V"),
      ]),
    G(P, "Aztek", "U-body", F5_115, source=K + "aztek/3778/u-body-2001-2005/7602", tailles=[
        T("6.5Jx16 ET52", "215/65 R16 96S"),
        T("6.5Jx17 ET52", "225/60 R17 97H"),
    ]),
    G(P, "Grand Prix", "W-body 1997", F5_115, source=K + "grand-prix/3789/w-body-1997-2003/7632", tailles=[
        T("6Jx15 ET52", "205/70 R15 95S", variantes=r"^3\.1"),
        T("6.5Jx16 ET52", "225/60 R16 97H", variantes=r"^(3\.8|GTP)"),
    ]),
    G(P, "Grand Prix", "W-body 2004", F5_115, source=K + "grand-prix/3789/w-body-2004-2008/7633", tailles=[
        T("6.5Jx16 ET52", "225/60 R16 97S", variantes=r"^3\.8"),
        T("6.5Jx17 ET52", "225/55 R17 95V", variantes=r"^GTP"),
        T("8Jx18 ET40", "255/45 R18 97V", jante_ar="7Jx18 ET55", pneu_ar="225/50 R18 95V", variantes=r"^GXP"),
    ]),
    G(P, "GTO", "Monaro", Fixation(5, "120", "69.5", "M12 x 1,5", "ECROUS", None), source=K + "gto/3792/v-body-2004-2006/7639",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("8Jx17 ET48", "245/45 ZR17 95W"),
      ]),
    G(P, "Sunfire", "J-body", Fixation(5, "100", "57.1", "M12 x 1,5", "ECROUS", 140), source=K + "sunfire/3800/j-body-1995-2005/7656", tailles=[
        T("6Jx14 ET46", "195/70 R14 90S", variantes=r"^2\.2 122"),
        T("6Jx15 ET47", "195/65 R15 89S", variantes=r"^2\.2"),
        T("6Jx16 ET47", "205/55 R16 89H", variantes=r"^(2\.4|2\.2 Ecotec)"),
    ]),
]

# ---------------------------------------------------------------------- lot 3
F_120 = Fixation(5, "120.65", "70.3", "M12 x 1,5", "ECROUS", None)
JANTES += [
    G(P, "Grand Am", "N-body 1999", F5_115, source=K + "grand-am/3788/n-body-1999-2005/7628", tailles=[
        T("6Jx15 ET42", "215/60 R15 93S", variantes=r"^(2\.2|2\.4)"),
        T("6.5Jx16 ET42", "225/50 R16 91V", variantes=r"^3\.4"),
    ]),
    G(P, "Grand Prix", "W-body", F5_115, source=K + "grand-prix/3789/w-body-1988-1996/7631", tailles=[
        T("5.5Jx14 ET38", "195/75 R14", variantes=r"^2\.8"),
        T("6Jx15 ET42", "205/70 R15", variantes=r"^3\.1 V6"),
        T("6.5Jx16 ET42", "215/60 R16 H", variantes=r"^(Turbo|GTP)"),
    ]),
    G(P, "Bonneville", "G-body", F5_115, source=K + "bonneville/3779/gmx310-2000-2005/7609", tailles=[
        T("6.5Jx16 ET46", "215/65 R16 97S", variantes=r"^3\.8"),
        T("7Jx16 ET51", "225/60 R16 97S", variantes=r"^3\.8"),
        T("7.5Jx17 ET52", "235/55 R17 98H"),
        T("8Jx18 ET51", "235/50 ZR18 97W", variantes=r"^GXP"),
    ]),
    G(P, "Firebird", "F-body 1993", F_120, source=K + "firebird/3782/f-body-iv-1993-1997/7616",
      remarques="Essieu avant ; 3.8 V6 : page 1998-2002 (" + K + "firebird/3782/f-body-iv-1998-2002/7617).", tailles=[
          T("7.5Jx16 ET55", "215/60 R16", variantes=r"^3\.4"),
          T("8Jx16 ET55", "245/50 ZR16 (3.8 : 235/55 R16)", variantes=r"^(3\.8|Formula)"),
      ]),
    G(P, "Trans Am", "F-body 1993", F_120, source=K + "firebird/3782/f-body-iv-1998-2002/7617",
      remarques="Essieu avant selon la source (Firebird V8).", tailles=[
          T("8Jx16 ET55", "245/50 ZR16", variantes=r"^5\.7"),
          T("9Jx17 ET50", "275/40 ZR17", variantes=r"^WS6"),
      ]),
    G(P, "Fiero", "P-body", Fixation(5, "100", "57.1", "M12 x 1,5", "ECROUS", None), source=K + "fiero/3781/p-body-1984-1988/7612", tailles=[
        T("5.5Jx13 ET42", "185/80 R13", variantes=r"^2\.5"),
        T("6Jx14 ET35", "195/70 R14", variantes=r"^2\.5"),
        T("6Jx15 ET37", "205/60 R15 V", jante_ar="7Jx15 ET30", pneu_ar="215/60 R15 V", variantes=r"^GT"),
    ]),
]
