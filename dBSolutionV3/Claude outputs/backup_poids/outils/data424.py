LOT="Lot 424 (1er janv. 2027) : Range Rover Velar, BMW XM"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_bmw_xm_label_l424",_a+"XM Label 748 (systeme), 4395 cm3 (ab 04/26) 2795"+_f,_u+"bmw/xm/g09/348813/"),
("adac_rr_velar1_p300_l424",_a+"Range Rover Velar P300 300, 1998 cm3 (04/19 - 09/20) 1884"+_f,_u+"land-rover/range-rover-velar/1generation/302972/"),
("adac_rr_velar1_sva_l424",_a+"Range Rover Velar P550 SVAutobiography Dynamic Edition 550, 4999 cm3 2160"+_f,_u+"land-rover/range-rover-velar/1generation/302980/"),
("adac_rr_velar2_p250_l424",_a+"Range Rover Velar P250 S 250, 1998 cm3 (02/23 - 04/24) 1950"+_f,_u+"land-rover/range-rover-velar/1generation-facelift/327144/"),
]
K=[x[0] for x in S]
V={"BMW M":[("XM","G09","1","XM Label 748",2795,K[0])],
"Range Rover":[("Range Rover Velar","L560","1","P300 2.0 300",1884,K[1]),("Range Rover Velar","L560","1","SVAutobiography Dynamic 5.0 V8 SC 550",2160,K[2]),("Range Rover Velar","L560","2","P250 2.0 250",1950,K[3])]}
