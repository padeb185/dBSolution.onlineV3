LOT="Lot 422 (1er janv. 2027) : Rolls-Royce, Lynk & Co"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_a="ADAC, Autokatalog, lu le 01/01/2027 ; Leergewicht (EU) : "
_u="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
S=[
("adac_rr_spectre_l422",_a+"Spectre 585 (584 dans la reference), 101,7 kWh net 2890"+_f,_u+"rolls-royce/spectre/1generation/326415/"),
("adac_rr_phantom8s2_l422",_a+"Phantom 6.8 V12 571, 6749 cm3 (ab 05/22) 2560"+_f,_u+"rolls-royce/phantom/viii-series-ii-facelift/346695/"),
("adac_rr_ghost2s2_l422",_a+"Ghost 6.8 V12 571, 6749 cm3 (ab 08/24) 2490"+_f,_u+"rolls-royce/ghost/ii-series-ii-facelift/346693/"),
("adac_rr_ghost2s2_bb_l422",_a+"Ghost 6.8 V12 Black Badge 600, 6749 cm3 (ab 05/24) 2490"+_f,_u+"rolls-royce/ghost/ii-series-ii-facelift/346697/"),
("adac_rr_ghost2_bb_l422",_a+"Ghost 6.8 V12 Black Badge 600, 6749 cm3 (10/21 - 08/24) 2490"+_f,_u+"rolls-royce/ghost/ii/346698/"),
("adac_lynk_01_hev_l422",_a+"01 1.5T HEV DCTH 197, 1477 cm3 1739"+_f,_u+"lynk--co/01/1generation/320480/"),
]
K=[x[0] for x in S]
V={"Rolls-Royce":[("Spectre","Spectre","1","Électrique 584",2890,K[0]),("Phantom","Phantom VIII","2","6.75 V12 Biturbo 571",2560,K[1]),("Ghost","Ghost II","2","6.75 V12 Biturbo 571",2490,K[2]),("Ghost","Ghost II","2","Black Badge 6.75 V12 Biturbo 600",2490,K[3]),("Ghost","Ghost II","1","Black Badge 6.75 V12 Biturbo 600",2490,K[4])],
"Lynk & Co":[("01","CX11","1","Hybrid 1.5T 197",1739,K[5])]}
