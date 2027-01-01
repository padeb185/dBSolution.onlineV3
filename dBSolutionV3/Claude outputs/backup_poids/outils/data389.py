LOT="Lot 389 (1er janv. 2027) : Renault, Ford Bronco, Lada Kalina"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_renault_scenic2_dci150_l389",_a+"Scenic 2.0 dCi Exception 150, 5 places, 1995 cm3 1540"+_f,_u+"renault/scenic/ii/205928/"),
("adac_renault_laguna1_v6_l389",_a+"Laguna 3.0 V6 24V Concorde 190, 5 portes, 2946 cm3 1470"+_f,_u+"renault/laguna/i-facelift/986073/"),
("adac_renault_zoe_r240_l389",_a+"Zoe R240 (22 kWh) Life 88 1547"+_f,_u+"renault/zoe/1generation/231809/"),
("adac_renault_austral_140_l389",_a+"Austral Mild Hybrid 140 Equilibre, boite 6, 1332 cm3 1448"+_f,_u+"renault/austral/1generation/325914/"),
("adac_renault_arkana_140_l389",_a+"Arkana Mild Hybrid 140 Equilibre EDC, 1332 cm3 1411"+_f,_u+"renault/arkana/1generation/325569/"),
("adac_ford_bronco_335_l389",_a+"Bronco 2.7 EcoBoost Outer Banks 335, 5 portes, 2694 cm3 2289"+_f,_u+"ford/bronco/1generation/327479/"),
("adac_lada_kalina_98_l389",_a+"Kalina 1.6 16V Norma 98, 5 portes, 1596 cm3 1090"+_f,_u+"lada/kalina/1generation-facelift/255031/"),
]
K=[x[0] for x in S]
V={"Renault":[("Scénic","JM","1","2.0 dCi 150",1540,K[0]),("Laguna","B56","2","3.0 V6 190",1470,K[1]),("Zoe","X10","1","R240 88",1547,K[2]),("Austral","HCB","1","1.3 TCe mhev 140",1448,K[3]),("Arkana","LJL","1","1.3 TCe mhev 140",1411,K[4])],
"Ford":[("Bronco","U725","1","2.7 EcoBoost V6 335",2289,K[5])],
"Lada":[("Kalina","Kalina","1","1.6 16V 98",1090,K[6])]}
