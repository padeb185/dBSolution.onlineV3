import sys,re
sys.path.insert(0,'/tmp')
import rap
from rap import V,M,idx,typ
from collections import Counter
EXC=re.compile(r'Cab Chassis|Hearse|Limo|Livery|Conversion|Cargo|SFE|XFE|HFE|Taxi|Special Service|Incomplete|CNG|Municipal|Coach|Aero$|Wagon 4WD|TSX Wagon|CTS Wagon|Mud Terrain|Warlock|RHO',re.I)
def vtyp(k,v):
    if re.search(r'PHEV|Plug-in|EREV|Energi|^Volt |^ELR ',v) or k.startswith('Chrysler|Pacifica') and 'Hybrid' in v: return 'P'
    if re.search(r'hybrid|eAssist|eTorque|HEV|i-FORCE MAX|48V|E-Ray',v,re.I): return 'H'
    if re.search(r'Diesel|Duramax|TDI|CRDi|Power Stroke|Cummins',v): return 'D'
    return 'G'
# (motif variante, modèle exigé, modèle exclu, filtre)
S=[
(r'P(552|702).*Raptor 3.5',r'RAPTOR 4WD',None,None),(r'P415.*SVT Raptor',r'Raptor',None,None),
(r'^Ford USA\|F-150\|(?!.*Raptor)',None,r'(?i)Raptor|Tremor|Limited',None),
(r'\|LE Eco','LE Eco',None,None),(r'E170\|1\|1\.8',None,r'iM|Eco',None),(r'Corolla iM',r'iM$',None,None),(r'Yaris iA',r'iA$',None,None),(r'GR Corolla','GR Corolla',None,None),
(r'Impala|Cruze',None,'Limited|eAssist',None),(r'Acadia',None,'Limited',None),
(r'Encore\|.* 140',None,None,lambda r:'SIDI' not in r['eng_dscr']),(r'Encore\|.* 155',None,None,lambda r:'SIDI' in r['eng_dscr']),
(r'TourX','TourX',None,None),(r'E2XX\|1\|Sportback',None,'TourX|AWD',None),
(r'Regal.*Turbo 2.0 223',None,None,lambda r:'FFV' in r['eng_dscr']),
(r'ATS\|.*325',None,None,lambda r:r['year']<='2015'),(r'(ATS|CTS)\|.*340',None,None,lambda r:r['year']>='2016'),
(r'Tacoma IV.* 231',r'^Tacoma [24]WD$',None,None),
(r'^Jeep\|(Grand )?(Cherokee|Wagoneer)',None,r' L |WK|Trailhawk|SRT|Track',None),(r'^GMC\|Yukon',None,r'XL',None),
(r'CX-.0\|KK.* 284',None,None,lambda r:'Premium' not in r['fuelType']),(r'CX-.0\|KK.* 345',None,None,lambda r:'Premium' in r['fuelType']),
(r'Outlander',None,'Sport',None),(r'G80\|DH',None,'Coupe',None),
(r'Armada.* 309',None,None,lambda r:r['year']<='2015'),
(r'Atlas\|',None,'Cross Sport',lambda r:r['year']<='2023'),(r'Atlas Cross',r'Cross Sport',None,None),
(r'^Ram\|1500 Classic','Classic',None,None),(r'^Ram\|1500\|',None,'Classic|TRX',None),(r'Hurricane HO.*548','HO',None,None),(r'Hurricane Biturbo 426',None,'HO',None),
(r'LB\|1\|R/T','R/T',None,None),(r'LB\|1\|Scat','Scat',None,None),
(r'^Dodge\|Durango',None,'SRT',None),
(r'Charger SRT.*(Widebody|Redeye)','Widebody',None,None),(r'Demon 170','Demon 170',None,None),
(r'GV80\|JX1\|2',None,None,lambda r:r['year']>='2025'),(r'E-Ray','E-R',None,None),(r'C8\|1\|Z06','Z06$',None,None),(r'C8\|1\|ZR1 ','ZR1$',None,None),(r'C8\|1\|ZR1X','ZR1X',None,None),(r'C7\|1\|Z06',None,'ZR1',None),(r'C7\|1\|ZR1','ZR1',None,None),
(r'CT4-V\||CT5-V\|',' V',None,None),(r'^Cadillac\|CT[45]\|',None,' V',None),(r'ATS-V\|','ATS-V',None,None),(r'^Cadillac\|ATS',None,'ATS-V',None),(r'Escalade-V',' V ',None,None),
(r'GT350','GT350',None,None),(r'S550\|2\|5.2','GT500',None,None),
]
# pas de donnée EPA propre à la version
VIDE=re.compile(r'Boss 302|SRT Demon 6|Super Stock|Q70L|Coupé 3.5T AWD|GS-6')
TUR=re.compile(r'[Tt]urbo|EcoBoost|TSI|Hurricane|\dT\b|Sixpack|GR Corolla')
def choix(t):
    b,mo,g,p,v,a,f=t; k='|'.join(t)
    if (b,mo,g) not in M or VIDE.search(k): return None
    mk,bm,m1,m2=M[(b,mo,g)]; ty=vtyp(k,v)
    m=re.search(r'\b(\d\.\d)',v); d=float(m[1]) if m else None
    c=re.search(r'\bV(\d+)',v); c=c[1] if c else None
    out=[]
    for x in mk:
        for n in bm:
            for r in idx.get((x,n),[]):
                if not m1<=int(r['year'])<=m2 or EXC.search(r['model']) or 'XFE' in r['eng_dscr'] or float(r['co2TailpipeGpm'])<=0: continue
                if typ(r)!=ty or d and (not r['displ'] or abs(float(r['displ'])-d)>.051) or c and r['cylinders']!=c: continue
                if ty=='G':
                    s='Compresseur' in v
                    if (s!=(r['sCharger']=='S') and not (r['tCharger']=='T' and not s)) or bool(TUR.search(v))!=(r['tCharger']=='T'): continue
                if any(re.search(z[0],k) and (z[1] and not re.search(z[1],r['model']) or z[2] and re.search(z[2],r['model']+' ') or z[3] and not z[3](r)) for z in S): continue
                out.append(r)
    if re.search(r'AWD|4WD',v) and b+mo!='AcuraRLX' and 'MHEV' not in ' '.join(r['model'] for r in out): out=[r for r in out if re.search('AWD|4WD',r['model'])]
    a1=int(a) if a!='None' else 0; f1=int(f) if f!='None' else 9999
    o=[r for r in out if a1<=int(r['year'])<=f1] or [r for r in out if a1<=int(r['year'])<=f1+1]
    if not o: return []
    o.sort(key=lambda r:(int(r['year']),r['id']))
    if ty=='P':
        q=Counter(r['co2TailpipeGpm'] for r in o); mx=max(q.values()); w=next(r for r in o if q[r['co2TailpipeGpm']]==mx)
    else: w=min(o,key=lambda r:float(r['co2TailpipeGpm']))
    return w,o
if __name__=='__main__':
    n=0
    for t in V:
        z=choix(t)
        if z is None: continue
        if not z: print('RIEN','|'.join(t)); continue
        w,o=z; n+=1; C=[float(r['co2TailpipeGpm'])/1.609344 for r in o]
        print('|'.join(t),'=>',round(float(w['co2TailpipeGpm'])/1.609344),f"({min(C):.0f}-{max(C):.0f})",w['year'],w['model'],w['trany'][:12],w['eng_dscr'][:22])
    print(n)
