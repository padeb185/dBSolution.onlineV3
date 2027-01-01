LOT="Lot 300 (31 déc. 2026) : Aston Martin, Honda, Ferrari, Nissan, Volvo, Skoda, Toyota, Mazda, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Volvo","V70 / XC70","P3","1",("2.0 145",1467),("2.5 T 200",1552),("1.6 DRIVe 109",1512),("D4 181",1558),cle="v70")
a("Toyota","MR2","W30","1",("1.8 VVT-i 140",950))
a("Toyota","Urban Cruiser","XP110","1",("1.33 Dual VVT-i 101",1095))
a("Honda","Legend","KA9","1",("3.5 V6 213",1725))
a("Honda","Legend","KB1","1",("3.5 V6 294",1864))
a("Honda","NSX","NA1","1",("3.2 V6 280",1370),("NSX-T 3.0 V6 252",1425))
a("Honda","FR-V","BE","1",("1.8 i-VTEC 140",1394),("2.2 i-CTDi 140",1543))
a("Mazda","Mazda MX-5","NC","1",("1.8 126",1000),("2.0 160",1015),cle="mx-5")
a("Nissan","Patrol","Y61","1",("2.8 TD 129",2055),("3.0 Di 158",2155))
a("Nissan","Terrano II","R20","1",("2.4 118",1595),("2.7 TDi 125",1755))
a("Ferrari","612 Scaglietti","F137","1",("612 Scaglietti 540",1840),cle="612")
a("Ferrari","599","F141","1",("GTB Fiorano 620",1690),("GTO 670",1605))
a("Ferrari","550","F133","1",("Maranello 485",1690))
a("Aston Martin","V12 Vanquish","V12 Vanquish","1",("V12 Vanquish 460",1780),("V12 Vanquish S 520",1850),cle="vanquish")
a("Aston Martin","Vanquish","VH","1",("Vanquish 5.9 573",1785))
a("Aston Martin","Rapide","VH","1",("Rapide 5.9 477",1965),("Rapide S 5.9 560",1990))
a("Aston Martin","DB7","DB7","2",("DB7 Vantage 5.9 420",1780),("DB7 GT 5.9 435",1780))
a("Aston Martin","DBS","VH","1",("DBS 5.9 517",1695))
a("Skoda","Felicia","6U","2",("1.3 54",935),("1.3 68",935),("1.6 75",965),("1.9 D 64",1020))
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l300"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
