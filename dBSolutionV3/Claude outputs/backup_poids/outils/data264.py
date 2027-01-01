LOT="Lot 264 (31 déc. 2026) : Chevrolet (fin) et Toyota Europe"
d="; bases mixtes acceptees par l utilisateur le 25/12/2026"
z=" ; source secondaire"+d
def c(ma,mo,t,part=False): return ("carsdata_%s_%s"%(ma,mo.replace("-","")),"cars-data.com, classement "+ma.capitalize()+" "+mo+", lu le 31/12/2026 ; « Kerb weight » (kg), puissance non affichee, version reconnue par moteur et annee"+(", 100 versions les plus lourdes seulement" if part else "")+" : "+t+z,"https://cars-data.com/en/%s/%s/spec/kerb-weight"%(ma,mo))
S=[c("chevrolet","spark","1.0 832 ; 1.2 839"),c("chevrolet","lacetti","1.4 1145 ; 1.6 1150 ; 1.8 1180 ; 2.0 TCDI 1255"),c("chevrolet","epica","2.0 1460 ; 2.5 1500 ; 2.0 VCDI 1535"),
c("toyota","yaris","1.8 TS 2007 1120, 2009 1095 ; 1.5 Hybrid 2017-2020 1055 ; GRMN 1110",1),
c("toyota","auris","2007 2.0 D-4D et 2.2 D-CAT 1360 ; 2010 hybride et 2.0 D-4D 1380 ; 2013 hybride 1285, 2.0 D-4D 1295 ; 2015 hybride 1310, 1.6 D-4D 1295",1),
c("toyota","corolla","2.0 D-4D 2007-2010 1385 ; 2.0 Hybrid 2019 1315",1),
c("toyota","verso","2.2 D-CAT 177 2009 1530 ; 2.0 D-4D 1515 ; 1.6 D-4D 1495 ; Corolla Verso 2007 2.2 D-CAT 1485, 2.2 D-4D 1470",1),
c("toyota","prius","2000 1225 ; 2004 1275 ; 1.8 2009 1345 ; Plug-in 2012 1390 ; 1.8 2016 1350"),
c("toyota","hilux","2.4 cabine simple 4x2 2016 1845 ; 2.5 cabine simple 4x2 2012 1705 ; 3.0 double cabine 4x4 2012 1945"),
c("toyota","land-cruiser","3.0 2010 1960, 2013 1965 ; 4.0 V6 2010 2085 ; 2.8 2015 1965, 2017 1995, 2020 1965 ; 250 2.8 2315",1),
c("toyota","rav4","2.2 D-4D 4WD 2013 1580 ; 2.2 D-4D 2WD 2010-2012 1520",1),
c("toyota","avensis","berline 2009 2.2 D-4D et D-CAT 177 1490, 2.0 D-4D 1455 ; 2015 1.6 D-4D 1430, 2.0 D-4D Touring Sports 1465 ; 2005 2.2 D-CAT 1430",1),
("parkers_gt86_2012","Parkers, Toyota GT86 2.0 197 bhp 2012, lu le 31/12/2026 dans l extrait de recherche ; « Weight » 1240 kg"+z,"https://parkers.co.uk/toyota/gt86/coupe-2012/20-2d/specs")]
def g(mo,ge,p,key,*vs): return [(mo,ge,p,v,w,"carsdata_"+key if not key.startswith("parkers") else key) for v,w in vs]
V={"Chevrolet":g("Spark","M300","1","chevrolet_spark",("1.0 68",832),("1.2 82",839))+g("Lacetti","J200","1","chevrolet_lacetti",("1.4 95",1145),("1.6 109",1150),("1.8 122",1180),("2.0 VCDi 121",1255))+g("Epica","V250","1","chevrolet_epica",("2.0 144",1460),("2.5 156",1500),("2.0 VCDi 150",1535)),
"Toyota":g("Yaris","XP90","1","toyota_yaris",("1.8 TS 133",1120))+g("Yaris","XP90","2","toyota_yaris",("1.8 TS 133",1095))+g("Yaris","XP130","3","toyota_yaris",("1.5 Hybrid 100",1055),("GRMN 212",1110))
+g("Auris","E150","1","toyota_auris",("2.0 D-4D 126",1360),("2.2 D-CAT 177",1360))+g("Auris","E150","2","toyota_auris",("1.8 HSD 136",1380),("2.0 D-4D 126",1380))
+g("Auris","E180","1","toyota_auris",("1.8 Hybrid 136",1285),("2.0 D-4D 124",1295))+g("Auris","E180","2","toyota_auris",("1.8 Hybrid 136",1310),("1.6 D-4D 112",1295))
+g("Corolla","E150","1","toyota_corolla",("2.0 D-4D 126",1385))+g("Corolla","E210","1","toyota_corolla",("2.0 Hybrid 180",1315))
+g("Verso","R20","1","toyota_verso",("2.2 D-CAT 177",1530),("2.0 D-4D 126",1515),("1.6 D-4D 112",1495))+g("Corolla Verso","AR10","1","toyota_verso",("2.2 D-CAT 177",1485),("2.2 D-4D 136",1470))
+g("Prius","NHW11","1","toyota_prius",("1.5 Hybrid 72",1225))+g("Prius","NHW20","1","toyota_prius",("1.5 Hybrid 110",1275))+g("Prius","ZVW30","1","toyota_prius",("1.8 Hybrid 136",1345),("1.8 Plug-in 136",1390))+g("Prius","ZVW50","1","toyota_prius",("1.8 Hybrid 122",1350))
+g("Hilux","AN120","1","toyota_hilux",("2.4 D-4D 150",1845))+g("Hilux","AN10","1","toyota_hilux",("2.5 D-4D 144",1705),("3.0 D-4D 171",1945))
+g("Land Cruiser","J250","1","toyota_landcruiser",("2.8 D-4D 204",2315))+g("Land Cruiser","J150","1","toyota_landcruiser",("3.0 D-4D 173",1960),("3.0 D-4D 190",1965),("2.8 D-4D 177",1965),("4.0 V6 282",2085))+g("Land Cruiser","J150","2","toyota_landcruiser",("2.8 D-4D 177",1995),("2.8 D-4D 204",1965))
+g("RAV4","XA40","1","toyota_rav4",("2.2 D-4D 150",1580))+g("RAV4","XA30","1","toyota_rav4",("2.2 D-4D 150",1520))
+g("Avensis","T270","1","toyota_avensis",("2.2 D-4D 150",1490),("2.2 D-CAT 177",1490),("2.0 D-4D 126",1455))+g("Avensis","T270","2","toyota_avensis",("1.6 D-4D 112",1430),("2.0 D-4D 143",1465))+g("Avensis","T250","1","toyota_avensis",("2.2 D-CAT 177",1430))
+g("GT86","ZN6","1","parkers_gt86_2012",("2.0 D-4S 200",1240))}
print({b:len(v) for b,v in V.items()})
