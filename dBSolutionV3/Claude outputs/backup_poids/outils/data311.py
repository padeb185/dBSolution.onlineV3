LOT="Lot 311 (31 déc. 2026) : Volkswagen, Opel, Mini, Aston Martin, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Opel","Karl","Karl","1",("1.0 75",839),cle="karl")
a("Opel","Speedster","Speedster","1",("2.2 147",870),("Turbo 2.0 200",930),cle="speedster")
a("Opel","Frontera","Frontera B","1",("2.2 136",1635),("3.2 V6 205",1701),("2.2 DTI 116",1695),cle="frontera")
a("Opel","Grandland","Grandland X","1",("1.2 Turbo 130",1270),("1.6 Turbo 180",1400),("1.5 D 130",1335),("2.0 D 180",1475),cle="grandland")
a("Opel","Grandland","Grandland (2024)","1",("Electric AWD 325",2250),cle="grandland")
a("Opel","Ampera","Ampera","1",("1.4 Range Extender 150",1635),cle="ampera")
a("Opel","Ampera-e","Ampera-e","1",("Électrique 204",1611),cle="ampera-e")
a("Volkswagen","ID.3","E1","1",("Pure 150",1672),("Pro 145",1705),("Pro 204",1705),("Pro S 204",1828),cle="id-3")
a("Volkswagen","ID.3","E1","2",("Pro 204",1713),("GTX 326",1925),cle="id-3")
a("Volkswagen","ID.3","E1","3",("Neo 170",1785),("Neo 190",1788),("Neo 231",1866),cle="id-3")
a("Volkswagen","ID.4","E2","1",("Pure 148",1868),("Pure 170",1887),("Pro 204",2020),("GTX 299",2124),cle="id-4")
a("Volkswagen","ID.5","E3","1",("Pro 174",2017),("Pro 204",2017),("GTX 299",2142),cle="id-5")
a("Volkswagen","ID. Buzz","EB","1",("Pro 204",2397),("Pro 286",2516),("GTX 340",2626),cle="id-buzz")
a("Volkswagen","ID. Polo","MEB+","1",("ID. Polo 211",1476),("ID. Polo 116",1469),("ID. Polo 135",1475),cle="id-polo")
a("Volkswagen","ID. Cross","MEB+","1",("ID. Cross 211",1531),("ID. Cross 116",1524),("ID. Cross 135",1530),cle="id-cross")
a("Volkswagen","Taigo","CS","1",("1.0 TSI 95",1120),("1.0 TSI 110",1142),cle="taigo")
a("Volkswagen","Tayron","CT2","1",("eHybrid 204",1839),("eHybrid 272",1848),cle="tayron")
a("Volkswagen","XL1","XL1","1",("0.8 TDI Hybride rechargeable 75",795),cle="xl1")
a("Mini","Aceman","J05","1",("Aceman SE 218",1685),("Aceman JCW 258",1725),cle="aceman")
a("Mini","Coupé","R58","1",("John Cooper Works 1.6 211",1140),("Cooper SD 2.0 143",1150),cle="coupe")
a("Mini","Roadster","R59","1",("Cooper 1.6 122",1095),("Cooper S 1.6 184",1160),("Cooper SD 2.0 143",1175),cle="roadster")
a("Aston Martin","Cygnet","AJ10","1",("Cygnet 1.33 98",988),cle="cygnet")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l311"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/lynk-&-co/","/en/lynk-co/").replace("/en/honda-s2000/","/en/honda/").replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
