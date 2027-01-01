"""Rapproche les fichiers ADEME (Car Labelling 2001-2015 et fichier actuel WLTP) des variantes du referentiel.
Usage depuis dBSolutionV3 : python3 -B "Claude outputs/co2_adac/rapprocher_ademe.py"  -> ecrit ademe/resultat.json"""
import sys,re,os,glob,csv,io,json,zipfile,unicodedata,collections
sys.path.insert(0,'.'); sys.dont_write_bytecode=True
import xlrd
from voiture.voiture_modele.data.modeles import MODELES
from voiture.voiture_moteur.data.moteurs import MOTEURS
PHASES='phases' in sys.argv
A='Claude outputs/co2_adac/ademe/'
def norm(s):
    s=unicodedata.normalize('NFKD',str(s or '')).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+',' ',s).strip()
def num(v):
    try: return float(str(v).replace(',','.').strip() or 0)
    except ValueError: return 0.0
def coupe(s):   # "C320CDI" -> c 320 cdi ; "320d" -> 320 d
    return ' '.join(re.findall(r'[a-z]+|\d+',norm(s)))
TXT=('modele version','modeles versions','modele','dscom','designation commerciale')
CBR=('carb','energie','carburant','typ cbr','cod cbr','energ'); KW=('puiss','puissance reelle','puissance max','puiss max','puissance maximale kw')
BV=('bv','typ boite nb rapp','boite de vitesse'); CO2=('co2','co2 mixte','co2 g km'); DOS=('lib mod doss','modele dossier'); HY=('hybride',)
def lignes():
    L=[]
    def table(an,rows,ent=None):
        for l in rows:
            if ent is None: ent=[norm(c) for c in l]; continue
            g=lambda noms:next((l[ent.index(n)] for n in noms if n in ent and ent.index(n)<len(l)),'')
            c=num(g(CO2)); k=num(g(KW)); t=str(g(TXT))
            if not(30<c<700 or 0<c<=30) or not k or not t: continue
            L.append((an,norm(l[0]),norm(g(DOS)),t,str(g(CBR)).strip().upper(),k,0,str(g(BV)).strip().upper()[:1],c,'NEDC',str(g(HY)).strip().lower()=='oui'))
    for f in sorted(glob.glob(A+'*.zip'))+glob.glob(A+'*2002.xls'):
        an=int(re.search(r'(20\d\d)',os.path.basename(f)).group(1))
        if f.endswith('.zip'):
            z=zipfile.ZipFile(f); i=z.infolist()[0]; b=z.read(i); n=i.filename
        else: b=open(f,'rb').read(); n=f
        if n.endswith('.csv'): table(an,csv.reader(io.StringIO(b.decode('cp1252')),delimiter=';'))
        else:
            for sh in xlrd.open_workbook(file_contents=b).sheets():
                rows=[[str(c).strip() for c in sh.row_values(r)] for r in range(sh.nrows)]
                if an==2006: table(an,rows,['marque','modele version','cnit','mine','energie','puissance fiscale','puissance reelle','bv','urb','ex urb','mixte','co2','d'])
                elif rows: table(an,rows)
    for r in csv.DictReader(open(A+'ademe-car-labelling.csv',encoding='utf-8-sig'),delimiter=';'):
        c=num(r['CO2 vitesse mixte Min']); k=num(r['Puissance maximale'])
        if not c or not k: continue
        t=r['Description Commerciale']
        try: t=t.encode('cp1252').decode('utf-8')
        except Exception: pass
        e=r['Energie']; f={'ESSENCE':'ES','GAZOLE':'GO','GAZ+ELEC HNR':'GO','ESS+ELEC HNR':'ES','ELEC+ESSENC HR':'EE','ELEC+GAZOLE HR':'GL','SUPERETHANOL':'FE','ESS+G.P.L.':'ES/GP'}.get(e,'X')
        L.append((2026,norm(r['Marque']),norm(r['Libellé modèle']),t,f,k,num(r['Cylindrée'])/1000,r['Type de boite'][:1],c,'WLTP','HNR' in e))
    return L
MQ={'b m w':['bmw','bmw m'],'bmw':['bmw','bmw m'],'mercedes':['mercedes benz','mercedes amg'],'mercedes benz':['mercedes benz','mercedes amg'],'audi':['audi','audi s','audi rs'],
    'opel':['opel','vauxhall'],'land rover':['land rover','range rover'],'rover':['rover','land rover','range rover'],'m g':['mg'],'rolls royc':['rolls royce'],'rolls royce':['rolls royce'],'lamborghin':['lamborghini'],
    'ds':['ds automobiles'],'citroen':['citroen','ds automobiles'],'seat':['seat','cupra'],'corvette':['chevrolet corvette','chevrolet'],'lotus':['lotus','lotus exige','lotus elise'],'fiat':['fiat','abarth'],'quattro':['audi','audi rs','audi s'],'mcc':['smart']}
ESS={'ES','EH','FE','ES/GP','ES/GN','ESS','EE','EL/ES','ESS+ELEC HNR'}; DSL={'GO','GH','GL','EL/GO'}
PHEV={'EE','GL','ELEC+ESSENC HR'}
QUATRE=re.compile(r'awd|4x4|4wd|4motion|quattro|xdrive|4matic|all4|4drive|allgrip|hybrid4|x drive')
TECH=set('''tdi sdi hdi bluehdi dci tdci crdi jtd jtdm mjet multijet cdi d4d cdti dti tdv6 sdv6 tdv8 ddis did di dtec ctdi tid ttid cdh vcdi crd td hdif blue
mpi fsi tfsi tsi gti_ tce thp vti puretech vvt i vtec dohc sohc cvvt ivtec dualvvt valvematic mivec gdi tgdi mpfi ecotec twinport twin port turbo biturbo t jet tb tbi twinair evo ecoboost scti duratec
tivct zetec duratorq skyactiv g x d e v6 v8 v10 v12 w12 r5 r6 i4 v5 vr6 8v 12v 16v 20v 24v 32v 40v ts jts fire start stop s_ compresseur compressor kompressor cgi dig ig efficientdynamics mhev mild hybrid hybride hev phev etech
full e tech flat 6 4 5 bva bvm quattro 4motion 4x4 4wd awd xdrive sdrive 4matic tronic edc dsg boxer lpt hpt ti ci'''.split())
ECO=('bluemotion','efficientdynamics','ecomotive','greenline','econetic','ecoflex','ecodrive','bleue','eco2','blueefficiency','airdream','effic','eco')
AUTRES_CORPS=('ambulance','corbillard','blinde')
def moteur(d):
    for mt,code in d.get('moteurs',[]):
        for m in MOTEURS.get(mt,[]):
            if m['code_moteur'].lower()==code.lower(): return m
ref=collections.defaultdict(list)
for marque,ls in MODELES.items():
    for d in ls:
        if not d.get('variante'): continue
        mo=moteur(d)
        if not mo or mo['carburant'] not in('ESS','DSL'): continue
        if d.get('batterie') and not d.get('reservoir'): continue
        a1=(d.get('annee_debut') or 0)+((d.get('mois_debut') or 1)-1)/12; a2=(d.get('annee_fin') or 9999)+(d.get('mois_fin') or 12)/12
        v=norm(d['variante']); j=v.split()
        mots=[t for t in j if re.search('[a-z]',t)]
        ref[norm(marque)].append(dict(m=marque,d=d,mo=mo,a1=a1,a2=a2,v=v,ps=float(mo['puissance_ch']),cyl=float(mo['cylindree_l']),hyb=str(mo.get('type_moteur','')).startswith('HYB'),phev=(d.get('batterie') or 0)>=5))
def modele_ok(r,mq,txt,tc,dos):
    """le modele (et pour BMW / Mercedes / Mini la designation) est bien dans le libelle"""
    n=norm(r['d']['modele']); var=r['v']; j=set(txt.split())|set(tc.split())|set(dos.split())|set(coupe(dos).split())
    dsg=re.sub(r'\b\d+$','',var).strip()           # sans la puissance finale
    if mq in('b m w','bmw'):
        t=coupe(dsg); ok=(' '+t+' ') in (' '+tc+' ')
        if re.match(r'serie \w',n): return ok and bool(re.match(r'(m |)%s'%n.split()[1],t))
        return ok and n.split()[0] in j|set(norm(txt).split()) if n else False
    if mq in('mercedes','mercedes benz'):
        t=coupe(re.sub(r'\b(blueefficiency|bluetec)\b','',dsg)); return (' '+t+' ') in (' '+tc+' ')
    if mq=='mini':
        t=coupe(dsg); return (' '+t+' ') in (' '+tc.replace('mini ','')+' ') and ((n in('cooper','hatch','mini')) or all(x in j for x in n.split()))
    for p in str(r['d']['modele']).split('/'):
        a=norm(p).split(); b=coupe(p).split()
        mr=norm(r['m']).split()
        if len(a)>1 and a[0] in mr: a=a[1:]; b=coupe(' '.join(a)).split()
        if a and (all(x in j for x in a) or all(x in j for x in b)): return True
        c=''.join(a)
        if len(c)>=3 and (txt.replace(' ','').startswith(c) or dos.replace(' ','')==c): return True
    return False
def rapprocher():
    amb=collections.defaultdict(list); vals=collections.defaultdict(list); st=collections.Counter(); vus=set()
    for an,mq,dos,t,cb,kw,cc,bv,co2,nrm,hyb in lignes():
        txt=norm(t); k=(an,mq,dos,txt,cb,kw,cc,bv,co2)
        if k in vus: continue
        vus.add(k); st['lignes']+=1
        cb='ESS' if cb in ESS else 'DSL' if cb in DSL else None
        phev=k[4] in PHEV and nrm=='WLTP'
        if not cb: st['carburant']+=1; continue
        if any(x in txt.split() for x in AUTRES_CORPS): continue
        tc=coupe(t); ps=kw*1.35962
        if nrm=='WLTP': w0,w1=2026.9,2023.0
        else: w0,w1=an+.5,an-1.2
        cs=[r for b in MQ.get(mq,[mq]) for r in ref.get(b,[]) if r['mo']['carburant']==cb and r['a1']<=w0 and r['a2']>=w1]
        if not cs: st['marque ou dates']+=1; continue
        cs=[r for r in cs if modele_ok(r,mq,txt,tc,dos)]
        if not cs: st['modele']+=1; continue
        lm=max(len(norm(r['d']['modele']).split()) for r in cs)
        if mq not in('b m w','bmw','mercedes','mercedes benz','mini'): cs=[r for r in cs if len(norm(r['d']['modele']).split())==lm]
        if nrm=='WLTP' or an>=2012: cs=[r for r in cs if r['hyb']==hyb or not(r['hyb'] and not hyb) and nrm!='WLTP' or nrm=='WLTP' and r['phev']==phev and not phev]
        cs=[r for r in cs if not r['phev'] or phev or hyb]
        if nrm=='WLTP': cs=[r for r in cs if r['phev']==phev]
        cy=[float(x.replace(',','.')) for x in re.findall(r'(?<![\d.,])(\d[.,]\d)(?![\d.,]*\s*t\b)(?!\d)',t) if .5<float(x.replace(',','.'))<9]
        cy+=[int(x)/1000 for x in re.findall(r'(?<!\d)([1-6]\d00)(?!\d)',t) if mq!='peugeot' and not re.search(r'(?<!\d)%s(?!\d)'%x,' '.join(norm(r['d']['modele']) for r in cs))]
        cs=[r for r in cs if (abs(r['cyl']-cc)<.07 if cc else (not cy or any(abs(r['cyl']-x)<=.11 for x in cy)))]
        cs=[r for r in cs if abs(r['ps']-ps)<=3.3]
        ecr=[int(x) for x in re.findall(r'(?<!\d)(\d{2,3})\s*ch\b',t.lower())]            # puissance ecrite en clair : doit concorder
        cs=[r for r in cs if not ecr or any(abs(r['ps']-x)<=6 for x in ecr)]
        if re.search(r'hybri|e-?tron|plug',t.lower()): cs=[r for r in cs if r['hyb'] or r['phev'] or 'hybrid' in r['v'] or nrm=='WLTP' and 'hev' in r['v']]
        pre=(txt.split() or [''])[0]
        if re.fullmatch(r'[a-z]{1,2}\d{1,2}',pre) and any(pre==norm(r['d']['modele']) for b in MQ.get(mq,[mq]) for r in ref.get(b,[])): cs=[r for r in cs if pre in norm(r['d']['modele']).split()]
        if not cs: st['puissance ou cylindree']+=1; continue
        mn=min(abs(r['ps']-ps) for r in cs); cs=[r for r in cs if abs(r['ps']-ps)<=mn+.8]
        q=bool(QUATRE.search((txt+' '+dos).replace(' ','')))
        v4=lambda r:bool(QUATRE.search(r['v'].replace(' ','')))
        cs=[r for r in cs if not(v4(r) and not q)]
        if q:
            if any(v4(r) for r in cs): cs=[r for r in cs if v4(r)]
            quatre=True
        else: quatre=False
        js=set(txt.split())|set(tc.split())|set(norm(dos).split())
        md=lambda r:set(norm(r['d']['modele']).split())|set(norm(r['d'].get('generation')).split())
        def manque(r): return [x for x in r['v'].split() if re.search('[a-z]',x) and x not in js and x not in TECH and coupe(x) not in tc and x not in md(r)]
        cs=[r for r in cs if not manque(r)]
        if not cs: st['mots']+=1; continue
        spec=lambda r:sum(1 for x in r['v'].split() if re.search('[a-z]',x) and x not in TECH and (x in js or coupe(x) in tc))
        for m in {r['m'] for r in cs}:
            c=[r for r in cs if r['m']==m]; mx=max(map(spec,c)); c=[r for r in c if spec(r)==mx]
            if len({(r['d']['modele'],r['d'].get('generation'),str(r['d'].get('phase'))) for r in c})>1:
                
                    if len({(r['d']['modele'],r['d'].get('generation')) for r in c})==1 and len({r['d']['variante'] for r in c})==1:
                        for r in c: amb[(m,r['d']['modele'],r['d'].get('generation') or '',str(r['d'].get('phase')),r['d']['variante'])].append((an,co2,bv,nrm,any(x in js for x in ECO) and not any(x in r['v'] for x in ECO),quatre and not v4(r),t,bool(cy or cc),round(ps)))
                    st['ambigu generation']+=1; continue
            if len({r['d']['variante'] for r in c})>1:
                st['ambigu variante']+=1; continue
            r=c[0]; st['ok']+=1
            eco=any(x in js for x in ECO) and not any(x in r['v'] for x in ECO)
            vals[(m,r['d']['modele'],r['d'].get('generation') or '',str(r['d'].get('phase')),r['d']['variante'])].append((an,co2,bv,nrm,eco,quatre and not v4(r),t,bool(cy or cc),round(ps)))
    return amb if PHASES else vals,st
if __name__=='__main__':
    vals,st=rapprocher(); print(dict(st)); print('variantes',len(vals))
    json.dump([list(k)+[v] for k,v in vals.items()],open(A+('resultat_phases.json' if PHASES else 'resultat.json'),'w'),ensure_ascii=False)
