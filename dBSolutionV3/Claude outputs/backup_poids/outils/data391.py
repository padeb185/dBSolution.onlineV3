LOT="Lot 391 (1er janv. 2027) : Lada Samara, Kia, Mazda"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_lada_samara5_13_l391",_a+"Samara 1.3 Optima 65, 5 portes, 1288 cm3 925 (peut-etre sans conducteur)"+_f,_u+"lada/samara/1generation/299059/"),
("adac_kia_xceed2_160_l391",_a+"XCeed 1.5 T-GDI Vision 160, boite 6, 1482 cm3 1370 (fiche sans mention du 48V)"+_f,_u+"kia/xceed/cd-facelift/325939/"),
("adac_kia_stonic3_100_l391",_a+"Stonic 1.0 T-GDI 100 Core, boite 6, 998 cm3 1205"+_f,_u+"kia/stonic/yb-facelift/345051/"),
("adac_kia_sorentomq4_202_l391",_a+"Sorento 2.2 CRDi Edition 7 2WD DCT8 202, 5 places, 2151 cm3 1790"+_f,_u+"kia/sorento/mq4/314174/"),
("adac_mazda_323bj_14_l391",_a+"323F 1.4 Exclusive 73, 5 portes, 1324 cm3 1145"+_f,_u+"mazda/323/bj/988029/"),
("adac_mazda_121_125_l391",_a+"121 1.25i 16V Sportive 75, 3 portes, 1242 cm3 940 (peut-etre sans conducteur)"+_f,_u+"mazda/121/sm-facelift/263646/"),
]
K=[x[0] for x in S]
V={"Lada":[("Samara 5 portes","2109","1","1.3 65",925,K[0])],
"Kia":[("XCeed","CD CUV","2","1.5 T-GDi 48V 160",1370,K[1]),("Stonic","YB CUV","3","1.0 T-GDi 100",1205,K[2]),("Sorento","MQ4","1","2.2 CRDi 202",1790,K[3])],
"Mazda":[("Mazda 323","BJ","1","1.4 73",1145,K[4]),("Mazda 121","JASM","1","1.25 75",940,K[5])]}
