# Les cles sans suffixe l433 sont des sources deja presentes (meme voiture, listee deux fois ou autre carburant)
LOT="Lot 433 (1er janv. 2027) : Ligier JS50, Koenigsegg, Morgan Aero"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
_q=" (peut-etre sans conducteur ni batterie)"
S=[
("adac_ligier_js50_e12_l433",_a+"JS 50 Elektro Elite, batterie 12,42 kWh, 8 ch, 10/24 - 06/25 400"+_q+_f,_u+"ligier/js-50/2generation/337252/"),
("adac_ligier_js50_e11_l433",_a+"JS 50 Elektro Select, batterie 11,04 kWh, 8 ch, des 06/25 400"+_q+_f,_u+"ligier/js-50/2generation/352763/"),
("adac_koenigsegg_cc8s_l433",_a+"CC8S 655, 4600 cm3 1250 (peut-etre sans conducteur ; poids a sec constructeur 1175)"+_f,_u+"koenigsegg/cc8s/1generation/261302/"),
("koenigsegg_ts_one1_l433","Koenigsegg (koenigsegg.com, site du constructeur), page Technical specifications lue le 01/01/2027 : One:1, 1 MW a 7500 tr/min, Curb weight 1360 kg (tous fluides plus 50 % de carburant) ; l ADAC donne 1435 ; ATTENTION base differente : Curb weight du constructeur (pas DIN)"+_f,"https://www.koenigsegg.com/technical-specifications-one1"),
]
K=[x[0] for x in S]
V={"Ligier":[("JS50","JS50 (2024)","1","Électrique Haute Performance 8",400,K[0]),("JS50","JS50 (2024)","1","Électrique B11 8",400,K[1])],
"Koenigsegg":[("CC8S","CC8S","1","4.7 V8 Compresseur 655",1250,K[2]),("One:1","Agera","1","5.0 V8 Biturbo 1360",1360,K[3]),("Agera RS","Agera","1","5.0 V8 Biturbo 1176",1395,"koenigsegg_ts_agera_rs")],
"Morgan Aero":[("Aero 8","Series I","1","4.4 V8 286",1145,"adac_morgan_aero8_44_l381"),("Aero 8","Series IV","1","4.8 V8 367",1175,"adac_morgan_aero8_48_l399"),("Aero SuperSports","SuperSports","1","4.8 V8 367",1220,"adac_morgan_aerosupersports_l381")]}
