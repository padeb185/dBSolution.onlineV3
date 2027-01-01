LOT="Lot 315 (31 déc. 2026) : Rover, Hongqi, Mercedes-Benz, BYD, Tesla, Rolls-Royce, Jaguar, Leapmotor, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Mercedes-Benz","VLE","VAN.EA","1",("VLE 300 272",2793),("VLE 400 4MATIC 415",3001),cle="vle")
a("Jaguar","E-Pace","X540","2",("P200 2.0 MHEV 200",1847),cle="e-pace")
a("Rover","Streetwise","R3","2",("1.4 103",1015),("1.6 109",1020),("2.0 TD 101",1120),cle="streetwise")
a("BYD","Seal 6 DM-i","DM-i 5.0","1",("Seal 6 DM-i 184",1640),("Seal 6 DM-i 212",1740),cle="seal-6")
a("Tesla","Roadster","Roadster","1",("Roadster 248",1240),("Roadster Sport 292",1240),cle="roadster")
a("Rolls-Royce","Dawn","Dawn","1",("Black Badge 6.6 V12 Biturbo 601",2460),cle="dawn")
a("Rolls-Royce","Silver Seraph","Silver Seraph","1",("5.4 V12 326",2350),cle="silver-seraph")
a("Hongqi","EH7","EH7","1",("Long Range Électrique 111 kWh 344",2254),cle="eh7")
a("Hongqi","EHS7","EHS7","1",("Long Range Électrique 111 kWh 343",2350),("AWD Électrique 111 kWh 619",2475),cle="ehs7")
a("Leapmotor","B05","B05","1",("Électrique 218",1649),cle="b05")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l315"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/nissan-nismo/","/en/nissan/").replace("/en/lotus-exige/","/en/lotus/").replace("/en/mitsubishi-evo/","/en/mitsubishi/").replace("/en/toyota-gr/","/en/toyota/").replace("/en/honda-type-r/","/en/honda/").replace("/en/lynk-&-co/","/en/lynk-co/").replace("/en/honda-s2000/","/en/honda/").replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
