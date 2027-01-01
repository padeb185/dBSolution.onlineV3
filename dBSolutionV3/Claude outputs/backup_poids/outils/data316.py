LOT="Lot 316 (31 déc. 2026) : Peugeot, Volkswagen, SEAT, Renault, Citroen, pages relues, cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Volkswagen","Golf","Mk8","1",("1.0 eTSI 110",1164),("1.5 eTSI 130",1247),cle="golf")
a("Volkswagen","Golf","Mk7","2",("1.4 TSI 125",1168),("1.6 TDI 90",1221),cle="golf")
a("Renault","Mégane","M","1",("2.0 dCi 150",1285),cle="megane")
a("Renault","Clio","R","2",("1.5 dCi 105",1175),cle="clio")
a("Renault","Clio","VI","1",("TCe 115 EDC",1130),cle="clio")
a("SEAT","Leon","1P","2",("FR 2.0 TFSI 211",1295),cle="leon")
a("SEAT","Leon","KL","1",("1.4 e-Hybrid 204",1514),cle="leon")
a("SEAT","Leon","KL","2",("1.5 eTSI 150",1277),("1.5 e-Hybrid 204",1570),cle="leon")
a("Peugeot","308","T9","1",("1.2 PureTech 110",1055),("1.2 PureTech 130",1065),("1.6 THP 125",1140),("1.6 THP 156",1140),("1.6 e-HDi 115",1135),("1.6 BlueHDi 120",1160),("GT 1.6 THP 205",1175),cle="308")
a("Peugeot","308","T9","2",("1.6 BlueHDi 120",1160),cle="308")
a("Citroën","Berlingo","B9","1",("1.6 HDi 75",1244),cle="berlingo")
a("Citroën","C4","L","1",("VTS 2.0 16v 180",1312),cle="c4")
a("Citroën","C4","L","2",("1.6 THP 150",1251),cle="c4")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l316"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/nissan-nismo/","/en/nissan/").replace("/en/lotus-exige/","/en/lotus/").replace("/en/mitsubishi-evo/","/en/mitsubishi/").replace("/en/toyota-gr/","/en/toyota/").replace("/en/honda-type-r/","/en/honda/").replace("/en/lynk-&-co/","/en/lynk-co/").replace("/en/honda-s2000/","/en/honda/").replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
