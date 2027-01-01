LOT="Lot 395 (1er janv. 2027) : Alfa Romeo 4C, Subaru Outback"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_alfa_4c_240_l395",_a+"4C coupe 240, 1742 cm3 970 (peut-etre sans conducteur)"+_f,_u+"alfa-romeo/4c/960/238417/"),
("adac_subaru_outback2_h6_l395",_a+"Outback 3.0 H6 Automatik 209, 3000 cm3 1610"+_f,_u+"subaru/outback/ii-facelift/993362/"),
]
K=[x[0] for x in S]
V={"Alfa Romeo":[("4C","960","1","4C 1.75 TBi 240",970,K[0])],
"Subaru":[("Outback","BE","2","3.0 H6 209",1610,K[1])]}
