LOT="Lot 310 (31 déc. 2026) : Lucid, Hummer, Aiways, Lynk & Co, Jaecoo, Leapmotor, Omoda, Lada, NIO, Hongqi, Honda S2000, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Honda S2000","S2000","AP1","1",("2.0 VTEC 240",1220),cle="s2000")
a("Honda S2000","S2000","AP2","1",("2.0 VTEC 240",1220),cle="s2000")
a("Leapmotor","T03","T03","1",("Électrique 95",1150),cle="t03")
a("Leapmotor","B10","B10","1",("Électrique 218",1680),("REEV 1.5 218",1605),cle="b10")
a("Omoda","5","C5","1",("SHS-H 1.5 TGDI 224",1621),cle="5")
a("Omoda","E5","C5","E",("Électrique 204",1710),cle="5")
a("Omoda","9","C9","1",("SHS-P 1.5 TGDI 4x4 537",2195),cle="9")
a("Jaecoo","7","J7","1",("SHS-P 1.5 TGDI 204",1795),("SHS-P 1.5 TGDI 279",1795),cle="7")
a("Jaecoo","5","J5","1",("Électrique 211",1707),("SHS-H 1.5 TGDI 204",1446),cle="5")
a("Lynk & Co","01","CX11","1",("Plug-in Hybrid 1.5T 261",1854),cle="01")
a("Lynk & Co","01","CX11","2",("Plug-in Hybrid 1.5T 280",1830),cle="01")
a("Lynk & Co","02","SEA","1",("Électrique 272",1820),cle="02")
a("Lynk & Co","08","08","1",("Plug-in Hybrid 1.5T 350",2112),cle="08")
a("Hummer","H2","H2","1",("6.0 V8 320",2903),("6.0 V8 330",2903),("6.2 V8 398",2840),cle="h2")
a("Hummer","H3","H3","1",("3.5 I5 223",2132),("3.7 I5 245",2194),cle="h3")
a("Aiways","U5","MAS","1",("Standard 204",1720),("Premium 204",1770),cle="u5")
a("Aiways","U5","MAS","2",("Standard 204",1720),("Premium 204",1770),cle="u5")
a("Aiways","U6","MAS","C",("U6 218",1790),cle="u6")
a("Lucid","Air","Air","1",("Dream Edition Range AWD 946",2360),("Dream Edition Performance AWD 1127",2375),("Grand Touring AWD 830",2360),("Touring AWD 629",2150),("Pure RWD 436",2100),("Sapphire AWD 1251",2375),cle="air")
a("Lada","Kalina","Kalina","1",("1.4 16V 89",1098),("1.6 81",1050),cle="kalina")
a("Lada","Priora","Priora","1",("1.6 16V 98",1103),cle="priora")
a("NIO","EL8","EL8","1",("Électrique 75 kWh 653",2538),("Électrique 100 kWh 653",2558),cle="el8")
a("Hongqi","E-HS9","E-HS9","1",("Électrique 99 kWh 435",2630),("Électrique 120 kWh 551",2777),cle="e-hs9")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l310"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/lynk-&-co/","/en/lynk-co/").replace("/en/honda-s2000/","/en/honda/").replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
