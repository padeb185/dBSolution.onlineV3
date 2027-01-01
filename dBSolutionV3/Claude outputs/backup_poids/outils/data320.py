LOT="Lot 320 (31 déc. 2026) : documents constructeurs Volkswagen, Kia et Dacia"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_v=" ; Leergewicht avec conducteur 68 kg, 7 kg de bagages et reservoir a 90 %"
_s=" ; masse a vide en ordre de marche (MVODM) SANS conducteur, donc environ 75 kg sous la masse UE"
_n=" ; conducteur non precise dans le document"
_e=" (lu dans l extrait de recherche)"
_a="https://autocatalogarchive.com/wp-content/uploads/"
S=[
("vw_at_tiguan_2021_l320","Volkswagen Autriche, brochure Tiguan, novembre 2021 (copie autocatalogarchive.com), lu le 31/12/2026"+_v+" : 2.0 TSI 190 DSG 1719 ; R 320 DSG 1746 ; 2.0 TDI 122 manuelle 1598 ; 2.0 TDI 200 DSG 1715"+_f,_a+"2021/12/VW-Tiguan-2021-AT.pdf"),
("vw_arteon_sb_2021_l320","Volkswagen, fiche technique Arteon Shooting Brake, novembre 2021 (copie concessionnaire), lu le 31/12/2026, carrosserie SHOOTING BRAKE"+_v+" : 2.0 TDI 150 manuelle 1637"+_f,"https://www.borgmann-krefeld.de/fileadmin/volkswagen/vw-borgmann-krefeld-arteon-shooting-brake-technische-daten.pdf"),
("vw_newsroom_arteon_r_l320","Volkswagen Newsroom, Technische Daten Arteon R, lu le 31/12/2026"+_n+" : Arteon R 320 (berline) 1778"+_e+_f,"https://www.volkswagen-newsroom.com/de/arteon-r-und-arteon-r-shooting-brake-test-drive-7003/technische-daten-7015"),
("vw_de_tayron_l320","volkswagen.de, Technische Daten Tayron, lu le 31/12/2026"+_n+" ; Leergewicht min. : 2.0 TDI 150 1773 ; 2.0 TDI 193 1827 (lu seulement dans l extrait de recherche ; la page ouverte ensuite n affichait pas les poids)"+_f,"https://www.volkswagen.de/de/modelle/der-neue-tayron.html/__layer/layers/models/tayron/iq-light/master.layer/__ui/technische-daten.app?tc=soc-fj"),
("vw_de_golf_r_l320","volkswagen.de, Technische Daten Golf R 245 kW (333 PS), lu le 31/12/2026"+_n+" ; Leergewicht min. 1550"+_f,"https://www.volkswagen.de/de/modelle/golf-r.html/__ui/technische-daten/dimensionImagesTrim/R.app"),
("kia_de_sorento_2026_l320","Kia Deutschland, Preise und Daten Sorento, 1er octobre 2026, lu le 31/12/2026 ; EG-Leergewicht avec conducteur 75 kg et reservoir a 90 %, mini 5 places : 2.2 CRDi 194 2WD 1825"+_f,"https://www.kia.com/content/dam/kwcms/kme/de/de/assets/contents/utility/Preisliste/Kia-Germany-Sorento-pricelist.pdf"),
("dacia_fr_sandero_2020_l320","Dacia France, brochure Sandero 2020 (copie autocatalogarchive.com), lu le 31/12/2026"+_s+" : Blue dCi 95 1117 ; Stepway Blue dCi 95 1151"+_f,_a+"2020/03/Dacia-Sandero-2020-FR.pdf"),
("dacia_fr_sandero_2018_l320","Dacia France, brochure Sandero 2018 (copie autocatalogarchive.com), lu le 31/12/2026"+_s+" : dCi 90 1085"+_f,_a+"2018/06/Dacia-Sandero-2018-FR.pdf"),
("dacia_fr_sandero_2013_l320","Dacia France, brochure Sandero 2013 (copie autocatalogarchive.com), lu le 31/12/2026"+_s+" : 1.2 16V 75 941 ; dCi 75 1033 ; dCi 90 1033 ; Stepway dCi 90 1083"+_f,_a+"2016/08/Dacia-Sandero-2013-FR.pdf"),
("dacia_fr_sandero_2011_l320","Dacia France, brochure Sandero 2011 (copie autocatalogarchive.com), lu le 31/12/2026 ; a vide en ordre de marche"+_n+" : 1.5 dCi 90 1090"+_e+_f,_a+"2016/08/Dacia-Sandero-2011-FR.pdf"),
("dacia_fr_lodgy_2018_l320","Dacia France, brochure Lodgy, aout 2018, lu le 31/12/2026 ; MVODM 5 places"+_n+" : SCe 100 1139 ; Blue dCi 95 1263"+_f,"https://de.cdn-website.com/90892e30707d4e77bf89b17349068d05/files/uploaded/38e09ac2-07f5-42f7-a1ec-f71c34efebf3.pdf"),
("dacia_fr_dokker_2020_l320","Dacia France, brochure Dokker 2020 (copie autocatalogarchive.com), lu le 31/12/2026 ; MVODM"+_n+" : Blue dCi 95 1293"+_e+_f,_a+"2020/03/Dacia-Dokker-2020-FR.pdf"),
]
K=[x[0] for x in S]
T=("Tiguan","AD1","2");D1=("Sandero","B52","1");D2=("Sandero","B52","2")
V={"Volkswagen":[T+("2.0 TSI 190",1719,K[0]),T+("R 2.0 TSI 320",1746,K[0]),T+("2.0 TDI 122",1598,K[0]),T+("2.0 TDI 200",1715,K[0]),
("Arteon","3H","2","2.0 TDI 150",1637,K[1]),("Arteon","3H","2","R 2.0 TSI 320",1778,K[2]),
("Tayron","CT2","1","2.0 TDI 150",1773,K[3]),("Tayron","CT2","1","2.0 TDI 193",1827,K[3]),("Golf","Mk8","2","R 2.0 TSI 333",1550,K[4])],
"Kia":[("Sorento","MQ4","2","2.2 CRDi 194",1825,K[5])],
"Dacia":[D2+("Blue dCi 95",1117,K[6]),D2+("Stepway Blue dCi 95",1151,K[6]),D2+("1.5 dCi 90",1085,K[7]),
D1+("1.2 16V 75",941,K[8]),D1+("1.5 dCi 75",1033,K[8]),D1+("1.5 dCi 90",1033,K[8]),D1+("Stepway 1.5 dCi 90",1083,K[8]),
("Sandero","B90","1","1.5 dCi 90",1090,K[9]),("Lodgy","J92","1","SCe 100",1139,K[10]),("Lodgy","J92","1","Blue dCi 95",1263,K[10]),("Dokker","F67","1","Blue dCi 95",1293,K[11])]}
