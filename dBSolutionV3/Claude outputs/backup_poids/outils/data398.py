LOT="Lot 398 (1er janv. 2027) : Alfa Romeo 145 146 147, Subaru Impreza"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_alfa_145_td90_l398",_a+"145 2.0 TD 90, 3 portes, 1929 cm3 (nommee 1.9 TD dans la reference) 1210"+_f,_u+"alfa-romeo/145/930-facelift/984040/"),
("adac_alfa_146_td90_l398",_a+"146 2.0 TD 90, 1929 cm3 (nommee 1.9 TD dans la reference) 1245"+_f,_u+"alfa-romeo/146/930-facelift/984041/"),
("adac_alfa_147_170_l398",_a+"147 1.9 JTDM 16V Veloce Q2 170, 5 portes, 1910 cm3 1385"+_f,_u+"alfa-romeo/147/937-facelift-2/217438/"),
("adac_subaru_impreza4_20_l398",_a+"Impreza 2.0i Active 150, 5 portes, 1995 cm3 1400"+_f,_u+"subaru/impreza/iv-facelift/251741/"),
]
K=[x[0] for x in S]
V={"Alfa Romeo":[("145","930","1","1.9 TD 90",1210,K[0]),("146","930","1","1.9 TD 90",1245,K[1]),("147","937","1","1.9 JTD 170",1385,K[2])],
"Subaru":[("Impreza","GJ","1","2.0 150",1400,K[3])]}
