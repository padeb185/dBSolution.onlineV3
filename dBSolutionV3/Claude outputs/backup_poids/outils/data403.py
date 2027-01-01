LOT="Lot 403 (1er janv. 2027) : Chrysler Voyager, Maybach Zeppelin"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_chrysler_voyager3_20_l403",_a+"Voyager 2.0 Family 133, 1995 cm3 1780"+_f,_u+"chrysler/voyager/3generation/985436/"),
("adac_maybach_57z_l403",_a+"Maybach 57 Zeppelin 640, 5980 cm3 2735"+_f,_u+"maybach/maybach/1generation/352027/"),
("adac_maybach_62z_l403",_a+"Maybach 62 Zeppelin 640, 5980 cm3 2855"+_f,_u+"maybach/maybach/1generation/352028/"),
]
K=[x[0] for x in S]
V={"Chrysler":[("Voyager","GS","1","2.0 133",1780,K[0])],
"Maybach":[("Maybach 57","W240","1","57 Zeppelin 6.0 V12 Biturbo 640",2735,K[1]),("Maybach 62","V240","1","62 Zeppelin 6.0 V12 Biturbo 640",2855,K[2])]}
