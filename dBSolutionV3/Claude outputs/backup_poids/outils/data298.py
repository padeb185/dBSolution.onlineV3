LOT="Lot 298 (31 déc. 2026) : Cadillac, Kia GT, Corvette, Chevrolet, Polestar et autres, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Hyundai N","i30 N","PDe N","1",("2.0 T-GDi 250",1400),("Performance 2.0 T-GDi 275",1429),cle="i30")
a("Kia GT","Ceed GT","JD","1",("GT 1.6 T-GDi 204",1282),cle="ceed")
a("Kia GT","ProCeed GT","CD","1",("GT 1.6 T-GDi 204",1311),cle="proceed")
a("Kia GT","Stinger","CK","1",("2.2 CRDi 200",1710),("2.0 T-GDi 245",1630),("GT 3.3 T-GDi V6 370",1833),cle="stinger")
a("Kia GT","Stinger","CK","2",("GT 3.3 T-GDi V6 366",1833),cle="stinger")
a("Kia","ProCeed","CD","1",("1.0 T-GDi 120",1260),("1.4 T-GDi 140",1278),cle="proceed")
a("Chevrolet Corvette","Corvette","C5","1",("5.7 V8 350",1472),cle="corvette")
a("Chevrolet Corvette","Corvette","C6","1",("6.0 V8 405",1483),("6.2 V8 437",1483),("Z06 7.0 V8 512",1418),("ZR1 6.2 V8 Compresseur 647",1519),cle="corvette")
a("Chevrolet Corvette","Corvette","C7","1",("Stingray 6.2 V8 466",1539),cle="corvette")
a("Dodge SRT","Viper","ZB","1",("SRT-10 8.3 V10 507",1565),cle="viper")
a("Chevrolet","Orlando","J309","1",("2.0 VCDi 131",1630),("2.0 VCDi 163",1630))
a("Chevrolet","Matiz","M200","1",("0.8 52",775),("1.0 67",795))
a("Polestar","Polestar 2","Polestar 2","1",("Long Range Dual Motor 408",2098),("Standard Range Single Motor 224",1915),cle="2")
a("Polestar","Polestar 2","Polestar 2","2",("Standard Range Single Motor 272",1870),cle="2")
a("Cadillac","SRX","Sigma","X",("3.6 V6 259",1995),("4.6 V8 325",2051))
a("Cadillac","SRX","Theta","1",("3.0 V6 268",1995))
a("Cadillac","Seville","G-body","1",("SLS 4.6 V8 279",1802),("STS 4.6 V8 304",1857))
a("Cadillac","Escalade","GMT800","1",("6.0 V8 350",2550))
a("Cadillac","Escalade","GMT900","1",("6.2 V8 409",2609),("Hybrid 6.0 V8 337",2767))
a("Cadillac","Escalade","K2XL","1",("6.2 V8 426",2635))
a("Cadillac","Escalade","T1XX","1",("6.2 V8 426",2595),("3.0 Duramax 281",2595))
a("Daihatsu","Copen","L880","1",("0.66 Turbo 68",830),("1.3 87",850))
a("Ferrari","F430","F131 EVO","1",("F430 490",1450),("Spider 490",1520))
a("Porsche","Taycan","J1","1",("Taycan 408",2025))
a("Volvo","EX30","SEA","1",("Single Motor Extended Range 150",1750))
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l298"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
