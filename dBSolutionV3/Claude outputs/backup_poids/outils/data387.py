LOT="Lot 387 (1er janv. 2027) : Ford Escort Fiesta Ranger, Audi R8"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_ford_escort_16_l387",_a+"Escort 1.6 16V Classic 90, 1597 cm3, 5 portes 1176"+_f,_u+"ford/escort/v-facelift-2/988173/"),
("adac_ford_escort_18td_l387",_a+"Escort 1.8 TD Classic 90, 1753 cm3, 5 portes 1227"+_f,_u+"ford/escort/v-facelift-2/988176/"),
("adac_ford_ranger4_205_l387",_a+"Ranger cabine allongee 2.0 EcoBlue Tremor 205 automatique, 1996 cm3 2405"+_f,_u+"ford/ranger/4generation/327682/"),
("adac_ford_ranger4_240_l387",_a+"Ranger cabine allongee 3.0 EcoBlue XLT 240 automatique, 2993 cm3 2405"+_f,_u+"ford/ranger/4generation/347930/"),
("adac_ford_ranger4_phev_l387",_a+"Ranger double cabine 2.3 EcoBoost PHEV XLT 281 automatique 2511"+_f,_u+"ford/ranger/4generation/339391/"),
("adac_audi_r8_rwd570_l387",_a+"R8 coupe V10 performance RWD 570 1665"+_f,_u+"audi/r8/4s-facelift/321891/"),
("adac_audi_r8_gt620_l387",_a+"R8 coupe V10 GT RWD 620 1645"+_f,_u+"audi/r8/4s-facelift/326310/"),
("adac_ford_fiesta99_125_l387",_a+"Fiesta 1.25 16V Trend 75 3 portes, 1242 cm3 1015"+_f,_u+"ford/fiesta/v/990227/"),
("adac_ford_fiesta99_16_l387",_a+"Fiesta 1.6 16V Sport 103 3 portes, 1596 cm3 1029"+_f,_u+"ford/fiesta/v/990490/"),
]
K=[x[0] for x in S]
V={"Ford":[("Escort","CE14","2","1.6 16V 90",1176,K[0]),("Escort","CE14","2","1.8 TD 90",1227,K[1]),("Ranger","P703","1","2.0 EcoBlue Bi-Turbo 205",2405,K[2]),("Ranger","P703","1","3.0 V6 EcoBlue 240",2405,K[3]),("Ranger","P703","1","PHEV 2.3 EcoBoost 281",2511,K[4]),("Fiesta","Mk4","1","1.25 16V 75",1015,K[7]),("Fiesta","Mk4","1","1.6 16V 103",1029,K[8])],
"Audi":[("R8","4S","1","V10 performance RWD 570",1665,K[5]),("R8","4S","1","GT 620",1645,K[6])]}
