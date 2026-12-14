"""
Jantes d'origine — Ford USA, lot 4 : F-250, F-350 et F-450 Super Duty (1999 à 2023), Thunderbird (MN12, DEW98).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / ford »), pages du marché nord-américain
(« USA+ »). Fixation et montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
F-350 : roues simples (SRW, 8x170) et roues jumelées (DRW, 8x200) reprises séparément ; CarsCosts ne distingue pas
les deux carrosseries, la version reçoit donc les deux montes.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ford/"
F = "Ford USA"
F2, F3, F4 = K + "f-250/1476/", K + "f-350/1477/", K + "f-450-super-duty/1478/"
DRW = "Roues jumelées arrière (DRW)."


def srw(filetage="M14 x 1,5", couple=224):
    return Fixation(8, "170", "124.9", filetage, "ECROUS", couple)


def drw(filetage="M14 x 1,5", couple=224):
    return Fixation(8, "200", "142", filetage, "ECROUS", couple)


JANTES = [
    # ------------------------------------------------------------------ F-250
    G(F, "F-250", "1999", srw("M14 x 2,0 ou M14 x 1,5", None), variantes=r"^5\.4 V8 264", source=F2 + "phn131-super-duty-1999-2007/2773",
      remarques="Filetage : la source donne M14 x 2,0 ou M14 x 1,5 pour ce moteur (À vérifier).", tailles=[
          T("7Jx16 ET6.35", "LT235/85 R16 120/116Q", kw=(194,)),
      ]),
    G(F, "F-250", "1999", srw(couple=None), variantes=r"^5\.4 V8 3V", source=F2 + "phn131-super-duty-1999-2007/2773", tailles=[
        T("7.5Jx17 ET40", "LT245/75 R17 121/118R ; LT265/70 R17 121/118R", kw=(224,)),
    ]),
    G(F, "F-250", "2008", srw(couple=200), source=F2 + "p356-super-duty-2008-2010/2774", tailles=[
        T("7.5Jx17 ET40", "LT245/75 R17 121S ; LT265/70 R17 121S", kw=(224, 261, 270)),
    ]),
    G(F, "F-250", "2011", srw(), source=F2 + "p473-super-duty-2011-2016/2775", tailles=[
        T("7.5Jx17 ET40", "LT265/70 R17 121R", kw=(287, 298)),
        T("8Jx18 ET40", "LT275/70 R18 125R", kw=(287, 298)),
    ]),
    G(F, "F-250", "2017", srw(), source=F2 + "p558-super-duty-2017-2020/2776", tailles=[
        T("7.5Jx17 ET40", "LT245/75 R17 ; LT265/70 R17", kw=(287, 320, 328, 335, 354)),
        T("8Jx18 ET40", "LT275/65 R18 ; LT275/70 R18", kw=(287, 320, 328, 335, 354)),
        T("8Jx20 ET40", "LT275/65 R20", kw=(287, 320, 328, 335, 354)),
    ]),
    G(F, "F-250", "2023", srw(), source=F2 + "p708-super-duty-2023-now/2778", tailles=[
        T("7.5Jx17 ET40", "LT245/75 R17 ; LT265/70 R17", kw=(302, 320, 354, 373)),
        T("8Jx18 ET40", "LT275/70 R18 ; LT275/65 R18 ; LT285/75 R18", kw=(302, 320, 354, 373)),
        T("8Jx20 ET40", "LT275/65 R20", kw=(302, 320, 354, 373)),
    ]),
    # ------------------------------------------------------------------ F-350
    G(F, "F-350", "1999", srw(), source=F3 + "phn131-super-duty-1999-2007/2788", tailles=[
        T("7Jx16 ET6.35", "LT265/75 R16", kw=(175,)),
        T("8Jx18 ET40", "LT275/70 R18 125S", kw=(224, 242, 270)),
        T("8Jx20 ET40", "LT275/65 R20 126S", kw=(224, 242, 270)),
    ]),
    G(F, "F-350", "1999", drw("M14 x 2,0"), libelle="DRW", source=F3 + "phn131-super-duty-1999-2007/2788", remarques=DRW,
      tailles=[
          T("6Jx16 ET135.89", "LT235/85 R16 ; LT215/85 R16", kw=(175, 194, 205, 231)),
          T("6.5Jx17 ET142", "LT245/75 R17", kw=(224, 242, 270)),
      ]),
    G(F, "F-350", "2008", srw(), source=F3 + "p356-super-duty-2008-2010/2789", tailles=[
        T("7.5Jx17 ET40", "LT265/70 R17", kw=(224, 261, 270)),
        T("8Jx18 ET40", "LT275/70 R18 125S ; LT275/65 R18 123S", kw=(224, 261, 270)),
        T("8Jx20 ET40", "LT275/65 R20 126S", kw=(224, 261, 270)),
    ]),
    G(F, "F-350", "2008", drw(), libelle="DRW", source=F3 + "p356-super-duty-2008-2010/2789", remarques=DRW, tailles=[
        T("6.5Jx17 ET142", "LT245/75 R17 118S", kw=(224, 261, 270)),
    ]),
    G(F, "F-350", "2011", srw(), source=F3 + "p473-super-duty-2011-2016/2790", tailles=[
        T("7.5Jx17 ET40", "LT245/75 R17 121S", kw=(287, 298, 328)),
        T("8Jx18 ET40", "LT275/70 R18 125R ; LT275/65 R18 123S", kw=(287, 298, 328)),
        T("8Jx20 ET40", "LT275/65 R20 126R", kw=(287,)),
    ]),
    G(F, "F-350", "2011", drw(), libelle="DRW", source=F3 + "p473-super-duty-2011-2016/2790", remarques=DRW, tailles=[
        T("6.5Jx17 ET142", "LT245/75 R17 118S", kw=(287, 298, 328)),
    ]),
    G(F, "F-350", "2017", srw(), source=F3 + "p558-super-duty-2017-2020/2791", tailles=[
        T("7.5Jx17 ET40", "LT245/75 R17 121S", kw=(287, 328, 335)),
        T("8Jx18 ET40", "LT275/65 R18 123S ; LT275/70 R18 125R", kw=(287, 328, 335)),
        T("8Jx20 ET40", "LT275/65 R20 126R", kw=(287, 328, 335)),
    ]),
    G(F, "F-350", "2017", drw(), libelle="DRW", source=F3 + "p558-super-duty-2017-2020/2791", remarques=DRW, tailles=[
        T("6.5Jx17 ET142", "LT245/75 R17 118S", kw=(287, 328, 335)),
    ]),
    G(F, "F-350", "2023", srw(), source=F3 + "p708-super-duty-2023-now/2793", tailles=[
        T("7.5Jx17 ET40", "LT285/70 R17", kw=(302, 354, 373)),
        T("8Jx18 ET40", "LT275/70 R18 ; LT275/65 R18", kw=(302, 320, 354, 373)),
    ]),
    G(F, "F-350", "2023", drw(), libelle="DRW", source=F3 + "p708-super-duty-2023-now/2793", remarques=DRW, tailles=[
        T("6.5Jx17 ET142", "LT245/75 R17 118S", kw=(302, 321, 354, 373)),
    ]),
    # ------------------------------------------------------------------ F-450
    # Roues 19,5 pouces en 10x225 (alésage 170,1 mm) : hors des valeurs acceptées par la fiche jante
    # (8 fixations et 210 mm d'entraxe au plus), non reprises. Seule la monte 8x200 de 2011-2016 l'est.
    G(F, "F-450", "2011", Fixation(8, "200", "142", "M14 x 1,5", "ECROUS", None), variantes=r"40[56]",
      source=F4 + "p473-2011-2016/2797", tailles=[
          T("6.5Jx17 ET142", "LT245/75 R17", kw=(272, 298)),
      ]),
    # ------------------------------------------------------------------ THUNDERBIRD
    G(F, "Thunderbird", "MN12", Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", None),
      source=K + "thunderbird/1571/1989-1997/3164", tailles=[
          T("6Jx15 ET39", "205/70 R15", kw=(104,)),
          T("6.5Jx15 ET39", "215/70 R15", kw=(104, 108, 149)),
          T("7Jx16 ET39", "225/60 R16", kw=(152, 156, 171)),
      ]),
    G(F, "Thunderbird", "DEW98", Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", None),
      source=K + "thunderbird/1571/2002-2005/3165", tailles=[
          T("7.5Jx17 ET60", "235/50 R17 95V", kw=(187, 208)),
      ]),
]
