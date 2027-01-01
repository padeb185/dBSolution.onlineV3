LOT="Lot 407 (1er janv. 2027) : Lancia Musa, Daihatsu, Land Rover Defender"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
_p=" (peut-etre sans conducteur)"
S=[
("adac_lancia_musa_120_l407",_a+"Musa 1.6 JTD Multijet 16V Platino 120, 1598 cm3 1350"+_f,_u+"lancia/musa/350-facelift/214755/"),
("adac_daihatsu_yrv_87_l407",_a+"YRV 1.3 Pur 87, 1298 cm3 890"+_p+_f,_u+"daihatsu/yrv/1generation/993824/"),
("adac_daihatsu_terios_86_l407",_a+"Terios 1.3 86, propulsion, 1298 cm3 1030"+_f,_u+"daihatsu/terios/1generation-facelift/109806/"),
("adac_lr_defender_td5_l407",_a+"Defender 90 Station Wagon Td5 122, 2495 cm3 1870"+_f,_u+"land-rover/defender/i/989846/"),
("adac_lr_defender_24_l407",_a+"Defender 90 Soft Top Td4 E 122, 2402 cm3 1705"+_f,_u+"land-rover/defender/i-facelift/209523/"),
("adac_lr_defender_22_l407",_a+"Defender 90 Pick Up Td4 E 122, 2198 cm3 1740"+_f,_u+"land-rover/defender/i-facelift/230269/"),
]
K=[x[0] for x in S]
D="90/110/130"
V={"Lancia":[("Musa","350","1","1.6 Multijet 120",1350,K[0])],
"Daihatsu":[("YRV","M201","1","1.3 87",890,K[1]),("Terios","J100","1","1.3 86",1030,K[2])],
"Land Rover":[("Defender",D,"1","Td5 122",1870,K[3]),("Defender",D,"2","2.4 TDCi 122",1705,K[4]),("Defender",D,"2","2.2 TDCi 122",1740,K[5])]}
