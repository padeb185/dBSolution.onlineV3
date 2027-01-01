LOT="Lot 401 (1er janv. 2027) : VinFast, Maxus, Bugatti Chiron, Fiat Idea"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_vinfast_vf6_eco_l401",_a+"VF 6 Eco FWD 177, 59,6 kWh 1970"+_f,_u+"vinfast/vf-6/1generation/327301/"),
("adac_vinfast_vf6_plus_l401",_a+"VF 6 Plus FWD 204, 59,6 kWh 2035"+_f,_u+"vinfast/vf-6/1generation/327304/"),
("adac_vinfast_vf8_eco88_l401",_a+"VF 8 Eco (87,7 kWh) AWD 353 (354 dans la reference) 2455"+_f,_u+"vinfast/vf-8/1generation/326336/"),
("adac_maxus_euniq6_l401",_a+"Euniq 6 Limited 177, 70 kWh 1960"+_f,_u+"maxus/euniq-6/1generation/332240/"),
("adac_maxus_mifa9_l401",_a+"Mifa 9 Elite 245, 90 kWh, 7 places 2385"+_f,_u+"maxus/mifa-9/1generation/326860/"),
("adac_bugatti_chiron_l401",_a+"Chiron 1500, 7993 cm3 2070"+_f,_u+"bugatti/chiron/1generation/260893/"),
("adac_fiat_idea_12_l401",_a+"Idea 1.2 16V Active 80, 1242 cm3 1230"+_f,_u+"fiat/idea/350/997213/"),
]
K=[x[0] for x in S]
V={"VinFast":[("VF 6","VF 6","1","Eco Électrique 177",1970,K[0]),("VF 6","VF 6","1","Plus Électrique 204",2035,K[1]),("VF 8","VF 8","1","Eco AWD Électrique 88 kWh 354",2455,K[2])],
"Maxus":[("Euniq 6","Euniq 6","1","Électrique 177",1960,K[3]),("MIFA 9","MIFA 9","1","Électrique 245",2385,K[4])],
"Bugatti":[("Chiron","Chiron","1","Chiron 1500",2070,K[5])],
"Fiat":[("Idea","350","1","1.2 16V 80",1230,K[6])]}
