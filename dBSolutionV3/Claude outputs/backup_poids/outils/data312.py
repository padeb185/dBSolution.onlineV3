LOT="Lot 312 (31 déc. 2026) : Mercedes, Lotus Exige, Mitsubishi Evo, Ferrari, Toyota, etc., listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Mercedes-AMG","SLS","C197","1",("SLS 571",1595),("SLS GT 591",1595),cle="sls-amg")
a("Mercedes-AMG","GT 4 portes","X290","1",("GT 43 367",1790),("GT 53 435",1845),("GT 63 585",1900),("GT 63 S 639",1920),("GT 63 S E Performance 843",2280),cle="amg-gt-4-door")
a("Mercedes-AMG","GT 4 portes","AMG.EA","1",("GT 55 816",2435),("GT 63 1169",2435),cle="amg-gt-4-door")
a("Mercedes-Benz","SLR McLaren","C199","1",("SLR 626",1668),("SLR 722 Edition 650",1624),cle="slr-mclaren")
a("Lotus Exige","Exige","S1","1",("1.8 VHPD 177",780),cle="exige")
a("Lotus Exige","Exige","S2","1",("1.8 192",875),("S 1.8 Compresseur 221",935),("Cup 260 1.8 Compresseur 260",935),cle="exige")
a("Lotus Exige","Exige","S3","1",("S 3.5 V6 Compresseur 350",1176),cle="exige")
a("Mitsubishi Evo","Lancer Evolution","VII","1",("2.0 Turbo 280",1380),cle="lancer-evolution")
a("Mitsubishi Evo","Lancer Evolution","VIII","1",("2.0 Turbo 265",1445),cle="lancer-evolution")
a("Mitsubishi Evo","Lancer Evolution","IX","1",("2.0 Turbo 280",1440),cle="lancer-evolution")
a("Ferrari","575M","F133","2",("575M Maranello 515",1730),cle="575m")
a("Ferrari","Enzo","F140","1",("Enzo 660",1365),cle="enzo")
a("Toyota","Supra","A80","1",("3.0 Biturbo 330",1585),cle="supra")
a("Toyota GR","Supra GR","A90","1",("Supra GR 3.0 340",1470),cle="supra")
a("Toyota GR","Supra GR Sport","A90","1",("Supra GR Sport 2.0 258",1370),cle="supra")
a("Porsche","Carrera GT","980","1",("Carrera GT 612",1380),cle="carrera-gt")
a("Bugatti","Veyron","16.4","1",("Veyron 16.4 1001",1890),cle="veyron")
a("Abarth","500 / 595 / 695","312","1",("695 Tributo Ferrari 180",1070),cle="695")
a("Honda Type R","Integra Type R","DC2","1",("1.8 VTEC 190",1120),cle="integra")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l312"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/lotus-exige/","/en/lotus/").replace("/en/mitsubishi-evo/","/en/mitsubishi/").replace("/en/toyota-gr/","/en/toyota/").replace("/en/honda-type-r/","/en/honda/").replace("/en/lynk-&-co/","/en/lynk-co/").replace("/en/honda-s2000/","/en/honda/").replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
