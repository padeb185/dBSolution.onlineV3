LOT="Lot 341 (1er janv. 2027) : VW Passat, Peugeot 308, Mercedes Classe A, Citroen C4"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_vw_passatb7_14tsi122_l341",_a+"Passat berline 1.4 TSI 122 Trendline, boite 6 1440 (auto-data.net 1365, soit 75 kg de moins)"+_f,_u+"vw/passat/b7/225685/"),
("adac_vw_passatb7_36_l341",_a+"Passat berline 3.6 V6 300 Highline 4MOTION DSG 1722"+_f,_u+"vw/passat/b7/226978/"),
("adac_vw_passatb8_20tsi220_l341",_a+"Passat berline 2.0 TSI 220 Comfortline DSG 1505"+_f,_u+"vw/passat/b8/245068/"),
("adac_vw_passatb8_20tsi280_l341",_a+"Passat berline 2.0 TSI 280 Highline 4MOTION DSG 1615"+_f,_u+"vw/passat/b8/248390/"),
("adac_citroen_c4b7_hdi110_l341",_a+"C4 HDi 110 Attraction (82 kW, 112 PS), boite 6 1350"+_f,_u+"citroen/c4/2generation/225872/"),
("adac_peugeot_308t9p2_pt130_l341",_a+"308 1.2 PureTech 130 Active 5 portes, boite 6 1165"+_f,_u+"peugeot/308/2generation-facelift/279357/"),
("adac_peugeot_308t9p2_bhdi100_l341",_a+"308 1.5 BlueHDi 100 Access, boite 6 1280"+_f,_u+"peugeot/308/2generation-facelift/288247/"),
("adac_peugeot_308t9p2_bhdi150_l341",_a+"308 2.0 BlueHDi 150 Allure 5 portes, boite 6 1365"+_f,_u+"peugeot/308/2generation-facelift/279367/"),
("adac_peugeot_308t7p2_hdi150_l341",_a+"308 HDi FAP 150 Active, boite 6 1520"+_f,_u+"peugeot/308/1generation-facelift/227667/"),
("adac_peugeot_308t7p2_hdi163_l341",_a+"308 HDi FAP 160 (163 PS) Allure Automatik 5 portes 1543"+_f,_u+"peugeot/308/1generation-facelift/227669/"),
("adac_mercedes_w176p2_a220_l341",_a+"A 220 4MATIC 184 7G-DCT 1500"+_f,_u+"mercedes-benz/a-klasse/176-facelift/249056/"),
("adac_mercedes_w176p2_a160d_l341",_a+"A 160 d 90, boite 6 1395"+_f,_u+"mercedes-benz/a-klasse/176-facelift/249061/"),
]
K=[x[0] for x in S]
V={"Volkswagen":[("Passat","B7","1","1.4 TSI 122",1440,K[0]),("Passat","B7","1","3.6 VR6 300",1722,K[1]),("Passat","B8","1","2.0 TSI 220",1505,K[2]),("Passat","B8","1","2.0 TSI 280",1615,K[3])],
"Citroën":[("C4","B7","1","1.6 HDi 110",1350,K[4])],
"Peugeot":[("308","T9","2","1.2 PureTech 130",1165,K[5]),("308","T9","2","1.5 BlueHDi 100",1280,K[6]),("308","T9","2","2.0 BlueHDi 150",1365,K[7]),("308","T7","2","2.0 HDi 150",1520,K[8]),("308","T7","2","GT 2.0 HDi 163",1543,K[9])],
"Mercedes-Benz":[("Classe A","W176","2","A 220 184",1500,K[10]),("Classe A","W176","2","A 160 d 90",1395,K[11])]}
