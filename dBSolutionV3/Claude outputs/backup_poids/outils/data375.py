LOT="Lot 375 (1er janv. 2027) : Alpina, base Serie 3"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_n=" (peut-etre sans conducteur)"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU), berline : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/alpina/b3-b6-b8-c1-d3-3er-reihe/"
S=[
("adac_alpina_b3gt_g20_l375",_a+"B3 GT 529 Allrad 1875"+_f,_u+"g20-g21-facelift-2/335735/"),
("adac_alpina_b3_g20_495_l375",_a+"B3 495 Allrad 1875"+_f,_u+"g20-g21-facelift/324959/"),
("adac_alpina_b3_g20_462_l375",_a+"B3 462 Allrad 1785"+_n+_f,_u+"g20-g21/306843/"),
("adac_alpina_d3s_g20_l375",_a+"D3 S 355 Allrad 1950"+_f,_u+"g20-g21/312209/"),
("adac_alpina_b3s_f30_l375",_a+"B3 S Bi-Turbo 440, propulsion 1705"+_f,_u+"f30-f31-facelift/269207/"),
("adac_alpina_d3_f30_l375",_a+"D3 Bi-Turbo 350, propulsion 1685"+_f,_u+"f30-f31/238577/"),
("adac_alpina_b3_e90_360_l375",_a+"B3 Bi-Turbo 360, propulsion 1645"+_f,_u+"e90-e91-e92-e93/210532/"),
("adac_alpina_b3s_e90_l375",_a+"B3 S Bi-Turbo 400, propulsion 1645"+_f,_u+"e90-e91-e92-e93-facelift/223142/"),
("adac_alpina_d3_e90_200_l375",_a+"D3 200, boite manuelle 6 1460"+_n+_f,_u+"e90-e91-e92-e93/204722/"),
("adac_alpina_d3_e90_214_l375",_a+"D3 Bi-Turbo 214, boite manuelle 6 1555"+_f,_u+"e90-e91-e92-e93-facelift/215682/"),
]
K=[x[0] for x in S]
V={"Alpina":[("B3","G20","2","B3 GT 529",1875,K[0]),("B3","G20","2","B3 495",1875,K[1]),("B3","G20","1","B3 462",1785,K[2]),("D3 S","G20","1","D3 S 355",1950,K[3]),("B3","F30","1","B3 S BiTurbo 440",1705,K[4]),("D3","F30","1","D3 BiTurbo 350",1685,K[5]),("B3","E90","1","B3 BiTurbo 360",1645,K[6]),("B3","E90","1","B3 S BiTurbo 400",1645,K[7]),("D3","E90","1","D3 2.0 200",1460,K[8]),("D3","E90","1","D3 Bi-Turbo 214",1555,K[9])]}
