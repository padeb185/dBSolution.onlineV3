LOT="Lot 326 (31 déc. 2026) : documents constructeurs Mercedes-Benz et BMW"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_m=" (copie concessionnaire Kunzmann), lu le 31/12/2026 ; Leergewicht en ordre de marche, reservoir a 90 % et conducteur 75 kg compris"
_b=", lu le 31/12/2026 ; Leergewicht nach DIN/EU, valeur EU retenue (DIN + 75 kg)"
_e=" (lu dans l extrait de recherche)"
_k="https://www.kunzmann.de/tiny/"
S=[
("mb_de_a_2020_l326","Mercedes-Benz, liste de prix Classe A, 01/07/2020 (copie concessionnaire Kunzmann), lu le 31/12/2026 ; Leergewicht (note de definition non lue), 5 portes : A 200 d 1460 ; A 220 d 1520"+_e+_f,_k+"Marken/Mercedes_Benz/A_Klasse/Preisliste-Mercedes-Benz-A-Klasse.pdf"),
("mb_de_a_2023_l326","Mercedes-Benz, liste de prix Classe A, 10/05/2023"+_m+", 5 portes : A 200 d 1530"+_f,_k+"Marken/Mercedes_Benz/A_Klasse/Mercedes-Benz-Preisliste-A-Klasse-Limousine-Kompaktlimousine-WV177.pdf"),
("mb_de_b_2023_l326","Mercedes-Benz, liste de prix Classe B, 10/05/2023"+_m+" : B 200 d 1580"+_e+_f,_k+"Marken/Mercedes_Benz/B_Klasse/Mercedes-Benz-Preisliste-B-Klasse-W247.pdf"),
("mb_de_cle_2024_l326","Mercedes-Benz, liste de prix CLE Coupe, 25/04/2024"+_m+" : CLE 200 1790 ; CLE 220 d 1870"+_f,_k+"Marken/Mercedes_Benz/CLE/Mercedes-Benz-Preisliste-CLE-Coupe-C236.pdf"),
("mb_de_e_2023_l326","Mercedes-Benz, liste de prix Classe E berline, 12/10/2023"+_m+" : E 220 d 1915"+_f,_k+"Fahrzeuge/Neuwagen/Modelluebersicht/PKW/Mercedes_Benz/Mercedes-Benz-Preisliste-E-Klasse-Limousine-W214.pdf"),
("mb_de_gle_2023_l326","Mercedes-Benz, liste de prix GLE, 20/04/2023"+_m+" : GLE 300 d 4MATIC 2335"+_f,_k+"Marken/Mercedes_Benz/GLE/GLE_SUV/Mercedes-Benz-Preisliste-GLE-SUV-V167.pdf"),
("bmw_ts_225xe_2015_l326","BMW Medieninformation 09/2015, Technische Daten 225xe (copie 7-forum.com)"+_b+" : 225xe 1735"+_e+_f,"https://www.7-forum.com/news/2015/edrive/technische_daten_bmw_225xe.pdf"),
("bmw_ts_550i_2011_l326","BMW Medieninformation 08/2011, Technische Daten 550i (407) berline (copie treffseiten.de, fichier daten_550i_limousine_11_09.pdf)"+_b+" : 1905"+_e+_f,"http://www.treffseiten.de"),
]
K=[x[0] for x in S]
V={"Mercedes-Benz":[("Classe A","W177","1","A 200 d 150",1460,K[0]),("Classe A","W177","1","A 220 d 190",1520,K[0]),("Classe A","W177","2","A 200 d 150",1530,K[1]),
("Classe B","W247","2","B 200 d 150",1580,K[2]),("CLE","C236","1","CLE 200 204",1790,K[3]),("CLE","C236","1","CLE 220 d 197",1870,K[3]),
("Classe E","W214","1","E 220 d 197",1915,K[4]),("GLE","V167","2","GLE 300 d 269",2335,K[5])],
"BMW":[("Série 2","F45","1","225xe 224",1735,K[6]),("Série 5","F10","1","550i 407",1905,K[7])]}
