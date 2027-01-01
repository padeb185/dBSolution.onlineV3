LOT="Lot 355 (1er janv. 2027) : Toyota Hilux, Mitsubishi L200 K30/K60, Subaru BRZ"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_toyota_hilux_n140_102_l355",_a+"Hilux Xtra Cab 2.5 D-4D 102 4x4, boite manuelle 5 1755"+_f,_u+"toyota/hilux/rzn-facelift/108577/"),
("adac_toyota_hilux_an10_102_l355",_a+"Hilux Single Cab 2.5 D-4D 102 Heavy Duty 4x2, boite manuelle 5 1615"+_f,_u+"toyota/hilux/n25/204526/"),
("adac_toyota_hilux_an10_120_l355",_a+"Hilux Single Cab 2.5 D-4D 120 4x2, boite manuelle 5 1670"+_f,_u+"toyota/hilux/n25-facelift/216660/"),
("adac_toyota_hilux_an120_mhev_l355",_a+"Hilux Double Cab 2.8 D-Mildhybrid 204 Comfort 4x4, boite automatique 6 2295"+_f,_u+"toyota/hilux/an1p-facelift/337882/"),
("adac_toyota_hilux_an220_mhev_l355",_a+"Hilux Double Cab 2.8 D-Mildhybrid 204 Duty 4x4, boite automatique 6 2250"+_f,_u+"toyota/hilux/an2p/351004/"),
("adac_mitsubishi_l200k_99_l355",_a+"L200 Club Cab 2.5 TD Magnum (73 kW, 100 ch chez ADAC, 99 au referentiel), boite manuelle 5 1795"+_f,_u+"mitsubishi/l200/1generation/990122/"),
("adac_mitsubishi_l200k_115_l355",_a+"L200 double cabine 2.5 TD 115 Invite, boite manuelle 5 1820"+_f,_u+"mitsubishi/l200/1generation/201914/"),
("adac_subaru_brz2_l355",_a+"BRZ 2.4 Sport (172 kW, 235 ch chez ADAC, 234 au referentiel), boite manuelle 6 1275"+_f,_u+"subaru/brz/2generation/327356/"),
]
K=[x[0] for x in S]
V={"Toyota":[("Hilux","N140","1","2.5 D-4D 102",1755,K[0]),("Hilux","AN10","1","2.5 D-4D 102",1615,K[1]),("Hilux","AN10","1","2.5 D-4D 120",1670,K[2]),("Hilux","AN120","2","2.8 D-4D Hybrid 48V 204",2295,K[3]),("Hilux","AN220","1","2.8 D-4D Hybrid 48V 204",2250,K[4])],
"Mitsubishi":[("L200","K30/K60","1","2.5 TD 99",1795,K[5]),("L200","K30/K60","1","2.5 TD 115",1820,K[6])],
"Subaru":[("BRZ","ZD8","1","2.4 234",1275,K[7])]}
