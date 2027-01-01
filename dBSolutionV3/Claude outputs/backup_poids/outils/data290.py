LOT="Lot 290 (31 déc. 2026) : utilitaires et reliquats Volkswagen, Renault, Peugeot, Citroen, Ford, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Volkswagen","Lupo","6X","1",("1.0 50",856),("1.4 60",912),("1.4 TDI 75",955),("1.7 SDI 60",955),("1.4 FSI 105",900),("GTI 1.6 125",975),("1.2 TDI 61",803))
a("Volkswagen","Jetta","1K2","1",("1.6 FSI 115",1271),("1.4 TSI 122",1283),("1.4 TSI 140",1334),("1.4 TSI 170",1340),("2.0 TFSI 200",1348),("2.0 TDI 170",1377))
a("Volkswagen","Jetta","16","1",("1.2 TSI 105",1205),("1.4 TSI 122",1245),("2.0 TSI 211",1330),("1.6 TDI 105",1295),("2.0 TDI 140",1311),("Hybrid 1.4 TSI 170",1405))
a("Volkswagen","Touareg","7L","1",("3.2 V6 241",2164),("5.0 V10 TDI 350",2577))
a("Volkswagen","Touareg","7P","2",("3.0 TDI 204",2085),("3.0 TDI 262",2085))
a("Volkswagen","Touareg","CR","1",("eHybrid 381",2443))
a("Volkswagen","Transporter","T5","2",("2.0 TDI 84",1662),("2.0 TDI 102",1662),("2.0 TDI 114",1662),("2.0 TDI 140",1697),("2.0 TDI 180",1741))
a("Volkswagen","Transporter","T6","1",("2.0 TSI 150",1741),("2.0 TSI 204",1788),("2.0 TDI 84",1743),("2.0 TDI 102",1743),("2.0 TDI 114",1738),("2.0 TDI 150",1768),("2.0 TDI 204",1817))
a("Volkswagen","Transporter","T6","2",("2.0 TDI 90",1789),("2.0 TDI 110",1789),("2.0 TDI 150",1819),("2.0 TDI 199",1861))
a("Volkswagen","Crafter","2E","2",("2.0 TDI 109",1804),("2.0 TDI 136",1804),("2.0 TDI 163",1804))
a("Volkswagen","Crafter","SY","1",("2.0 TDI 102",2033),("2.0 TDI 140",2042),("2.0 TDI 177",2051),("e-Crafter 136",2541))
a("Volkswagen","Amarok","2H","1",("2.0 TDI 122",1744),("2.0 TDI 140",1695),("2.0 TDI 163",1758),("2.0 TDI 180",1715))
a("Volkswagen","Amarok","2H","2",("3.0 V6 TDI 163",1955),("3.0 V6 TDI 204",2004),("3.0 V6 TDI 224",1954),("3.0 V6 TDI 258",2141))
a("Renault","Trafic","X83","2",("2.0 dCi 90",1685),("2.0 dCi 115",1665))
a("Renault","Trafic","X82","1",("1.6 dCi 90",1640),("1.6 dCi 115",1640),("1.6 dCi 120",1658),("1.6 dCi 125",1725),("1.6 dCi 140",1658),("2.0 Blue dCi 120",1730),("2.0 Blue dCi 145",1736),("2.0 Blue dCi 170",1736))
a("Renault","Trafic","X82","2",("2.0 Blue dCi 110",1760),("2.0 Blue dCi 130",1762),("2.0 Blue dCi 150",1762),("2.0 Blue dCi 170",1778))
a("Renault","Master","X62","1",("2.3 dCi 100",1745),("2.3 dCi 110",1797),("2.3 dCi 125",1766),("2.3 dCi 130",1833),("2.3 dCi 150",1766),("2.3 dCi 165",1806),("Z.E. 76",1930))
a("Renault","Master","X62","2",("2.3 dCi 135",1877),("2.3 dCi 150",1877),("2.3 dCi 180",1877),("Z.E. 76",1979))
a("Renault","Kangoo","KW","2",("1.5 dCi 110",1265),("Z.E. 33",1408))
a("Renault","Kangoo","KFB","1",("1.3 TCe 100",1299),("1.3 TCe 130",1334),("1.5 Blue dCi 75",1334),("1.5 Blue dCi 95",1383),("1.5 Blue dCi 115",1385),("E-Tech Electric 122",1583))
a("Peugeot","806","U6","1",("1.8 99",1423),("2.0 123",1478),("2.0 16v 132",1500),("2.0 Turbo 147",1543),("1.9 TD 90",1533),("2.1 TD 110",1578),("2.0 HDi 109",1570))
a("Peugeot","Expert","G9","1",("1.6 HDi 90",1680),("2.0 HDi 163",1760))
a("Peugeot","Expert","K0","1",("1.5 BlueHDi 100",1487),("1.5 BlueHDi 120",1533),("1.6 BlueHDi 95",1472),("1.6 BlueHDi 115",1498),("2.0 BlueHDi 120",1565),("2.0 BlueHDi 150",1594),("2.0 BlueHDi 180",1594),("e-Expert 136",1801),("e-Expert 136 75 kWh",1988))
a("Peugeot","Boxer","250","2",("2.0 BlueHDi 110",1820),("2.0 BlueHDi 130",1835),("2.0 BlueHDi 160",1835),("2.2 BlueHDi 140",1865),("2.2 BlueHDi 165",1870),("e-Boxer 122",2385))
a("Citroën","Jumpy","G9","1",("1.6 HDi 90",1680),("2.0 HDi 163",1739))
a("Citroën","Jumpy","K0","1",("1.5 BlueHDi 100",1487),("1.5 BlueHDi 120",1547),("1.6 BlueHDi 95",1472),("1.6 BlueHDi 115",1498),("2.0 BlueHDi 120",1565),("2.0 BlueHDi 150",1564),("2.0 BlueHDi 180",1621),("ë-Jumpy 136",1801),("ë-Jumpy 136 75 kWh",1988))
a("Citroën","Jumper","250","2",("2.0 BlueHDi 110",1820),("2.0 BlueHDi 130",1835),("2.0 BlueHDi 160",1835),("2.2 BlueHDi 140",1865),("2.2 BlueHDi 165",1870),("ë-Jumper 122",2315))
a("Ford","Ranger","T6","1",("2.2 TDCi 125",1950),("2.2 TDCi 150",1950),("3.2 TDCi 200",2047))
a("Ford","Ranger","T6","2",("2.2 TDCi 130",1876),("2.2 TDCi 160",1876),("3.2 TDCi 200",1981),("2.0 EcoBlue 130",2024),("2.0 EcoBlue 170",2024),("2.0 EcoBlue Bi-Turbo 213",2146),("Raptor 2.0 EcoBlue Bi-Turbo 213",2485))
a("Ford","Ranger","P703","1",("2.0 EcoBlue 170",1955))
a("Ford","Transit","V363","1",("2.0 EcoBlue 130",1997),("2.0 EcoBlue 170",1997))
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l290"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
