LOT="Lot 388 (1er janv. 2027) : Ford Fiesta Hybrid 155, Lada"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_ford_fiesta_hyb155_l388",_a+"Fiesta 1.0 EcoBoost Hybrid ST-Line 155, 3 portes, boite 6 1198"+_f,_u+"ford/fiesta/viii-facelift/321851/"),
("adac_lada_vesta106_l388",_a+"Vesta 1.6 16V berline 106, 1596 cm3 1250"+_f,_u+"lada/vesta/1generation/268722/"),
("adac_lada_granta_lb87_l388",_a+"Granta 1.6 8V Norma 87, 5 portes a hayon 1080"+_f,_u+"lada/granta/1generation/261289/"),
("adac_lada_granta_lb98_l388",_a+"Granta 1.6 16V Norma 98, 5 portes a hayon 1090"+_f,_u+"lada/granta/1generation/261290/"),
("adac_lada_4x4_83_l388",_a+"4x4 1.7 83, 3 portes, 1690 cm3 1285"+_f,_u+"lada/niva-taiga-4x4/1generation-facelift/250393/"),
("adac_lada_urban83_l388",_a+"Urban 1.7 4x4 83, 3 portes, 1690 cm3 1285"+_f,_u+"lada/urban/1generation/253493/"),
]
K=[x[0] for x in S]
V={"Ford":[("Fiesta","Mk7","2","1.0 EcoBoost Hybrid 155",1198,K[0])],
"Lada":[("Vesta","Vesta","1","1.6 16V 106",1250,K[1]),("Granta Liftback","Granta","L","1.6 87",1080,K[2]),("Granta Liftback","Granta","L","1.6 16V 98",1090,K[3]),("Niva (2121)","2121","1","1.7 83",1285,K[4]),("Urban Niva","2121","U","1.7 83",1285,K[5])]}
