LOT="Lot 426 (1er janv. 2027) : Great Wall Ora et Wey, Haval"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/gwm/"
S=[
("adac_gwm_ora03_48_l426",_a+"ORA 03 (48 kWh) 300 171, 47,8 kWh brut 1615"+_f,_u+"ora-03/1generation/330774/"),
("adac_gwm_ora03_63_l426",_a+"ORA 03 (63 kWh) 400 Pro 171, 63,1 kWh brut 1615"+_f,_u+"ora-03/1generation/330776/"),
("adac_gwm_ora07_gt_l426",_a+"ORA 07 GT AWD 408, 83,5 kWh net 2210"+_f,_u+"ora-07/1generation/335762/"),
("adac_gwm_wey05_l426",_a+"WEY 05 2.0 PHEV Premium AWD 476, 1998 cm3 (1.5 dans la reference, a verifier) 2410"+_f,_u+"wey-05/1generation/330779/"),
("adac_haval_h6_243_l426",_a+"HAVAL H6 1.5 HEV Premium DHT 243, 1499 cm3 1765"+_f,_u+"haval-h6/1generation/347927/"),
("adac_haval_jolionpro_177_l426",_a+"HAVAL Jolion Pro 1.5 Turbo Premium DCT 177, 1499 cm3 1595"+_f,_u+"haval-jolion-pro/1generation/349397/"),
]
K=[x[0] for x in S]
V={"Great Wall":[("Ora 03","Funky Cat","1","Électrique 48 kWh 171",1615,K[0]),("Ora 03","Funky Cat","1","Électrique 63 kWh 171",1615,K[1]),("Ora 07","Lightning Cat","1","GT AWD Électrique 83 kWh 408",2210,K[2]),("Wey 05","Coffee 01","1","Plug-in Hybrid 1.5 476",2410,K[3])],
"Haval":[("H6","H6 (3e gén.)","1","Hybrid 1.5 Turbo 243",1765,K[4]),("Jolion Pro","Jolion Pro","1","1.5 Turbo 177",1595,K[5])]}
