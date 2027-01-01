LOT="Lot 423 (1er janv. 2027) : Rolls-Royce Cullinan, Omoda 5 EV, Tesla Standard"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_rr_cullinans2_bb_l423",_a+"Cullinan 6.8 V12 Black Badge 600, 6749 cm3 (ab 05/24) 2660"+_f,_u+"rolls-royce/cullinan/series-ii-facelift/346691/"),
("adac_omoda_5ev_211_l423",_a+"Omoda 5 EV Select 211, 61 kWh brut (ab 10/26) 1785"+_f,_u+"omoda/5/1generation/353558/"),
("adac_tesla_m3_std_l423",_a+"Model 3 (ab 12/25) 283, 60 kWh net, LFP 1847"+_f,_u+"tesla/model-3/1generation-facelift/347729/"),
("adac_tesla_my_std_l423",_a+"Model Y (ab 10/25) 299, 60 kWh net, LFP 1981"+_f,_u+"tesla/model-y/1generation-facelift/345381/"),
]
K=[x[0] for x in S]
V={"Rolls-Royce":[("Cullinan","Cullinan","2","Black Badge 6.75 V12 Biturbo 600",2660,K[0])],"Omoda":[("E5","C5","E","Électrique 211",1785,K[1])],
"Tesla":[("Model 3","Model 3","2","3 Standard 283",1847,K[2]),("Model Y","Model Y","2","Y Standard 299",1981,K[3])]}
