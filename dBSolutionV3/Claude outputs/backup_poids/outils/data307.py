LOT="Lot 307 (31 déc. 2026) : Daewoo, Daihatsu, Genesis, Cupra, Chevrolet, Jaguar, listes completes cars-data.com"
d=" ; source secondaire ; bases mixtes acceptees par l utilisateur le 25/12/2026"
R={}
def a(ma,mo,ge,p,*vs,cle=None): R.setdefault((ma,cle or mo.lower().replace(" ","-")),[]).extend((mo,ge,p,v,w) for v,w in vs)
W="Volkswagen";A="Audi"
Z="BMW"
a("Daewoo","Nubira","J150","1",("1.6 16V 106",1169),("2.0 16V 133",1180),cle="nubira")
a("Daewoo","Leganza","V100","1",("2.0 16V 133",1325),("2.2 16V 136",1389),cle="leganza")
a("Daewoo","Matiz","M100","1",("0.8 51",751),cle="matiz")
a("Daewoo","Matiz","M150","1",("0.8 52",751),("1.0 64",795),cle="matiz")
a("Daewoo","Evanda","V200","1",("2.0 16V 131",1422),cle="evanda")
a("Daihatsu","Charade","G200","1",("1.3 16V 84",818),("GTti 1.6 105",878),cle="charade")
a("Daihatsu","Charade","XP90","1",("1.33 99",1025),cle="charade")
a("Daihatsu","Gran Move","G303","1",("1.5 90",965),("1.6 91",965),cle="gran-move")
a("Daihatsu","Materia","M400","1",("1.5 103",1010),cle="materia")
a("Daihatsu","Trevis","L651","1",("1.0 58",790),cle="trevis")
a("Daihatsu","Move","L901","1",("1.0 56",790),cle="move")
a("Chevrolet","Volt","Voltec","1",("Volt 150",1632),cle="volt")
a("Chevrolet","Camaro","5e gén.","1",("SS 6.2 V8 432",1795),cle="camaro")
a("Genesis","GV60","JW","2",("RWD 229",1965),("AWD 318",2070),("Performance AWD 490",2130),("Magma AWD 609",2140),cle="gv60")
a("Genesis","GV70","JK1 EV","2",("Electrified AWD 435",2235),cle="gv70")
a("Genesis","G80 Electrified","RG3 EV","2",("AWD 370",2310),cle="g80")
a("Cupra","Ateca","KH7","1",("2.0 TSI 4Drive 300",1515),cle="ateca")
a("Cupra","Raval","MEB+","1",("Raval 116",1493),("V Plus 135",1524),("V Endurance 211",1535),("VZ 226",1540),cle="raval")
a("Jaguar","I-Pace","X590","2",("EV400 400",2126),cle="i-pace")
import io
T=io.open("voiture/voiture_modele/data/poids.py",encoding="utf8").read()
S=[];V={}
for (ma,sl),L in R.items():
    key="carsdata_%s_%s_complet"%(ma.lower().replace("ë","e").replace(" ","-"),sl.replace("-",""))
    if '"%s"'%key in T: key+="_l307"
    S.append((key,"cars-data.com, classement complet %s %s, lu le 31/12/2026 ; « Kerb weight » (kg) le plus bas par moteur et annee, puissance pas toujours affichee, attribution par moteur et annee : "%(ma,sl)+" ; ".join("%s %s"%(v,w) for _,_,_,v,w in L)+d,"https://cars-data.com/en/%s/%s/spec/kerb-weight/all"%(ma.lower().replace("ë","e").replace(" ","-"),sl)))
    V.setdefault(ma,[]).extend(t+(key,) for t in L)
S=[(k,t,u.replace("/en/hyundai-n/","/en/hyundai/").replace("/en/kia-gt/","/en/kia/").replace("/en/chevrolet-corvette/","/en/chevrolet/").replace("/en/dodge-srt/","/en/dodge/").replace("/en/ds-automobiles/ds3/","/en/citroen/ds3/").replace("/en/ds-automobiles/","/en/ds/").replace("/en/jaguar-r/","/en/jaguar/").replace("/en/lexus-f/","/en/lexus/").replace("/en/bmw-m/","/en/bmw/").replace("/en/opel-opc/","/en/opel/").replace("/en/renault-rs/","/en/renault/").replace("/en/audi-s/","/en/audi/").replace("/en/audi-rs/","/en/audi/").replace("/en/range-rover/","/en/land-rover/").replace("/en/mercedes-amg/","/en/mercedes-benz/").replace("/en/ds-automobiles/","/en/citroen/")) for k,t,u in S]
print({b:len(v) for b,v in V.items()}); print({k[1]:len(L) for k,L in R.items()})
