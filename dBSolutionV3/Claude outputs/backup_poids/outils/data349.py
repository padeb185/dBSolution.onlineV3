LOT="Lot 349 (1er janv. 2027) : Lexus IS NX RX, Jaguar XF"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_lexus_is200t_l349",_a+"IS 200t 245, boite automatique 8 1665"+_f,_u+"lexus/is/xe3/251019/"),
("adac_lexus_nx200t_l349",_a+"NX 200t 238 traction, boite automatique 6 1755"+_f,_u+"lexus/nx/az1/245393/"),
("adac_lexus_rx200t_l349",_a+"RX 200t 238 traction, boite automatique 6 1885"+_f,_u+"lexus/rx/al2/251418/"),
("adac_jaguar_xf_30ds_l349",_a+"XF 3.0 V6 Diesel S 275 Luxury, boite automatique 6 1820"+_f,_u+"jaguar/xf/x250/217429/"),
("adac_jaguar_xfp2_30ds_l349",_a+"XF 3.0 V6 Diesel S 275, boite automatique 8 1770"+_f,_u+"jaguar/xf/x250-facelift/228375/"),
]
K=[x[0] for x in S]
V={"Lexus":[("IS","XE30","1","IS 200t 2.0 Turbo 245",1665,K[0]),("NX","AZ10","1","NX 200t 2.0 Turbo 238",1755,K[1]),("RX","AL20","1","RX 200t 2.0 Turbo 238",1885,K[2])],
"Jaguar":[("XF","X250","1","3.0d S V6 275",1820,K[3]),("XF","X250","2","3.0d S V6 275",1770,K[4])]}
