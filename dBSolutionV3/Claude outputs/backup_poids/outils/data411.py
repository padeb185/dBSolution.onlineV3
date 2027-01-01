LOT="Lot 411 (1er janv. 2027) : Lexus, Jaguar XF, Aston Martin"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
_p=" (peut-etre sans conducteur)"
S=[
("adac_lexus_rx350_276_l411",_a+"RX 350 Automatik 276, 3456 cm3 (03/06 - 05/09) 1910"+_f,_u+"lexus/rx/xu3/206009/"),
("adac_lexus_lm350h_250_l411",_a+"LM 350h Executive E-FOUR 250, 6+1 places (10/23 - 08/25) 2345"+_f,_u+"lexus/lm/2generation/329859/"),
("adac_jaguar_xf260_300_l411",_a+"XF 30t Pure AWD Automatik 300, 1997 cm3 (07/17 - 04/18) 1715"+_p+_f,_u+"jaguar/xf/x260/280799/"),
("adac_aston_dbxs_727_l411",_a+"DBX S Automatik 727, 3982 cm3 2320"+_f,_u+"aston-martin/dbx/1generation/340268/"),
("adac_aston_one77_l411",_a+"One-77 760, 7312 cm3 1740"+_f,_u+"aston-martin/one-77/1generation/231459/"),
("adac_aston_valhalla_l411",_a+"Valhalla 1079, 3982 cm3 1655 (peut-etre sans conducteur ou a sec)"+_f,_u+"aston-martin/valhalla/1generation/341265/"),
]
K=[x[0] for x in S]
V={"Lexus":[("RX","XU30","1","RX 350 3.5 V6 276",1910,K[0]),("LM","AW10","1","LM 350h 2.5 Hybride 250",2345,K[1])],
"Jaguar":[("XF","X260","1","P300 2.0 AWD 300",1715,K[2])],
"Aston Martin":[("DBX","DBX","2","DBX S 727",2320,K[3]),("One-77","One-77","1","One-77 760",1740,K[4]),("Valhalla","Valhalla","1","Valhalla 1079",1655,K[5])]}
