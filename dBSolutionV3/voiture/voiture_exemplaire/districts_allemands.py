"""Codes des districts allemands (Unterscheidungszeichen, 1 à 3 lettres), et regex des plaques tapées sans séparateur.

Source : paquet « german-license-plate-prefixes » 2.18.0 de Jannis R (CC-BY 3.0). Ajouter un nouveau code dans CODES.
Sans séparateur, la limite entre le district et les lettres n'est retenue que si une seule coupure donne un
district existant : HHAB1234 → HH-AB 1234, mais MAB1234 (M-AB ou MA-B) reste à séparer par l'utilisateur.
"""
CODES = frozenset("""
    A B C D E F G H J K L M N P R S V W Z
    AA AB AC AE AH AK AM AN AP AS AT AU AW AZ AÖ BA BB BC BE BF BH BI BK BL BM BN BO BS BT BZ BÖ CA CB CE CO CR CW
    DA DD DE DH DI DL DM DN DO DU DW DZ EA EB ED EE EF EG EH EI EL EM EN ER ES EU EW FB FD FF FG FI FL FN FO FR FS
    FT FW FZ FÜ GA GC GD GE GF GG GI GK GL GM GN GP GR GS GT GV GW GZ GÖ GÜ HA HB HC HD HE HF HG HH HI HK HL HM HN
    HO HP HR HS HU HV HX HY HZ IK IL IN IZ JE JL KA KB KC KE KF KG KH KI KK KL KM KN KO KR KS KT KU KW KY LA LB LC
    LD LF LG LH LI LL LM LN LP LR LU LÖ MA MB MC MD ME MG MH MI MK ML MM MN MO MQ MR MS MW MY MZ MÜ NB ND NE NF NH
    NI NK NM NP NR NT NU NW NY NZ NÖ OA OB OC OD OE OF OG OH OK OL OP OS OZ PA PB PE PF PI PL PM PN PR PS PW PZ RA
    RC RD RE RG RH RI RL RM RN RO RP RS RT RU RV RW RZ SB SC SE SG SI SK SL SM SN SO SP SR ST SU SW SY SZ TE TF TG
    TO TP TR TS TT TÜ UE UH UL UM UN VB VG VK VR VS WA WB WE WF WI WK WL WM WN WO WR WS WT WW WZ WÜ ZE ZI ZP ZR ZW
    ZZ ÜB
    ABG ABI AIB AIC ALF ALZ ANA ANG ANK APD ARN ART ASL ASZ AUR AZE BAD BAR BBG BCH BED BER BGD BGL BID BIN BIR
    BIT BIW BKS BLB BLK BNA BOG BOH BOR BOT BRA BRB BRG BRK BRL BRV BSB BSK BTF BUL BÜD BÜR BÜS BÜZ CAS CHA CLP
    CLZ COC COE CUX DAH DAN DAU DBR DEG DEL DGF DIL DIN DIZ DKB DLG DON DUD DÜW EBE EBN EBS ECK EIC EIL EIN EIS
    EMD EMS ERB ERH ERK ERZ ESB ESW FDB FDS FEU FFB FKB FLÖ FOR FRG FRI FRW FTL FÜS GAN GAP GDB GEL GEO GER GHA
    GHC GLA GMN GNT GOA GOH GRA GRH GRI GRM GRZ GTH GUB GUN GVM HAB HAL HAM HAS HBN HBS HCH HDH HDL HEB HEF HEI
    HER HET HGN HGW HHM HIG HIP HMÜ HOG HOH HOL HOM HOR HOT HRO HSK HST HVL HWI HÖS IGB ILL JÜL KEH KEL KEM KIB
    KLE KLZ KRU KUS KYF KÖN KÖT KÖZ KÜN LAN LAU LBS LBZ LDK LDS LEO LER LEV LIB LIF LIP LOS LRO LSZ LUP LWL LÖB
    LÜN MAB MAI MAK MAL MED MEG MEI MEK MEL MER MET MGH MGN MHL MIL MKK MOD MOL MON MOS MSE MSH MSP MST MTK MTL
    MYK MZG MÜB MÜR NAB NAI NAU NDH NEA NEB NEC NEN NES NEW NMB NMS NOH NOL NOM NOR NVP NWM OAL OBB OBG OCH OHA
    OHV OHZ OPR OSL OVI OVL OVP PAF PAN PAR PCH PEG PIR PLÖ PRÜ QFT QLB RDG REG REH REI RID RIE ROD ROF ROK ROL
    ROS ROT ROW RSL RÜD RÜG SAB SAD SAN SAW SBG SBK SCZ SDH SDL SDT SEB SEE SEF SEL SFB SFT SGH SHA SHG SHK SHL
    SIG SIM SLE SLF SLK SLN SLS SLZ SLÜ SMÜ SOB SOG SOK SON SPB SPN SRB SRO STA STB STD STE STL SUL SWA SZB SÖM
    SÜW TBB TDO TET TIR TUT TÖL UEM UER UFF USI VAI VEC VER VIB VIE VIT VOH WAF WAK WAN WAR WAT WBS WDA WEL WEN
    WER WES WHV WIL WIS WIT WIZ WLG WMS WND WOB WOH WOL WOR WOS WRN WSF WST WSW WTL WTM WUG WUN WUR WZL WÜM ZEL
    ZIG ÖHR
""".split())


def _alternative(longueur):
    """Codes d'une longueur, regroupés par début commun pour garder une regex courte (A(?:[ABC]|…))."""
    codes = sorted(c for c in CODES if len(c) == longueur)
    if longueur == 1:
        return "[" + "".join(codes) + "]"
    groupes = {}
    for code in codes:
        groupes.setdefault(code[:-1], []).append(code[-1])
    return "(?:" + "|".join(debut + "[" + "".join(fins) + "]" for debut, fins in groupes.items()) + ")"


UN, DEUX, TROIS = (_alternative(n) for n in (1, 2, 3))
DISTRICT = f"(?:{TROIS}|{DEUX}|{UN})"
# District suivi directement de 1 ou 2 lettres puis d'un chiffre, quand une seule coupure est possible
DISTRICT_COLLE = "(" + "|".join((
    f"{TROIS}(?=[A-Z]{{2}} ?[1-9])",
    f"(?!{DEUX}[A-Z]{{2}} ?[1-9]){TROIS}(?=[A-Z] ?[1-9])",
    f"(?!{TROIS}[A-Z] ?[1-9]){DEUX}(?=[A-Z]{{2}} ?[1-9])",
    f"(?!{UN}[A-Z]{{2}} ?[1-9]){DEUX}(?=[A-Z] ?[1-9])",
    f"(?!{DEUX}[A-Z] ?[1-9]){UN}(?=[A-Z]{{2}} ?[1-9])",
    f"{UN}(?=[A-Z] ?[1-9])",
)) + ")"
