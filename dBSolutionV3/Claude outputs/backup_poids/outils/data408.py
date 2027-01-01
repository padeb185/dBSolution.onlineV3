LOT="Lot 408 (1er janv. 2027) : Daewoo, Daihatsu Applause"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
_p=" (peut-etre sans conducteur)"
S=[
("adac_daewoo_musso_32_l408",_a+"Musso 3.2 Automatik 220, 3199 cm3 2005"+_f,_u+"daewoo/musso/1generation/989442/"),
("adac_daewoo_musso_29td_l408",_a+"Musso 2.9 TD EL 120, 2874 cm3 1965"+_f,_u+"daewoo/musso/1generation/989445/"),
("adac_daewoo_korando_29td_l408",_a+"Korando 2.9 TD EL 120, 2874 cm3 1905"+_f,_u+"daewoo/korando/1generation/989431/"),
("adac_daihatsu_applause_105_l408",_a+"Applause Li 105 (09/92 - 06/97), 1590 cm3 995"+_p+_f,_u+"daihatsu/applause/1generation-facelift/982310/"),
]
K=[x[0] for x in S]
V={"Daewoo":[("Musso","FJ","1","3.2 220",2005,K[0]),("Musso","FJ","1","2.9 TD 120",1965,K[1]),("Korando","KJ","1","2.9 TD 120",1905,K[2])],
"Daihatsu":[("Applause","A101","1","1.6 16V 105",995,K[3])]}
