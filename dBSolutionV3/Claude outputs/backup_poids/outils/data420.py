LOT="Lot 420 (1er janv. 2027) : DS N7, DS7, DS4, DS9"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ds-automobiles/"
S=[
("adac_ds_n7_hyb145_l420",_a+"N7 Hybrid Pallas 145, 1199 cm3 1556"+_f,_u+"n7/1generation/351181/"),
("adac_ds_n7_74_l420",_a+"N7 E-Tense Pallas 73,7 kWh net, 258 ch (230 dans la reference, version identifiee par la batterie) 2091"+_f,_u+"n7/1generation/351182/"),
("adac_ds_n7_97_l420",_a+"N7 E-Tense Long Range Pallas 97,2 kWh net, 281 ch (245 dans la reference, version identifiee par la batterie) 2138"+_f,_u+"n7/1generation/351187/"),
("adac_ds_n7_97awd_l420",_a+"N7 E-Tense Long Range Pallas AWD 97,2 kWh net, 375 ch (350 dans la reference, version identifiee par la transmission et la batterie) 2252"+_f,_u+"n7/1generation/351190/"),
("adac_ds_ds9_225_l420",_a+"DS 9 PureTech 225 Performance Line+ 225, 1598 cm3 1615"+_f,_u+"ds-9/1generation/319774/"),
("adac_ds_ds7f_130d_l420",_a+"DS 7 BlueHDi 130 Bastille Automatik 130, 1499 cm3 1651"+_f,_u+"ds-7/1generation-facelift/325847/"),
("adac_ds_ds4_225_l420",_a+"DS 4 PureTech 225 Performance Line+ 224 (225 dans la reference), 1598 cm3 1419"+_f,_u+"ds-4/2generation/321093/"),
]
K=[x[0] for x in S]
V={"DS Automobiles":[("N°7","STLA-M","1","1.2 Hybrid 145",1556,K[0]),("N°7","STLA-M","1","E-Tense 230",2091,K[1]),("N°7","STLA-M","1","E-Tense 245",2138,K[2]),("N°7","STLA-M","1","E-Tense 4x4 350",2252,K[3]),
("DS9","X83","1","1.6 PureTech 225",1615,K[4]),("DS7","X74","2","1.5 BlueHDi 130",1651,K[5]),("DS4","D41","1","1.6 PureTech 225",1419,K[6])]}
