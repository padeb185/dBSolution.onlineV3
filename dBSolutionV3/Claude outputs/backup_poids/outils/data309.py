LOT="Lot 309 (31 déc. 2026) : XPeng, NIO, Lada, Zeekr, Maybach, Leapmotor, Kia GT, Hyundai N, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("XPeng","P7","P7","1",("RWD Électrique 267",1920),("AWD Électrique 430",2040),cle="p7")
a("XPeng","G9","G9","1",("RWD Électrique 313",2110),("AWD Électrique 551",2240),cle="g9")
a("XPeng","G9","G9","2",("RWD Électrique 351",2110),("AWD Électrique 575",2240),cle="g9")
a("XPeng","G6","G6","1",("RWD Électrique 296",2025),("RWD LR Électrique 296",2025),("AWD Électrique 487",2120),cle="g6")
a("XPeng","G6","G6","2",("RWD Électrique 296",1965),("RWD LR Électrique 296",2115),cle="g6")
a("NIO","ET7","ET7","1",("Électrique 75 kWh 653",2359),("Électrique 100 kWh 653",2379),cle="et7")
a("NIO","ET5","ET5","1",("Électrique 75 kWh 490",2140),("Électrique 100 kWh 490",2160),cle="et5")
a("NIO","ET5 Touring","ET5","T",("Électrique 75 kWh 490",2140),("Électrique 100 kWh 490",2160),cle="et5")
a("NIO","EL7","EL7","1",("Électrique 75 kWh 653",2346),("Électrique 100 kWh 653",2366),cle="el7")
a("NIO","EL6","EL6","1",("Électrique 75 kWh 490",2403),("Électrique 100 kWh 490",2423),cle="el6")
a("Lada","Lada 111","2111","1",("1.5 78",1020),("1.5 16V 94",1030),("1.6 81",1045),("1.6 16V 89",1055),cle="111")
a("Lada","Lada 112","2112","1",("1.5 78",995),("1.5 16V 94",1015),("1.6 81",1040),("1.6 16V 89",1060),cle="112")
a("Zeekr","001","001","1",("Long Range AWD 544",2335),cle="001")
a("Zeekr","X","X","1",("RWD 272",1755),("AWD 428",1860),cle="x")
a("Zeekr","7X","7X","1",("RWD 421",2295),("Long Range RWD 421",2315),("AWD 646",2435),cle="7x")
a("Zeekr","7X","7X","2",("RWD 421",2255),("AWD 680",2405),cle="7x")
a("Maybach","Maybach 57","W240","1",("57 5.5 V12 Biturbo 550",2635),("57 S 6.0 V12 Biturbo 612",2635),cle="57")
a("Maybach","Maybach 62","V240","1",("62 5.5 V12 Biturbo 550",2755),("62 S 6.0 V12 Biturbo 612",2755),cle="62")
a("Leapmotor","C10","C10","1",("Électrique 218",1955),("REEV 1.5 218",1850),cle="c10")
a("Kia GT","EV3 GT","SV1","1",("GT AWD 292",1910),cle="ev3")
a("Kia GT","EV4 GT","CV1","1",("GT AWD 292",1960),cle="ev4")
a("Kia GT","EV5 GT","OV1","1",("GT AWD 306",2105),cle="ev5")
a("Hyundai N","Ioniq 6 N","CE N","1",("AWD 609",2101),cle="ioniq-6")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l309"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
