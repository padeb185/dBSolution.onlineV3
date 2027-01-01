LOT="Lot 397 (1er janv. 2027) : Skoda Octavia Fabia, Alfa Romeo 166"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_skoda_octavia3_tdi90_l397",_a+"Octavia 1.6 TDI Active 90, 5 portes, 1598 cm3 1375"+_f,_u+"skoda/octavia/3generation/237382/"),
("adac_skoda_fabia4_130_l397",_a+"Fabia 1.5 TSI 130 DSG 177, 1498 cm3 1268"+_f,_u+"skoda/fabia/4generation/345174/"),
("adac_alfa_166_185_l397",_a+"166 2.4 JTD 20V M-Jet Progression 185, 2387 cm3 1615"+_f,_u+"alfa-romeo/166/936-facelift/205677/"),
]
K=[x[0] for x in S]
V={"Skoda":[("Octavia","5E","1","1.6 TDI 90",1375,K[0]),("Fabia","PJ","1","130 1.5 TSI 177",1268,K[1])],
"Alfa Romeo":[("166","936","1","2.4 JTDm 185",1615,K[2])]}
