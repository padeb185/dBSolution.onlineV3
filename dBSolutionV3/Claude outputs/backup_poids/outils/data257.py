LOT="Lot 257 (31 déc. 2026) : Jeep (fiches constructeur Amérique du Nord, Avenger), Honda 2000-2008"
d="; bases mixtes acceptees par l utilisateur le 25/12/2026"
h="https://hondanews.eu/eu/en/cars/media/pressreleases/"; c="https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/"
x="lue le 31/12/2026 dans l extrait de recherche ; « Curb weight »"; k="« Kerb weight » non défini"
S=[("jeep_na_wrangler_2023","Jeep Canada, fiche technique Wrangler 2023, "+x+" 2 portes / 4 portes : 2.0 1791 / 1903 ; 3.0 EcoDiesel 4 portes 2111 ; 3.6 1778 (colonnes identifiées avec la fiche 2021)"+d,c+"CANADA_2023_Jeep_Wrangler_Specifications.pdf"),
("jeep_na_wrangler_4xe_2021","Jeep, fiche technique Wrangler 4xe 2021, "+x+" : 5000 lb (2268 kg) ; Sahara 5100 ; Rubicon 5222"+d,c+"2021_JP_Wrangler_4xe_SP3oj78skon97eivshempg1eg8in.pdf"),
("jeep_na_wrangler_392_2021","Jeep, fiche technique Wrangler Rubicon 392 2021, "+x+" : 5103 lb (2315 kg)"+d,c+"2021_JP_Wrangler_Rubicon_392_SP.pdf"),
("jeep_na_wrangler_2024","Jeep, fiche technique Wrangler 2024 reprise par Pickup Truck + SUV Talk, lue le 31/12/2026 ; « Curb weight » : 2.0 Sport 2 portes 4044 lb (1834 kg) ; 3.6 Sport 2 portes manuelle 4012 lb (1820 kg) ; 6.4 Rubicon 4 portes 5268 lb (2390 kg)"+d,"https://pickuptrucktalk.com/2023/04/2024-jeep-wrangler-specification-chart/"),
("jeep_na_gladiator_2024","Jeep, fiche technique Gladiator 2024, "+x+" : 3.6 Sport manuelle 4640 lb (2104 kg)"+d,c+"2024_JP_Gladiator_SPqsblublp94vcjnfthqnmb0dt0q.pdf"),
("jeep_na_gladiator_2021","Jeep, fiche technique Gladiator 2021, "+x+" (tableau de remorquage) : 3.0 diesel 4988 lb (2263 kg)"+d,c+"2021_JP_Gladiator_SPnjg1fg0lchf9kntfhlpmj63i18.pdf"),
("jeep_na_gcherokee_2018","Jeep, fiche technique Grand Cherokee 2018, "+x+" : 3.6 Laredo 2 roues motrices 2047 ; SRT 6.4 2315"+d,c+"2018JP_Grand-Cherokee_SP.pdf"),
("jeep_na_gcherokee_2019","Jeep, fiche technique Grand Cherokee 2019, "+x+" : Trackhawk 6.2 2429 (2433 en 2018)"+d,c+"2019_JP_Grand-Cherokee_SP.pdf"),
("jeep_na_gcherokee_2022","Jeep, fiche technique Grand Cherokee 2022 (copie regulations.gov), "+x+" : 3.6 Laredo 2 roues motrices 1922"+d,"https://downloads.regulations.gov/NHTSA-2023-0022-0101/attachment_6.pdf"),
("jeep_ca_gcherokee_2023","Jeep Canada, fiche technique Grand Cherokee 2023, "+x+" : 5.7 Overland 2266"+d,c+"CANADA_2023_Jeep_Grand_Cherokee_Specificationsbca27uj30d8u71l5ol6ncogial.pdf"),
("jeep_na_gcherokee4xe_2022","Jeep, fiche technique Grand Cherokee 4xe 2022, "+x+" : 5325 lb (2415 kg)"+d,c+"2022_JP_Grand_Cherokee_SPfeqmlt4rkva3nh1ivthld8no0u.pdf"),
("jeep_na_cherokee_2016","Jeep, fiche technique Cherokee 2016, "+x+" : 2.4 4x2 1658"+d,c+"2016_JP_Cherokee_SPcaimv6dnonn7oqpkklj8na0gpo.pdf"),
("jeep_na_cherokee_2020","Jeep, fiche technique Cherokee 2020, "+x+" 4x2 : 2.4 1629 ; 3.2 1683 ; 2.0 1692"+d,c+"2020_JP_Cherokee_SPa4ksv3l1f0k89a6juusbgmtp0i.pdf"),
("jeep_na_wagoneer_2022","Jeep, fiche technique Wagoneer et Grand Wagoneer 2022, "+x+" : Wagoneer 5.7 2 roues motrices 2703 ; Grand Wagoneer Series I 6.4 2876"+d,c+"2022_Wagoneer_Grand_Wagoneer_SP.pdf"),
("jeep_uk_avenger","Jeep UK, tarif Avenger, lu le 31/12/2026 dans l extrait de recherche ; « Kerb Weight » : 1.2 100 manuelle 1180 ; e-Hybrid 1288 ; électrique 156 1520"+d,"https://www.jeep.co.uk/content/dam/jeep/uk/pdf/Avenger-price-list.pdf"),
("honda_eu_crv_2006","Honda Europe, The All New CR-V, 2006, lu le 31/12/2026 ; "+k+" : 2.0 manuelle 1498-1613 ; 2.2 i-CTDi 1617-1729"+d,h+"34431/the-all-new-cr-v"),
("honda_frv_crv_2004","Honda, FR-V and CR-V Diesel, Paris 10/09/2004, lu le 31/12/2026 ; "+k+" : FR-V 1.7 1395-1397, 2.0 1457-1470 ; CR-V 2.0 1502, 2.2 i-CTDi 1631 ; FR-V diesel (1695) non saisi, écart avec d autres sources (1584)"+d,"https://global.honda/en/newsroom/worldnews/2004/c040910_1.html"),
("honda_eu_stream_2004","Honda Europe, Geneva Motorshow 2004, lu le 31/12/2026 ; "+k+", manuelle : Stream 1.7 1363 ; 2.0 1405"+d,h+"34368/geneva-motorshow-2004"),
("honda_eu_accord_ctdi","Honda Europe, Accord i-CTDi Specifications, lu le 31/12/2026 dans l extrait de recherche ; "+k+" : berline 1473-1523 ; Tourer 1578-1632"+d,h+"34419/accord-i-ctdi-specifications")]
def r(mo,g,p,k,*vs): return [(mo,g,p,v,w,k) for v,w in vs]
V={"Jeep":r("Wrangler","JL","1","jeep_na_wrangler_2023",("3.6 V6 289",1778),("2.0T 274",1791),("3.0 EcoDiesel 264",2111))
+r("Wrangler","JL","1","jeep_na_wrangler_4xe_2021",("4xe 2.0T PHEV 380",2268))+r("Wrangler","JL","1","jeep_na_wrangler_392_2021",("Rubicon 392 6.4 V8 477",2315))
+r("Wrangler","JL","2","jeep_na_wrangler_2024",("3.6 V6 289",1820),("2.0T 274",1834),("Rubicon 392 6.4 V8 477",2390))
+r("Gladiator","JT","1","jeep_na_gladiator_2024",("3.6 V6 289",2104))+r("Gladiator","JT","1","jeep_na_gladiator_2021",("3.0 EcoDiesel 264",2263))
+r("Grand Cherokee","WK2","2","jeep_na_gcherokee_2018",("3.6 V6 294",2047),("SRT 6.4 V8 481",2315))+r("Grand Cherokee","WK2","2","jeep_na_gcherokee_2019",("Trackhawk 6.2 V8 SC 717",2429))
+r("Grand Cherokee","WL","1","jeep_na_gcherokee_2022",("3.6 V6 297",1922))+r("Grand Cherokee","WL","1","jeep_ca_gcherokee_2023",("5.7 V8 362",2266))+r("Grand Cherokee","WL","1","jeep_na_gcherokee4xe_2022",("4xe 2.0T PHEV 380",2415))
+r("Cherokee","KL","1","jeep_na_cherokee_2016",("2.4 187",1658))+r("Cherokee","KL","2","jeep_na_cherokee_2020",("2.4 182",1629),("3.2 V6 275",1683),("2.0T 274",1692))
+r("Wagoneer","WS","1","jeep_na_wagoneer_2022",("5.7 V8 eTorque 397",2703))+r("Grand Wagoneer","WS","1","jeep_na_wagoneer_2022",("6.4 V8 478",2876))
+r("Avenger","Avenger","1","jeep_uk_avenger",("Électrique 156",1520),("1.2 Turbo 100",1180),("e-Hybrid 1.2 100",1288)),
"Honda":r("CR-V","RE","1","honda_eu_crv_2006",("2.0 150",1498),("2.2 i-CTDi 140",1617))+r("CR-V","RD4","1","honda_frv_crv_2004",("2.0 150",1502),("2.2 i-CTDi 140",1631))
+r("FR-V","BE","1","honda_frv_crv_2004",("1.7 125",1395),("2.0 150",1457))+r("Stream","RN","1","honda_eu_stream_2004",("1.7 125",1363),("2.0 156",1405))
+r("Accord","CL","1","honda_eu_accord_ctdi",("2.2 i-CTDi 140",1473))}
