LOT="Lot 340 (1er janv. 2027) : Mini F56, Kia Soul, Volvo V60 et V40, Mercedes GLE"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_mini_f56_one75_l340",_a+"Mini 3 portes One First 55 kW 75 PS (1198 cm3), boite 6 1165"+_f,_u+"mini/mini/f55-f56-f57/241603/"),
("adac_mini_f56_one102_l340",_a+"Mini 3 portes One 75 kW 102 PS (1198 cm3), boite 6 1165"+_f,_u+"mini/mini/f55-f56-f57/240417/"),
("adac_kia_soulps_gdi_l340",_a+"Soul 1.6 GDI 132 Edition 7, boite 6 1287"+_f,_u+"kia/soul/ps/240522/"),
("adac_kia_soulps_crdi_l340",_a+"Soul 1.6 CRDi 128 Dream-Team Edition, boite 6 1383"+_f,_u+"kia/soul/ps/278704/"),
("adac_volvo_v60_d3_l340",_a+"V60 D3 150 Momentum break, boite 6 1695"+_f,_u+"volvo/s60-v60/3generation/288050"),
("adac_volvo_v60_d4_l340",_a+"V60 D4 190 Inscription Geartronic break, traction 1752"+_f,_u+"volvo/s60-v60/3generation/288058/"),
("adac_volvo_v40_t3_l340",_a+"V40 T3 150 Kinetic 5 portes, boite 6 1470"+_f,_u+"volvo/s40-s50-v40-v50/3generation/232091"),
("adac_mercedes_v167_350d_l340",_a+"GLE 350 d 4MATIC 272 SUV 2235"+_f,_u+"mercedes-benz/gle/167/296634/"),
]
K=[x[0] for x in S]
V={"Mini":[("Cooper","F56","1","One 1.2 75",1165,K[0]),("Cooper","F56","1","One 1.2 102",1165,K[1])],
"Kia":[("Soul","PS","1","1.6 GDI 132",1287,K[2]),("Soul","PS","1","1.6 CRDi 128",1383,K[3])],
"Volvo":[("S60 / V60","SPA","1","D3 150",1695,K[4]),("S60 / V60","SPA","1","D4 190",1752,K[5]),("V40","P1-V40","1","T3 150",1470,K[6])],
"Mercedes-Benz":[("GLE","V167","1","GLE 350 d 272",2235,K[7])]}
