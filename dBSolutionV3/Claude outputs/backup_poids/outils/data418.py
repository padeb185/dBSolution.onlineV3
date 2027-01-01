LOT="Lot 418 (1er janv. 2027) : Mercedes Classe G, VW Passat, Opel Astra, BMW E39"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
_p=" (peut-etre sans conducteur)"
S=[
("adac_vw_passatb8f_240_l418",_a+"Passat 2.0 TDI SCR Elegance 4MOTION DSG 240, 1968 cm3 1730"+_f,_u+"vw/passat/b8-facelift/300371/"),
("adac_mercedes_g463f4_350_l418",_a+"G 350 BlueTEC Station-Wagen lang 211, 2987 cm3 2570"+_f,_u+"mercedes-benz/g-klasse/463-facelift-4/232075/"),
("adac_mercedes_g463f4_500_l418",_a+"G 500 Station-Wagen lang 387 (388 dans la reference), 5461 cm3 2530"+_f,_u+"mercedes-benz/g-klasse/463-facelift-4/232074/"),
("adac_mercedes_g463f5_500_l418",_a+"G 500 Station-Wagen lang 422 (421 dans la reference), 3982 cm3 2595"+_f,_u+"mercedes-benz/g-klasse/463-facelift-5/248616/"),
("adac_opel_astralf_15d_l418",_a+"Astra 1.5 Diesel Start Automatik 130, 1498 cm3 1438"+_f,_u+"opel/astra/l-facelift/353144/"),
("adac_bmw_e39_535i235_l418",_a+"535i Automatic 235, 3498 cm3 (03/96 - 09/98) 1540"+_p+_f,_u+"bmw/5er-reihe/e39/964696/"),
]
K=[x[0] for x in S]
V={"Volkswagen":[("Passat","B8","2","2.0 TDI 240",1730,K[0])],
"Mercedes-Benz":[("Classe G","W463","3","G 350 BlueTEC 211",2570,K[1]),("Classe G","W463","3","G 500 388",2530,K[2]),("Classe G","W463","3","G 500 421",2595,K[3])],
"Opel":[("Astra","Astra L","2","1.5 D 130",1438,K[4])],
"BMW":[("Série 5","E39","1","535i 235",1540,K[5])]}
