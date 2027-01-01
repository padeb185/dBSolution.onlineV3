LOT="Lot 365 (1er janv. 2027) : Toyota Corolla E170 Land Cruiser, Infiniti Q50"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_toyota_corollae17_133_l365",_a+"Corolla 1.33 99 Cool berline, boite manuelle 6 1225"+_f,_u+"toyota/corolla/e17/239827/"),
("adac_toyota_corollae17_16_l365",_a+"Corolla 1.6 132 Comfort berline, boite manuelle 6 1270"+_f,_u+"toyota/corolla/e17/239828/"),
("adac_toyota_corollae17_14d_l365",_a+"Corolla 1.4 D-4D 90 Cool berline, boite manuelle 6 1270"+_f,_u+"toyota/corolla/e17/239834/"),
("adac_toyota_lc100_47v8_l365",_a+"Land Cruiser 100 4.7 V8 235 Special, boite automatique 4 2335"+_f,_u+"toyota/land-cruiser-j8-j10-j20/j10/985861/"),
("adac_toyota_lc90_30td_l365",_a+"Land Cruiser 90 3.0 TD 125, 3 portes, boite manuelle 5 1775"+_f,_u+"toyota/land-cruiser-j7-j9-j12-j15-j25/j9/984468/"),
("adac_toyota_lc90_v6_l365",_a+"Land Cruiser 90 V6 178 Special (3378 cm3), 3 portes, boite manuelle 5 1785"+_f,_u+"toyota/land-cruiser-j7-j9-j12-j15-j25/j9/984466/"),
("adac_infiniti_q50p2_20t_l365",_a+"Q50 2.0t 211 Premium, propulsion, boite automatique 7 1587"+_f,_u+"infiniti/q50/v37-facelift/284077/"),
("adac_infiniti_q50p2_30t_l365",_a+"Q50 3.0t 405 Sport, propulsion, boite automatique 7 1799"+_f,_u+"infiniti/q50/v37-facelift/284086/"),
]
K=[x[0] for x in S]
V={"Toyota":[("Corolla","E170","1","1.33 Dual VVT-i 99",1225,K[0]),("Corolla","E170","1","1.6 Valvematic 132",1270,K[1]),("Corolla","E170","1","1.4 D-4D 90",1270,K[2]),("Land Cruiser V8","J100","1","4.7 V8 235",2335,K[3]),("Land Cruiser","J90","1","KZJ90 3.0 TD 125",1775,K[4]),("Land Cruiser","J90","1","VZJ90 3.4 V6 178",1785,K[5])],
"Infiniti":[("Q50","V37","2","2.0t 211",1587,K[6]),("Q50","V37","2","Red Sport 3.0t V6 405",1799,K[7])]}
