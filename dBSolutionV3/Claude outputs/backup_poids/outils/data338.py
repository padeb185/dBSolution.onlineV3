LOT="Lot 338 (1er janv. 2027) : Mini Countryman, Dacia Logan, Renault Megane, Mercedes Classe E"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_mini_f60p2_oned_l338",_a+"Countryman One D 116, boite 6 1515 (auto-data.net 1440, soit 75 kg de moins)"+_f,_u+"mini/countryman/f60-facelift/313328/"),
("adac_mini_f60p2_cooperd_l338",_a+"Countryman Cooper D 150, boite 6 1550"+_f,_u+"mini/countryman/f60-facelift/313330/"),
("adac_mini_f60p2_coopersd_l338",_a+"Countryman Cooper SD 190 Steptronic 1610"+_f,_u+"mini/countryman/f60-facelift/313334/"),
("adac_dacia_logan2_14_l338",_a+"Logan 1.4 75, boite 5 1050"+_f,_u+"dacia/logan/1generation-facelift/214778/"),
("adac_dacia_logan2_16_l338",_a+"Logan 1.6 Laureate (64 kW, 87 PS), boite 5 1055"+_f,_u+"dacia/logan/1generation-facelift/214781/"),
("adac_dacia_logan2_1616v_l338",_a+"Logan 1.6 16V 105 Laureate, boite 5 1135"+_f,_u+"dacia/logan/1generation-facelift/214782/"),
("adac_dacia_logan2_dci68_l338",_a+"Logan 1.5 dCi Ambiance (50 kW, 68 PS), boite 5 1140"+_f,_u+"dacia/logan/1generation-facelift/214783/"),
("adac_renault_megane3_dci105_l338",_a+"Megane dCi 110 FAP Expression 5 portes (78 kW, 106 PS), boite 6 1290"+_f,_u+"renault/megane/iii/219994/"),
("adac_renault_megane3p2_16_l338",_a+"Megane 1.6 16V 110 Expression 5 portes, boite 6 1290"+_f,_u+"renault/megane/iii-facelift/231615/"),
("adac_renault_megane4p2_phev_l338",_a+"Megane E-Tech Plug-in 160 Zen 5 portes 1605"+_f,_u+"renault/megane/iv-facelift/320494/"),
("adac_mercedes_w212_e350cdi265_l338",_a+"E 350 CDI BlueEFFICIENCY 265 berline 7G-TRONIC PLUS 1835"+_f,_u+"mercedes-benz/e-klasse/207-212/224364/"),
]
K=[x[0] for x in S]
V={"Mini":[("Countryman","F60","2","One D 1.5 116",1515,K[0]),("Countryman","F60","2","Cooper D 2.0 150",1550,K[1]),("Countryman","F60","2","Cooper SD 2.0 190",1610,K[2])],
"Dacia":[("Logan","L90","2","1.4 MPI 75",1050,K[3]),("Logan","L90","2","1.6 MPI 90",1055,K[4]),("Logan","L90","2","1.6 16V 105",1135,K[5]),("Logan","L90","2","1.5 dCi 70",1140,K[6])],
"Renault":[("Mégane","Z","1","1.5 dCi 105",1290,K[7]),("Mégane","Z","2","1.6 16v 110",1290,K[8]),("Mégane","B9A","2","E-Tech Plug-in 160",1605,K[9])],
"Mercedes-Benz":[("Classe E","W212","1","E 350 CDI 265",1835,K[10])]}
