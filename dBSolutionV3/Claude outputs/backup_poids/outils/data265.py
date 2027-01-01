LOT="Lot 265 (31 déc. 2026) : Nissan (Europe) et Toyota Aygo diesel, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
def s(mo,t,u="/all"): return ("carsdata_nissan_"+mo.replace("-",""),"cars-data.com, classement Nissan "+mo+", lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance rarement affichee : "+t+d,"https://cars-data.com/en/nissan/%s/spec/kerb-weight%s"%(mo,u))
S=[s("micra","K11 780 a 875 ; K12 915 a 1018 ; K13 885 et 930 ; K14 924 a 1082"),s("note","E11 1067 a 1164 ; E12 1036 et 1129"),s("almera","N15 1015 a 1130 ; N16 1080 a 1263"),s("primera","P11 1185 a 1270 ; P12 1262 a 1394"),
s("pulsar","DIG-T 115 1165 ; DIG-T 190 1270 ; dCi 110 1245",""),s("juke","2010 1.6 DIG-T 1225, 1.5 dCi 1220 ; 2014 DIG-T 115 1178, DIG-T 190 1242, dCi 110 1247 ; DIG-T 114 1162 ; Hybrid 143 1327"),
s("qashqai","2010 1.6 1210, 2.0 1255, 2.0 dCi 1395 ; 2007 2.0 dCi 2WD 1478 ; 2014 1.2 DIG-T 1250, 1.6 DIG-T 163 1290 ; DIG-T 140 et 160 1275 ; dCi 150 1425 ; DIG-T 158 1322 ; e-Power 1587"),
s("x-trail","2001 2.0 1390, 2.5 1410, 2.2 1500 ; 2003 2.2 dCi 1490 ; 2007 2.0 1482, 2.5 1544, 2.0 dCi 173 1651 ; 2010 2.0 dCi 150 1580 ; T32 1405 a 1570"),
s("navara","2010 King Cab 2.5 dCi 1930 ; 3.0 dCi Double Cab 2185 ; 2016 2.3 dCi 160 1923, 190 1933"),s("pathfinder","2005 2.5 dCi 2081, 4.0 V6 2170 ; 2010 2.5 dCi 2060, 3.0 dCi V6 2185",""),
s("murano","2005 3.5 V6 1865 ; 2010 3.5 V6 1765 ; 2.5 dCi 1850",""),s("leaf","24 kWh et 30 kWh 1474 ; 2026 52 kWh 1789, 75 kWh 1881",""),s("350z","coupe 2003 1545, 2006 et 2007 1534",""),s("370z","coupe et Nismo 1471",""),s("gt-r","2009 et 2011 1740 ; 2012 1660 ; 2018 Nismo 1725",""),
("carsdata_toyota_aygo","cars-data.com, classement Toyota Aygo, lu le 31/12/2026 ; « Kerb weight » (kg) : 1.4 diesel 2005 855"+d,"https://cars-data.com/en/toyota/aygo/spec/kerb-weight")]
def g(mo,ge,p,key,*vs): return [(mo,ge,p,v,w,"carsdata_nissan_"+key) for v,w in vs]
N=[]
for a in [("Micra","K11","1","micra",("1.0 55",780),("1.3 75",800),("1.4 82",840),("1.5 D 57",875)),
("Micra","K12","1","micra",("1.0 65",915),("1.2 80",921),("1.4 88",935),("1.6 160 SR 110",992),("1.5 dCi 65",954),("1.5 dCi 86",1018)),
("Micra","K13","1","micra",("1.2 80",885),("1.2 DIG-S 98",930)),("Micra","K14","1","micra",("1.0 71",924),("0.9 IG-T 90",959),("1.0 IG-T 100",1035),("1.5 dCi 90",1082)),
("Note","E11","1","note",("1.4 88",1067),("1.6 110",1082),("1.5 dCi 86",1164),("1.5 dCi 90",1140)),("Note","E12","1","note",("1.2 80",1036),("1.2 DIG-S 98",1036),("1.5 dCi 90",1129)),
("Almera","N15","1","almera",("1.4 87",1015),("1.6 100",1045),("2.0 GTi 143",1130),("2.0 D 75",1115)),("Almera","N16","1","almera",("1.5 90",1080),("1.8 114",1135),("2.2 dCi 112",1248),("2.2 dCi 136",1263),("1.5 dCi 82",1141)),
("Primera","P11","1","primera",("1.6 99",1185),("1.8 114",1235),("2.0 115",1215),("2.0 GT 140",1225),("2.0 TD 90",1270)),("Primera","P12","1","primera",("1.6 109",1262),("1.8 116",1268),("2.0 140",1314),("1.9 dCi 120",1388),("2.2 dCi 139",1394)),
("Pulsar","C13","1","pulsar",("1.2 DIG-T 115",1165),("1.6 DIG-T 190",1270),("1.5 dCi 110",1245)),
("Juke","F15","1","juke",("1.6 DIG-T 190",1225),("1.5 dCi 110",1220)),("Juke","F15","2","juke",("1.2 DIG-T 115",1178),("1.6 DIG-T 190",1242),("1.5 dCi 110",1247)),("Juke","F16","1","juke",("1.0 DIG-T 114",1162),("1.6 Hybrid 143",1327)),
("Qashqai","J10","1","qashqai",("2.0 dCi 150",1478)),("Qashqai","J10","2","qashqai",("1.6 117",1210),("2.0 141",1255),("2.0 dCi 150",1395)),("Qashqai","J11","1","qashqai",("1.2 DIG-T 115",1250),("1.6 DIG-T 163",1290)),
("Qashqai","J11","2","qashqai",("1.2 DIG-T 115",1250),("1.3 DIG-T 140",1275),("1.3 DIG-T 160",1275),("1.7 dCi 150",1425)),("Qashqai","J12","1","qashqai",("1.3 DIG-T MHEV 158",1322),("e-Power 190",1587)),
("X-Trail","T30","1","xtrail",("2.0 140",1390),("2.5 165",1410),("2.2 dCi 114",1500),("2.2 dCi 136",1490)),("X-Trail","T31","1","xtrail",("2.0 141",1482),("2.5 169",1544),("2.0 dCi 150",1580),("2.0 dCi 173",1651)),
("X-Trail","T32","1","xtrail",("1.6 DIG-T 163",1405),("1.6 dCi 130",1475),("2.0 dCi 177",1570),("1.7 dCi 150",1555),("1.3 DIG-T 160",1460)),
("Navara","D40","1","navara",("2.5 dCi 190",1930),("3.0 V6 dCi 231",2185)),("Navara","D23","1","navara",("2.3 dCi 160",1923),("2.3 dCi 190",1933)),
("Pathfinder","R51","1","pathfinder",("2.5 dCi 174",2081),("2.5 dCi 190",2060),("3.0 V6 dCi 231",2185),("4.0 V6 269",2170)),
("Murano","Z50","1","murano",("3.5 V6 234",1865)),("Murano","Z51","1","murano",("3.5 V6 256",1765),("2.5 dCi 190",1850)),
("Leaf","ZE0","1","leaf",("Leaf 24 kWh 109",1474),("Leaf 30 kWh 109",1474)),("Leaf","ZE2","1","leaf",("Leaf 177",1789),("Leaf 218",1881)),
("350Z","Z33","1","350z",("350Z 280",1545),("350Z 300",1534),("350Z 313",1534)),("370Z","Z34","1","370z",("370Z 328",1471),("370Z 344",1471)),
("GT-R","R35","1","gtr",("GT-R 480",1740),("GT-R 530",1740),("GT-R 550",1660),("GT-R 570",1725))]: N+=g(*a)
V={"Nissan":N,"Toyota":[("Aygo","AB10","1","1.4 D-4D 54",855,"carsdata_toyota_aygo")]}
print({b:len(v) for b,v in V.items()})
