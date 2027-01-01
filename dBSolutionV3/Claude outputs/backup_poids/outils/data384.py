LOT="Lot 384 (1er janv. 2027) : Saab 9-3, Renault Clio Megane Scenic"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_saab_93_130_l384",_a+"9-3 2.0i 130, 1985 cm3 1375"+_f,_u+"saab/9-3/1generation/985671/"),
("adac_saab_93_150_l384",_a+"9-3 2.0t 150, 1985 cm3 1325 (peut-etre sans conducteur)"+_f,_u+"saab/9-3/1generation/992424/"),
("adac_saab_93_185_l384",_a+"9-3 2.0 Turbo 185, 1985 cm3 1390"+_f,_u+"saab/9-3/1generation/985672/"),
("adac_saab_93ii_122_l384",_a+"9-3 1.8i Linear 122, 1796 cm3 1440"+_f,_u+"saab/9-3/2generation/996597/"),
("adac_renault_clio5p2_sce65_l384",_a+"Clio SCe 65 Evolution, 999 cm3, 67 ch a l ADAC (65 au referentiel) 1124"+_f,_u+"renault/clio/v-facelift/328976/"),
("adac_renault_megane4_dci90_l384",_a+"Megane ENERGY dCi 90 Experience, 1461 cm3, 5 portes 1280"+_f,_u+"renault/megane/iv/251507/"),
("adac_renault_scenic3p2_dci160_l384",_a+"Scenic dCi 160 FAP Bose Edition, 1995 cm3, boite manuelle 6 1595"+_f,_u+"renault/scenic/iii-facelift/281734/"),
]
K=[x[0] for x in S]
V={"Saab":[("9-3","9-3 I","1","2.0 130",1375,K[0]),("9-3","9-3 I","1","2.0t 150",1325,K[1]),("9-3","9-3 I","1","2.0 T 185",1390,K[2]),("9-3","9-3 II","1","1.8 122",1440,K[3])],
"Renault":[("Clio","BF","2","1.0 SCe 65",1124,K[4]),("Mégane","B9A","1","1.5 dCi 90",1280,K[5]),("Scénic","JZ","2","2.0 dCi 160",1595,K[6])]}
