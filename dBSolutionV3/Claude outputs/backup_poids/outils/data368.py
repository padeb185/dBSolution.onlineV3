LOT="Lot 368 (1er janv. 2027) : Mini F66 R53, Aston Martin DB11 Rapide"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_mini_f66_c_l368",_a+"Cooper C 156 Essential Trim 3 portes, boite double embrayage 1335"+_f,_u+"mini/mini/j01-f65-f66-f67/332612/"),
("adac_mini_r53_jcw_l368",_a+"Cooper S John Cooper Works Kit 3 portes 211 ch a l ADAC (210 au referentiel), boite manuelle 6 1215"+_f,_u+"mini/mini/r50-r53-r52/300400/"),
("adac_aston_db11_510_l368",_a+"DB11 Coupe V8 510 1760 (peut-etre sans conducteur)"+_f,_u+"aston-martin/db11/1generation/281639/"),
("adac_aston_db11_535_l368",_a+"DB11 Coupe V8 535 1760 (peut-etre sans conducteur)"+_f,_u+"aston-martin/db11/1generation/321389/"),
("adac_aston_rapide_558_l368",_a+"Rapide S 558 2065"+_f,_u+"aston-martin/rapide/1generation-facelift/238001/"),
("adac_aston_rapide_amr_l368",_a+"Rapide AMR 604 ch a l ADAC (603 au referentiel) 2065"+_f,_u+"aston-martin/rapide/1generation-facelift/291879/"),
]
K=[x[0] for x in S]
V={"Mini":[("Cooper","F66","1","Cooper C 1.5 156",1335,K[0]),("Cooper","R53","2","John Cooper Works 1.6 210",1215,K[1])],
"Aston Martin":[("DB11","DB11","2","DB11 V8 510",1760,K[2]),("DB11","DB11","2","DB11 V8 535",1760,K[3]),("Rapide","VH","1","Rapide S 5.9 558",2065,K[4]),("Rapide","VH","1","Rapide AMR 5.9 603",2065,K[5])]}
