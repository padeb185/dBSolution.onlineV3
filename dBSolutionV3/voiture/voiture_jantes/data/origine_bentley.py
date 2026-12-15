"""
Jantes d'origine — Bentley (lot 1 : Continental GT, Flying Spur, Bentayga, Mulsanne, Arnage, Azure, Brooklands,
Continental R).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / bentley »), une page par génération : fixation
(entraxe, alésage, filetage, vis) et montes marquées « OEM ». Couple de serrage non indiqué par la source.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/bentley/"
P = "Bentley"
F112 = Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", None)
F130 = Fixation(5, "130", "71.6", "M14 x 1,5", "VIS", None)
F120 = Fixation(5, "120", "72.6", "M14 x 1,5", "VIS", None)
F155 = Fixation(5, "154.94", "117.6", '1/2" - 20 UNF', "VIS", None)

JANTES = [
    G(P, "Continental GT", "3S", F112, phase="1", libelle="phase 1", variantes=r"^Continental GT (W12|Speed)",
      source=K + "continental-gt/235/2003-2011/447",
      remarques="Source : essieu avant seul marqué OEM. Supersports (page dédiée) non repris.", tailles=[
          T("9Jx19 ET41", "275/40 ZR19 101Y"),
      ]),
    G(P, "Continental GT", "3W", F112, variantes=r"^Continental GT (W12|Speed|V8 )", source=K + "continental-gt/235/2011-2018/448",
      remarques="GT3-R et Supersports absents de la page source.", tailles=[
          T("9.5Jx20 ET41", "275/40 ZR20 106Y"),
      ]),
    G(P, "Continental GT", "3S", F130, phase="2",
      libelle="phase 2", source=K + "continental-gt/235/2018-now/449", tailles=[
          T("9Jx21 ET61", "265/40 ZR21 105Y", jante_ar="10.5Jx21 ET52", pneu_ar="305/35 ZR21 109Y", variantes=r"V8"),
          T("9Jx21 ET61", "265/40 ZR21 105Y", jante_ar="10.5Jx21 ET62", pneu_ar="305/35 ZR21 109Y",
            variantes=r"^Continental GT W12"),
          T("9Jx22 ET64", "275/35 ZR22 104Y", jante_ar="10.5Jx22 ET55", pneu_ar="315/30 ZR22 107Y", variantes=r"Speed"),
      ]),
    G(P, "Flying Spur", "3S", F112, phase="1", libelle="phase 1", source=K + "continental-flying-spur/242/2005-2013/461",
      tailles=[
          T("9Jx19 ET41", "275/40 ZR19 105Y"),
      ]),
    G(P, "Flying Spur", "3W", F112, source=K + "flying-spur/237/2013-2019/453", tailles=[
        T("9Jx19 ET41", "275/40 ZR19 105Y"),
    ]),
    G(P, "Flying Spur", "3S", F130, phase="2", libelle="phase 2", source=K + "flying-spur/237/2019-now/454", tailles=[
        T("9Jx21 ET61", "265/40 ZR21 105Y", jante_ar="10.5Jx21 ET52", pneu_ar="305/35 ZR21 109Y"),
    ]),
    G(P, "Bentayga", "4V", Fixation(5, "130", "71.5", "M14 x 1,5", "VIS", None), phase="1", libelle="phase 1",
      source=K + "bentayga/234/pl71-2015-2020/445", tailles=[
          T("9Jx20 ET28", "275/50 ZR20 113W"),
      ]),
    G(P, "Bentayga", "4V", Fixation(5, "130", "71.5", "M14 x 1,5", "VIS", None), phase="2", libelle="phase 2",
      exclure=r"Speed V8", source=K + "bentayga/234/pl71-2020-now/446",
      remarques="Bentayga Speed V8 (2024) absente de la source.", tailles=[
          T("10Jx22 ET28", "285/40 ZR22 110Y"),
      ]),
    G(P, "Mulsanne", "BY", F130, source=K + "mulsanne/244/2009-2016/464",
      remarques="Source : essieu avant seul marqué OEM. Restylage 2016 identique : " + K + "mulsanne/244/2016-2020/465.",
      tailles=[
          T("9Jx20 ET61", "265/45 ZR20 108Y"),
      ]),
    G(P, "Arnage", "RBS", F120, source=K + "arnage/238/1998-2002/455",
      remarques="Restylage 2002 : " + K + "arnage/238/2002-2009/456.", tailles=[
          T("7.5Jx17 ET41", "255/55 R17", variantes=r"Green Label"),
          T("8Jx18 ET61", "255/50 R18", variantes=r"(Red Label|Arnage R |Arnage RL)"),
          T("8Jx18 ET55", "255/50 R18", variantes=r"^Arnage T 6\.75 457"),
          T("9Jx19 ET61", "255/45 R19", variantes=r"^Arnage T 6\.75 507"),
      ]),
    G(P, "Azure", "SZ", F155, source=K + "azure/239/1995-2005/457", tailles=[
        T("8Jx18 ET55", "255/50 R18"),
    ]),
    G(P, "Azure", "RBS", F120, variantes=r"^Azure 6\.75", source=K + "azure/239/2005-2009/458",
      remarques="Azure T (2009) absente de la source.", tailles=[
          T("8Jx18 ET55", "255/50 R18"),
      ]),
    G(P, "Brooklands", "RBS", F120, source=K + "brooklands/240/2008-2011/459", tailles=[
        T("8.5Jx19 ET41", "255/45 ZR19 104Y"),
    ]),
    G(P, "Continental R", "SZ", Fixation(5, "154.94", "117.6", '1/2" - 20 UNF', "ECROUS", None), variantes=r"^Continental R ",
      source=K + "continental/241/1991-2002/460",
      remarques="Continental T : la source indique 275/55 R15 sur 7.5Jx15 ET63, valeur douteuse non reprise (À vérifier).",
      tailles=[
          T("7.5Jx17 ET41", "255/55 R17 108V"),
      ]),
]
