"""
Jantes d'origine — Dodge SRT (Viper SR, ZB, VX ; Neon SRT-4 ; Challenger SRT8).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / dodge »), pages viper, neon-srt et challenger :
fixation (entraxe, alésage, filetage, écrous, couple quand donné) et montes marquées « OEM ».
Non repris (absents de la source) : Caliber SRT4, Charger SRT8 / SRT 392 / Hellcat, Challenger Hellcat / Demon / Super Stock,
Durango SRT, Ram 1500 TRX.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/dodge/"
P = "Dodge SRT"
F_VIPER = Fixation(6, "114.3", "71.6", '1/2" - 20 UNF', "ECROUS", None)
VIPER_SR = [T("10Jx17 ET51", "275/40 R17 98Z", jante_ar="13Jx17 ET71", pneu_ar="335/35 R17 106Z")]
VIPER_ZB = [T("10Jx18 ET50.8", "275/35 R18 87Z", jante_ar="13Jx19 ET71.1", pneu_ar="345/30 R19 98Z")]

JANTES = [
    G(P, "Viper", "SR", F_VIPER, phase="1", libelle="phase 1", source=K + "viper/1111/sr-i-1992-1995/2227", tailles=VIPER_SR),
    G(P, "Viper", "SR", F_VIPER, phase="2", libelle="phase 2", source=K + "viper/1111/sr-ii-1996-2002/2228", tailles=VIPER_SR),
    G(P, "Viper", "ZB", F_VIPER, phase="1", libelle="phase 1", source=K + "viper/1111/zb-i-2003-2006/2229", tailles=VIPER_ZB),
    G(P, "Viper", "ZB", F_VIPER, phase="2", libelle="phase 2", source=K + "viper/1111/zb-ii-2008-2010/2230", tailles=VIPER_ZB),
    G(P, "Viper", "VX", F_VIPER, source=K + "viper/1111/vx-i-2013-2017/2231",
      remarques="La source ne donne qu'une monte, sans distinguer l'ACR.",
      tailles=[T("10.5Jx18 ET50.8", "295/30 R18 87Z", jante_ar="13Jx19 ET71.1", pneu_ar="355/30 R19 98Z")]),
    G(P, "Neon SRT-4", "PL", Fixation(5, "100", "57.1", "M12 x 1,5", "ECROUS", None), source=K + "neon-srt/1099/pl-2003-2005/2205",
      tailles=[T("6Jx17 ET45", "205/50 R17 89V")]),
    G(P, "Challenger SRT", "LC", Fixation(5, "115", "71.6", "M14 x 1,5", "ECROUS", 176), source=K + "challenger/1072/lc-2008-now/2141",
      remarques="Seule la monte avant est marquée OEM dans la source ; à l'arrière, 255/45 ZR20 sur la même jante.",
      tailles=[T("9Jx20 ET25.5", "245/45 ZR20 94W", variantes=r"^SRT8")]),
]
