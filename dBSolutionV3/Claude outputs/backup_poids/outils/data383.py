LOT="Lot 383 (1er janv. 2027) : Peugeot 208, 508, Citroen C2 VTS, Saxo VTS"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_peugeot_508r8_pt225_l383",_a+"508 1.6 PureTech 225 GT EAT8 berline 1495"+_f,_u+"peugeot/508/2generation/301164/"),
("adac_peugeot_508r8p2_pt130_l383",_a+"508 1.2 PureTech 130 Allure EAT8 berline, 131 ch a l ADAC 1501"+_f,_u+"peugeot/508/2generation-facelift/327328/"),
("adac_peugeot_208a9_thp165_l383",_a+"208 1.6 THP 165 Allure 3 portes (GT au referentiel) 1260"+_f,_u+"peugeot/208/1generation-facelift/246812/"),
("adac_citroen_c2_vts_l383",_a+"C2 1.6 16V VTS Gold-Edition, 1587 cm3, 122 ch a l ADAC (125 au referentiel) 1159"+_f,_u+"citroen/c2/1generation/281036/"),
("adac_citroen_saxo_vts_l383",_a+"Saxo 1.6 16V VTS 3 portes, 118 ch a l ADAC (120 au referentiel) 935 (peut-etre sans conducteur)"+_f,_u+"citroen/saxo/1generation-facelift/990652/"),
]
K=[x[0] for x in S]
V={"Peugeot":[("508","R8","1","GT 1.6 PureTech 225 EAT8",1495,K[0]),("508","R8","2","1.2 PureTech 130 EAT8",1501,K[1]),("208","A9","2","GT 1.6 THP 165",1260,K[2])],
"Citroën":[("C2","JM","1","VTS 1.6 16v 125",1159,K[3]),("Saxo","S0","2","VTS 1.6 16v 120",935,K[4])]}
