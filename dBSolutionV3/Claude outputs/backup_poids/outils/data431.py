LOT="Lot 431 (1er janv. 2027) : Aixam"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/aixam/"
_p=" (peut-etre sans conducteur)"
_q=" (peut-etre sans conducteur ni batterie)"
_d=", 479 cm3, 8 ch (7 dans la reference), modele 02/26 "
_e=", batterie 7,5 kWh (8 dans la reference), 8 ch, modele 02/26 "
S=[
("adac_aixam_city_d_l431",_a+"City Pack Diesel"+_d+"425"+_p+_f,_u+"city/1generation/352706/"),
("adac_aixam_city_e_l431",_a+"City Elektro Pack"+_e+"400"+_q+_f,_u+"city/1generation/352716/"),
("adac_aixam_coupe_d_l431",_a+"Coupe Sport Diesel"+_d+"425"+_p+_f,_u+"coupe/1generation/352709/"),
("adac_aixam_coupe_e_l431",_a+"Coupe Elektro Sport"+_e+"415"+_q+_f,_u+"coupe/1generation/352717/"),
("adac_aixam_crossover_d_l431",_a+"Crossover Pack Diesel"+_d+"425"+_p+_f,_u+"crossover/1generation/352711/"),
("adac_aixam_crossover_e_l431",_a+"Crossover Elektro Premium"+_e+"415"+_q+_f,_u+"crossover/1generation/352724/"),
]
K=[x[0] for x in S]
V={"Aixam":[("City","City","1","Diesel 0.5 7",425,K[0]),("City","City","1","e-City 8",400,K[1]),("Coupé","Coupé","1","Diesel 0.5 7",425,K[2]),("Coupé","Coupé","1","e-Coupé 8",415,K[3]),("Crossover","Crossover","1","Diesel 0.5 7",425,K[4]),("Crossover","Crossover","1","e-Crossover 8",415,K[5])]}
