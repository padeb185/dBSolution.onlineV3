LOT="Lot 409 (1er janv. 2027) : Daewoo Lanos, Daihatsu Applause, Fiat 600, Skoda Peaq"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
_p=" (peut-etre sans conducteur)"
S=[
("adac_daewoo_lanos_14_l409",_a+"Lanos 1.4 SE 75, 3 portes, 1349 cm3 1005"+_f,_u+"daewoo/lanos/1generation/985085/"),
("adac_daihatsu_applause_91_l409",_a+"Applause 1.6 16V L 91 (90 dans la reference, 06/91 - 09/92), 1590 cm3 920"+_p+_f,_u+"daihatsu/applause/1generation/286287/"),
("adac_fiat_600_12t_l409",_a+"600 1.2 Turbo 74 Pop 100, boite manuelle, 1199 cm3 1265"+_f,_u+"fiat/600/365/350386/"),
("adac_skoda_peaq_60_l409",_a+"Peaq 60 Selection 5 places 204, 63 kWh brut 2152"+_f,_u+"skoda/peaq/1generation/351669/"),
("adac_skoda_peaq_90_l409",_a+"Peaq 90 Selection 5 places 286, 91 kWh brut 2330"+_f,_u+"skoda/peaq/1generation/351670/"),
("adac_skoda_peaq_90x_l409",_a+"Peaq 90x Selection 5 places 299, 91 kWh brut 2403"+_f,_u+"skoda/peaq/1generation/351671/"),
]
K=[x[0] for x in S]
V={"Daewoo":[("Lanos","KLAT","1","1.4 75",1005,K[0])],"Daihatsu":[("Applause","A101","1","1.6 16V 90",920,K[1])],
"Fiat":[("600","STLA-S","1","1.2 Turbo 100",1265,K[2])],
"Skoda":[("Peaq","MEB+","1","60 204",2152,K[3]),("Peaq","MEB+","1","90 286",2330,K[4]),("Peaq","MEB+","1","90x 299",2403,K[5])]}
