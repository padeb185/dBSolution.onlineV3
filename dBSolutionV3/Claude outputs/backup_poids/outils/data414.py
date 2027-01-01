LOT="Lot 414 (1er janv. 2027) : Citroen C3, Peugeot 308 et Rifter, Aston Martin Vantage F1"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_citroen_c3sc2_hdi70_l414",_a+"C3 HDi 70 Attraction 68 (70 dans la reference), 1398 cm3 1164"+_f,_u+"citroen/c3/2generation-facelift/235967/"),
("adac_peugeot_308t9_hdi92_l414",_a+"308 HDi 92 Access 92, 1560 cm3 1340"+_f,_u+"peugeot/308/2generation/238009/"),
("adac_peugeot_rifter2_bhdi130_l414",_a+"Rifter L1 1.5 BlueHDi 130 GT EAT8 130, 1499 cm3 1582 (L2 manuelle : 1627)"+_f,_u+"peugeot/rifter/1generation-facelift/333882/"),
("adac_aston_vantage_f1_l414",_a+"Vantage Coupe V8 F1 Edition Automatik 535, 3982 cm3 1685"+_f,_u+"aston-martin/vantage/2generation/320565/"),
]
K=[x[0] for x in S]
V={"Citroën":[("C3","SC","2","1.4 HDi 70",1164,K[0])],
"Peugeot":[("308","T9","1","1.6 e-HDi 92",1340,K[1]),("Rifter","K9","2","1.5 BlueHDi 130",1582,K[2])],
"Aston Martin":[("Vantage","VH5","1","Vantage F1 Edition 535",1685,K[3])]}
