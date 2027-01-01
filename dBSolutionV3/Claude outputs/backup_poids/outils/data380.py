LOT="Lot 380 (1er janv. 2027) : Morgan, Wiesmann"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_s=" (probablement poids a sec)"
_n=" (peut-etre sans conducteur)"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_wiesmann_gtmf4_l380",_a+"GT MF4 367 1280"+_n+_f,_u+"wiesmann/gt/1generation/208434/"),
("adac_wiesmann_gtmf5_l380",_a+"GT MF5 507 1395"+_n+_f,_u+"wiesmann/gt/1generation/213750/"),
("adac_wiesmann_mf3_l380",_a+"Roadster MF3 343 1180"+_n+_f,_u+"wiesmann/roadster/1generation/208435/"),
("adac_wiesmann_rmf4_l380",_a+"Roadster MF4 367 1316"+_n+_f,_u+"wiesmann/roadster/1generation/219469/"),
("adac_wiesmann_rmf5_l380",_a+"Roadster MF5 507 1395"+_n+_f,_u+"wiesmann/roadster/1generation/220750/"),
("adac_morgan_44_16_l380",_a+"4/4 1.6 16V Competition, 1595 cm3, 111 ch a l ADAC (110 au referentiel) 800"+_s+_f,_u+"morgan/4-4/1generation/228493/"),
("adac_morgan_44_18_l380",_a+"4/4 1.8 16V 2001-2005, 1796 cm3, 111 ch a l ADAC (114 au referentiel) 868"+_s+_f,_u+"morgan/4-4/1generation/107634/"),
("adac_morgan_roadster_30_l380",_a+"Roadster 3.0 V6, 2967 cm3, 226 ch a l ADAC (223 au referentiel) 950"+_s+_f,_u+"morgan/roadster/1generation/201761/"),
("adac_morgan_roadster_37_l380",_a+"Roadster 3.7 V6 284, 3721 cm3 950"+_s+_f,_u+"morgan/roadster/1generation/284318/"),
("adac_morgan_plusfour_l380",_a+"Plus Four 2.0 Turbo, boite manuelle 6, 258 ch a l ADAC (255 au referentiel) 1013"+_s+_f,_u+"morgan/plus-four/1generation/320324/"),
("adac_morgan_plussix_l380",_a+"Plus Six 3.0 Turbo 340 automatique 1075"+_s+_f,_u+"morgan/plus-six/1generation/320325/"),
("adac_morgan_supersport_l380",_a+"Supersport 3.0 Turbo 340 automatique 1170"+_s+_f,_u+"morgan/supersport/1generation/344814/"),
]
K=[x[0] for x in S]
V={"Wiesmann":[("GT MF4","MF4","1","4.8 V8 367",1280,K[0]),("GT MF5","MF5","1","5.0 V10 507",1395,K[1]),("Roadster MF3","MF30 / MF3","2","3.2 343",1180,K[2]),("Roadster MF4","MF4","1","4.8 V8 367",1316,K[3]),("Roadster MF5","MF5","1","5.0 V10 507",1395,K[4])],
"Morgan":[("4/4","Sigma","1","1.6 Sigma 110",800,K[5]),("4/4","1800","1","1.8 Zetec 114",868,K[6]),("Roadster","Roadster","1","3.0 V6 223",950,K[7]),("Roadster","Roadster","2","3.7 V6 284",950,K[8]),("Plus Four","CX","1","2.0 255",1013,K[9]),("Plus Six","CX","1","3.0 340",1075,K[10]),("Supersport","CXV","1","3.0 340",1170,K[11])]}
