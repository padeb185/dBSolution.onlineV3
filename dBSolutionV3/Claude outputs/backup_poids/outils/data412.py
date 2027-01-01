LOT="Lot 412 (1er janv. 2027) : Aston Martin Vanquish S, McLaren Artura, Lexus ES"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_aston_vanquishs_603_l412",_a+"Vanquish Coupe S Touchtronic 603 (600 dans la reference), 5935 cm3 1814"+_f,_u+"aston-martin/vanquish/2generation/281644/"),
("adac_mclaren_artura_700_l412",_a+"Artura 700 (ab 02/24), 2993 cm3 1498"+_f,_u+"mclaren/supercar-series/1generation/333205/"),
("adac_lexus_es300h_awd_l412",_a+"ES 300h Comfort E-FOUR 201, 2487 cm3 (ab 09/26) 1955"+_f,_u+"lexus/es/xz2/351329/"),
]
K=[x[0] for x in S]
V={"Aston Martin":[("Vanquish","VH","1","Vanquish S 5.9 600",1814,K[0])],
"McLaren":[("Artura","P16 Artura","2","3.0 V6 Biturbo Hybride 700",1498,K[1])],
"Lexus":[("ES","ES (2026)","1","ES 300h AWD 2.5 Hybride 201",1955,K[2])]}
