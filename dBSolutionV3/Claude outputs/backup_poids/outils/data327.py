LOT="Lot 327 (31 déc. 2026) : documents constructeurs Mercedes-Benz, Audi et BMW"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_c=" ; en ordre de marche, reservoir a 90 % et conducteur 75 kg compris"
_n=" ; base du poids non precisee dans la partie lue"
_b=", lu le 31/12/2026 ; poids DIN/EU, valeur EU retenue (DIN + 75 kg)"
_k="https://www.kunzmann.de/tiny/Marken/Mercedes_Benz/"
S=[
("mb_de_gla_2023_l327","Mercedes-Benz, liste de prix GLA, 10/05/2023 (copie Kunzmann), lu le 31/12/2026"+_n+" : GLA 200 d 1660 ; GLA 220 d 4MATIC 1725"+_f,_k+"GLA/Mercedes-Benz-Preisliste-GLA-SUV-H247.pdf"),
("mb_de_glb_2023_l327","Mercedes-Benz, liste de prix GLB, 10/05/2023 (copie Kunzmann), lu le 31/12/2026"+_n+" : GLB 200 d 1730 ; GLB 220 d 4MATIC 1790"+_f,_k+"GLB/Mercedes-Benz-Preisliste-GLB-X247.pdf"),
("mb_de_slc_2016_l327","Mercedes-Benz, liste de prix SLC, 06/10/2016 (copie mbslk.de), lu le 31/12/2026"+_n+" : SLC 300 1505 ; SLC 250 d 1605"+_f,"https://www.mbslk.de/files/artikel/Preisliste_SLC_161006.pdf"),
("mb_de_g_2016_l327","Mercedes-Benz, liste de prix G 350 d Professional, 01/06/2016 (copie le-parnass.com), lu le 31/12/2026 ; en ordre de marche, reservoir a 90 %, conducteur 68 kg et bagages 7 kg compris : 2608"+_f,"https://blog.le-parnass.com/catalogue_pdf/mercedes-benz_g_class_professional_spec201606_g.pdf"),
("mb_de_g_2024_l327","Mercedes-Benz, liste de prix Classe G, 05/06/2024 (copie mbpassion.de), lu le 31/12/2026"+_c+" : G 450 d 2555 ; G 500 2485 ; G 580 EQ 3085"+_f,"https://media.mbpassion.de/preisliste/Mercedes-Benz-Preisliste-G-Klasse-WN465.pdf"),
("audi_de_q5_my22_l327","Audi, liste de prix Q5, annee-modele 2022 (copie Borgmann Krefeld), lu le 31/12/2026"+_c+" : 40 TDI quattro 1880 ; 50 TDI quattro 2010"+_f,"https://www.borgmann-krefeld.de/fileadmin/audi/audi-borgmann-krefeld-q5-preisliste.pdf"),
("bmw_ch_x1_2012_l327","BMW Medieninformation X1, 05/2012"+_b+" : sDrive18i manuelle 1505 (lu dans l extrait de recherche)"+_f,"https://www.press.bmwgroup.com/switzerland/article/attachment/T0126487DE/188319"),
("bmw_en_z4_2013_l327","BMW Media information Z4, 04/2013"+_b+" : sDrive18i 1470 (lu dans l extrait de recherche)"+_f,"https://www.press.bmwgroup.com/global/article/attachment/T0139857EN/213508"),
]
K=[x[0] for x in S]
V={"Mercedes-Benz":[("GLA","H247","2","GLA 200 d 150",1660,K[0]),("GLA","H247","2","GLA 220 d 190",1725,K[0]),
("GLB","X247","2","GLB 200 d 150",1730,K[1]),("GLB","X247","2","GLB 220 d 190",1790,K[1]),
("SLC","R172","2","SLC 300 245",1505,K[2]),("SLC","R172","2","SLC 250 d 204",1605,K[2]),
("Classe G","W463","3","G 350 d 245",2608,K[3]),("Classe G","W463A","2","G 450 d 367",2555,K[4]),("Classe G","W463A","2","G 500 449",2485,K[4]),("Classe G","W463A","2","G 580 EQ 587",3085,K[4])],
"Audi":[("Q5","FY","2","40 TDI 204",1880,K[5]),("Q5","FY","2","50 TDI 286",2010,K[5])],
"BMW":[("X1","E84","2","sDrive18i 150",1505,K[6]),("Z4","E89","1","sDrive18i 156",1470,K[7])]}
