LOT="Lot 335 (1er janv. 2027) : Renault Fluence, Latitude, Peugeot 4008, Citroen C4"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_renault_fluence_16_l335",_a+"Fluence 1.6 16V 110 Expression, boite 5 1265 (auto-data.net 1225)"+_f,_u+"renault/fluence/1generation/224354/"),
("adac_renault_fluence_20_l335",_a+"Fluence 2.0 16V 140 Dynamique, boite 6 1280"+_f,_u+"renault/fluence/1generation/224359/"),
("adac_renault_fluence_dci90_l335",_a+"Fluence dCi 90 FAP Expression, boite 5 1280"+_f,_u+"renault/fluence/1generation/224361/"),
("adac_renault_fluence_dci110_l335",_a+"Fluence dCi 110 FAP Sportway 81 kW, boite 6 1360"+_f,_u+"renault/fluence/1generation/232872/"),
("adac_peugeot_4008_115_l335",_a+"4008 HDi FAP 115 Allure 4WD, boite 6 1500"+_f,_u+"peugeot/4008/1generation/232562/"),
("adac_peugeot_4008_150_l335",_a+"4008 HDi FAP 150 Allure 4WD, boite 6 1570"+_f,_u+"peugeot/4008/1generation/232563/"),
("adac_citroen_c4l2_thp140_l335",_a+"C4 THP 140 Exclusive 5 portes, boite automatique 4 1365"+_f,_u+"citroen/c4/1generation-facelift/215080/"),
("adac_renault_latitude_dci175_l335",_a+"Latitude dCi 175 FAP Initiale (127 kW, 173 PS), boite automatique 1695"+_f,_u+"renault/latitude/1generation/226301/"),
]
K=[x[0] for x in S]
V={"Renault":[("Fluence","L38","1","1.6 16v 110",1265,K[0]),("Fluence","L38","1","2.0 16v 140",1280,K[1]),("Fluence","L38","1","1.5 dCi 90",1280,K[2]),("Fluence","L38","1","1.5 dCi 110",1360,K[3]),("Latitude","L70","1","2.0 dCi 175",1695,K[7])],
"Peugeot":[("4008","4008","1","1.6 HDi 115",1500,K[4]),("4008","4008","1","1.8 HDi 150",1570,K[5])],
"Citroën":[("C4","L","2","1.6 THP 140",1365,K[6])]}
