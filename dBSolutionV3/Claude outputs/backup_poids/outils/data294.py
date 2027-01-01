LOT="Lot 294 (31 déc. 2026) : Volkswagen, Suzuki, Mazda, Toyota, Alfa Romeo, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Volkswagen","Golf","Mk4","1",("GTI 1.8T 180",1213),("2.3 V5 170",1214))
a("Volkswagen","Golf","Mk5","1",("GTI 2.0 TFSI 200",1322),("GTI Edition 30 2.0 TFSI 230",1332))
a("Volkswagen","Golf","Mk6","1",("GTI Edition 35 2.0 TSI 235",1301))
a("Volkswagen","Golf","Mk7","1",("GTI 2.0 TSI 220",1251),("GTI 2.0 TSI 230",1282),("GTI Clubsport 2.0 TSI 265",1275))
a("Volkswagen","Golf","Mk7","2",("GTI 2.0 TSI 230",1286),("GTI TCR 2.0 TSI 290",1310))
a("Volkswagen","Golf","Mk8","1",("GTI 2.0 TSI 245",1463),("eHybrid 204",1590),("GTE 245",1624))
a("Volkswagen","Golf","Mk8","2",("GTE 272",1570))
a("Volkswagen","Touran","1T","1",("1.6 102",1402),("1.6 FSI 115",1398),("2.0 FSI 150",1484))
a("Volkswagen","Touran","1T","2",("1.6 102",1402),("2.0 EcoFuel 109",1538))
a("Volkswagen","Touran","1T","3",("1.2 TSI 105",1353),("1.4 TSI 140",1416))
a("Volkswagen","Touran","5T","1",("1.0 TSI 115",1360),("1.2 TSI 110",1336),("1.4 TSI 150",1354),("1.5 TSI 150",1390))
a("Volkswagen","Passat","B5","1",("2.8 V6 193",1413),("2.5 V6 TDI 150",1423))
a("Volkswagen","Passat","B5","2",("2.8 V6 193",1499),("4.0 W8 275",1664),("2.5 V6 TDI 163",1534))
a("Volkswagen","Passat","B6","1",("3.2 VR6 250",1635),("R36 3.6 VR6 300",1636))
a("Volkswagen","Passat","B7","1",("1.4 TSI 150 EcoFuel",1498),("1.8 TSI 160",1402))
a("Volkswagen","Passat","B8","1",("2.0 TDI 240",1621))
a("Suzuki","Splash","EX","1",("1.0 65",950),("1.2 86",965),("1.3 DDiS 75",1060),("1.2 94",965))
a("Suzuki","Ignis","FH","1",("1.3 83",855),("1.3 94",855),("Sport 1.5 109",910),("1.3 DDiS 70",995))
a("Suzuki","Ignis","MF","1",("1.2 90",785),("1.2 SHVS 90",810))
a("Suzuki","S-Cross","JY","1",("1.6 120",1060),("1.6 DDiS 120",1215),("1.0 Boosterjet 111",1060),("1.4 Boosterjet 140",1125),("1.4 Boosterjet Hybrid 129",1155))
a("Suzuki","Liana","ER","1",("1.3 90",1115),("1.6 106",1110),("1.4 DDiS 90",1160))
a("Suzuki","Baleno","EG","1",("1.3 85",870),("1.6 98",880),("GTi 1.8 120",935))
a("Suzuki","Baleno","EW","1",("1.2 SHVS 90",880),("1.0 Boosterjet 111",880))
a("Mazda","Mazda 323","BJ","1",("1.6 98",1070),("1.8 114",1080),("2.0 DiTD 90",1155),("2.0 DiTD 101",1165),cle="323")
a("Mazda","Mazda RX-8","SE3P","1",("Renesis 192",1394),("Renesis 231",1390),cle="rx-8")
a("Mazda","Mazda5","CR / CW","1",("1.8 116",1370),("2.0 145",1385),("2.0 D 143",1510),cle="5")
a("Mazda","626","GF / GW","1",("1.8 100",1145),("2.0 115",1150),("2.0 DiTD 101",1165))
a("Mazda","Premacy","CP","1",("1.8 100",1210),("2.0 DiTD 90",1300))
a("Toyota","Corolla Verso","AR10","1",("1.6 VVT-i 110",1320),("1.8 VVT-i 129",1330),("2.0 D-4D 116",1450))
a("Toyota","Verso","R20","1",("1.6 Valvematic 132",1305),("1.8 Valvematic 147",1305),("2.2 D-4D 150",1570))
a("Toyota","Celica","T230","1",("1.8 VVT-i 143",1075),("1.8 TS 192",1115))
a("Toyota","Aygo","AB10","1",("1.0 VVT-i 68",765))
a("Toyota","Aygo","AB10","2",("1.0 VVT-i 68",775),("1.0 VVT-i 69",775))
a("Toyota","Aygo","AB40","1",("1.0 VVT-i 69",815))
a("Toyota","Aygo","AB40","2",("1.0 VVT-i 72",830))
a("Alfa Romeo","Spider","916","1",("2.0 TS 16V 150",1297),("3.0 V6 24V 220",1390),("2.0 JTS 165",1380),("3.2 V6 240",1445))
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l294"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
