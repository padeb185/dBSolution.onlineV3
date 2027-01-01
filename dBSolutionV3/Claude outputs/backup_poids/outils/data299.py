LOT="Lot 299 (31 déc. 2026) : Volkswagen, Abarth, Ford, Mercedes, Polestar, Volvo, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Volkswagen","Caddy","2K","1",("1.9 SDI 69",1373))
a("Volkswagen","Caddy","SA","1",("2.0 TDI 122",1454),("2.0 TDI 150",1365))
a("Volkswagen","Caddy","SB","1",("1.5 TSI 114",1377),("2.0 TDI 75",1445),("2.0 TDI 102",1445),("2.0 TDI 122",1447))
a("Volkswagen","Polo","6N","2",("GTI 1.6 125",984))
a("Volkswagen","Polo","9N","2",("1.2 60",989),("1.2 70",991))
a("Volkswagen","Polo","6C","1",("1.4 TDI 75",1090))
a("Volkswagen","up!","AA","1",("e-up! 82",1114),cle="up")
a("Volkswagen","up!","AA","2",("1.0 MPI 65",880),("GTI 1.0 TSI 115",967),("e-up! 83",1135),cle="up")
a("Volkswagen","Multivan","ST7","1",("eHybrid 218",2122))
a("Ford","Tourneo Custom","V362","1",("2.2 TDCi 125",2036),("2.2 TDCi 155",2036),("1.0 EcoBoost PHEV 126",2409))
a("Ford","Tourneo Courier","B460","1",("1.0 EcoBoost 100",1185))
a("Ford","Tourneo Courier","B795","1",("E-Tourneo Courier 136",1624))
a("Mercedes-Benz","EQA","H243","2",("EQA 250+ 190",1955),("EQA 350 4MATIC 292",2010))
a("Mercedes-Benz","CLE","C236","1",("CLE 300 4MATIC 258",1680))
a("Mercedes-AMG","CLE 53","C236","1",("CLE 53 449",1825),cle="cle")
a("Abarth","500 / 595 / 695","312","1",("500 135",1035),("500C 140",1085),("595 Turismo 160",1010),("595 Competizione 160",1035),("595 140",1010),("695 Biposto 190",997),cle="500")
a("Abarth","500e","332","1",("500e Scorpionissima 155",1375),cle="500")
a("Polestar","Polestar 3","Polestar 3","1",("Long Range Dual Motor 489",2490),("Long Range Dual Motor Performance 517",2525),("Long Range Single Motor 299",2380),cle="3")
a("Volvo","EX90","SPA2","1",("Twin Motor 408",2625),("Twin Motor Performance 517",2625))
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l299"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
