LOT="Lot 372 (1er janv. 2027) : Porsche Panamera, Lamborghini Diablo"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_porsche_panamera_4sd_l372",_a+"Panamera 4S Diesel 422 PDK 2125"+_f,_u+"porsche/panamera/971/259159/"),
("adac_lamborghini_diablo_vt60_l372",_a+"Diablo VT 6.0 V12 550 1625 (probablement poids a sec)"+_f,_u+"lamborghini/diablo/1generation/101116/"),
]
K=[x[0] for x in S]
V={"Porsche":[("Panamera","971","1","Panamera 4S Diesel 422",2125,K[0])],
"Lamborghini":[("Diablo","Diablo","2","VT 6.0 V12 550",1625,K[1])]}
