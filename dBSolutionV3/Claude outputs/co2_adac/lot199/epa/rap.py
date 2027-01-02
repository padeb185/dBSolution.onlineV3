import re,sys
sys.path.insert(0,'/tmp')
from epa_l import R
from collections import defaultdict
idx=defaultdict(list)
for r in R: idx[(r['make'],r['baseModel'])].append(r)
V=[l.rstrip('\n').split('|') for l in open('/tmp/us.txt',encoding='utf-8')]
M={}
for l in open('/tmp/map.txt',encoding='utf-8'):
    b,mo,g,mk,bm,y1,y2=l.strip().split('|'); M[(b,mo,g)]=(mk.split(','),bm.split(','),int(y1),int(y2))
EXC=re.compile(r'Cab Chassis|Hearse|Limo|Livery|Conversion|Cargo|SFE|XFE|HFE|\bEco\b|Hybrid Taxi|Special Service|Incomplete|CNG|Municipal',re.I)
def typ(r):
    a=r['atvType']
    if a in('EV','FCV','eFCV'): return 'E'
    if a=='Plug-in Hybrid': return 'P'
    if a=='Hybrid': return 'H'
    if a=='Diesel' or 'Diesel' in r['fuelType']: return 'D'
    if 'CNG' in a: return 'X'
    return 'G'
def vtyp(v):
    if re.search(r'PHEV|Plug-in|EREV|Energi|^Volt |^ELR ',v): return 'P'
    if re.search(r'hybrid|eAssist|eTorque|MHEV|i-FORCE MAX|48V',v,re.I): return 'H'
    if re.search(r'Diesel|Duramax|TDI|CRDi|Power Stroke|Cummins',v): return 'D'
    return 'G'
def cand(t):
    b,mo,g,p,v,a,f=t
    if (b,mo,g) not in M: return None
    mk,bm,y1,y2=M[(b,mo,g)]
    if a!='None': y1=max(y1,int(a))
    if f!='None': y2=min(y2,int(f)+1)
    m=re.search(r'\b(\d\.\d)',v); d=float(m.group(1)) if m else None
    c=re.search(r'\bV(\d+)',v); c=c.group(1) if c else None
    out=[]
    for k in mk:
        for n in bm:
            for r in idx.get((k,n),[]):
                if not y1<=int(r['year'])<=y2: continue
                if EXC.search(r['model']): continue
                if typ(r)!=vtyp(v): continue
                if d and (not r['displ'] or abs(float(r['displ'])-d)>0.051): continue
                if c and r['cylinders']!=c: continue
                out.append(r)
    return out
if __name__=='__main__':
    miss=[]
    for t in V:
        o=cand(t)
        if o is None: miss.append('|'.join(t)); continue
        if not o: print('RIEN',*t[:5],sep='|'); continue
        C=[float(r['co2TailpipeGpm']) for r in o]
        n=sorted({r['model'] for r in o}); e=sorted({r['eng_dscr'] for r in o if r['eng_dscr']})
        print('|'.join(t[:5]),f"{min(C)/1.609344:.0f}-{max(C)/1.609344:.0f}",len(o),f"{min(r['year'] for r in o)}-{max(r['year'] for r in o)}",'; '.join(n)[:130],'#','/'.join(e)[:60])
    print(len(miss)); print('\n'.join(x for x in miss if not re.search('Fiesta|TCR|GT3|GT500|WRC|Rezvani|Hennessey|SSC|Saleen|F-[234]50|[23]500',x)))
