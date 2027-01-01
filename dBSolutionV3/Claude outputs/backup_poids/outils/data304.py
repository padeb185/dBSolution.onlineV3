LOT="Lot 304 (31 déc. 2026) : Mitsubishi, Chrysler, Cadillac, Kia, SsangYong, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Mitsubishi","Galant","EA0","1",("2.0 136",1235),("2.5 V6 163",1265),cle="galant")
a("Mitsubishi","Space Wagon","N80","1",("2.4 GDI 150",1485),cle="space-wagon")
a("Mitsubishi","Pajero Pinin","H60","1",("1.8 GDI 120",1260),("2.0 GDI 129",1275),cle="pajero-pinin")
a("Mitsubishi","i-MiEV","HA","1",("Électrique 67",1085),cle="i-miev")
a("SsangYong","XLV","X100","1",("1.6 e-XGi 128",1315),("1.6 e-XDi 115",1405),cle="xlv")
a("Chrysler","Grand Voyager","RT","1",("3.8 V6 197",2025),("2.8 CRD 163",2100),cle="grand-voyager")
a("Chrysler","300M","LH","2",("2.7 V6 203",1540),("3.5 V6 257",1560),cle="300m")
a("Chrysler","Stratus","JA","1",("2.0 133",1350),("2.5 V6 165",1435),cle="stratus")
a("Cadillac","ATS","Alpha","A",("2.0 Turbo 276",1540),cle="ats")
a("Cadillac","CT6","Omega","1",("3.0 V6 Twin Turbo 410",1879),cle="ct6")
a("Cadillac","STS","Sigma","S",("3.6 V6 259",1782),("4.6 V8 325",1817),cle="sts")
a("Cadillac","XLR","Y-body","1",("4.6 V8 325",1654),cle="xlr")
a("Kia","EV5","OV1","1",("Long Range 218",1969),cle="ev5")
a("Kia","EV2","SY1","1",("Standard Range 147",1520),("Long Range 135",1525),cle="ev2")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l304"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
