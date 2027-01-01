LOT="Lot 356 (1er janv. 2027) : Volvo S60 V70, Mercedes GL"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_volvo_v70p3_t6_l356",_a+"V70 T6 285 Momentum AWD Geartronic, boite automatique 6 1815"+_f,_u+"volvo/s70-v70-xc70/3generation/210213/"),
("adac_volvo_v70p3_24d175_l356",_a+"V70 2.4D 175 Kinetic, boite manuelle 6 1674"+_f,_u+"volvo/s70-v70-xc70/3generation/218292/"),
("adac_volvo_s60p2_24170_l356",_a+"S60 2.4 170, boite manuelle 5 1501"+_f,_u+"volvo/s60-v60/1generation/992645/"),
("adac_volvo_s60p2_r_l356",_a+"S60 R 300 (2003-2004), boite manuelle 6 1689"+_f,_u+"volvo/s60-v60/1generation/996289/"),
("adac_volvo_s60p2_d5_l356",_a+"S60 D5 163, boite manuelle 5 1604"+_f,_u+"volvo/s60-v60/1generation/108613/"),
("adac_volvo_s60p2f_r_l356",_a+"S60 R 300 (2004-2007), boite manuelle 6 1689"+_f,_u+"volvo/s60-v60/1generation-facelift/999097/"),
("adac_mercedes_gl450p2_l356",_a+"GL 450 340 4MATIC 7G-TRONIC 2430"+_f,_u+"mercedes-benz/gl-klasse/164-facelift/218811/"),
("adac_mercedes_gl500p2_l356",_a+"GL 500 388 4MATIC 7G-TRONIC 2445"+_f,_u+"mercedes-benz/gl-klasse/164-facelift/218812/"),
]
K=[x[0] for x in S]
V={"Volvo":[("V70 / XC70","P3","1","T6 285",1815,K[0]),("V70 / XC70","P3","1","2.4 D 175",1674,K[1]),("S60 / V70","P2","1","2.4 170",1501,K[2]),("S60 / V70","P2","1","R 300",1689,K[3]),("S60 / V70","P2","1","D5 163",1604,K[4]),("S60 / V70","P2","2","R 300",1689,K[5])],
"Mercedes-Benz":[("Classe GL","X164","2","GL 450 340",2430,K[6]),("Classe GL","X164","2","GL 500 388",2445,K[7])]}
