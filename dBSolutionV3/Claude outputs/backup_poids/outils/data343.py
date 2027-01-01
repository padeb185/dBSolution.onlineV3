LOT="Lot 343 (1er janv. 2027) : Ford Focus et Kuga, Hyundai i30 et i20, Mercedes Classe A"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_ford_focus2_14_l343",_a+"Focus 1.4 80 Ambiente 3 portes, boite 5 1229"+_f,_u+"ford/focus/ii/999294/"),
("adac_ford_focus2_18_l343",_a+"Focus 1.8 125 Style 3 portes, boite 5 1288"+_f,_u+"ford/focus/ii/211234/"),
("adac_ford_focus2p2_16_l343",_a+"Focus 1.6 Ti-VCT 115 Style 3 portes, boite 5 1239"+_f,_u+"ford/focus/ii-facelift/212128/"),
("adac_ford_kuga2_tdci120_l343",_a+"Kuga 2.0 TDCi 120 Trend 2x4, boite 6 1614"+_f,_u+"ford/kuga/ii/243970/"),
("adac_ford_kuga2p2_tdci180_l343",_a+"Kuga 2.0 TDCi 180 Business Edition 4x4, boite 6 1702"+_f,_u+"ford/kuga/ii-facelift/259664/"),
("adac_hyundai_i30fd2_crdi90_l343",_a+"i30 1.6 CRDi 90 Classic (2010-2011) 5 portes, boite 6 1366"+_f,_u+"hyundai/i30/1generation-facelift/224428/"),
("adac_hyundai_i20gb_14_l343",_a+"i20 Coupe 1.4 100 Trend 3 portes, boite 6 1085"+_f,_u+"hyundai/i20/2generation/247397/"),
("adac_mercedes_w169p2_a160_l343",_a+"A 160 BlueEFFICIENCY 95 Classic 3 portes, boite 5 1215"+_f,_u+"mercedes-benz/a-klasse/169-facelift/218579/"),
]
K=[x[0] for x in S]
V={"Ford":[("Focus","C307","1","1.4 80",1229,K[0]),("Focus","C307","1","1.8 125",1288,K[1]),("Focus","C307","2","1.6 Ti-VCT 115",1239,K[2]),("Kuga","C520","1","2.0 TDCi 120",1614,K[3]),("Kuga","C520","2","2.0 TDCi 180",1702,K[4])],
"Hyundai":[("i30","FD","2","1.6 CRDi 90",1366,K[5]),("i20","GB","1","1.4 100",1085,K[6])],
"Mercedes-Benz":[("Classe A","W169","2","A 160 95",1215,K[7])]}
