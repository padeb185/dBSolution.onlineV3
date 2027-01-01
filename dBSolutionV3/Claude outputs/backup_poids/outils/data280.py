LOT="Lot 280 (31 déc. 2026) : Suzuki, Lancia, Alfa Romeo, Fiat, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Suzuki","Swift","AA/AB","1",("1.0 53",735),cle="swift")
a("Suzuki","Swift","RS","1",("1.3 92",945),("1.5 102",955),("1.3 DDiS 75",1020),("Sport 1.6 125",1005),cle="swift")
a("Suzuki","Swift","FZ","1",("1.3 DDiS 75",1040),cle="swift")
a("Suzuki","Swift","AZ","1",("1.2 SHVS 90",825),("1.0 Boosterjet 111",840),cle="swift")
a("Suzuki","SX4","GY","1",("1.5 112",1105),("1.6 107",1105),("1.9 DDiS 120",1240),("1.6 120",1115),cle="sx4")
a("Suzuki","Grand Vitara","FT","1",("1.6 94",1190),("2.0 128",1230),("2.5 V6 144",1380),("2.0 HDi 109",1420),("XL-7 2.7 V6 173",1580),cle="grand-vitara")
a("Suzuki","Grand Vitara","JT","1",("2.0 140",1480),("1.9 DDiS 129",1470),("3.2 V6 233",1652),cle="grand-vitara")
a("Lancia","Ypsilon","840","1",("1.1 54",850),("1.2 60",835),("1.2 16V 86",885),("1.4 12V 80",942),cle="ypsilon")
a("Lancia","Ypsilon","843","1",("1.2 60",920),("1.4 77",950),("1.4 16V 95",955),("1.3 Multijet 90",1020),cle="ypsilon")
a("Lancia","Ypsilon","846","1",("1.2 69",940),("0.9 TwinAir 85",950),cle="ypsilon")
a("Lancia","Ypsilon","V5","1",("Elettrica 156",1461),("Hybrid 1.2 100",1182),("HF Line Hybrid 1.2 110",1182),cle="ypsilon")
a("Lancia","Delta","844","1",("1.4 T-Jet 120",1295),("1.4 T-Jet 150",1295),("1.6 Multijet 120",1385),("1.9 Multijet Twin Turbo 190",1405),("1.8 Di TBi 200",1405),("2.0 Multijet 165",1405),cle="delta")
a("Lancia","Musa","350","1",("1.4 77",1130),("1.4 16V 95",1130),("1.3 Multijet 70",1175),("1.3 Multijet 90",1175),("1.9 Multijet 100",1250),cle="musa")
a("Lancia","Lybra","839","1",("1.6 16V 103",1225),("1.8 16V 131",1275),("2.0 20V 150",1325),("1.9 JTD 105",1285),("1.9 JTD 115",1285),("2.4 JTD 136",1345),("2.4 JTD 150",1345),cle="lybra")
a("Lancia","Thesis","841","1",("2.0 20V Turbo 185",1755),("2.4 20V 170",1735),("3.0 V6 215",1795),("3.2 V6 230",1795),("2.4 JTD 150",1765),("2.4 Multijet 175",1765),("2.4 Multijet 185",1795),cle="thesis")
a("Lancia","Kappa","838","1",("2.0 20V 146",1424),("2.0 20V Turbo 205",1465),("2.4 20V 175",1438),("3.0 V6 204",1467),("2.4 JTD 136",1540),cle="kappa")
a("Alfa Romeo","GTV","916","1",("2.0 TS 16V 150",1345),("2.0 V6 Turbo 200",1380),("3.0 V6 220",1390),("2.0 JTS 165",1345),("3.2 V6 240",1420),cle="gtv")
a("Alfa Romeo","Brera","939","1",("1.75 TBi 200",1420),("2.0 JTDm 170",1550),("2.2 JTS 185",1420),("3.2 JTS V6 260",1515),("2.4 JTDm 200",1575),("2.4 JTDm 210",1550),cle="brera")
a("Alfa Romeo","Giulia","952","1",("Veloce 2.0 T 280",1505),("Quadrifoglio 2.9 V6 510",1555),("Veloce 2.2 JTDm 210",1510),cle="giulia")
a("Alfa Romeo","145","930","1",("1.4 TS 16V 103",1110),("1.6 TS 16V 120",1160),("1.8 TS 16V 140",1175),("2.0 TS 16V 150",1215),("1.9 JTD 105",1185),cle="145")
a("Alfa Romeo","146","930","1",("1.4 TS 16V 103",1135),("1.6 TS 16V 120",1185),("1.8 TS 16V 140",1200),("2.0 TS 16V 150",1237),("1.9 JTD 105",1220),cle="146")
a("Fiat","Croma","194","1",("1.8 16V 140",1405),("2.2 16V 147",1485),("1.9 Multijet 120",1495),("1.9 Multijet 150",1505),("2.4 Multijet 200",1625),cle="croma")
a("Fiat","Multipla","186","1",("1.6 16V 103",1275),("1.9 JTD 105",1345),cle="multipla")
a("Fiat","Multipla","186","2",("1.6 16V 103",1275),("1.9 Multijet 120",1345),cle="multipla")
a("Fiat","Idea","350","1",("1.4 77",1130),("1.4 16V 95",1130),("1.3 Multijet 70",1175),("1.3 Multijet 90",1175),("1.9 Multijet 100",1250),cle="idea")
a("Fiat","Marea","185","1",("1.6 16V 103",1115),("1.8 16V 113",1170),("2.0 20V 147",1230),("1.9 JTD 105",1190),("2.4 JTD 130",1255),cle="marea")
a("Fiat","Sedici","FY","1",("1.6 16V 107",1220),("1.9 Multijet 120",1325),("1.6 16V 120",1115),cle="sedici")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l280"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
