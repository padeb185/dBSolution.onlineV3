LOT="Lot 371 (1er janv. 2027) : McLaren, Lamborghini"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_n=" (probablement sans conducteur)"
_s=" (probablement poids a sec)"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_mclaren_12c_625_l371",_a+"12C 625 1434"+_n+_f,_u+"mclaren/super-series/1generation/260904/"),
("adac_mclaren_senna_l371",_a+"Senna 800 1384"+_n+_f,_u+"mclaren/ultimate-series/3generation/287891/"),
("adac_mclaren_p1_l371",_a+"P1 916 1480"+_n+_f,_u+"mclaren/ultimate-series/2generation/260902/"),
("adac_mclaren_w1_l371",_a+"W1 1275 1399"+_s+_f,_u+"mclaren/ultimate-series/4generation/337087/"),
("adac_lamborghini_lp610_l371",_a+"Huracan LP610-4 coupe 1422"+_s+_f,_u+"lamborghini/huracan/1generation/239729/"),
("adac_lamborghini_revuelto_l371",_a+"Revuelto 1015 1847"+_f,_u+"lamborghini/revuelto/1generation/327681/"),
("adac_lamborghini_temerario_l371",_a+"Temerario 920 1765"+_f,_u+"lamborghini/temerario/1generation/336769/"),
]
K=[x[0] for x in S]
V={"McLaren":[("MP4-12C","P11","1","3.8 V8 Biturbo 625",1434,K[0]),("Senna","P15","1","4.0 V8 Biturbo 800",1384,K[1]),("P1","P12","1","3.8 V8 Biturbo Hybride 916",1480,K[2]),("W1","P18","1","4.0 V8 Biturbo Hybride 1275",1399,K[3])],
"Lamborghini":[("Huracán","LB724","1","LP610-4 5.2 V10 610",1422,K[4]),("Revuelto","LB744","1","6.5 V12 HPEV 1015",1847,K[5]),("Temerario","LB634","1","4.0 V8 Biturbo HPEV 920",1765,K[6])]}
