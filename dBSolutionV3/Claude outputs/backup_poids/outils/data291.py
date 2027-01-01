LOT="Lot 291 (31 déc. 2026) : Mitsubishi, Volvo, Mercedes Classe R et G, SsangYong, Fiat, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Volvo","S60 / V70","P2","1",("2.4 140",1451),("2.4 T 200",1467),("T5 250",1473),("2.4 D 130",1504),cle="s60")
a("Volvo","S60 / V70","P2","2",("2.5 T 210",1437),("T5 260",1461),("D5 185",1478),("2.4 D 163",1477),("2.4 D 130",1458),cle="s60")
a("Volvo","S60 / V60","P3","1",("T5 240",1422),("D4 181",1448),("T6 304",1488),("D3 163",1451),("D5 215",1469),("T5 245",1457),cle="s60")
a("Volvo","S80","TS","1",("2.4 T 200",1508),("T6 272",1548),("2.9 204",1536),("2.5 TDI 140",1566),("2.5 T 210",1483),("D5 163",1510),cle="s80")
a("Mitsubishi","Colt","Z30","1",("1.1 75",905),("1.3 95",930),("1.5 109",935),("CZT 1.5 Turbo 150",1045))
a("Mitsubishi","Colt","Z30","2",("1.1 75",910),("1.3 95",915))
a("Mitsubishi","Colt","BF","1",("1.0 MPI 65",1024),("1.0 T 90",1072),("HEV 145",1231))
a("Mitsubishi","Carisma","DA","1",("1.6 90",1055),("1.8 116",1085),("1.9 TD 90",1105),("1.8 GDI 125",1115),("1.9 DI-D 102",1260))
a("Mitsubishi","Pajero","V60","1",("3.2 DI-D 160",1895),("3.5 V6 GDI 202",1850))
a("Mitsubishi","Pajero","V80","1",("3.2 DI-D 170",2075),("3.2 DI-D 200",2080))
a("Mitsubishi","Lancer","CY","1",("1.5 109",1205),("1.8 143",1295),("2.0 DI-D 140",1400),("1.8 DI-D 116",1360))
a("Mitsubishi","ASX","GA","1",("1.8 DI-D 116",1390),("1.8 DI-D 150",1390))
a("Mitsubishi","L200","KL","1",("2.4 DI-D 154",1790),("2.4 DI-D 181",1790),("2.2 DI-D 150",1910))
a("Mercedes-Benz","Classe R","W251","1",("R 280 231",2030),("R 350 272",2030),("R 280 CDI 190",2095),("R 320 CDI 224",2150),("R 500 306",2190),("R 500 388",2120),cle="r-class")
a("Mercedes-Benz","Classe R","W251","2",("R 350 272",2080),("R 300 CDI 190",2085),("R 350 CDI 265",2150),cle="r-class")
a("Mercedes-Benz","Classe G","W463","1",("G 300 Turbodiesel 177",2145),cle="g-class")
a("Mercedes-Benz","Classe G","W463","2",("G 320 215",2175),("G 270 CDI 156",2275),("G 400 CDI 250",2285),("G 500 296",2145),("G 500 388",2145),("G 320 CDI 224",2175),("G 350 BlueTEC 211",2175),cle="g-class")
a("SsangYong","Korando","C200","1",("2.0 e-XDi 175",1591),("2.0 e-XDi 149",1591),("2.0 149",1537),("2.2 e-XDi 178",1598))
a("SsangYong","Korando","C300","1",("e-Motion 190",1740))
a("SsangYong","Rexton","Y290","1",("2.0 e-XDi 155",1900))
a("SsangYong","Tivoli","X100","1",("1.6 e-XGi 128",1270),("1.6 e-XDi 115",1355))
a("SsangYong","Rodius","A100","1",("2.7 Xdi 165",1982))
a("SsangYong","Rodius","A200","1",("2.0 e-XDi 155",1981))
a("SsangYong","Kyron","D100","1",("2.0 Xdi 141",1796),("2.7 Xdi 165",1943))
a("Fiat","Doblò","119","1",("1.2 65",1195),("1.9 JTD 100",1295),("1.3 Multijet 85",1330),cle="doblo")
a("Fiat","Doblò","263","1",("1.4 95",1315),("1.6 Multijet 105",1385),("2.0 Multijet 135",1425),cle="doblo")
a("Fiat","Doblò","K9","1",("1.2 PureTech 110",1284),("1.5 BlueHDi 100",1371),("1.5 BlueHDi 130",1375),("e-Doblò 136",1590),cle="doblo")
a("Fiat","Qubo","225","1",("1.4 73",1155),("1.3 Multijet 75",1175),("1.3 Multijet 95",1175))
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l291"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
