LOT="Lot 308 (31 déc. 2026) : Renault, Ford, Audi, Suzuki, Skoda, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Renault","Safrane","B54","2",("2.0 16V 140",1425),("2.5 20V 165",1495),("3.0 V6 190",1600),("2.2 dT 113",1550),cle="safrane")
a("Renault","Wind","E4M","1",("1.2 TCe 100",1106),("1.6 133",1148),cle="wind")
a("Renault","Twizy","MAM","1",("80 Électrique 17",474),cle="twizy")
a("Renault","Rafale","RHN","1",("E-Tech full hybrid 200",1653),("E-Tech 4x4 300",1934),cle="rafale")
a("Renault","Austral","HCB","1",("1.2 TCe mhev 130",1396),cle="austral")
a("Renault","Arkana","LJL","1",("1.3 TCe mhev 160",1322),cle="arkana")
a("Renault","Zoe","X10","1",("Q90",1403),("R90",1403),("R110",1475),cle="zoe")
a("Renault","4 E-Tech","AmpR Small","1",("Comfort Range 120",1462),cle="4")
a("Ford","Tourneo Connect","V408","1",("1.0 EcoBoost 100",1393),("1.6 TDCi 95",1358),("1.5 TDCi 120",1443),cle="tourneo-connect")
a("Ford","Tourneo Connect","SK8","1",("1.5 EcoBoost PHEV 150",1568),cle="tourneo-connect")
a("Ford","Ka+","B515","1",("1.2 70",955),("1.2 85",955),cle="ka-plus")
a("Suzuki","Celerio","LF","1",("1.0 68",790),cle="celerio")
a("Suzuki","Kizashi","RE","1",("2.4 178",1395),cle="kizashi")
a("Suzuki","Swace","E210","1",("1.8 Hybrid 140",1375),cle="swace")
a("Audi","Cabriolet","B4","1",("1.8 125",1370),("2.0 115",1315),("2.6 V6 150",1415),("2.8 V6 174",1430),("1.9 TDI 90",1390),cle="cabriolet")
a("Skoda","Epiq","MEB+","1",("35 115",1467),("40 135",1502),("55 211",1507),cle="epiq")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l308"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
