LOT="Lot 396 (1er janv. 2027) : Alfa Romeo 8C, Opel Antara Vectra Tigra"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_alfa_8c_450_l396",_a+"8C coupe 450, 4691 cm3 1660"+_f,_u+"alfa-romeo/8c/920/260963/"),
("adac_opel_antara_127_l396",_a+"Antara 2.0 CDTI 127 traction, 1991 cm3 1845"+_f,_u+"opel/antara/1generation/216068/"),
("adac_opel_antara_150_l396",_a+"Antara 2.0 CDTI Edition 150 traction, 1991 cm3 1845"+_f,_u+"opel/antara/1generation/220107/"),
("adac_opel_vectrac_140_l396",_a+"Vectra 1.8 140, 5 portes, 1796 cm3 1393"+_f,_u+"opel/vectra/c-facelift/205138/"),
("adac_opel_vectrab_136_l396",_a+"Vectra 2.0 16V 136, 5 portes, 1998 cm3 1388"+_f,_u+"opel/vectra/b/984004/"),
("adac_opel_tigra2_70_l396",_a+"Tigra Twintop 1.3 CDTI Enjoy 70, 1248 cm3 1278"+_f,_u+"opel/tigra/2generation/201262/"),
]
K=[x[0] for x in S]
V={"Alfa Romeo":[("8C Competizione","8C","1","8C 4.7 V8 450",1660,K[0])],
"Opel":[("Antara","Antara","1","2.0 CDTI 127",1845,K[1]),("Antara","Antara","1","2.0 CDTI 150",1845,K[2]),("Vectra","Vectra C","1","1.8 140",1393,K[3]),("Vectra","Vectra B","1","2.0 16V 136",1388,K[4]),("Tigra","Tigra TwinTop","1","1.3 CDTI 70",1278,K[5])]}
