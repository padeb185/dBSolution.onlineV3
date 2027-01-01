LOT="Lot 303 (31 déc. 2026) : Infiniti, Bentley, Dacia, SsangYong, Kia, Mitsubishi, Chrysler, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Bentley","Arnage","RBS","1",("Arnage Green Label 4.4 354",2396),("Arnage Red Label 6.75 405",2520),("Arnage R 6.75 405",2485),("Arnage T 6.75 457",2485),("Arnage T 6.75 507",2585),cle="arnage")
a("Bentley","Mulsanne","BY","1",("Mulsanne 6.75 512",2585),("Mulsanne 6.75 Speed 537",2585),("Mulsanne Extended Wheelbase 512",2630),cle="mulsanne")
a("Infiniti","G","V36","1",("G37 3.7 V6 320",1609),("G37 3.7 V6 AWD 320",1701),cle="g")
a("Infiniti","Q60","CV36","1",("3.7 V6 320",1665),cle="q60")
a("Infiniti","Q60","CV37","1",("2.0t 211",1622),cle="q60")
a("Infiniti","QX70","S51","2",("3.7 V6 320",1912),("3.0d V6 238",2050),("5.0 V8 390",2020),cle="qx70")
a("Infiniti","EX","J50","1",("EX37 3.7 V6 320",1776),("EX30d 3.0 V6 238",1885),cle="ex")
a("Infiniti","QX50","J50","2",("3.7 V6 320",1776),("3.0d V6 238",1885),cle="qx50")
a("Infiniti","QX30","H15","1",("2.0t AWD 211",1442),("2.2d AWD 170",1510),cle="qx30")
a("Dacia","Jogger","RJI","1",("TCe 100 ECO-G 100",1198),cle="jogger")
a("Dacia","Jogger","RJI","2",("ECO-G 120",1292),cle="jogger")
a("Dacia","Bigster","CMF-B","1",("ECO-G 140",1409),("Hybrid-G 4x4 150",1536),cle="bigster")
a("Dacia","Spring","BBG","1",("Electric 45",912),("Extreme 65",935),cle="spring")
a("Dacia","Spring","BBG","3",("Electric 70",995),("Electric 100",1013),cle="spring")
a("Chrysler","Neon","PL","1",("2.0 133",1085),("1.6 116",1165),cle="neon")
a("Chrysler","Crossfire","ZH","1",("3.2 V6 218",1352),("SRT-6 3.2 V6 Compresseur 335",1455),cle="crossfire")
a("SsangYong","Musso","FJ","1",("2.3 150",1810),("3.2 220",1930),("2.9 TD 120",1865),cle="musso")
a("SsangYong","Actyon","C100","1",("2.0 Xdi 141",1748),("2.3 150",1748),cle="actyon")
a("SsangYong","Actyon Sports","Q100","1",("2.0 Xdi 141",1823),("2.0 e-XDi 155",1873),cle="actyon")
a("Kia","EV3","SV1","1",("Standard Range 204",1700),("Long Range 204",1785),cle="ev3")
a("Kia","EV4","CV1","1",("Standard Range 204",1705),("Long Range 204",1790),cle="ev4")
a("Mitsubishi","Grandis","NA4W","1",("2.4 165",1620),("2.0 DI-D 136",1685),cle="grandis")
a("Mitsubishi","Grandis","Symbioz","1",("HEV 160",1365),cle="grandis")
a("Mitsubishi","Eclipse Cross","GK","1",("1.5 T 163",1400),cle="eclipse-cross")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l303"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
