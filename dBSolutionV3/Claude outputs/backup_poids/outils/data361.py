LOT="Lot 361 (1er janv. 2027) : Abarth 500 Punto, MG F MGS6"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_abarth_500esseesse_l361",_a+"500 Esseesse 160, 3 portes, boite manuelle 5 1120"+_f,_u+"abarth/500-595-695/1generation/215946/"),
("adac_abarth_punto163_l361",_a+"Punto (120 kW, 163 ch chez ADAC, 165 au referentiel), boite manuelle 6 1260"+_f,_u+"abarth/punto/1generation-facelift-2/227337/"),
("adac_mg_f_18_l361",_a+"MG F 1.8i 120, boite manuelle 5 1150"+_f,_u+"mg/f/1generation/983638/"),
("adac_mg_f_vvc_l361",_a+"MG F 1.8i VVC 145, boite manuelle 5 1150"+_f,_u+"mg/f/1generation/983639/"),
("adac_mg_mgs6_awd_l361",_a+"MGS6 EV Luxury AWD (266 kW, 361 ch chez ADAC, 359 au referentiel) 2080"+_f,_u+"mg/mgs6/1generation/350150/"),
]
K=[x[0] for x in S]
V={"Abarth":[("500 / 595 / 695","312","1","500 esseesse 160",1120,K[0]),("Grande Punto","199","3","Punto 1.4 T-Jet 165",1260,K[1])],
"MG":[("MG TF","MGF","1","MGF 1.8 120",1150,K[2]),("MG TF","MGF","1","MGF VVC 1.8 145",1150,K[3]),("MGS6 EV","S6","1","AWD 359",2080,K[4])]}
