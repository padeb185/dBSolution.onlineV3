LOT="Lot 370 (1er janv. 2027) : Ferrari"
_f=" (probablement sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ferrari/"
S=[
("adac_ferrari_ff_l370",_a+"FF 660 1880"+_f,_u+"ff/1generation/228213/"),
("adac_ferrari_gtc4_690_l370",_a+"GTC4Lusso 690 1920"+_f,_u+"gtc4lusso/1generation/259157/"),
("adac_ferrari_gtc4t_l370",_a+"GTC4Lusso T 610 1870"+_f,_u+"gtc4lusso/1generation/261867/"),
("adac_ferrari_488gtb_l370",_a+"488 GTB 670 1475"+_f,_u+"488/1generation/250599/"),
("adac_ferrari_f8tributo_l370",_a+"F8 Tributo 720 1435"+_f,_u+"f8/1generation/304745/"),
("adac_ferrari_f12_l370",_a+"F12 berlinetta 740 1630"+_f,_u+"f12-berlinetta/1generation/233543/"),
("adac_ferrari_californiat_l370",_a+"California T 560 1730"+_f,_u+"california-t/1generation/240858/"),
("adac_ferrari_456m_l370",_a+"456M GT 442, boite manuelle 6 1790"+_f,_u+"456m-gt/1generation/987451/"),
]
K=[x[0] for x in S]
V={"Ferrari":[("FF","F151","1","FF 660",1880,K[0]),("GTC4Lusso","F151M","1","GTC4Lusso 690",1920,K[1]),("GTC4Lusso","F151M","1","GTC4Lusso T 610",1870,K[2]),("488","F142M","1","GTB 670",1475,K[3]),("F8","F142MFL","1","Tributo 720",1435,K[4]),("F12","F152","1","F12berlinetta 740",1630,K[5]),("California","F149M","1","California T 560",1730,K[6]),("456","F116","1","456M GT 442",1790,K[7])]}
