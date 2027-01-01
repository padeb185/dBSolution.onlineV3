LOT="Lot 351 (1er janv. 2027) : Fiat Panda 319, Ford B-Max, Lexus GS, Chevrolet Malibu"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_fiat_panda319_mjt95_l351",_a+"Panda 1.3 Multijet 95 Lounge, traction, boite manuelle 5 1120"+_f,_u+"fiat/panda/312/250245/"),
("adac_ford_bmax_14_l351",_a+"B-MAX 1.4 90 Ambiente, boite manuelle 5 1275"+_f,_u+"ford/b-max/1generation/231924/"),
("adac_lexus_gs250_l351",_a+"GS 250 209, boite automatique 6 1715"+_f,_u+"lexus/gs/l10/232991/"),
("adac_lexus_gs200t_l351",_a+"GS 200t 245, boite automatique 8 1745"+_f,_u+"lexus/gs/l10-facelift/264805/"),
("adac_chevrolet_malibu_24_l351",_a+"Malibu 2.4 167 LTZ, boite manuelle 6 1595"+_f,_u+"chevrolet/malibu/1generation/233377/"),
("adac_chevrolet_malibu_20d_l351",_a+"Malibu 2.0 D 160 LT+, boite manuelle 6 1670"+_f,_u+"chevrolet/malibu/1generation/233379/"),
]
K=[x[0] for x in S]
V={"Fiat":[("Panda","319","1","1.3 Multijet 95",1120,K[0])],
"Ford":[("B-Max","JK8","1","1.4 90",1275,K[1])],
"Lexus":[("GS","L10","1","GS 250 2.5 V6 209",1715,K[2]),("GS","L10","1","GS 200t 2.0 Turbo 245",1745,K[3])],
"Chevrolet":[("Malibu","V300","1","2.4 167",1595,K[4]),("Malibu","V300","1","2.0 VCDi 160",1670,K[5])]}
