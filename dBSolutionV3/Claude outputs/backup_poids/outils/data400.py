LOT="Lot 400 (1er janv. 2027) : Isuzu D-Max Trooper, Lotus, Fiat Panda 141"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
_p=" (peut-etre sans conducteur)"
S=[
("adac_isuzu_dmax3f2_22_l400",_a+"D-MAX simple cabine 2.2 Diesel L 2WD 163, 2164 cm3 1900"+_f,_u+"isuzu/d-max/3generation-facelift-2/350988/"),
("adac_isuzu_trooper2_v6_l400",_a+"Trooper 3.5 V6 215, 3 portes, 3494 cm3 1939"+_f,_u+"isuzu/trooper/2generation/990760/"),
("adac_isuzu_trooper2_dti_l400",_a+"Trooper 3.0 DTI 159, 3 portes, 2999 cm3 2039"+_f,_u+"isuzu/trooper/2generation/990762/"),
("adac_lotus_3eleven_416_l400",_a+"3-Eleven Road 416, 3456 cm3 925"+_p+_f,_u+"lotus/3-eleven/1generation/261083/"),
("adac_lotus_2eleven_255_l400",_a+"2-Eleven Road 256 (255 dans la reference), 1796 cm3 670"+_p+_f,_u+"lotus/2-eleven/1generation/261082/"),
("adac_lotus_esprit_v8_l400",_a+"Esprit V8 GT 354, 3506 cm3 1325"+_p+_f,_u+"lotus/esprit/s3/108633/"),
("adac_lotus_elise_cup250_l400",_a+"Elise Cup 250 246 (245 dans la reference), 1798 cm3 924"+_p+_f,_u+"lotus/elise/s3/298804/"),
("adac_fiat_panda141_750_l400",_a+"Panda 750 Fire Crazy 34, 769 cm3 700"+_p+_f,_u+"fiat/panda/141-facelift-2/289719/"),
("adac_fiat_panda141_1000_l400",_a+"Panda 1000 Fire 44 (45 dans la reference), 999 cm3 700"+_p+_f,_u+"fiat/panda/141-facelift-2/253580/"),
]
K=[x[0] for x in S]
V={"Isuzu":[("D-Max","RG","2","2.2 Ddi 163",1900,K[0]),("Trooper","UBS","2","3.5 V6 215",1939,K[1]),("Trooper","UBS","2","3.0 DTI 159",2039,K[2])],
"Lotus":[("3-Eleven","3-Eleven","1","Road 3.5 V6 Compresseur 416",925,K[3]),("2-Eleven","2-Eleven","1","1.8 Compresseur 255",670,K[4]),("Esprit","X180","1","V8 3.5 Biturbo 354",1325,K[5]),("Elise","S3","1","Cup 250 1.8 Compresseur 245",924,K[6])],
"Fiat":[("Panda","141","2","750 Fire 34",700,K[7]),("Panda","141","2","1000 Fire 45",700,K[8])]}
