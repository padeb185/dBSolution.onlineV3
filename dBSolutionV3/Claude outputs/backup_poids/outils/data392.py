LOT="Lot 392 (1er janv. 2027) : Hyundai et Audi"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_hyundai_i10_crdi75_l392",_a+"i10 1.1 CRDi Style 75, 5 portes, 1120 cm3 1115"+_f,_u+"hyundai/i10/1generation/212484/"),
("adac_hyundai_bayon2_90_l392",_a+"Bayon 1.0 T-GDI Select 90, boite 6, 998 cm3 1175"+_f,_u+"hyundai/bayon/1generation-facelift/346932/"),
("adac_hyundai_sonatanf_150_l392",_a+"Sonata 2.0 CRDi VGT Classic 150, 1991 cm3 1666"+_f,_u+"hyundai/sonata/4generation-facelift/214752/"),
("adac_hyundai_staria_177_l392",_a+"Staria 2.2 CRDi Trend 177 automatique, 9 places, 2199 cm3 2367"+_f,_u+"hyundai/staria/1generation/328208/"),
("adac_audi_a8d5_60tfsi_l392",_a+"A8 60 TFSI quattro tiptronic 460, 3996 cm3 2095"+_f,_u+"audi/a8/d5/312321/"),
("adac_audi_q4_45q_265_l392",_a+"Q4 45 e-tron quattro 265, 77 kWh net 2210"+_f,_u+"audi/q4-e-tron/fz/325866/"),
]
K=[x[0] for x in S]
V={"Hyundai":[("i10","PA","1","1.1 CRDi 75",1115,K[0]),("Bayon","BC3 CUV","2","1.0 T-GDi 90",1175,K[1]),("Sonata","NF","1","2.0 CRDi 150",1666,K[2]),("Staria","US4","1","2.2 CRDi 177",2367,K[3])],
"Audi":[("A8","D5","1","60 TFSI 460",2095,K[4]),("Q4 e-tron","FZ","1","45 e-tron quattro 265",2210,K[5])]}
