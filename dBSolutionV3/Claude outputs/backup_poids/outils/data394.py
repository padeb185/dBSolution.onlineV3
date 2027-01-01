LOT="Lot 394 (1er janv. 2027) : Volvo S70 et V40"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/volvo/"
_s=_u+"s70-v70-xc70/1generation/"
S=[
("adac_volvo_s70_126_l394",_a+"S70 2.0 126 berline, 1984 cm3 1444"+_f,_s+"984703/"),
("adac_volvo_s70_144_l394",_a+"S70 2.5 144 berline, 2435 cm3 1445"+_f,_s+"984704/"),
("adac_volvo_s70_170_l394",_a+"S70 2.4 170 berline (07/1999-05/2000), 2435 cm3 1457 ; nommee 2.5 20v dans la reference"+_f,_s+"990041/"),
("adac_volvo_s70_193_l394",_a+"S70 2.4T 193 berline, 2435 cm3 1482"+_f,_s+"984706/"),
("adac_volvo_s70_t5_l394",_a+"S70 T5 240 (236 dans la reference) berline, 2319 cm3 1487"+_f,_s+"984707/"),
("adac_volvo_s70_r_l394",_a+"S70 R 250 berline, 2319 cm3 1524"+_f,_s+"985151/"),
("adac_volvo_s70_25d_l394",_a+"S70 2.5D 140 berline, 2461 cm3 1544"+_f,_s+"984708/"),
("adac_volvo_v40_t2_l394",_a+"V40 T2 120 (122 dans la reference), 1596 cm3 1463"+_f,_u+"s40-v40-v50/3generation/236015/"),
]
K=[x[0] for x in S]
m=("S70 / V70","P80","1")
V={"Volvo":[m+("2.0 126",1444,K[0]),m+("2.5 10v 144",1445,K[1]),m+("2.5 20v 170",1457,K[2]),m+("2.4 T 193",1482,K[3]),m+("T5 236",1487,K[4]),m+("R 250",1524,K[5]),m+("2.5 TDI 140",1544,K[6]),("V40","P1-V40","1","T2 122",1463,K[7])]}
