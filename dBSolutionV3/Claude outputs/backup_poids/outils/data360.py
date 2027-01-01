LOT="Lot 360 (1er janv. 2027) : MG MG5 ZS HS, Abarth Grande Punto 600e"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_mg_mg5_lr156_l360",_a+"MG5 Electric Maximum Range Comfort 156 (61,1 kWh bruts) 1562"+_f,_u+"mg/mg5/1generation/323581/"),
("adac_mg_zs_15_l360",_a+"ZS 1.5 VTi-Tech 106 Comfort, boite manuelle 5 1231"+_f,_u+"mg/zs/2generation-facelift/326189/"),
("adac_mg_zs_10t_l360",_a+"ZS 1.0 T-GDI 111 Luxury, boite manuelle 6 1259"+_f,_u+"mg/zs/2generation-facelift/326191/"),
("adac_mg_hs_15t162_l360",_a+"HS 1.5T GDI 162 Comfort, boite manuelle 6 1469"+_f,_u+"mg/hs-ehs/1generation/327071/"),
("adac_mg_hs2_15t170_l360",_a+"HS 1.5T GDI 170 Comfort, boite manuelle 6 1625"+_f,_u+"mg/hs-ehs/2generation/336995/"),
("adac_abarth_gpunto155_l360",_a+"Grande Punto 155, boite manuelle 6 1260"+_f,_u+"abarth/punto/1generation/211716/"),
("adac_abarth_gpunto180_l360",_a+"Grande Punto Esseesse 180, boite manuelle 6 1260"+_f,_u+"abarth/punto/1generation/215677/"),
("adac_abarth_600e_scorp_l360",_a+"600e Scorpionissima 280 1700"+_f,_u+"abarth/600/1generation/337358/"),
]
K=[x[0] for x in S]
V={"MG":[("MG5","MG5 EV","1","Long Range 156",1562,K[0]),("MG ZS","ZS","1","1.5 106",1231,K[1]),("MG ZS","ZS","1","1.0 T-GDI 111",1259,K[2]),("MG HS","HS","1","1.5 T-GDI 162",1469,K[3]),("MG HS","HS (2024)","1","1.5 T-GDI 170",1625,K[4])],
"Abarth":[("Grande Punto","199","1","Grande Punto 1.4 T-Jet 155",1260,K[5]),("Grande Punto","199","1","Grande Punto esseesse 180",1260,K[6]),("600e","600","1","600e Scorpionissima 280",1700,K[7])]}
