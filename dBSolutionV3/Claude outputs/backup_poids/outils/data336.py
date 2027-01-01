LOT="Lot 336 (1er janv. 2027) : Renault Twingo, Laguna, Citroen C4 SpaceTourer, Nissan Tiida"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_renault_twingo2_dci65_l336",_a+"Twingo dCi 65 Eco2 (47 kW, 64 PS) 1055"+_f,_u+"renault/twingo/ii/223351/"),
("adac_renault_twingo2_dci75_l336",_a+"Twingo dCi 75 FAP Authentique 1055"+_f,_u+"renault/twingo/ii/226162/"),
("adac_renault_twingo2_dci85_l336",_a+"Twingo dCi 85 Rip Curl (62 kW, 84 PS) 1055"+_f,_u+"renault/twingo/ii/218742/"),
("adac_renault_laguna3p2_dci130_l336",_a+"Laguna ENERGY dCi 130 Paris 5 portes, 1995 cm3, boite 6 1493"+_f,_u+"renault/laguna/iii-facelift/241417/"),
("adac_citroen_c4st_pt130_l336",_a+"C4 Spacetourer PureTech 130 Live 5 places, boite 6 1355"+_f,_u+"citroen/c4-spacetourer/1generation/290174/"),
("adac_citroen_c4st_bhdi130_l336",_a+"C4 Spacetourer BlueHDi 130 Feel 5 places, boite 6 1395"+_f,_u+"citroen/c4-spacetourer/1generation/291789/"),
("adac_citroen_c4st_bhdi160_l336",_a+"C4 Spacetourer BlueHDi 160 Selection EAT8 5 places (120 kW, 163 PS) 1592 (auto-data.net 1517, soit 75 kg de moins)"+_f,_u+"citroen/c4-spacetourer/1generation/290175/"),
("adac_nissan_tiida_16_l336",_a+"Tiida 1.6 110 Visia 5 portes 1278"+_f,_u+"nissan/tiida/c11/211989/"),
("adac_nissan_tiida_18_l336",_a+"Tiida 1.8 126 Acenta 5 portes 1307"+_f,_u+"nissan/tiida/c11/212000/"),
("adac_nissan_tiida_dci_l336",_a+"Tiida 1.5 dCi Visia 5 portes (78 kW, 106 PS) 1389"+_f,_u+"nissan/tiida/c11/212003/"),
]
K=[x[0] for x in S]
V={"Renault":[("Twingo","CN0","1","1.5 dCi 65",1055,K[0]),("Twingo","CN0","1","1.5 dCi 75",1055,K[1]),("Twingo","CN0","1","1.5 dCi 85",1055,K[2]),("Laguna","T","2","2.0 dCi 130",1493,K[3])],
"Citroën":[("C4 Picasso","B78","3","1.2 PureTech 130",1355,K[4]),("C4 Picasso","B78","3","1.5 BlueHDi 130",1395,K[5]),("C4 Picasso","B78","3","2.0 BlueHDi 160",1592,K[6])],
"Nissan":[("Tiida","C11","1","1.6 110",1278,K[7]),("Tiida","C11","1","1.8 126",1307,K[8]),("Tiida","C11","1","1.5 dCi 105",1389,K[9])]}
