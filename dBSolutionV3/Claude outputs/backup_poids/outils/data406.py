LOT="Lot 406 (1er janv. 2027) : Suzuki, Mitsubishi, Lancia Ypsilon"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
_p=" (peut-etre sans conducteur)"
S=[
("adac_suzuki_wagonr1_65_l406",_a+"Wagon R+ 1.0 65, 996 cm3 875"+_p+_f,_u+"suzuki/wagon-rplus/1generation/258660/"),
("adac_suzuki_wagonr2_ddis_l406",_a+"Wagon R+ 1.3 DDiS Club City 69 (70 dans la reference), 1248 cm3 1055"+_f,_u+"suzuki/wagon-rplus/2generation-facelift/282061/"),
("adac_suzuki_swift3_68_l406",_a+"Swift 1.3 GLS 68, 3 portes, 1298 cm3 805"+_p+_f,_u+"suzuki/swift/3generation/984678/"),
("adac_mitsu_outlander4_306_l406",_a+"Outlander 2.4 Plug-In Hybrid Basis 4WD 306, 22,7 kWh 2070"+_f,_u+"mitsubishi/outlander/4generation/337157/"),
("adac_mitsu_eclipsecross2_218_l406",_a+"Eclipse Cross EV Diamant Plus 218 (220 dans la reference), 87 kWh 1922"+_f,_u+"mitsubishi/eclipse-cross/2generation/344316/"),
("adac_mitsu_eclipsecross1_22_l406",_a+"Eclipse Cross 2.2 Diesel ClearTec Plus 4WD Automatik 148, 2268 cm3 1758"+_f,_u+"mitsubishi/eclipse-cross/1generation/297922/"),
("adac_lancia_ypsilon843_70_l406",_a+"Ypsilon 1.3 jtd Multijet 70, 1248 cm3 1120"+_f,_u+"lancia/ypsilon/843/996050/"),
]
K=[x[0] for x in S]
V={"Suzuki":[("Wagon R+","MM","1","1.0 65",875,K[0]),("Wagon R+","MM","1","1.3 DDiS 70",1055,K[1]),("Swift","AA/AB","1","1.3 68",805,K[2])],
"Mitsubishi":[("Outlander PHEV","GN","1","2.4 PHEV 306",2070,K[3]),("Eclipse Cross","RHN","1","Long Range 220",1922,K[4]),("Eclipse Cross","GK","1","2.2 DI-D 148",1758,K[5])],
"Lancia":[("Ypsilon","843","1","1.3 Multijet 70",1120,K[6])]}
