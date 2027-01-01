LOT="Lot 301 (31 déc. 2026) : Lancia, Subaru, Fiat, Peugeot, Citroen, Hyundai, Alfa Romeo, Maserati, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Lancia","Phedra","179","1",("2.0 16V 136",1645),("3.0 V6 204",1837),("2.0 JTD 109",1736),("2.2 JTD 128",1783),("2.0 JTD 136",1818),("2.2 Multijet 170",1875))
a("Lancia","Thema","LX","1",("3.0 V6 Multijet 190",1963),("3.0 V6 Multijet 239",1963),("3.6 V6 286",1801))
a("Lancia","Voyager","RT","1",("2.8 CRD 163",2142),("2.8 CRD 178",2142),("3.6 V6 283",1991))
a("Subaru","Tribeca","WX","1",("3.0 H6 245",1865),("3.6 H6 258",1881))
a("Subaru","Trezia","P120","1",("1.3 99",1045),("1.4 D 90",1110))
a("Subaru","Outback","BP","1",("2.5 165",1405),("3.0 H6 245",1495),("2.0 D 150",1480))
a("Subaru","Outback","BS","1",("2.5 175",1557),("2.0 D 150",1651))
a("Peugeot","508","W2","1",("RXH HYbrid4 200",1670))
a("Peugeot","508","W2","2",("RXH HYbrid4 200",1745))
a("Peugeot","4007","4007","1",("2.2 HDi 156",1690),("2.4 16v 170",1550))
a("Peugeot","iOn","iOn","1",("Électrique 67",1100),cle="ion")
a("Citroën","C-Zero","C-Zero","1",("Électrique 67",1110),cle="c-zero")
a("Fiat","Coupé","175","1",("1.8 16V 131",1180),("2.0 20V 147",1245),("2.0 20V Turbo 220",1285),cle="coupe")
a("Fiat","Barchetta","183","1",("1.8 16V 130",1048))
a("Fiat","Seicento","187","1",("0.9 39",705),("1.1 54",710))
a("Hyundai","Veloster","FS","1",("1.6 GDI 140",1160),("Turbo 1.6 T-GDi 186",1230))
a("Alfa Romeo","Stelvio","949","1",("2.2 JTDm 160",1579),("2.2 JTDm 190",1579))
a("Alfa Romeo","Stelvio","949","2",("Quadrifoglio 2.9 V6 520",1830))
a("Maserati","Levante","M161","1",("Diesel 3.0 V6 250",2205),("Diesel 3.0 V6 275",2205),("GTS 3.8 V8 Biturbo 530",2070))
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l301"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
