LOT="Lot 331 (31 déc. 2026) : Audi TT, Skoda Superb, Kia, Hyundai, Toyota Auris"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_e=" (lu dans l extrait de recherche)"
_t=", lu le 31/12/2026 ; catalogues tiers, pas de document constructeur"
_n=" ; base non precisee"
S=[
("audi_de_tt_2010_l331","Audi, catalogue TT 2010 (copie autocatalogarchive.com), lu le 31/12/2026 ; conducteur 68 kg, bagages 7 kg et reservoir a 90 % compris : Coupe 2.0 TFSI 211 manuelle 1335"+_f,"https://autocatalogarchive.com/wp-content/uploads/2023/09/Audi-TT-2010-GER.pdf"),
("skoda_de_superb_2021_l331","Skoda, Technische Daten Superb berline 2021 (skoda-media.de), lu le 31/12/2026 ; avec conducteur : 2.0 TDI 122 DSG 1560 a 1745"+_e+_f,"https://www.skoda-media.de/model_motor/genpdf/23813"),
("tiers_kia_ceedjd_l331","Kia Ceed JD, autoplenum.de"+_t+" ; 1.4 CVVT 100 1258 ; meme valeur et 1.4 CRDi 90 1365 sur auto.meinestadt.de"+_n+_e+_f,"https://www.autoplenum.de/auto/kia/ceed/schraegheck-2012/1-4-cvvt-100-ps"),
("tiers_kia_ceedcd_l331","Kia Ceed CD 1.4 100, autoplenum.de"+_t+" ; 1260 (idem angurten.de)"+_n+_e+_f,"https://www.autoplenum.de/auto/kia/ceed/schraegheck-2018/1-4-100-ps"),
("tiers_kia_stonic14_l331","Kia Stonic 1.4 99/100, angurten.de"+_t+" ; 1160 (idem autoplenum.de, auto-data.net et motor-talk.de)"+_n+_e+_f,"https://www.angurten.de/is/technische-daten/Kia-Stonic-14+(99+PS)-73-kW-99-PS-1734-15435.html"),
("tiers_kia_sportage136_l331","Kia Sportage QL 2.0 CRDi 136 2WD, autoplenum.de"+_t+" ; 1529 (auto-data.net 1454) ; ecart de 75 kg, valeur haute retenue comme conducteur compris"+_e+_f,"https://www.autoplenum.de/auto/kia/sportage/suv-2016/2-0-crdi-136-ps"),
("tiers_kia_sportage185_l331","Kia Sportage QL 2.0 CRDi 185 AWD, angurten.de"+_t+" ; 1587 (idem ultimatespecs.com)"+_n+_e+_f,"https://www.angurten.de/is/technische-daten/Kia-Sportage+2016-20+CRDi+185+AWD+(185+PS)-136-kW-185-PS-1634-14390.html"),
("tiers_hyundai_i30crdi_l331","Hyundai i30 GD 1.4 CRDi 90, autokosten.net"+_t+" ; valeur UE 1355 (idem autoplenum.de)"+_e+_f,"https://www.autokosten.net/hyundai/i30/i30-1-4-crdi/i30-03-12-05-15_3/technische-daten"),
("tiers_hyundai_i30_14_l331","Hyundai i30 GD 1.4 99/100, angurten.de"+_t+" ; 1260 (idem mobile.de)"+_n+_e+_f,"https://www.angurten.de/is/technische-daten/Hyundai-i30-14-80-kW-109-PS-1350-12157.html"),
("tiers_hyundai_ix35184_l331","Hyundai ix35 2.0 CRDi 4WD 184 manuelle, auto-wiki.org"+_t+" ; valeur UE 1600 (idem encycarpedia.com, 2010-2015)"+_e+_f,"https://auto-wiki.org/hyundai/ix35/el/ix35-2-0-crdi-premium-4wd-135-kw-69838/"),
("tiers_hyundai_santafe150_l331","Hyundai Santa Fe DM 2.0 CRDi 150 2WD, autoplenum.de"+_t+" ; 1777 (idem angurten.de et auto.meinestadt.de)"+_n+_e+_f,"https://www.autoplenum.de/auto/hyundai/santa-fe/suv-2012/2-0-crdi-150-ps"),
("tiers_toyota_auris90_l331","Toyota Auris restylee 1.4 D-4D 90, de.motor1.com"+_t+" ; 1340 a 1395 (angurten.de 1340)"+_n+_e+_f,"https://de.motor1.com/reviews/162557/toyota-auris-14-d-4d-im-test-kompakter-mit-90-ps-diesel/"),
]
K=[x[0] for x in S]
V={"Audi":[("TT","8J","1","2.0 TFSI 211",1335,K[0])],
"Skoda":[("Superb","3V","2","2.0 TDI 122",1560,K[1])],
"Kia":[("Ceed","JD","1","1.4 100",1258,K[2]),("Ceed","JD","1","1.4 CRDi 90",1365,K[2]),("Ceed","CD","1","1.4 MPi 100",1260,K[3]),("Stonic","YB CUV","1","1.4 100",1160,K[4]),("Sportage","QL","1","2.0 CRDi 136",1529,K[5]),("Sportage","QL","1","2.0 CRDi 185",1587,K[6])],
"Hyundai":[("i30","GD","1","1.4 CRDi 90",1355,K[7]),("i30","GD","1","1.4 100",1260,K[8]),("ix35","LM","1","2.0 CRDi 184",1600,K[9]),("ix35","LM","2","2.0 CRDi 184",1600,K[9]),("Santa Fe","DM","1","2.0 CRDi 150",1777,K[10])],
"Toyota":[("Auris","E150","2","1.4 D-4D 90",1340,K[11])]}
