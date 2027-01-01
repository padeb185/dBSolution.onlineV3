LOT="Lot 297 (31 déc. 2026) : DS, Mercedes-AMG, Cupra, Renault, Porsche, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("DS Automobiles","DS3","A55","1",("Racing 1.6 THP 207",1140),cle="ds3")
a("DS Automobiles","DS3","A55","2",("1.2 PureTech 82",949),("1.2 PureTech 110",1045),("1.2 PureTech 130",1065),("Performance 1.6 THP 208",1141),("1.6 BlueHDi 100",1060),("1.6 BlueHDi 120",1065),cle="3")
a("DS Automobiles","DS3","D34","1",("1.2 PureTech 130",1180),("1.2 PureTech 155",1180),("1.5 BlueHDi 100",1180),("1.5 BlueHDi 130",1180),cle="3")
a("DS Automobiles","DS3","D34","2",("1.2 Hybrid 136",1272),("E-Tense 156",1525),cle="3")
a("DS Automobiles","DS4","B75","2",("1.6 THP 210",1288),cle="4")
a("DS Automobiles","DS4 Crossback","B75","2",("1.2 PureTech 130",1230),("1.6 THP 165",1285),("1.6 BlueHDi 120",1265),("2.0 BlueHDi 180",1395),cle="4")
a("DS Automobiles","DS4","D41","1",("1.6 PureTech 180",1395),("1.2 Hybrid 136",1429),cle="4")
a("DS Automobiles","DS5","B81","2",("1.6 THP 210",1405),("Hybrid4 200",1635),cle="5")
a("DS Automobiles","DS7","X74","1",("1.2 PureTech 130",1393),cle="7")
a("DS Automobiles","DS7","X74","2",("E-Tense 225",1735),("E-Tense 4x4 300",1811),("E-Tense 4x4 360",1860),cle="7")
a("DS Automobiles","DS9","X83","1",("E-Tense 225",1814),cle="9")
a("Renault","Avantime","DE0","1",("2.0 T 165",1616),("3.0 V6 207",1716),("2.2 dCi 150",1728))
a("Mercedes-AMG","A 45","W176","1",("A 45 360",1455),cle="a-class")
a("Mercedes-AMG","A 45","W176","2",("A 45 381",1455),cle="a-class")
a("Mercedes-AMG","CLA 45","C117","1",("CLA 45 360",1485),cle="cla")
a("Mercedes-AMG","CLA 45","C117","2",("CLA 45 381",1485),cle="cla")
a("Mercedes-AMG","CLA 45","C118","1",("CLA 45 387",1560),cle="cla")
a("Mercedes-AMG","GLA 45","X156","1",("GLA 45 360",1485),cle="gla")
a("Mercedes-AMG","GLA 45","X156","2",("GLA 45 381",1485),cle="gla")
a("Mercedes-AMG","GLS 63","X166","2",("GLS 63 585",2480),cle="gls")
a("Mercedes-AMG","GLS 63","X167","1",("GLS 63 612",2530),cle="gls")
a("Mercedes-Benz","CLA","C117","1",("CLA 250 Sport 218",1380))
a("Porsche","Macan","95B","1",("Macan Turbo Performance 440",1900))
a("Porsche","Macan","95B","2",("Macan S 354",1840))
a("Cupra","Born","MEB","1",("Born 204",1711),("Born e-Boost 231",1738),("Born e-Boost 77 kWh 231",1846),("VZ 326",1899))
a("Cupra","Formentor","KM","2",("1.5 e-Hybrid 204",1642))
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l297"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
