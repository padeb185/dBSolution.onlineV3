LOT="Lot 386 (1er janv. 2027) : Toyota Yaris Cross RAV4 Yaris, Honda Prelude Civic"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_toyota_yariscross_awd_l386",_a+"Yaris Cross 1.5 Hybrid 116 Team Deutschland AWD-i 1260"+_f,_u+"toyota/yaris-cross/xpb1f/321396/"),
("adac_toyota_rav4xa1_l386",_a+"RAV4 3 portes, 1998 cm3, 128 ch a l ADAC (129 au referentiel) 1275"+_f,_u+"toyota/rav4/xa1-facelift/983113/"),
("adac_toyota_yarisxp13p2_133_l386",_a+"Yaris 1.33 99 3 portes, 1329 cm3 1105"+_f,_u+"toyota/yaris/xp13-facelift/242935/"),
("adac_honda_prelude_133_l386",_a+"Prelude 2.0i 133, 1997 cm3 1290"+_f,_u+"honda/prelude/5generation/984634/"),
("adac_honda_prelude_200_l386",_a+"Prelude 2.2i VTi 200, 2157 cm3 (2.2 Type-S au referentiel) 1355"+_f,_u+"honda/prelude/5generation/258639/"),
("adac_honda_civicek_vti160_l386",_a+"Civic 1.6 VTi 160 3 portes, 1595 cm3 1165"+_f,_u+"honda/civic/6generation/985820/"),
]
K=[x[0] for x in S]
V={"Toyota":[("Yaris Cross","XP210","1","1.5 Hybrid AWD-i 116",1260,K[0]),("RAV4","XA10","1","2.0 129",1275,K[1]),("Yaris","XP130","2","1.33 Dual VVT-i 99",1105,K[2])],
"Honda":[("Prelude","BB5","1","2.0 133",1290,K[3]),("Prelude","BB5","1","2.2 Type-S 200",1355,K[4]),("Civic","EK","1","VTi 1.6 160",1165,K[5])]}
