LOT="Lot 306 (31 déc. 2026) : Volvo, BYD, Mazda, Toyota, Rolls-Royce, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("BYD","Tang","EV","1",("Tang AWD 517",2489),cle="tang")
a("BYD","Han","EV","1",("Han AWD 517",2325),cle="han")
a("BYD","Dolphin","EA1","D",("Active 95",1405),("Boost 177",1455),cle="dolphin")
a("BYD","Seal U","EV","1",("Comfort 218",2020),("Design 218",2147),cle="seal-u")
a("BYD","Sealion 7","EP3","S",("Design AWD 530",2315),cle="sealion-7")
a("Volvo","EX40","CMA","1",("Single Motor 238",1940),("Single Motor Extended Range 252",1975),("Twin Motor 408",2084),cle="ex40")
a("Volvo","EX40","CMA","2",("Twin Motor 408",2084),cle="ex40")
a("Volvo","EC40","CMA","1",("Single Motor 238",1957),("Single Motor Extended Range 252",1995),("Twin Motor 408",2091),cle="ec40")
a("Volvo","ES90","SPA2-ES90","1",("Twin Motor 449",2528),cle="es90")
a("Rolls-Royce","Phantom","Phantom VII","1",("6.75 V12 460",2485),cle="phantom")
a("Rolls-Royce","Cullinan","Cullinan","1",("Black Badge 6.75 V12 Biturbo 600",2660),cle="cullinan")
a("Rolls-Royce","Cullinan","Cullinan","2",("6.75 V12 Biturbo 571",2700),cle="cullinan")
a("Toyota","Mirai","JPD10","1",("Mirai 154",1825),cle="mirai")
a("Toyota","C-HR","AX10","1",("1.2 T 116",1295),("1.8 Hybrid 122",1355),cle="c-hr")
a("Toyota","GT86","ZN6","2",("2.0 D-4S 200",1215),cle="gt86")
a("Toyota","Picnic","XM10","1",("2.0 129",1310),cle="picnic")
a("Mazda","Tribute","EP","1",("2.3 150",1520),("3.0 V6 197",1571),cle="tribute")
a("Mazda","Xedos 9","TA","1",("2.0 V6 144",1385),("2.5 V6 170",1390),("2.3 V6 Miller 211",1475),cle="xedos-9")
a("Mazda","Mazda CX-30","DM","1",("2.0 e-Skyactiv-X 180",1343),("1.8 Skyactiv-D 116",1319),cle="cx-30")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l306"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
