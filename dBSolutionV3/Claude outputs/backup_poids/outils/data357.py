LOT="Lot 357 (1er janv. 2027) : BMW 216i F45, Mazda2 DE"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_bmw_f45_216i_l357",_a+"216i Active Tourer 102, boite manuelle 6 1415"+_f,_u+"bmw/2er-reihe-active-gran-tourer/f45-f46/250555/"),
("adac_mazda2de_14cd_l357",_a+"Mazda 2 Sport 1.4 CD 68 Impuls, 3 portes, boite manuelle 5 1045"+_f,_u+"mazda/2/de/213501/"),
]
K=[x[0] for x in S]
V={"BMW":[("Série 2","F45","1","216i 102",1415,K[0])],
"Mazda":[("Mazda2","DE","1","1.4 D 68",1045,K[1])]}
