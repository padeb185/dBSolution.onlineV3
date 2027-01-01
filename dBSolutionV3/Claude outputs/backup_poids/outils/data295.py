LOT="Lot 295 (31 déc. 2026) : reliquats Hyundai, Kia, Suzuki, Honda, Toyota, Peugeot, Citroen, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Hyundai","Atos","MX","1",("1.0 54",785),("1.1 63",859))
a("Hyundai","Kona","OS","1",("Hybrid 141",1377))
a("Hyundai","Ioniq","AE","1",("Hybrid 141",1336),("Plug-in 141",1470))
a("Hyundai","Getz","TB","2",("1.5 CRDi 110",1087))
a("Kia","EV6","CV","1",("Standard Range 170",1775),("Long Range 229",1885),("Long Range AWD 325",1990))
a("Kia","Stonic","YB CUV","2",("1.0 T-GDi 48V 100",1125))
a("Kia","Stonic","YB CUV","3",("1.0 T-GDi 48V 115",1135))
a("Suzuki","Alto","HA","1",("1.0 53",705),("1.1 63",775))
a("Suzuki","Alto","GF","1",("1.0 68",830))
a("Suzuki","Jimny","JB","1",("1.3 80",960),("1.5 DDiS 65",1113))
a("Honda","HR-V","GH","1",("1.6 105",1080),("1.6 VTEC 124",1160))
a("Honda","Prelude","BB5","1",("2.2 VTi 185",1255))
a("Honda","Prelude","BF1","1",("e:HEV 200",1460))
a("Toyota","iQ","AJ10","1",("1.0 VVT-i 68",820),("1.33 Dual VVT-i 98",905),("1.4 D-4D 90",920))
a("Toyota","Verso-S","P120","1",("1.33 Dual VVT-i 99",1055))
a("Peugeot","Bipper","AA","1",("1.4 73",1091),("1.3 HDi 75",1111),("1.3 HDi 80",1065))
a("Citroën","Nemo","AA","1",("1.4 73",1137),("1.3 HDi 75",1157),("1.3 HDi 80",1065))
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l295"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
