LOT="Lot 348 (1er janv. 2027) : Skoda Fabia Enyaq, Mercedes GLC, Hyundai i10 i30, Volvo XC60"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_skoda_fabia2_14tdi70_l348",_a+"Fabia 1.4 TDI (51 kW, 69 ch chez ADAC, 70 au referentiel), boite manuelle 5 1200"+_f,_u+"skoda/fabia/2generation/208512/"),
("adac_skoda_enyaq_85_l348",_a+"Enyaq 85 (210 kW, 286 ch), propulsion 2137"+_f,_u+"skoda/enyaq/1generation/329797/"),
("adac_mercedes_glc300_l348",_a+"GLC 300 4MATIC 9G-TRONIC 245, SUV 5 portes 1735"+_f,_u+"mercedes-benz/glc/253/262088/"),
("adac_hyundai_i10ia_12_l348",_a+"i10 1.2 87 Trend, boite manuelle 5 1016"+_f,_u+"hyundai/i10/2generation/238790/"),
("adac_hyundai_i30gd2_turbo_l348",_a+"i30 Coupe 1.6 T-GDI Turbo 186, 3 portes, boite manuelle 6 1357"+_f,_u+"hyundai/i30/2generation-facelift/248021/"),
("adac_volvo_xc60_drive163_l348",_a+"XC60 DRIVe 163 Kinetic (1984 cm3), traction, boite manuelle 6 1847"+_f,_u+"volvo/xc60/1generation/227876/"),
]
K=[x[0] for x in S]
V={"Skoda":[("Fabia","5J","1","1.4 TDI 70",1200,K[0]),("Enyaq","MEB","1","85 286",2137,K[1])],
"Mercedes-Benz":[("GLC","X253","1","GLC 300 245",1735,K[2])],
"Hyundai":[("i10","IA","1","1.2 87",1016,K[3]),("i30","GD","2","Turbo 1.6 T-GDi 186",1357,K[4])],
"Volvo":[("XC60","P3","1","DRIVe 2.0 D 163",1847,K[5])]}
