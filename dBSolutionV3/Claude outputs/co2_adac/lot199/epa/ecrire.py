import sys,re; sys.path[:0]=['.','Claude outputs/co2_adac','/tmp']
from couverture_co2 import MODELES,co2_variante
from epa_l import R
from rap import V
from regle import choix
res={}
def add(b,cle,w):
    res.setdefault(b,[]).append((*cle,round(float(w['co2TailpipeGpm'])/1.609344),'EPA','https://www.fueleconomy.gov/feg/Find.do?action=sbs&id='+w['id']))
for t in V:
    z=choix(t)
    if z: add(t[0],t[1:5],z[0])
X=[ # marque, motif modèle|gen|phase|variante ; marque EPA, modèle, cylindrée, suralim., années
('Chevrolet Camaro ZL1',r'5e gén.*588','Chevrolet','^Camaro$','6.2','S',2013,2015),('Chevrolet Camaro ZL1',r'6e gén.*ZL1 6.2','Chevrolet','^Camaro$','6.2','S',2017,2023),
('Genesis G70 Sport',r'\|1\|.*2.0T','Genesis','G70 RWD','2.0','T',2019,2021),('Genesis G70 Sport',r'\|1\|.*3.3T V6 370$','Genesis','G70 RWD','3.3','T',2019,2021),('Genesis G70 Sport',r'\|1\|.*AWD','Genesis','G70 AWD','3.3','T',2019,2021),
('Genesis G70 Sport',r'\|2\|.*3.3T V6 370$','Genesis','G70 RWD','3.3','T',2022,2023),('Genesis G70 Sport',r'\|2\|.*AWD','Genesis','G70 AWD','3.3','T',2022,2023),
('Genesis G70 Sport',r'\|3\|.*2.5T','Genesis','G70 RWD','2.5','T',2024,2027),('Genesis G70 Sport',r'\|3\|.*3.3T V6 380$','Genesis','G70 RWD','3.3','T',2024,2027),('Genesis G70 Sport',r'\|3\|.*AWD','Genesis','G70 AWD','3.3','T',2024,2027),
('Hyundai N','Veloster','Hyundai','Veloster N','2.0','T',2019,2022),('Hyundai N',r'Elantra N\|CN7 N\|1','Hyundai','Elantra N','2.0','T',2022,2023),('Hyundai N',r'Elantra N\|CN7 N\|2','Hyundai','Elantra N','2.0','T',2024,2027),
('Kia GT','Forte','Kia','^Forte$','1.6','T',2020,2024),('Kia GT','K5','Kia','^K5$','2.5','T',2021,2024),
('Mitsubishi Evo',r'\|2.0 Turbo 295','Mitsubishi','Lancer Evolution','2.0','T',2013,2015),
('Subaru STI','Type RA','Subaru','Type RA','2.5','T',2018,2018),('Subaru STI','S209','STI','S209','2.5','T',2019,2019),
('Lexus F','IS F','Lexus','^IS F','5.0','',2013,2014),('Lexus F',r'RC F\|XC10\|1','Lexus','^RC F','5.0','',2015,2019),('Lexus F',r'RC F\|XC10\|2\|RC F 5','Lexus','^RC F','5.0','',2020,2025),('Lexus F','GS F','Lexus','^GS F','5.0','',2016,2020),('Lexus F','IS 500','Lexus','^IS 500','5.0','',2022,2025),
('Toyota',r'Camry\|XV80.*Hybrid 230','Toyota','Camry HEV','2.5','',2025,2027),('Mercedes-Benz','Metris','Mercedes-Benz','Cargo Van','2.0','T',2016,2023)]
for b,p,mk,mo,di,s,y1,y2 in X:
    c=[r for r in R if r['make']==mk and re.search(mo,r['model']) and r['displ']==di and r['tCharger']+r['sCharger']==s and y1<=int(r['year'])<=y2 and float(r['co2TailpipeGpm'])>0]
    w=min(c,key=lambda r:(float(r['co2TailpipeGpm']),r['year'])); n=0
    for d in MODELES[b]:
        cle=(d['modele'],str(d.get('generation')),str(d.get('phase')),d['variante'])
        if re.search(p,'|'.join(cle)) and co2_variante(b,d) is None: add(b,cle,w); n+=1; print(b,*cle,res[b][-1][4],w['year'],w['model'])
    assert n,(b,p)
f='voiture/voiture_modele/data/co2_epa.py'; s=open(f,encoding='utf-8').read(); i=s.index('CO2_EPA = {')
L=[s[:i].rstrip()+'\n\nCO2_EPA = {\n']
for b in sorted(res):
    L.append(f'    {b!r}: [\n'); L+=[f'        {x!r},\n' for x in res[b]]; L.append('    ],\n')
open(f,'w',encoding='utf-8').write(''.join(L)+'}\n'); print(sum(map(len,res.values())))
