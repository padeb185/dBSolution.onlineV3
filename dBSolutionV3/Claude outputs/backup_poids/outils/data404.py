LOT="Lot 404 (1er janv. 2027) : SEAT Leon Ibiza, Smart Fortwo Forfour"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
_p=" (peut-etre sans conducteur)"
S=[
("adac_seat_leon5f_86_l404",_a+"Leon SC 1.2 TSI 86, 3 portes, 1197 cm3 1168"+_f,_u+"seat/leon/5f/235629/"),
("adac_seat_leon5f_125_l404",_a+"Leon SC 1.4 TSI Style 125, 3 portes, 1395 cm3 1213"+_f,_u+"seat/leon/5f/241030/"),
("adac_seat_leon5f_tdi90_l404",_a+"Leon SC 1.6 TDI 90, 3 portes, 1598 cm3 1261"+_f,_u+"seat/leon/5f/235640/"),
("adac_seat_ibiza6k2_10_l404",_a+"Ibiza 1.0 Select 50, 3 portes, 999 cm3 945"+_p+_f,_u+"seat/ibiza/6k-facelift-2/990319/"),
("adac_smart_fortwo453_60_l404",_a+"fortwo coupe 1.0 60 (61 dans la reference), 999 cm3 885"+_f,_u+"smart/fortwo/453/244178/"),
("adac_smart_forfour453_60_l404",_a+"forfour 1.0 60 (61 dans la reference), 999 cm3 970"+_f,_u+"smart/forfour/453/244170/"),
("adac_smart_450_45_l404",_a+"city-coupe pure 45, 599 cm3 720"+_p+_f,_u+"smart/fortwo/450/985454/"),
("adac_smart_450_55_l404",_a+"city-coupe pure 55, 599 cm3 720"+_p+_f,_u+"smart/fortwo/450/100336/"),
("adac_smart_450_61_l404",_a+"city-coupe pulse 61, 599 cm3 720"+_p+_f,_u+"smart/fortwo/450/994375/"),
("adac_smart_450_cdi_l404",_a+"city-coupe cdi pure 41, 799 cm3 730"+_p+_f,_u+"smart/fortwo/450/990499/"),
]
K=[x[0] for x in S]
V={"SEAT":[("Leon","5F","1","1.2 TSI 86",1168,K[0]),("Leon","5F","1","1.4 TSI 125",1213,K[1]),("Leon","5F","1","1.6 TDI 90",1261,K[2]),("Ibiza","6K","2","1.0 50",945,K[3])],
"Smart":[("Fortwo","453","1","1.0 61",885,K[4]),("Forfour","453","1","1.0 61",970,K[5]),("Fortwo","450","1","0.6 45",720,K[6]),("Fortwo","450","1","0.6 55",720,K[7]),("Fortwo","450","1","0.6 61",720,K[8]),("Fortwo","450","1","0.8 CDI 41",730,K[9])]}
