LOT="Lot 305 (31 déc. 2026) : Lotus, BMW, Mercedes-Benz, Lexus, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Lexus","SC","Z40","1",("SC 430 4.3 V8 286",1740),cle="sc")
a("Lexus","LC","Z100","1",("LC 500h 3.5 V6 Hybride 359",1960),("LC 500 5.0 V8 477",1910),cle="lc")
a("Lexus","ES","XZ10","1",("ES 300h 2.5 Hybride 218",1655),cle="es")
a("Lexus","ES","ES (2026)","1",("ES 300h 2.5 Hybride 201",1795),("ES 350e 224",2125),("ES 500e 343",2180),cle="es")
a("Lexus","RZ","XEBM15","1",("RZ 450e 313",2030),cle="rz")
a("Lotus","Evora","Evora","1",("3.5 V6 280",1382),("S 3.5 V6 Compresseur 350",1435),cle="evora")
a("Lotus","Emira","Type 131","1",("V6 3.5 Compresseur 405",1458),("Turbo 2.0 360",1430),("Turbo SE 2.0 406",1446),cle="emira")
a("Lotus","Eletre","Type 132","1",("Eletre 612",2600),("Eletre R 918",2700),("Eletre 600 603",2565),("Eletre X 2.0 X-Hybrid 952",2615),cle="eletre")
a("Lotus","Emeya","Type 133","1",("Emeya 612",2550),("Emeya R 918",2650),cle="emeya")
a("Lotus","Europa S","Type 121","1",("2.0 Turbo 200",995),cle="europa")
a("Mercedes-Benz","EQE SUV","X294","1",("EQE 300 245",2245),("EQE 350+ 292",2295),("EQE 350 4MATIC 292",2365),("EQE 500 4MATIC 408",2415),cle="eqe-suv")
a("Mercedes-Benz","EQS SUV","X296","1",("EQS 450+ 360",2520),("EQS 450 4MATIC 360",2630),("EQS 580 4MATIC 544",2635),cle="eqs-suv")
a("Mercedes-Benz","EQV","W447","2",("EQV 300 204",2535),cle="eqv")
a("Mercedes-Benz","EQV","W447","3",("EQV 300 204",2535),cle="eqv")
a("BMW","Z8","E52","1",("Z8 400",1590),cle="z8")
a("BMW","i8","I12","1",("i8 362",1460),cle="i8")
a("BMW","i8","I12","2",("i8 374",1510),cle="i8")
a("BMW","i7","G70","1",("eDrive50 455",2495),("M70 660",2670),cle="i7")
a("BMW","iX3","G08","1",("iX3 286",2160),cle="ix3")
a("BMW","iX3","NA5","1",("50 xDrive 469",2260),cle="ix3")
a("BMW","X1","U11","1",("iX1 eDrive20 204",1865),cle="ix1")
a("BMW","X2","U10","1",("iX2 eDrive20 204",1860),("iX2 xDrive30 313",1995),cle="ix2")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l305"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
