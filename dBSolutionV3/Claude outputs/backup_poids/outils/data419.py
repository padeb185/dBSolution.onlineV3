LOT="Lot 419 (1er janv. 2027) : DS N4 et N8, VW Passat B5, Renault Kangoo"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_vw_passatb5f_136_l419",_a+"Passat 2.0 TDI DPF 136, berline, 1968 cm3 1445"+_f,_u+"vw/passat/b5-facelift/997230/"),
("adac_renault_kangoo1_19d_l419",_a+"Kangoo 1.9 D eco RN 55, 1870 cm3 1175"+_f,_u+"renault/kangoo/i/985603/"),
("adac_ds_n4_hyb145_l419",_a+"N4 Hybrid 145 Pallas 145, 1199 cm3 1463"+_f,_u+"ds-automobiles/n4/1generation/340330/"),
("adac_ds_n4_phev225_l419",_a+"N4 Plug-in-Hybrid 225 Pallas 224 (225 dans la reference), 1598 cm3 1693"+_f,_u+"ds-automobiles/n4/1generation/340334/"),
("adac_ds_n4_bhdi130_l419",_a+"N4 BlueHDi 130 Pallas Automatik 130, 1499 cm3 1436"+_f,_u+"ds-automobiles/n4/1generation/348456/"),
("adac_ds_n4_etense213_l419",_a+"N4 E-Tense Pallas 213, 58,3 kWh net 1792"+_f,_u+"ds-automobiles/n4/1generation/340338/"),
("adac_ds_n8_74_l419",_a+"N8 Pallas 73,7 kWh net, 258 ch maxi (230 dans la reference, version identifiee par la batterie) 2132"+_f,_u+"ds-automobiles/n8/1generation/337926/"),
("adac_ds_n8_97_l419",_a+"N8 Long Range Pallas 97,2 kWh net, 281 ch maxi (245 dans la reference, version identifiee par la batterie) 2180"+_f,_u+"ds-automobiles/n8/1generation/337927/"),
("adac_ds_n8_97awd_l419",_a+"N8 Long Range Pallas AWD 97,2 kWh net, 375 ch maxi (350 dans la reference, version identifiee par la transmission et la batterie) 2289"+_f,_u+"ds-automobiles/n8/1generation/341086/"),
]
K=[x[0] for x in S]
V={"Volkswagen":[("Passat","B5","2","2.0 TDI 136",1445,K[0])],"Renault":[("Kangoo","KC","1","1.9 D 55",1175,K[1])],
"DS Automobiles":[("N°4","D41","2","1.2 Hybrid 145",1463,K[2]),("N°4","D41","2","E-Tense 225",1693,K[3]),("N°4","D41","2","1.5 BlueHDi 130",1436,K[4]),("N°4","D41","2","E-Tense 213",1792,K[5]),
("N°8","STLA-M","1","E-Tense 230",2132,K[6]),("N°8","STLA-M","1","E-Tense 245",2180,K[7]),("N°8","STLA-M","1","E-Tense 4x4 350",2289,K[8])]}
