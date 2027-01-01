LOT="Lot 413 (1er janv. 2027) : Citroen C4 Picasso, Peugeot 406"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_citroen_c4picasso1_163_l413",_a+"C4 Picasso HDi 165 FAP Exclusive Automatik 163, 1997 cm3 (10/10 - 06/13) 1753"+_f,_u+"citroen/c4-picasso/1generation/225816/"),
("adac_citroen_c4picasso2f_100_l413",_a+"C4 Picasso BlueHDi 100 Live 99 (100 dans la reference), 1560 cm3 1371"+_f,_u+"citroen/c4-picasso/2generation-facelift/261482/"),
("adac_peugeot_406_v6210_l413",_a+"406 V6 210 Sport 207 (210 dans la reference), 2946 cm3 1530"+_f,_u+"peugeot/406/1generation-facelift/992117/"),
]
K=[x[0] for x in S]
V={"Citroën":[("C4 Picasso","U","2","2.0 HDi 163",1753,K[0]),("C4 Picasso","B78","2","1.6 BlueHDi 100",1371,K[1])],
"Peugeot":[("406","D8","2","3.0 V6 210",1530,K[2])]}
