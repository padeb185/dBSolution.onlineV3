import sys,re,runpy; sys.path[:0]=['.','Claude outputs/co2_adac','/tmp']
from couverture_co2 import MODELES,co2_variante
from voiture.voiture_modele.data.co2_epa import CO2_EPA
from epa_l import R
res={k:list(v) for k,v in CO2_EPA.items()}
P,B,K,MB='Porsche','Bugatti','Koenigsegg','Mercedes-Benz'
X=[(P,'Carrera T 385',P,'911 Carrera T','3.0',2022,2024),(P,r'992\|1\|Carrera GTS 480',P,'911 Carrera GTS','3.0',2022,2024),(P,'Turbo GT 659',P,'Cayenne Turbo GT','4.0',2025,2027),
('Jaguar',r'X351\|1',"Jaguar",'XJ','5.0S',2013,2015),('Jaguar',r'X351\|2',"Jaguar",'XJ','5.0S',2016,2019),('Jaguar R','XKR 5.0 V8 SC 510','Jaguar','XK','5.0S',2013,2014),
('Aston Martin','DB9 GT','Aston Martin','DB9','5.9',2015,2016),('Aston Martin','V8 Vantage GT 4.7','Aston Martin','Vantage GT','4.7',2015,2017),('Aston Martin','V12 Vantage 700','Aston Martin','Vantage V12','5.2',2023,2023),('Aston Martin','Valhalla 1079','Aston Martin','Valhalla','4.0',2025,2027),
(B,'Veyron Grand Sport',B,'Veyron','8.0',2013,2015),(B,'Divo 1500',B,'Divo','8.0',2019,2021),(B,'Mistral 1600',B,'Mistral','8.0',2024,2025),
(K,r'Agera RS.*1176',K,'Agera RS','5.0',2015,2018),(K,'Regera',K,'Regera','5.0',2016,2022),
('Pagani','Biturbo 730','Pagani','Huayra Coupe','6.0',2012,2018),('Pagani','Roadster BC','Pagani','Huayra Roadster BC','6.0',2019,2022),('Pagani','Utopia.*Roadster','Pagani','Utopia Roadster','6.0',2024,2027),
('Maybach','S 500 455',MB,'Maybach S550 4matic','4.7',2015,2017),('Maybach','S 560 469',MB,'Maybach S560 4matic|S560 4matic Maybach','4.0',2017,2020),('Maybach',r'X222.*S 600 530',MB,'Maybach S ?600','6.0',2015,2017),('Maybach',r'X222.*S 650 630',MB,'Maybach S650','6.0',2017,2020),('Maybach','GLS 600 558',MB,'GLS600 4matic Maybach','4.0',2020,2027),
('BMW M','M3 Competition 450','BMW','M3','3.0',2016,2018),('BMW M','M4 Competition 450','BMW','M4 Coupe Competition','3.0',2016,2020),('BMW M','M5 Competition 575','BMW','M5','4.4',2013,2016),('BMW M','M6 Competition 575','BMW','M6 Coupe','4.4',2013,2018),
('McLaren','Speedtail','McLaren Automotive','Speedtail','4.0',2020,2021),('McLaren','McLaren Sabre','McLaren Automotive','Sabre','4.0',2020,2021),
('Lamborghini','Ultimae','Lamborghini','Aventador Coupe','6.5',2022,2022),('Lamborghini','FKP 37','Lamborghini','Aventador Sian Coupe','6.5',2020,2021),('Lamborghini','Veneno','Lamborghini','Aventador Veneno Coupe|Veneno Roadster','6.5',2013,2015),
('Ferrari','Aperta 963','Ferrari','LaFerrari Aperta','6.3',2016,2018),('Bentley','Supersports W12 710','Bentley','Continental Supersports','6.0',2017,2018),('Bentley','Supersports 666','Bentley','Supersports','4.0',2026,2027),
(MB,'GLE 350 258',MB,'GLE350( 4matic)?','2.0T',2019,2023),(MB,r'V167\|3\|GLE 580',MB,'GLE580 4matic','4.0',2027,2027),('Land Rover',r'L663\|2\|P300','Land Rover','Defender (90|110)','2.0',2024,2026)]
n=0
for b,p,mk,mo,di,y1,y2 in X:
    s=di[3:]; c=[r for r in R if r['make']==mk and re.fullmatch(mo,r['model']) and r['displ']==di[:3] and (not s or r['tCharger']+r['sCharger']==s) and y1<=int(r['year'])<=y2 and float(r['co2TailpipeGpm'])>0]
    if not c: print('RIEN',b,p); continue
    w=min(c,key=lambda r:(float(r['co2TailpipeGpm']),r['year'])); k=0
    for d in MODELES[b]:
        cle=(d['modele'],str(d.get('generation')),str(d.get('phase')),d['variante'] or '')
        if d.get('variante') and re.search(p,'|'.join(cle)) and co2_variante(b,d) is None:
            res.setdefault(b,[]).append((*cle,round(float(w['co2TailpipeGpm'])/1.609344),'EPA','https://www.fueleconomy.gov/feg/Find.do?action=sbs&id='+w['id'])); k+=1; n+=1
            print(b,*cle,res[b][-1][4],'<-',w['year'],w['model'])
    if not k: print('AUCUNE',b,p)
f='voiture/voiture_modele/data/co2_epa.py'; s=open(f,encoding='utf-8').read(); i=s.index('CO2_EPA = {')
t=s[:i].replace('Taux de CO2 des voitures américaines vendues depuis 2013','Taux de CO2 des voitures vendues aux États-Unis depuis 2013')
L=[t.rstrip()+'\n\nCO2_EPA = {\n']
for b in sorted(res): L.append(f'    {b!r}: [\n'); L+=[f'        {x!r},\n' for x in res[b]]; L.append('    ],\n')
open(f,'w',encoding='utf-8').write(''.join(L)+'}\n'); print(n,sum(map(len,res.values())))
