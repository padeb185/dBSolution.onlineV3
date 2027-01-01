LOT="Lot 393 (1er janv. 2027) : Hyundai Lantra Ioniq 6, Volvo C40"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_hyundai_lantra_16_l393",_a+"Lantra 1.6 GLS 116 (114 dans la reference), 4 portes, 1599 cm3 1242"+_f,_u+"hyundai/lantra/2generation-facelift/983895/"),
("adac_hyundai_lantra_20_l393",_a+"Lantra 2.0 GLS 139, 4 portes, 1975 cm3 1247"+_f,_u+"hyundai/lantra/2generation-facelift/985161/"),
("adac_hyundai_ioniq6_325_l393",_a+"IONIQ 6 (84 kWh) N Line Allrad 325 2134"+_f,_u+"hyundai/ioniq-6/1generation-facelift/348387/"),
("adac_volvo_c40_408_l393",_a+"C40 Recharge Twin Motor Core 408, 78 kWh 2207"+_f,_u+"volvo/c40/1generation/323953/"),
]
K=[x[0] for x in S]
V={"Hyundai":[("Lantra","J2","1","1.6 114",1242,K[0]),("Lantra","J2","1","2.0 139",1247,K[1]),("Ioniq 6","CE","2","Long Range AWD 325",2134,K[2])],
"Volvo":[("EC40","CMA","1","Recharge Twin 408",2207,K[3])]}
