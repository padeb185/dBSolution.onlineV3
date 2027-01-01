LOT="Lot 378 (1er janv. 2027) : Alpina B5 S, B6, B7, B8, B10"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_n=" (peut-etre sans conducteur)"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/"
_5=_u+"b5-b7-b9-b10-d5-d10-5er-reihe/"
_7=_u+"b7-b11-b12-7er-reihe/"
S=[
("adac_alpina_b8_g16_l378",_a+"B8 Gran Coupe 621 Allrad 2175"+_f,_u+"b8-b12-8er-reihe/g16/320050/"),
("adac_alpina_b10_33_l378",_a+"B10 3.3 280 berline Switch-Tronic 1570"+_n+_f,_5+"e39-facelift/102690/"),
("adac_alpina_b10_v8s_l378",_a+"B10 V8S 375 berline Switch-Tronic 1690"+_n+_f,_5+"e39-facelift/109804/"),
("adac_alpina_b5s_e60_l378",_a+"B5 S 530 berline 1795"+_f,_5+"e60-e61-facelift/213705/"),
("adac_alpina_b6_e63_l378",_a+"B6 coupe 500 1795"+_f,_u+"b6-6er-reihe/e63-e64/204723/"),
("adac_alpina_b6s_e63_l378",_a+"B6 S coupe 530 1795"+_f,_u+"b6-6er-reihe/e63-e64-facelift/213707/"),
("adac_alpina_b7_f01_507_l378",_a+"B7 Bi-Turbo 507, chassis court, propulsion 2115"+_f,_7+"f01-f02/217798/"),
("adac_alpina_b7_f01_540_l378",_a+"B7 Bi-Turbo 540, chassis court, propulsion 2115"+_f,_7+"f01-f02-facelift/233707/"),
("adac_alpina_b7_e65_l378",_a+"B7 500, chassis court 1950"+_f,_7+"e65-e66/997822/"),
]
K=[x[0] for x in S]
V={"Alpina":[("B8 Gran Coupé","G16","1","B8 621",2175,K[0]),("B10","E39","1","B10 3.3 280",1570,K[1]),("B10","E39","1","B10 V8 S 4.8 375",1690,K[2]),("B5","E60","1","B5 S 4.4 Compresseur 530",1795,K[3]),("B6","E63","1","B6 4.4 Compresseur 500",1795,K[4]),("B6","E63","1","B6 S 4.4 Compresseur 530",1795,K[5]),("B7","F01","1","B7 BiTurbo 507",2115,K[6]),("B7","F01","1","B7 BiTurbo 540",2115,K[7]),("B7","E65","1","B7 4.4 Compresseur 500",1950,K[8])]}
