LOT="Lot 259 (31 déc. 2026) : Ram, Ford USA, Jeep Grand Cherokee WK2, Dodge Dart, Chrysler 200"
d="; bases mixtes acceptees par l utilisateur le 25/12/2026"
c="https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/"
l=", lue le 31/12/2026 ; "; x=", lue le 31/12/2026 dans l extrait de recherche ; "
w="« Curb weight »"; b="« Base Weight » (équipement de série, pleins faits)"
S=[("ram_na_1500_towing_2023","Ram, tableau de remorquage 1500 2023"+x+b+" : 3.6 Quad Cab 4x2 4768.99 lb (2163 kg)"+d,c+"2023_RAM_1500_Towingkecmrqn399hj506s9t8ss71i3t.pdf"),
("ram_na_1500_towing_2020","Ram, tableau de remorquage 1500 2020"+l+b+", Quad Cab 4x2 Tradesman : 5.7 sans eTorque 4997.46 lb (2267 kg) ; 3.0 EcoDiesel 5160.07 lb (2341 kg)"+d,c+"2020_RAM_1500_TowingChartqco8qpknek3eu41cbio9sertdh.pdf"),
("ram_na_1500_towing_2018","Ram, tableau de remorquage 1500 2018 (en-têtes 2017)"+l+b+", cabine simple 4x2 : 3.6 4523.90 lb (2052 kg) ; 5.7 4746.52 lb (2153 kg) ; EcoDiesel 5094.87 lb (2311 kg)"+d,c+"2018_RAM_1500_Towing_Charts9erd3oqa5hsbon6ei8s89jubbj.pdf"),
("ram_na_hd_towing_2021","Ram, tableau de remorquage 2500 et 3500 2021"+l+b+", cabine simple 4x2, benne 8 pieds : 2500 6.4 5524.22 lb (2506 kg), 6.7 6842.89 lb (3104 kg) ; 3500 6.7 6885.89 lb (3123 kg), HO 7005.29 lb (3178 kg) ; versions sans benne non retenues"+d,c+"2021_RAM_2500_3500_HD_TowingChartevlal4hu4iu465hrhh9udegr4.pdf"),
("jeep_na_gcherokee_2013","Jeep, fiche technique Grand Cherokee 2013"+x+w+" 2 roues motrices : 3.6 2056 ; 5.7 2201"+d,c+"2013_JP_GrandCherokee_SP.pdf"),
("jeep_na_gcherokee_srt8_2012","Jeep, fiche technique Grand Cherokee SRT8 2012"+x+w+" 2336"+d,c+"12_JP_GrCherokee_SRT8_SP_Nov.pdf"),
("jeep_na_gcherokee_2018b","Jeep, fiche technique Grand Cherokee 2018"+l+w+" : 5.7 4WD Limited 2273 ; 3.0 EcoDiesel 2WD Limited 2258"+d,c+"2018JP_Grand-Cherokee_SP.pdf"),
("dodge_na_dart_2014","Dodge, fiche technique Dart 2014"+l+w+", manuelle : 2.0 3186 lb (1445 kg) ; 1.4 3191 lb (1447 kg) ; 2.4 3297 lb (1495 kg)"+d,c+"2014_DG_Dart_SP.pdf"),
("chrysler_na_200_2013","Chrysler, fiche technique 200 berline 2013"+x+w+" : 2.4 1543 ; 3.6 1622"+d,c+"2013_CH_200_SP.pdf"),
("ford_na_f150_2021","Ford, F-150 2021 Technical Specs"+x+"« Base Curb Weight », cabine simple 4x2 : 3.3 4021 lb (1824 kg) ; 2.7 4171 lb (1892 kg) ; 5.0 4300 lb (1950 kg) ; 3.5 EcoBoost 4428 lb (2008 kg) ; PowerBoost SuperCrew 5228 lb (2371 kg)"+d,"https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2021/specs/2021-F-150-Technical-Specs.pdf"),
("ford_na_maverick_2022","Ford, Maverick 2022 Technical Specifications"+x+"« Base Curb Weights » traction : hybride 3674 lb (1666 kg) ; 2.0 3563 lb (1616 kg)"+d,"https://media.ford.com/content/dam/fordmedia/North%20America/US/product/2022/maverick/pdf/2022-Ford-Maverick-Technical-Specifications.pdf"),
("ford_na_broncosport_2022","Ford, Bronco Sport 2022 Technical Specifications"+x+w+" : 1.5 3457 lb (1568 kg) ; 2.0 3713 lb (1684 kg)"+d,"https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2022/specs/2022-Ford-Bronco-Sport-Technical-Specifications.pdf"),
("fordauthority_explorer_2020","Ford Authority, Explorer 2020"+x+"« Base curb weight » : 2.3 4345 lb (1971 kg) ; ST 4701 lb (2132 kg) ; source secondaire"+d,"https://fordauthority.com/fmc/ford/ford-explorer/2020-ford-explorer/"),
("autocat_boss302_2013","automobile-catalog.com, Mustang Boss 302 2013"+x+"« Curb weight (without a driver) » 1647 (3631 lb, aussi chez encyCARpedia) ; source secondaire"+d,"https://www.automobile-catalog.com/car/2013/1771370/ford_mustang_boss_302.html")]
def r(mo,g,p,k,*vs): return [(mo,g,p,v,w,k) for v,w in vs]
V={"Ram":r("1500","DT","1","ram_na_1500_towing_2023",("3.6 V6 eTorque 309",2163))+r("1500","DT","1","ram_na_1500_towing_2020",("5.7 Hemi V8 401",2267),("3.0 EcoDiesel V6 264",2341))
+r("1500","DS","1","ram_na_1500_towing_2018",("3.6 V6 309",2052),("5.7 Hemi V8 395",2153),("3.0 EcoDiesel V6 243",2311))
+r("2500","DJ","2","ram_na_hd_towing_2021",("6.4 Hemi V8 416",2506),("6.7 Cummins 375",3104))+r("3500","D2","2","ram_na_hd_towing_2021",("6.7 Cummins 375",3123),("6.7 Cummins HO 426",3178)),
"Jeep":r("Grand Cherokee","WK2","1","jeep_na_gcherokee_2013",("3.6 V6 294",2056),("5.7 V8 365",2201))+r("Grand Cherokee","WK2","1","jeep_na_gcherokee_srt8_2012",("SRT8 6.4 V8 476",2336))
+r("Grand Cherokee","WK2","2","jeep_na_gcherokee_2018b",("5.7 V8 365",2273),("3.0 EcoDiesel 243",2258)),
"Dodge":r("Dart","PF","1","dodge_na_dart_2014",("2.0 162",1445),("1.4 Turbo 162",1447),("2.4 186",1495)),
"Chrysler":r("200","JS","2","chrysler_na_200_2013",("2.4 175",1543),("3.6 V6 287",1622)),
"Ford USA":r("F-150","P702","1","ford_na_f150_2021",("3.3 V6 294",1824),("2.7 EcoBoost 330",1892),("5.0 V8 406",1950),("3.5 EcoBoost 406",2008),("PowerBoost 3.5 Hybrid 436",2371))
+r("Maverick","P758","1","ford_na_maverick_2022",("Hybrid 2.5 194",1666),("2.0 EcoBoost 253",1616))+r("Bronco Sport","CX430","1","ford_na_broncosport_2022",("1.5 EcoBoost 183",1568),("2.0 EcoBoost 253",1684))
+r("Explorer","U625","1","fordauthority_explorer_2020",("2.3 EcoBoost 304",1971),("ST 3.0 EcoBoost 406",2132))+r("Mustang","S197","1","autocat_boss302_2013",("Boss 302 5.0 V8 450",1647))}
