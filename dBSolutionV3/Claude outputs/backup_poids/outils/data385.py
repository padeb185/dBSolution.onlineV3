LOT="Lot 385 (1er janv. 2027) : Hyundai Accent Getz, Honda NSX CR-Z"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_hyundai_accentmc_crdi110_l385",_a+"Accent 1.5 CRDi GLS 110, 1493 cm3 1227"+_f,_u+"hyundai/accent/3generation/205270/"),
("adac_hyundai_accentlc_crdi82_l385",_a+"Accent 1.5 CRDi GLS 82, 1493 cm3 1205"+_f,_u+"hyundai/accent/2generation-facelift/995196/"),
("adac_hyundai_getz_crdi88_l385",_a+"Getz 1.5 CRDi GLS 88 3 portes, 1493 cm3 1187"+_f,_u+"hyundai/getz/1generation-facelift/203903/"),
("adac_honda_nsx_nc1_l385",_a+"NSX 581 1847"+_f,_u+"honda/nsx/2generation/261128/"),
("adac_honda_crz_137_l385",_a+"CR-Z 1.5 Hybrid S 137, 1497 cm3 1159 (peut-etre sans conducteur)"+_f,_u+"honda/cr-z/1generation-facelift/316992/"),
]
K=[x[0] for x in S]
V={"Hyundai":[("Accent","MC","1","1.5 CRDi 110",1227,K[0]),("Accent","LC","1","1.5 CRDi 82",1205,K[1]),("Getz","TB","2","1.5 CRDi 88",1187,K[2])],
"Honda":[("NSX","NC1","1","3.5 V6 Hybrid 581",1847,K[3]),("CR-Z","ZF1","1","1.5 IMA 137",1159,K[4])]}
