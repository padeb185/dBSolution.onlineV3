import sys,re,json,unicodedata; sys.path[:0]=['.','Claude outputs/co2_adac']
from couverture_co2 import MODELES,co2_variante
B="Renault,Mercedes-Benz,Volkswagen,Citroën,Peugeot,Chevrolet,Lada,Toyota,Dodge,Ford,Porsche,SEAT,Vauxhall,BMW,Hyundai,Opel,Saab,Alfa Romeo,Audi,Isuzu,Jeep,Mazda,TVR,Aston Martin,Cadillac,Nissan,Honda,Chrysler,Mitsubishi Evo,Ferrari,Lamborghini,Mercedes-AMG,Fiat,Opel OPC,Renault RS,SsangYong,Subaru,Suzuki,Bentley,Lancia,Lotus,Rover,Alpina,Dacia,Maserati,Mitsubishi,Daewoo,MG,Skoda,Jaguar R,Mini,Morgan,Morgan Aero,Audi S,Infiniti,Range Rover,Alpine,BMW M,Chevrolet Corvette,Citroën Sport,Daihatsu,Hummer,Jaguar,Kia,Lexus,Subaru STI,Volvo,Wiesmann,DS Automobiles,Land Rover,Lotus Exige,Mazda Speed,Rolls-Royce,Honda Type R,Maybach,Lexus F,Abarth,Artega,Audi RS,Cupra,Honda S2000,Caterham,Donkervoort,Smart,Ruf,PGO,Aro,Tatra,Genesis".split(',')
MK={'Mercedes-AMG':'MERCEDES-BENZ','Opel OPC':'OPEL','Renault RS':'RENAULT','Vauxhall':'OPEL','Mitsubishi Evo':'MITSUBISHI','Jaguar R':'JAGUAR','Morgan Aero':'MORGAN','Audi S':'AUDI','Audi RS':'AUDI','Range Rover':'LAND ROVER','Alpine':'RENAULT','BMW M':'BMW','Chevrolet Corvette':'CHEVROLET','Citroën Sport':'CITROEN','Subaru STI':'SUBARU','DS Automobiles':'DS','Lotus Exige':'LOTUS','Mazda Speed':'MAZDA','Honda Type R':'HONDA','Maybach':'MERCEDES-BENZ','Lexus F':'LEXUS','Honda S2000':'HONDA','Cupra':'SEAT'}
def up(s): return unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().upper()
COURSE=re.compile(r'WRC|DTM|F1|Rally|GT3|GTE|LMP|Dakar|Kit ?Car|S1600|Trophy|Cup|Formul|Clubsport|TCR|R5|LMDh|GT500|Super Trofeo|\bR\d',re.I)
L=[]
for b in B:
    for i,d in enumerate(MODELES.get(b,[])):
        f=d.get('annee_fin') or 2026
        if not(d.get('variante') and str(d.get('phase')) in '123456789' and d.get('annee_debut') and f>=1998 and co2_variante(b,d) is None): continue
        v=d['variante']; 
        if COURSE.search(d['modele']+' '+v) and not re.search('Type R',d['modele']) or re.search('course|compétition non|non homologu',str(d.get('remarques'))): continue
        m=re.search(r'(\d\.\d)',v); ch=re.search(r'(\d+)$',v)
        if not ch: continue
        mo=up(d['modele']).replace('MAZDA ','')
        n=v[:ch.start()].strip()
        t=re.sub(r'[^A-Z0-9]',' ',mo).split()
        if b in('Mercedes-Benz','Mercedes-AMG','BMW','BMW M','Alpina','Maybach','Lexus'): p='%'.join(re.findall(r'[A-Z]+|\d+',up(n))[:2])
        else: p=t[0] if t else ''
        D=bool(re.search(r'\bS?[DT]*D\b|TDS|DTI|D-4D|HDi|CDI|TDI|dCi|CRDi|JTD|SDI|DTI|DiTD|\dd\b|\bd\b|i-DTEC|CTDi|VCDi|DI-D|CDTi|TDCi|TDdi|Multijet|DDiS|BlueHDi',v,re.I)) and 'GDI' not in v
        L.append((b,i,MK.get(b,up(b)),p,m[1] if m else '',int(ch[1]),'D' if D else 'B',max(d['annee_debut'],1996),f,v))
json.dump(L,open('/tmp/jobs.json','w'))
if __name__=='__main__':
    print(len(L)); k=None
    for x in L:
        if x[2]!=k: k=x[2]; print('#'+k)
        print(f"{x[3]};{x[4]};{x[5]}{x[6]};{str(x[7])[2:]}{str(x[8])[2:]}"+('' if x[4] else ' <'+x[9]))
