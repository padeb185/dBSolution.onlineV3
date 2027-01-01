LOT="Lot 390 (1er janv. 2027) : Ford GT Fiesta, Lada 110 Samara"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_ford_gt2_656_l390",_a+"GT 656, 3497 cm3 1465 (peut-etre sans conducteur)"+_f,_u+"ford/gt/ii/266340/"),
("adac_ford_gt1_550_l390",_a+"GT 550, 5409 cm3 1581 (peut-etre sans conducteur)"+_f,_u+"ford/gt/i/260469/"),
("adac_ford_fiesta7_tdci70_l390",_a+"Fiesta 1.4 TDCi Ambiente 70, 3 portes, 1399 cm3 1100"+_f,_u+"ford/fiesta/vii/228438/"),
("adac_lada_110_16v_l390",_a+"110 1.6 16V 89, 4 portes, 1596 cm3 1115"+_f,_u+"lada/110-111-112/1generation/206609/"),
("adac_lada_samara3_13_l390",_a+"Samara 1.3 Plus 65, 3 portes, 1288 cm3 925 (peut-etre sans conducteur)"+_f,_u+"lada/samara/1generation/299072/"),
]
K=[x[0] for x in S]
V={"Ford":[("GT","2017","1","GT 3.5 EcoBoost V6 656",1465,K[0]),("GT","2005","1","GT 5.4 V8 550",1581,K[1]),("Fiesta","Mk6","1","1.4 TDCi 70",1100,K[2])],
"Lada":[("Lada 110","2110","1","1.6 16V 89",1115,K[3]),("Samara 3 portes","2108","1","1.3 65",925,K[4])]}
