LOT="Lot 353 (1er janv. 2027) : Mitsubishi Colt Lancer, BMW 520d E60, Fiat Punto, Jaguar F-Pace"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_mitsubishi_coltz30p2_turbo_l353",_a+"Colt 1.5 Turbo 150, nommee Ralliart 3 portes chez ADAC (CZT au referentiel), boite manuelle 5 1135"+_f,_u+"mitsubishi/colt/6generation-facelift/215950/"),
("adac_bmw_e60_520d_l353",_a+"520d DPF 163 berline, boite manuelle 6 1585"+_f,_u+"bmw/5er-reihe/e60-e61/203815/"),
("adac_mitsubishi_lancercs_13_l353",_a+"Lancer 1.3 82 berline, boite manuelle 5 1240"+_f,_u+"mitsubishi/lancer/7generation/996189/"),
("adac_mitsubishi_lancercs_20_l353",_a+"Lancer 2.0 135 Sport berline, boite manuelle 5 1345"+_f,_u+"mitsubishi/lancer/7generation/998554/"),
("adac_fiat_punto199p3_mjt95_l353",_a+"Punto 1.3 Multijet 95 5 portes, boite manuelle 5 1220"+_f,_u+"fiat/punto/199-facelift-2/280976/"),
("adac_jaguar_fpace_s380_l353",_a+"F-Pace 35t S AWD 380 (2995 cm3 essence), boite automatique 8 1861"+_f,_u+"jaguar/f-pace/x761/250472/"),
]
K=[x[0] for x in S]
V={"Mitsubishi":[("Colt","Z30","2","CZT 1.5 Turbo 150",1135,K[0]),("Lancer","CS","1","1.3 82",1240,K[2]),("Lancer","CS","1","2.0 135",1345,K[3])],
"BMW":[("Série 5","E60","1","520d 163",1585,K[1])],
"Fiat":[("Punto","199","3","1.3 Multijet 95",1220,K[4])],
"Jaguar":[("F-Pace","X761","1","S 3.0 V6 SC 380",1861,K[5])]}
