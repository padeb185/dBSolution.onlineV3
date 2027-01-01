LOT="Lot 345 (1er janv. 2027) : Audi A3 A4, Kia Optima, Toyota Corolla E120, Renault Scenic 4, VW Polo 9N"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_audi_a4b9_30tdi272_l345",_a+"A4 berline 3.0 TDI 272 quattro tiptronic, boite automatique 8 1735"+_f,_u+"audi/a4/b9/250289/"),
("adac_audi_a4b9p2_50tdi_l345",_a+"A4 berline 50 TDI 286 quattro tiptronic, boite automatique 8 1765"+_f,_u+"audi/a4/b9-facelift/297575/"),
("adac_audi_a38vp2_20tdi184_l345",_a+"A3 2.0 TDI 184 design quattro S tronic, 3 portes 1470"+_f,_u+"audi/a3/8v-facelift/257975/"),
("adac_kia_optimatf_20_l345",_a+"Optima 2.0 165 Attract, boite manuelle 6 1496"+_f,_u+"kia/optima/tf/238258/"),
("adac_kia_optimajf_20_l345",_a+"Optima 2.0 163 Edition 7 berline, boite manuelle 6 1530"+_f,_u+"kia/optima/jf/251012/"),
("adac_toyota_corollae12_d4d90_l345",_a+"Corolla 2.0 D-4D 90 C 3 portes, boite manuelle 5 1345"+_f,_u+"toyota/corolla/e12/108321/"),
("adac_toyota_corollae12_d4d116_l345",_a+"Corolla 2.0 D-4D 116 Luna 3 portes, boite manuelle 5 1360"+_f,_u+"toyota/corolla/e12/996324/"),
("adac_renault_scenic4_hybridassist_l345",_a+"Scenic ENERGY dCi 110 Hybrid Assist Experience, boite manuelle 6 1583"+_f,_u+"renault/scenic/iv/269188/"),
("adac_renault_scenic4_bluedci150_l345",_a+"Scenic BLUE dCi 150 Limited (1750 cm3), boite manuelle 6 1637"+_f,_u+"renault/scenic/iv/293764/"),
("adac_vw_polo9n_14tdi75_l345",_a+"Polo 1.4 TDI 75 3 portes, boite manuelle 5 1163"+_f,_u+"vw/polo/iv/107809/"),
]
K=[x[0] for x in S]
V={"Audi":[("A4","B9","1","3.0 TDI 272",1735,K[0]),("A4","B9","2","50 TDI 286",1765,K[1]),("A3","8V","2","2.0 TDI 184",1470,K[2])],
"Kia":[("Optima","TF","1","2.0 CVVT 165",1496,K[3]),("Optima","JF","1","2.0 GDI 163",1530,K[4])],
"Toyota":[("Corolla","E120","1","2.0 D-4D 90",1345,K[5]),("Corolla","E120","1","2.0 D-4D 116",1360,K[6])],
"Renault":[("Scénic","JFA","1","Hybrid Assist 1.5 dCi 110",1583,K[7]),("Scénic","JFA","1","1.7 Blue dCi 150",1637,K[8])],
"Volkswagen":[("Polo","9N","1","1.4 TDI 75",1163,K[9])]}
