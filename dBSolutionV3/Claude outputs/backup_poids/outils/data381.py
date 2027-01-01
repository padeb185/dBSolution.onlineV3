LOT="Lot 381 (1er janv. 2027) : Morgan (fin), Maserati"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_s=" (probablement poids a sec)"
_n=" (peut-etre sans conducteur)"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_morgan_supersport400_l381",_a+"Supersport 400, 408 ch automatique 1170"+_s+_f,_u+"morgan/supersport/1generation/350842/"),
("adac_morgan_plus4_145_l381",_a+"Plus 4 2.0 16V 145, 1999 cm3, fiche 2009-2011 877"+_s+_f,_u+"morgan/plus-4/1generation/219341/"),
("adac_morgan_plus8_39_l381",_a+"Plus 8 3.9 V8 190 940"+_s+_f,_u+"morgan/plus-8/1generation/990845/"),
("adac_morgan_plus8_46_l381",_a+"Plus 8 4.6 V8 220 1014"+_s+_f,_u+"morgan/plus-8/1generation/985897/"),
("adac_morgan_aerosupersports_l381",_a+"Aero Supersports 4.8 V8 367 1220"+_s+_f,_u+"morgan/aero-supersports/1generation/284320/"),
("adac_morgan_aero8_44_l381",_a+"Aero 4.4 V8 286 1145"+_s+_f,_u+"morgan/aero/1generation/107637/"),
("adac_maserati_mc20_l381",_a+"MC20 630 coupe 1469"+_n+_f,_u+"maserati/mc20/1generation/316628/"),
("adac_maserati_mcpura_l381",_a+"MCPURA 630 coupe 1469"+_n+_f,_u+"maserati/mcpura/1generation/341249/"),
("adac_maserati_3200gt_l381",_a+"3200 GT 370 1590"+_n+_f,_u+"maserati/3200-gt/1generation/987946/"),
("adac_maserati_spyder_l381",_a+"Spyder 4.2 V8 GT 390 1620"+_n+_f,_u+"maserati/spyder/1generation/108602/"),
]
K=[x[0] for x in S]
V={"Morgan":[("Supersport","CXV","1","400 3.0 408",1170,K[0]),("Plus 4","Plus 4 (2005)","1","2.0 Duratec 145",877,K[1]),("Plus 8","Plus 8","1","3.9 V8 190",940,K[2]),("Plus 8","Plus 8","1","4.6 V8 220",1014,K[3]),("Aero SuperSports","Aero 8","S","4.8 V8 367",1220,K[4]),("Aero 8","Aero 8","1","4.4 V8 286",1145,K[5])],
"Maserati":[("MC20","M240","1","3.0 V6 Nettuno 630",1469,K[6]),("MCPura","M240","2","3.0 V6 Nettuno 630",1469,K[7]),("3200 GT","M338","1","3.2 V8 Biturbo 370",1590,K[8]),("Maserati Spyder","M138","1","4.2 V8 390",1620,K[9])]}
