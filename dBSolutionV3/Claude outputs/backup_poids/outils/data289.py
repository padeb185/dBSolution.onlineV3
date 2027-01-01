LOT="Lot 289 (31 déc. 2026) : MG, Daewoo, Dodge, Cadillac, Lotus, Maserati, Infiniti, Rolls-Royce, Daihatsu, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("MG","MG ZR","ZR","1",("1.4 105",1020),("1.8 VVC 160",1090),("2.0 TD 101",1130),cle="zr")
a("MG","MG ZS","ZS (Rover)","1",("1.8 120",1125),("2.5 V6 177",1235),("2.0 TD 113",1230),cle="zs")
a("MG","MG7","ZT","1",("ZT 1.8 Turbo 160",1435),("ZT 2.5 V6 190",1460),("ZT CDTi 2.0 135",1510),("ZT 260 4.6 V8 260",1640),cle="zt")
a("MG","MG TF","TF","1",("1.6 115",1095),("1.8 135",1105),("1.8 VVC 160",1115),cle="tf")
a("MG","MG ZS EV","ZS EV","1",("EV 143",1491),cle="zs")
a("MG","MG ZS EV","ZS EV","2",("Standard Range 177",1570),("Long Range 156",1620),cle="zs")
a("Daewoo","Lanos","KLAT","1",("1.5 86",1011),("1.6 16V 106",1031))
a("Daewoo","Tacuma","U100","1",("1.6 16V 105",1247),("1.8 98",1247),("2.0 16V 121",1281))
a("Daewoo","Kalos","T200","1",("1.2 72",960),("1.4 83",995),("1.4 16V 94",1030))
a("Daewoo","Lacetti","J200","1",("1.4 16V 95",1145),("1.6 16V 109",1150),("1.8 16V 122",1180))
a("Daihatsu","Terios","J100","1",("1.3 83",1005))
a("Daihatsu","Terios","J200","1",("1.5 105",1140))
a("Dodge","Caliber","PM","1",("1.8 150",1295),("2.0 158",1335),("2.4 174",1375),("2.0 CRD 140",1400))
a("Dodge","Avenger","JS","1",("2.0 158",1480),("2.4 174",1510),("2.0 CRD 140",1560))
a("Dodge","Journey","JC","1",("2.7 V6 187",1730),("2.0 CRD 140",1760))
a("Dodge","Nitro","KA","1",("3.7 V6 205",1875),("2.8 CRD 177",1855),("4.0 V6 264",1945))
a("Infiniti","M","Y51","1",("M37 3.7 V6 320",1715),("M30d 3.0 V6 238",1845),("M35h 3.5 Hybrid 364",1830))
a("Infiniti","Q70","Y51","2",("3.7 V6 320",1715),("3.5 Hybrid 364",1794),("3.0d V6 238",1845),("2.2d 170",1772))
a("Rolls-Royce","Ghost","Ghost I","1",("6.6 V12 Biturbo 570",2335))
a("Rolls-Royce","Ghost","Ghost II","1",("6.75 V12 Biturbo 571",2490))
a("Maserati","Quattroporte IV","AM337","1",("2.0 V6 Biturbo 287",1543),("3.2 V8 Biturbo 336",1647),cle="quattroporte")
a("Maserati","Quattroporte V","M139","1",("4.2 V8 400",1860),("S 4.7 V8 430",1880),("Sport GT S 4.7 V8 440",1880),cle="quattroporte")
a("Maserati","Quattroporte VI","M156","1",("S 3.0 V6 Biturbo 410",1760),("GTS 3.8 V8 Biturbo 530",1800),("Diesel 3.0 V6 275",1795),cle="quattroporte")
a("Cadillac","BLS","Epsilon","1",("2.0 Turbo 175",1460),("2.0 Turbo 210",1485),("2.8 V6 Turbo 255",1560),("1.9 TiD 150",1510),("1.9 TiD 180",1510))
a("Cadillac","CTS","Sigma","1",("2.8 V6 213",1680),("3.2 V6 223",1714),("3.6 V6 259",1681))
a("Cadillac","CTS","Sigma II","1",("3.0 V6 274",1810),("3.6 V6 309",1810))
a("Cadillac","CTS","Alpha","1",("2.0 Turbo 276",1659))
a("Lotus","Elise","S1","1",("1.8 120",699),("111S 1.8 145",714))
a("Lotus","Elise","S2","1",("1.8 122",710),("111S 1.8 156",757),("S 1.8 136",860),("111R 1.8 192",860),("SC 1.8 Compresseur 220",860))
a("Lotus","Elise","S3","1",("1.6 136",876),("S 1.8 Compresseur 220",924))
a("Lotus","340R","340R","1",("1.8 177",658),cle="elise")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l289"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
