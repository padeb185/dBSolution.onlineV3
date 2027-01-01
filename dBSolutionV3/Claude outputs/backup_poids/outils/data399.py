LOT="Lot 399 (1er janv. 2027) : Isuzu D-Max, Maserati GranCabrio, Morgan Aero 8"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_isuzu_dmax1_136_l399",_a+"D-MAX simple cabine 2.5 Diesel Basic 2WD 136, 2499 cm3 1710"+_f,_u+"isuzu/d-max/1generation/210522/"),
("adac_isuzu_dmax1_163_l399",_a+"D-MAX simple cabine 3.0 Diesel Basic 4WD 163, 2999 cm3 1900"+_f,_u+"isuzu/d-max/1generation/210523/"),
("adac_isuzu_dmax2_163_l399",_a+"D-MAX simple cabine 2.5 Diesel Basic 2WD 163, 2499 cm3 1820"+_f,_u+"isuzu/d-max/2generation/233833/"),
("adac_isuzu_dmax2f_19_l399",_a+"D-MAX simple cabine 1.9 Diesel Basic 2WD 163 (164 dans la reference), 1898 cm3 1775"+_f,_u+"isuzu/d-max/2generation-facelift/278969/"),
("adac_isuzu_dmax3_19_l399",_a+"D-MAX simple cabine 1.9 Diesel L 2WD 163 (164 dans la reference), 1898 cm3 1870"+_f,_u+"isuzu/d-max/3generation/318522/"),
("adac_isuzu_dmax3f_19_l399",_a+"D-MAX simple cabine 1.9 Diesel L 2WD Automatik 163 (164 dans la reference), 1898 cm3 1905"+_f,_u+"isuzu/d-max/3generation-facelift/341465/"),
("adac_maserati_grancabrio_440_l399",_a+"GranCabrio Automatik 440, 4691 cm3 1980"+_f,_u+"maserati/grancabrio/1generation/220918/"),
("adac_morgan_aero8_48_l399",_a+"Aero 4.8 V8 368 (367 dans la reference), 4799 cm3 1175 (peut-etre sans conducteur)"+_f,_u+"morgan/aero/1generation-facelift/219335/"),
]
K=[x[0] for x in S]
V={"Isuzu":[("D-Max","TFR","1","2.5 TD 136",1710,K[0]),("D-Max","TFR","1","3.0 TD 163",1900,K[1]),("D-Max","RT50","1","2.5 TD 163",1820,K[2]),("D-Max","RT50","2","1.9 Ddi 164",1775,K[3]),("D-Max","RG","1","1.9 Ddi 164",1870,K[4]),("D-Max","RG","2","1.9 Ddi 164",1905,K[5])],
"Maserati":[("GranCabrio","M145","1","4.7 V8 440",1980,K[6])],
"Morgan":[("Aero 8","Aero 8","1","4.8 V8 367",1175,K[7])]}
