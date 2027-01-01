LOT="Lot 379 (1er janv. 2027) : Alpina B6 F12, B7 G11, B10 V8, B12, Roadster S"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_n=" (peut-etre sans conducteur)"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/"
_7=_u+"b7-b11-b12-7er-reihe/"
S=[
("adac_alpina_b6_f12_540_l379",_a+"B6 Bi-Turbo coupe 540 1940"+_f,_u+"b6-6er-reihe/f06-f12-f13/231196/"),
("adac_alpina_b6_f12_600_l379",_a+"B6 Bi-Turbo coupe 600 1940"+_f,_u+"b6-6er-reihe/f06-f12-f13-facelift/269205/"),
("adac_alpina_b12_57_l379",_a+"B12 5.7, chassis court, 388 ch a l ADAC (387 au referentiel) 1960"+_f,_7+"e38/283101/"),
("adac_alpina_b12_60_l379",_a+"B12 6.0 430, chassis court 2010"+_f,_7+"e38/990776/"),
("adac_alpina_b7_g12_l379",_a+"B7 Bi-Turbo 608 Allrad, chassis long (seul liste par l ADAC) 2110"+_f,_7+"g12/253987/"),
("adac_alpina_b10_v8_l379",_a+"B10 V8 340 berline Switch-Tronic 1660"+_n+_f,_u+"b5-b7-b9-b10-d5-d10-5er-reihe/e39/283082/"),
("adac_alpina_roadster_s_l379",_a+"Roadster S (Z4 E85) 300, boite manuelle 6 1320"+_n+_f,_u+"roadster-s-z4/e85/997824/"),
]
K=[x[0] for x in S]
V={"Alpina":[("B6","F12","1","B6 BiTurbo 540",1940,K[0]),("B6","F12","1","B6 BiTurbo 600",1940,K[1]),("B12","E38","1","B12 5.7 387",1960,K[2]),("B12","E38","1","B12 6.0 430",2010,K[3]),("B7","G11","1","B7 BiTurbo 608",2110,K[4]),("B10","E39","1","B10 V8 4.6 340",1660,K[5]),("Roadster S","E85 Z4","1","Roadster S 3.4 300",1320,K[6])]}
