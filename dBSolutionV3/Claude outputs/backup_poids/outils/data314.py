LOT="Lot 314 (31 déc. 2026) : Nissan, Subaru, Mazda, Smart, Kia, Toyota, Hyundai, BMW, Volvo, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Nissan","Micra","AmpR Small","1",("Micra 122",1377),("Micra 150",1452),cle="micra")
a("Nissan","Maxima QX","A32 / A33","1",("2.0 V6 140",1350),("3.0 V6 193",1365),cle="maxima-qx")
a("Nissan","Cube","Z12","1",("1.6 110",1090),cle="cube")
a("Nissan","Serena","C23","1",("1.6 97",1380),("2.0 D 75",1460),cle="serena")
a("Mazda","Mazda RX-7","FD","1",("13B-REW Biturbo 239",1300),cle="rx-7")
a("Mazda","MPV","LV / LW / LY","1",("2.0 125",1500),cle="mpv")
a("Smart","#1","HX11","1",("Pro+ 272",1788),cle="1")
a("Smart","#5","HY11","1",("Premium 587",2345),cle="5")
a("Kia","Seltos","SP3","1",("1.6 Hybrid 154",1465),("1.6 Hybrid e-AWD 178",1575),cle="seltos")
a("Subaru","Uncharted","e-SGP","U",("FWD 167",1815),("AWD 343",2025),cle="uncharted")
a("Subaru","E-Outback","e-SGP","1",("AWD 343",2005),cle="e-outback")
a("Toyota","C-HR+","C-HR+","1",("C-HR+ 167",1745),cle="c-hr-plus")
a("Toyota","Prius+","ZVW40","1",("1.8 Hybrid 136",1470),cle="prius-plus")
a("Hyundai","Ioniq 3","SX3","1",("Long Range 135",1455),("Standard Range 147",1450),cle="ioniq-3")
a("BMW","iX5","G65","1",("60 xDrive 578",2800),cle="ix5")
a("Volvo","EX60","SPA3","1",("P12 AWD 680",2305),cle="ex60")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l314"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/nissan-nismo/","/en/nissan/").replace("/en/lotus-exige/","/en/lotus/").replace("/en/mitsubishi-evo/","/en/mitsubishi/").replace("/en/toyota-gr/","/en/toyota/").replace("/en/honda-type-r/","/en/honda/").replace("/en/lynk-&-co/","/en/lynk-co/").replace("/en/honda-s2000/","/en/honda/").replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
