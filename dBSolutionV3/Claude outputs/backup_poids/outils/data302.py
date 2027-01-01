LOT="Lot 302 (31 déc. 2026) : Hyundai, Alfa Romeo, Maserati, Subaru, Fiat, Peugeot, Lancia, Citroen, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Maserati","Maserati Coupé","M138","1",("4.2 V8 390",1570),cle="coupe")
a("Maserati","GranSport","M138","1",("4.2 V8 400",1580),cle="coupe")
a("Maserati","Grecale","M182","1",("Folgore 557",2480),cle="grecale")
a("Alfa Romeo","Tonale","965","1",("1.5 Hybrid 130",1500),cle="tonale")
a("Alfa Romeo","Tonale","965","2",("Plug-in Hybrid Q4 280",1810),cle="tonale")
a("Alfa Romeo","Junior","STLA-S","1",("Ibrida 145",1280),("Ibrida Q4 145",1475),cle="junior")
a("Subaru","Solterra","e-SGP","1",("AWD 218",2010),cle="solterra")
a("Subaru","Solterra","e-SGP","2",("AWD 343",2025),cle="solterra")
a("Hyundai","Ioniq 6","CE","2",("Standard Range 170",1817),("Long Range 229",1925),cle="ioniq-6")
a("Hyundai","Ioniq 9","ME","1",("Long Range AWD 308",2628),("Performance AWD 435",2644),cle="ioniq-9")
a("Hyundai","Nexo","NH2","1",("Fuel Cell 204",1855),cle="nexo")
a("Hyundai","Staria","US4","1",("Electric 218",2335),cle="staria")
a("Lancia","Flavia","JS","1",("2.4 170",1765),cle="flavia")
a("Fiat","600","STLA-S","1",("1.2 Hybrid 100",1255),("1.2 Hybrid 145",1255),cle="600")
a("Peugeot","Rifter","K9","1",("1.5 BlueHDi 130",1430),cle="rifter")
a("Peugeot","Rifter","K9","2",("e-Rifter 136",1755),cle="rifter")
a("Citroën","C5 X","E43","1",("1.2 Hybrid 136 e-DCS6",1491),cle="c5-x")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l302"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
