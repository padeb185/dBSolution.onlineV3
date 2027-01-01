LOT="Lot 402 (1er janv. 2027) : Bugatti Chiron, VinFast VF 9, Maxus"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_bugatti_chiron_sport_l402",_a+"Chiron Sport 1500, 7993 cm3 2052"+_f,_u+"bugatti/chiron/1generation/293372/"),
("adac_bugatti_chiron_pursport_l402",_a+"Chiron Pur Sport 1500, 7993 cm3 2052"+_f,_u+"bugatti/chiron/1generation/310612/"),
("adac_vinfast_vf9_123_l402",_a+"VF 9 Eco (123 kWh) AWD 408 2911"+_f,_u+"vinfast/vf-9/1generation/326340/"),
("adac_maxus_t90ev_l402",_a+"T90 EV Elite 177, 89 kWh 2375"+_f,_u+"maxus/t90-ev/1generation/327575/"),
("adac_maxus_t60max_215_l402",_a+"T60 MAX 2.0 Diesel Luxury 4WD 215, 1996 cm3 2275"+_f,_u+"maxus/t60-max/1generation/338682/"),
("adac_maxus_eterron9_l402",_a+"eTERRON 9 Luxury 4WD 442, 102,2 kWh 2925"+_f,_u+"maxus/eterron-9/1generation/338039/"),
("adac_maxus_edeliver3_50_l402",_a+"eDeliver 3 fourgon L1 (50 kWh) 122 1695"+_f,_u+"maxus/deliver-3/1generation/324017/"),
("adac_maxus_deliver7_l402",_a+"Deliver 7 fourgon L2 2.0 Diesel 148 (150 dans la reference), 1996 cm3 2360"+_f,_u+"maxus/deliver-7/1generation/338683/"),
("adac_maxus_deliver9_150_l402",_a+"Deliver 9 fourgon L3H2 2.0 Diesel traction 148 (150 dans la reference), 1996 cm3 2360"+_f,_u+"maxus/deliver-9/1generation/327355/"),
("adac_maxus_deliver9_163_l402",_a+"Deliver 9 fourgon L3H2 2.0 Diesel propulsion 161 (163 dans la reference), 1996 cm3 2435"+_f,_u+"maxus/deliver-9/1generation/324029/"),
]
K=[x[0] for x in S]
V={"Bugatti":[("Chiron","Chiron","1","Chiron Sport 1500",2052,K[0]),("Chiron","Chiron","1","Chiron Pur Sport 1500",2052,K[1])],
"VinFast":[("VF 9","VF 9","1","AWD Électrique 123 kWh 408",2911,K[2])],
"Maxus":[("T90 EV","T90","1","Électrique 177",2375,K[3]),("T60 Max","T60","1","2.0 D Biturbo 4x4 215",2275,K[4]),("eTerron 9","eTerron 9","1","Électrique AWD 442",2925,K[5]),("eDeliver 3","EV30","1","Électrique 50 kWh 122",1695,K[6]),("Deliver 7","Deliver 7","1","2.0 D 150",2360,K[7]),("Deliver 9","V90","1","2.0 D 150",2360,K[8]),("Deliver 9","V90","1","2.0 D 163",2435,K[9])]}
