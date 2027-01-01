LOT="Lot 328 (31 déc. 2026) : listes de prix Audi, Mercedes-Benz et Cupra, catalogues concordants pour SEAT Toledo, CLA et 518d"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_e=" (lu dans l extrait de recherche)"
_t=", lu le 31/12/2026 ; catalogues tiers, pas de document constructeur"
S=[
("audi_de_a5_2022_l328","Audi, liste de prix A5, 07/02/2022, lu le 31/12/2026 ; conducteur 75 kg et reservoir a 90 % compris : 50 TDI quattro Coupe 1805 (Sportback 1845)"+_f,"https://emea-dam.audi.com/adobe/assets/urn:aaid:aem:4e9fea3d-af4a-4cf1-b91e-7d5eb05cceaa/original/as/preisliste_a5-sportback_a5-sportback-g-tron_s5-sportback_a5-cabriolet_s5-cabriolet_a5-coupe_s5-coupe.pdf"),
("mb_de_eqa_2024_l328","Mercedes-Benz, liste de prix EQA, 11/07/2024 (copie mbpassion.de), lu le 31/12/2026 ; base du poids non lue : EQA 250 2045 ; EQA 300 4MATIC 2110"+_e+_f,"https://media.mbpassion.de/preisliste/mbpassion.de-mercedes-benz-verzichtet-vollstaendig-auf-preislisten-mercedes-benz-preisliste-eqa-h243.pdf"),
("cupra_de_leon_2026_l328","Cupra, liste de prix Leon, 03/06/2026, lu le 31/12/2026 ; conducteur 75 kg et reservoir a 90 % compris : 1.5 eTSI 150 1394 ; Sportstourer 2.0 TSI 4Drive 333 1651"+_f,"https://www.cupra.com/content/dam/countries/de/cupra-website/pdf/preisliste/cars-models-pricelist-KL1-NA-NA-NA.pdf"),
("tiers_seat_toledo_l328","SEAT Toledo NH, auto.meinestadt.de"+_t+" ; 1.0 TSI 95 1170 (idem mobile.de) ; 1.0 TSI 110 1190 (idem angurten.de) ; 1.6 TDI 105 1265 (idem auto-data.net) ; base non precisee"+_e+_f,"https://auto.meinestadt.de/technische-daten/seat/seat-toledo"),
("tiers_mb_cla220_l328","Mercedes-Benz CLA C117 2016, autoevolution.com"+_t+" ; CLA 220 4MATIC 184 ch 1530 (idem carfolio.com) ; base non precisee"+_e+_f,"https://www.autoevolution.com/cars/mercedes-benz-cla-c117-2016.html"),
("tiers_bmw_518d_l328","BMW 518d F10 105 kW, autokosten.net"+_t+" ; Leergewicht (EU) 1690 (idem auto-wiki.org)"+_e+_f,"https://www.autokosten.net/bmw/5er-reihe-limousine/518d/5er-reihe-f10-limousine_11/technische-daten"),
]
K=[x[0] for x in S]
V={"Audi":[("A5","F5","2","50 TDI 286",1805,K[0])],
"Mercedes-Benz":[("EQA","H243","2","EQA 250 190",2045,K[1]),("EQA","H243","2","EQA 300 4MATIC 228",2110,K[1]),("CLA","C117","2","CLA 220 184",1530,K[4])],
"Cupra":[("Leon","KL","2","1.5 eTSI 150",1394,K[2]),("Leon","KL","2","VZ 2.0 TSI 4Drive 333",1651,K[2])],
"SEAT":[("Toledo","NH","1","1.0 TSI 95",1170,K[3]),("Toledo","NH","1","1.0 TSI 110",1190,K[3]),("Toledo","NH","1","1.6 TDI 105",1265,K[3])],
"BMW":[("Série 5","F10","1","518d 143",1690,K[5])]}
