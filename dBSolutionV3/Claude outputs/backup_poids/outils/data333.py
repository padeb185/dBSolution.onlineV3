LOT="Lot 333 (31 déc. 2026) : VW Golf 6, Polo AW, Skoda Superb, Audi A3 8Y"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog (colonne Herstellerangabe), lu le 31/12/2026 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_vw_golf6_14tsi160_l333",_a+"Golf VI 1.4 TSI 160 Comfortline 5 portes, boite 6 1346 (idem angurten.de)"+_f,_u+"vw/golf/vi/215447/"),
("adac_vw_golf6_20tdi110_l333",_a+"Golf VI 2.0 TDI 110 Trendline 3 portes, boite 5 1341"+_f,_u+"vw/golf/vi/215456/"),
("tiers_vw_poloaw_16tdi80_l333","VW Polo VI 1.6 TDI SCR 80, angurten.de, lu le 31/12/2026 ; 1280 (idem auto-data.net) ; catalogues tiers, pas de document constructeur ; base non precisee"+_f,"https://www.angurten.de/is/technische-daten/VW-Polo+VI-16+TDI+SCR+%2880+PS%29-59-kW-80-PS-1730-15676.html"),
("adac_skoda_superb3v_20tsi220_l333",_a+"Superb berline 2.0 TSI 220 Style DSG 1525"+_f,_u+"skoda/superb/3generation/245629"),
("adac_audi_a38y_35tfsi_l333",_a+"A3 Sportback 35 TFSI advanced S tronic 1395"+_f,_u+"audi/a3/8y/311650/"),
]
K=[x[0] for x in S]
V={"Volkswagen":[("Golf","Mk6","1","1.4 TSI 160",1346,K[0]),("Golf","Mk6","1","2.0 TDI 110",1341,K[1]),("Polo","AW","1","1.6 TDI 80",1280,K[2])],
"Skoda":[("Superb","3V","1","2.0 TSI 220",1525,K[3])],
"Audi":[("A3","8Y","1","35 TFSI S tronic 150",1395,K[4])]}
