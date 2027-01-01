LOT="Lot 325 (31 déc. 2026) : documents constructeurs BMW, SEAT et Volvo"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_b=", lu le 31/12/2026 ; Leergewicht nach DIN/EU, valeur EU retenue (DIN + 75 kg)"
_e=" (lu dans l extrait de recherche)"
S=[
("bmw_ts_f45_2018_l325","BMW Medieninformation 01/2018, Technische Daten 2er Active Tourer"+_b+" : 216i 1425 ; 218i 1430 ; 220i 1480 ; 225xe 1735"+_e+_f,"https://www.press.bmwgroup.com/switzerland/article/attachment/T0277785DE/400939"),
("bmw_de_f45_2020_l325","BMW, liste de prix 2er Active Tourer, juillet 2020 (copie concessionnaire), lu le 31/12/2026 ; Leergewicht EG : 216d 1495 ; 218d 1530 ; 220d automatique 1560"+_e+_f,"https://www.bmw-kimbeck.de/fileadmin/user_upload/Preislisten_Kataloge/!20200615/2er%20Active%20Tourer%20(F45)/Preisliste_F45_II.pdf"),
("bmw_ts_f45_2014_l325","BMW Medieninformation 11/2014, Technische Daten 2er Active Tourer"+_b+" : 220i manuelle 1475"+_e+_f,"https://www.press.bmwgroup.com/deutschland/article/attachment/T0193422DE/312193"),
("bmw_at_u06_2023_l325","BMW Autriche, liste de prix 2er Active Tourer, juillet 2023, lu le 31/12/2026 ; Leergewicht EG avec conducteur 75 kg et reservoir a 90 % : 218i 1545 ; 220i 1595 ; 223i 1620 ; 225e 1900 ; 230e 1920 ; 218d 1620"+_f,"https://www.bmw.at/content/dam/bmw/marketAT/bmw_at/topics/pricelists-brochures/pricelists/U06_2er_active_tourer_0723_Ausgabe2_online.pdf"),
("bmw_ts_g32_2017_l325","BMW Medieninformation 06/2017, Technische Daten 6er Gran Turismo (copie 7-forum.com)"+_b+" : 630i 1795 ; 640i 1845 ; 630d (265) 1900"+_f,"https://www.7-forum.com/news/2017/bmw_6er_gt_g32/technische_daten.pdf"),
("bmw_de_g32_2022_l325","BMW, liste de prix 6er Gran Turismo, juillet 2022 (copie concessionnaire), lu le 31/12/2026 ; Leergewicht EG : 620d 1910 ; 630d (286) 2005"+_e+_f,"https://www.praller.de/wp-content/uploads/2022/03/6er-Gran-Turismo-Preisliste-G32.pdf"),
("bmw_ts_f01_2010_l325","BMW Medieninformation 07/2010, Technische Daten 7er Limousine (copie 7-forum.com)"+_b+" : 750i 2020 ; 760i 2180"+_f,"https://www.7-forum.com/modelle/f01/BMW_7er_TD_09_2010_740i_750i_760i_Technische_Daten.pdf"),
("bmw_ts_g15_2018_l325","BMW Medieninformation 10/2018, Technische Daten 8er Coupe"+_b+" : M850i xDrive (390 kW, 530 ch DIN soit 523 hp SAE) 1965"+_e+_f,"https://www.press.bmwgroup.com/deutschland/article/attachment/T0284332DE/416125"),
("seat_de_leon_2026_l325","SEAT Allemagne, liste de prix Leon, 03/06/2026, lu le 31/12/2026 ; Leergewicht avec conducteur 75 kg et reservoir a 90 % : 1.5 TSI 150 manuelle 1346"+_f,"https://www.seat.de/content/dam/countries/de/seat-website/download/pdf/autos/modelle/preisliste/leon/cars-models-pricelist-KL1-NA-NA-NA.pdf"),
("seat_de_arona_2019_l325","SEAT Allemagne, liste de prix Arona (copie concessionnaire), lu le 31/12/2026 ; Leergewicht : 1.6 TDI 95 5 vitesses 1297 (note de definition non lue)"+_e+_f,"https://www.seat-schneider.de/website/themes/seat-schneider.de/dynamic/fe/Kataloge/arona_preisliste.pdf"),
("volvo_at_s90_2020_l325","Volvo Autriche, liste de prix S90, avril 2020, lu le 31/12/2026 ; Leergewicht selon reglement UE 1230/2012, conducteur et reservoir a 90 % compris : B5 AWD Diesel 235 1828"+_f,"http://downloads.volvocars-aktionen.at/pricelist/Volvo_S90.pdf"),
]
K=[x[0] for x in S]
A1=("Série 2","F45","1");A2=("Série 2","F45","2");U=("Série 2","U06","1");G=("Série 6","G32","1")
V={"BMW":[A2+("216i 109",1425,K[0]),A2+("218i 140",1430,K[0]),A2+("220i 192",1480,K[0]),A2+("225xe 224",1735,K[0]),
A2+("216d 116",1495,K[1]),A2+("218d 150",1530,K[1]),A2+("220d 190",1560,K[1]),A1+("220i 192",1475,K[2]),
U+("218i 136",1545,K[3]),U+("220 170",1595,K[3]),U+("223 218",1620,K[3]),U+("225e 245",1900,K[3]),U+("230e 326",1920,K[3]),U+("218d 150",1620,K[3]),
G+("630i 258",1795,K[4]),G+("640i 340",1845,K[4]),G+("630d 265",1900,K[4]),G+("620d 190",1910,K[5]),G+("630d 286",2005,K[5]),
("Série 7","F01","1","750i 407",2020,K[6]),("Série 7","F01","1","760i 544",2180,K[6]),("Série 8","G15","1","M850i 523",1965,K[7])],
"SEAT":[("Leon","KL","2","1.5 TSI 150",1346,K[8]),("Arona","KJ7","1","1.6 TDI 95",1297,K[9])],
"Volvo":[("S90 / V90","SPA","2","B5 Diesel 235",1828,K[10])]}
