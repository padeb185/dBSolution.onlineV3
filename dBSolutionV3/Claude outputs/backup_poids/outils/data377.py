LOT="Lot 377 (1er janv. 2027) : Alpina B4, XB7, XD3, XD4"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/"
S=[
("adac_alpina_b4gt_g26_l377",_a+"B4 GT Gran Coupe 529 Allrad 1965"+_f,_u+"b4-d4-4er-reihe/g26-facelift/335739/"),
("adac_alpina_b4_g26_l377",_a+"B4 Gran Coupe 495 Allrad 1965"+_f,_u+"b4-d4-4er-reihe/g26/324099/"),
("adac_alpina_b4s_f32_l377",_a+"B4 S Bi-Turbo coupe 440, propulsion 1690"+_f,_u+"b4-d4-4er-reihe/f32-f33-facelift/269200/"),
("adac_alpina_b4_f32_l377",_a+"B4 Bi-Turbo coupe 410, propulsion 1690"+_f,_u+"b4-d4-4er-reihe/f32-f33/239317/"),
("adac_alpina_xb7_g07_l377",_a+"XB7 621 2655"+_f,_u+"xb7/g07/312341/"),
("adac_alpina_xd3_g01_l377",_a+"XD3 388 1970"+_f,_u+"xd3/g01/292856/"),
("adac_alpina_xd4_g02_l377",_a+"XD4 388 1970"+_f,_u+"xd4/g02/292857/"),
]
K=[x[0] for x in S]
V={"Alpina":[("B4 Gran Coupé","G26","1","B4 GT 529",1965,K[0]),("B4 Gran Coupé","G26","1","B4 495",1965,K[1]),("B4","F32","1","B4 S BiTurbo 440",1690,K[2]),("B4","F32","1","B4 BiTurbo 410",1690,K[3]),("XB7","G07","1","XB7 621",2655,K[4]),("XD3","G01","1","XD3 BiTurbo 388",1970,K[5]),("XD4","G02","1","XD4 BiTurbo 388",1970,K[6])]}
