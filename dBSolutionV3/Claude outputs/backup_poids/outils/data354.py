LOT="Lot 354 (1er janv. 2027) : Toyota Verso-S Urban Cruiser, Fiat Sedici, Mitsubishi L200, Jaguar XJ"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_toyota_versos_d4d90_l354",_a+"Verso-S 1.4 D-4D 90, boite manuelle 6 1210"+_f,_u+"toyota/verso-s/xp12/226892/"),
("adac_toyota_urbancruiser_d4d_l354",_a+"Urban Cruiser 1.4 D-4D 90 4x4, boite manuelle 6 1315"+_f,_u+"toyota/urban-cruiser/xp11/226003/"),
("adac_fiat_sedici_20mjt_l354",_a+"Sedici 2.0 Multijet 135 Emotion 4x2, boite manuelle 6 1360"+_f,_u+"fiat/sedici/fy-facelift/220152/"),
("adac_mitsubishi_l200kb_136_l354",_a+"L200 Single Cab 2.5 DI-D 136 Inform 4WD, boite manuelle 5 1845"+_f,_u+"mitsubishi/l200/2generation/205263/"),
("adac_mitsubishi_l200kb_178_l354",_a+"L200 Club Cab 2.5 DI-D+ 178 Intense 4WD, boite manuelle 5 1890"+_f,_u+"mitsubishi/l200/2generation-facelift/222386/"),
("adac_jaguar_xjp2_v6sc_l354",_a+"XJ 3.0 V6 Kompressor 340 Premium Luxury AWD, boite automatique 8 1865"+_f,_u+"jaguar/xj/x351-facelift/249038/"),
]
K=[x[0] for x in S]
V={"Toyota":[("Verso-S","P120","1","1.4 D-4D 90",1210,K[0]),("Urban Cruiser","XP110","1","1.4 D-4D AWD 90",1315,K[1])],
"Fiat":[("Sedici","FY","1","2.0 Multijet 135",1360,K[2])],
"Mitsubishi":[("L200","KB","1","2.5 DI-D 136",1845,K[3]),("L200","KB","1","2.5 DI-D 178",1890,K[4])],
"Jaguar":[("XJ","X351","2","3.0 V6 SC 340",1865,K[5])]}
