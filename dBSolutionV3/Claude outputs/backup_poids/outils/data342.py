LOT="Lot 342 (1er janv. 2027) : Mercedes Classe C et CLA, VW Sharan, Ford Focus ST, Hyundai i30"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_mercedes_w204p2_c250cdi_l342",_a+"C 250 CDI 204 Classic berline, boite 6 1615"+_f,_u+"mercedes-benz/c-klasse/204-facelift/227098/"),
("adac_mercedes_w204p2_c300cdi_l342",_a+"C 300 CDI 231 Avantgarde 4MATIC berline 1735"+_f,_u+"mercedes-benz/c-klasse/204-facelift/227107/"),
("adac_mercedes_c117p2_250sport_l342",_a+"CLA Coupe 250 Sport 218, traction, boite 6 1460"+_f,_u+"mercedes-benz/cla/117-facelift/254937/"),
("adac_vw_sharan7n1_tdi115_l342",_a+"Sharan 2.0 TDI 115 Trendline (2011-2015), boite 6 1772"+_f,_u+"vw/sharan/ii/228990/"),
("adac_vw_sharan7n2_tdi115_l342",_a+"Sharan 2.0 TDI 115 Trendline (2015-2017), boite 6 1772"+_f,_u+"vw/sharan/ii-facelift/246872/"),
("adac_ford_focus3p2_st250_l342",_a+"Focus ST 2.0 EcoBoost 250 5 portes, boite 6 1437"+_f,_u+"ford/focus/iii-facelift/243627"),
("adac_hyundai_i30fd_crdi90_l342",_a+"i30 1.6 CRDi 90 Classic (2008-2010), boite 5 1366"+_f,_u+"hyundai/i30/1generation/211120/"),
]
K=[x[0] for x in S]
V={"Mercedes-Benz":[("Classe C","W204","2","C 250 CDI 204",1615,K[0]),("Classe C","W204","2","C 300 CDI 231",1735,K[1]),("CLA","C117","2","CLA 250 Sport 218",1460,K[2])],
"Volkswagen":[("Sharan","7N","1","2.0 TDI 115",1772,K[3]),("Sharan","7N","2","2.0 TDI 115",1772,K[4])],
"Ford":[("Focus","C346","2","ST 2.0 EcoBoost 250",1437,K[5])],
"Hyundai":[("i30","FD","1","1.6 CRDi 90",1366,K[6])]}
