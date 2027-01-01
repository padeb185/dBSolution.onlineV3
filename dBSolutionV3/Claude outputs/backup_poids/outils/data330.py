LOT="Lot 330 (31 déc. 2026) : Audi, Volkswagen, Volvo, Nissan, Jeep, Toyota, Peugeot"
_f=" ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_e=" (lu dans l extrait de recherche)"
_t=", lu le 31/12/2026 ; catalogues tiers, pas de document constructeur"
S=[
("audi_de_a4_2013_l330","Audi, catalogue A4 2013 (copie autocatalogarchive.com), lu le 31/12/2026 ; conducteur 68 kg, bagages 7 kg et reservoir a 90 % compris : berline manuelle 3.0 TDI 204 1650 ; 3.0 TDI quattro 245 1715"+_f,"https://autocatalogarchive.com/wp-content/uploads/2016/06/Audi-A4-2013-GER.pdf"),
("tiers_audi_a3_etron_l330","Audi A3 Sportback e-tron 8V, versicherung-typklasse.de"+_t+" ; 1615 (idem carpidus.de, restylee) ; presse specialisee : 1540 sans conducteur"+_e+_f,"https://www.versicherung-typklasse.de/marke/Audi/modell/A3-Sportback-e-tron/"),
("tiers_volvo_xc60_b4d_l330","Volvo XC60 B4 Diesel traction, angurten.de"+_t+" ; 1912 (idem 3ve-blog.de) ; base non precisee"+_e+_f,"https://www.angurten.de/is/technische-daten/Volvo-XC60-B4%20Diesel%20(197%20PS)-145-kW-197-PS-1710-18296.html"),
("tiers_nissan_micra117_l330","Nissan Micra K14 DIG-T 117, autoplenum.de"+_t+" ; 1170 (idem versicherung-typklasse.de) ; base non precisee"+_e+_f,"https://www.autoplenum.de/auto/nissan/micra/schraegheck-2017/dig-t-117-1-0-117-ps"),
("tiers_nissan_xtrail163_l330","Nissan X-Trail T33 1.5 VC-T Mild Hybrid 163, angurten.de"+_t+" ; 1664 au minimum (idem ultimatespecs.com) ; base non precisee"+_e+_f,"https://www.angurten.de/is/technische-daten/Nissan-X-Trail+2022-15+VC-T+Mild-Hybrid+(163+PS)-120-kW-163-PS-2087-18658.html"),
("tiers_jeep_compass130_l330","Jeep Compass 1.6 Multijet 130, Il Sole 24 Ore"+_t+" ; 1615, conducteur et bagages compris (idem automoto.it)"+_e+_f,"https://listino.motori24.ilsole24ore.com/auto-prezzi/jeep/compass-2021/16-multijet-ii-limited/"),
("tiers_vw_golf7r300_l330","VW Golf VII R 300, mobile.de"+_t+" ; 1476 (automobile-sportive.com 1401) ; ecart de 75 kg, valeur haute retenue comme conducteur compris"+_e+_f,"https://www.mobile.de/auto/vw/golf-r/2013/schraegheck/modell/daten-fakten/"),
("tiers_vw_golf7r310_l330","VW Golf VII R 310 manuelle, carfolio.com"+_t+" ; 1483 (wikipedia.de 1483 a 1505) ; base non precisee"+_e+_f,"https://www.carfolio.com/volkswagen-golf-r-4motion-524546?l=de"),
("tiers_vw_tiguan245_l330","VW Tiguan II 2.0 TSI 4MOTION 245, angurten.de"+_t+" ; 1690 (idem autoplenum.at) ; base non precisee"+_e+_f,"https://www.angurten.de/is/technische-daten/VW-Tiguan+II-20+TSI+4MOTION+(245+PS)-180-kW-245-PS-1600-17849.html"),
("tiers_toyota_camry218_l330","Toyota Camry 2.5 Hybrid 218, zeperfs.com"+_t+" ; 1595 DIN sans conducteur, 1670 UE (autoplenum.de 1595) ; valeur basse retenue"+_e+_f,"https://zeperfs.com/en/fiche8020-toyota-camry-2-5-hybrid.htm"),
("tiers_peugeot_308_110_l330","Peugeot 308 II restylee 1.2 PureTech 110, ultimatespecs.com"+_t+" ; 1155 (idem cataloge.eu, 1.2 PureTech, masse a vide en ordre de marche)"+_e+_f,"https://www.ultimatespecs.com/fr/car-specs/Peugeot/110485/Peugeot-308-2018-12-PureTech-110.html"),
]
K=[x[0] for x in S]
V={"Audi":[("A4","B8","2","3.0 TDI 204",1650,K[0]),("A4","B8","2","3.0 TDI 245",1715,K[0]),("A3","8V","1","1.4 TFSI e-tron 204",1615,K[1]),("A3","8V","2","1.4 TFSI e-tron 204",1615,K[1])],
"Volvo":[("XC60","SPA","2","B4 Diesel 197",1912,K[2])],
"Nissan":[("Micra","K14","1","1.0 DIG-T 117",1170,K[3]),("X-Trail","T33","1","1.5 VC-T MHEV 163",1664,K[4])],
"Jeep":[("Compass","MP","2","1.6 Multijet 130",1615,K[5])],
"Volkswagen":[("Golf","Mk7","1","R 2.0 TSI 300",1476,K[6]),("Golf","Mk7","2","R 2.0 TSI 310",1483,K[7]),("Tiguan","AD1","2","2.0 TSI 245",1690,K[8])],
"Toyota":[("Camry","XV70","1","2.5 Hybrid 218",1595,K[9])],
"Peugeot":[("308","T9","2","1.2 PureTech 110",1155,K[10])]}
