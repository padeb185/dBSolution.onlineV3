LOT="Lot 432 (1er janv. 2027) : voiturettes, Hummer H3, Koenigsegg CCR"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
_p=" (peut-etre sans conducteur)"
_q=" (peut-etre sans conducteur ni batterie)"
S=[
("adac_aixam_minauto_d_l432",_a+"Minauto Access Diesel, 479 cm3, 8 ch (7 dans la reference), 10/23 - 02/26 425"+_p+_f,_u+"aixam/minauto/2generation/332662/"),
("adac_aixam_minauto_e_l432",_a+"eMinauto Access, batterie 5,5 kWh (8 dans la reference), 8 ch, 11/23 - 02/26 425"+_q+_f,_u+"aixam/minauto/2generation/337249/"),
("adac_ligier_js50_dci_l432",_a+"JS 50 Diesel DCI Revolution Sport Young, 480 cm3, 8 ch, 09/19 - 10/24 400"+_p+_f,_u+"ligier/js-50/1generation/324266/"),
("adac_ligier_js50_revo_l432",_a+"JS 50 REVO D+ Select, 500 cm3, 8 ch, des 06/25 400"+_p+_f,_u+"ligier/js-50/2generation/340719/"),
("adac_ligier_js50_e8_l432",_a+"JS 50 Elektro Select, batterie 8,28 kWh, 8 ch, 10/24 - 06/25 400"+_q+_f,_u+"ligier/js-50/2generation/337250/"),
("adac_microcar_due_l432",_a+"Due 5 Diesel Progress ACT Initial, 498 cm3, 8 ch (7 dans la reference), 09/18 - 09/19 400"+_p+_f,_u+"microcar/due/1generation-facelift/324282/"),
("adac_hummer_h3_53_l432",_a+"H3 5.3 V8 Luxury Automatik 305 (304 dans la reference), 5328 cm3, 05/08 - 04/10 2374"+_f,_u+"hummer/h3/3generation/214344/"),
("adac_koenigsegg_ccr_l432",_a+"CCR 806, 4700 cm3, 03/03 - 03/05 1255"+_p+_f,_u+"koenigsegg/ccr/1generation/261306/"),
]
K=[x[0] for x in S]
V={"Aixam":[("Minauto","Minauto","1","Diesel 0.5 7",425,K[0]),("Minauto","Minauto","1","e-Minauto 8",425,K[1])],
"Ligier":[("JS50","JS50","1","DCI 0.5 8",400,K[2]),("JS50","JS50 (2024)","1","Diesel REVO D+ 0.5 8",400,K[3]),("JS50","JS50 (2024)","1","Électrique 8",400,K[4])],
"Microcar":[("Due","Due","1","Diesel 0.5 7",400,K[5])],
"Hummer":[("H3","H3","1","Alpha 5.3 V8 304",2374,K[6])],
"Koenigsegg":[("CCR","CCR","1","4.7 V8 Compresseur 806",1255,K[7])]}
