LOT="Lot 427 (1er janv. 2027) : Lotus Exige, Toyota GR86, Borgward BX7 TS, Rolls-Royce Ghost"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
_p=" (peut-etre sans conducteur)"
S=[
("adac_borgward_bx7ts_l427",_a+"BX7 2.0 TGDI TS AWD Automatik 224, 1981 cm3 1854"+_f,_u+"borgward/bx7/1generation/295839/"),
("adac_toyota_gr86_l427",_a+"GR86 2.4 Pure 235 (234 dans la reference), 2387 cm3 1346"+_f,_u+"toyota/gt86-gr86/t2/324006/"),
("adac_lotus_exige_350_l427",_a+"Exige Coupe Sport 350 350, 3456 cm3 1110"+_p+_f,_u+"lotus/exige/s3/261076/"),
("adac_lotus_exige_380_l427",_a+"Exige Coupe Sport 380 380, 3456 cm3 1110"+_p+_f,_u+"lotus/exige/s3/268524/"),
("adac_lotus_exige_c380_l427",_a+"Exige Coupe Cup 380 380, 3456 cm3 1105"+_p+_f,_u+"lotus/exige/s3/284912/"),
("adac_lotus_exige_410_l427",_a+"Exige Coupe Sport 410 416, 3456 cm3 1110"+_p+_f,_u+"lotus/exige/s3/298806/"),
("adac_lotus_exige_c430_l427",_a+"Exige Coupe Cup 430 436, 3456 cm3 1093"+_p+_f,_u+"lotus/exige/s3/284911/"),
("adac_rr_ghost1s2_bb_l427",_a+"Ghost 6.6 V12 Black Badge 612, 6592 cm3 (08/16 - 08/18) 2360"+_f,_u+"rolls-royce/ghost/i-series-ii-facelift/266788/"),
]
K=[x[0] for x in S]
V={"Borgward":[("BX7 TS","BX7","1","TS 2.0 TGDI 224",1854,K[0])],"Toyota GR":[("GR86","ZN8","1","GR86 2.4 234",1346,K[1])],
"Lotus Exige":[("Exige","S3","2","Sport 350 3.5 V6 Compresseur 350",1110,K[2]),("Exige","S3","2","Sport 380 3.5 V6 Compresseur 380",1110,K[3]),("Exige","S3","2","Cup 380 3.5 V6 Compresseur 380",1105,K[4]),("Exige","S3","2","Sport 410 3.5 V6 Compresseur 416",1110,K[5]),("Exige","S3","2","Cup 430 3.5 V6 Compresseur 436",1093,K[6])],
"Rolls-Royce":[("Ghost","Ghost I","2","Black Badge 6.6 V12 Biturbo 612",2360,K[7])]}
