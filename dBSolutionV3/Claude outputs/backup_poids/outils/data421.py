LOT="Lot 421 (1er janv. 2027) : Mercedes Viano, Dacia Striker, Mini classique"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_mercedes_viano639f_35_l421",_a+"Viano kompakt 3.5 Trend Automatik 258, 3498 cm3 2040"+_f,_u+"mercedes-benz/viano/639-facelift/225053/"),
("adac_dacia_striker_140_l421",_a+"Striker mild hybrid-G 140 Essential 140, 1199 cm3 1475"+_f,_u+"dacia/striker/1generation/353245/"),
("adac_mini_classic_13_l421",_a+"MINI Classic Hatch 1.3 63 (09/96 - 12/00), 1275 cm3 770"+_f,_u+"mini/mini/mk-vii-facelift-7/984682/"),
("adac_mini_classic_cooper_l421",_a+"MINI Classic Hatch 1.3 Classic Cooper 63 (04/00 - 12/00), 1275 cm3 770"+_f,_u+"mini/mini/mk-vii-facelift-7/981795/"),
]
K=[x[0] for x in S]
V={"Mercedes-Benz":[("Viano","W639","2","Viano 3.5 258",2040,K[0])],"Dacia":[("Striker","CMF-B","1","Mild Hybrid-G 140",1475,K[1])],
"Mini":[("Mini","ADO15","Mk6-7","1.3i 63",770,K[2]),("Mini","ADO15","Mk6-7","Cooper 1.3 63",770,K[3])]}
