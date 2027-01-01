LOT="Lot 339 (1er janv. 2027) : Mercedes Classe E et C, Jeep Renegade, Mini R50, Subaru Impreza"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_mercedes_w212_e500_408_l339",_a+"E 500 BlueEFFICIENCY Elegance berline propulsion 408 1940"+_f,_u+"mercedes-benz/e-klasse/207-212/229467/"),
("adac_mercedes_w205_c400_l339",_a+"C 400 Avantgarde 4MATIC berline 333 1645"+_f,_u+"mercedes-benz/c-klasse/205/243333/"),
("adac_mercedes_w205_c300h_l339",_a+"C 300 h berline (170 kW, 231 PS cumules) 1715"+_f,_u+"mercedes-benz/c-klasse/205/246025/"),
("adac_jeep_renegade_16_l339",_a+"Renegade 1.6 E-torQ 110 Sport, traction, boite 5 1395"+_f,_u+"jeep/renegade/bu/242205/"),
("adac_jeep_renegade_20_140_l339",_a+"Renegade 2.0 MultiJet 140 Longitude Active Drive, boite 6 1505"+_f,_u+"jeep/renegade/bu/242208/"),
("adac_jeep_renegade_20_170_l339",_a+"Renegade 2.0 MultiJet 170 Trailhawk Active Drive Low, automatique 1610"+_f,_u+"jeep/renegade/bu/242210/"),
("adac_mini_r50_oned75_l339",_a+"Mini 3 portes One D 55 kW 75 PS, boite 6 1175"+_f,_u+"mini/mini/r50-r53-r52/995545/"),
("adac_mini_r50_oned88_l339",_a+"Mini 3 portes One D 65 kW 88 PS, boite 6 1175"+_f,_u+"mini/mini/r50-r53-r52/203532/"),
("adac_subaru_impreza4_16_l339",_a+"Impreza 1.6i 114 Comfort, 4 roues motrices, boite 5 1395"+_f,_u+"subaru/impreza/iv/235627/"),
]
K=[x[0] for x in S]
V={"Mercedes-Benz":[("Classe E","W212","1","E 500 408",1940,K[0]),("Classe C","W205","1","C 400 333",1645,K[1]),("Classe C","W205","1","C 300 h 231",1715,K[2])],
"Jeep":[("Renegade","BU","1","1.6 E-Torq 110",1395,K[3]),("Renegade","BU","1","2.0 Multijet 4x4 140",1505,K[4]),("Renegade","BU","1","2.0 Multijet 4x4 170",1610,K[5])],
"Mini":[("Cooper","R50","1","One D 1.4 75",1175,K[6]),("Cooper","R50","2","One D 1.4 88",1175,K[7])],
"Subaru":[("Impreza","GJ","1","1.6 114",1395,K[8])]}
