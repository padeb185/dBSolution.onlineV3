"""Ecrit voiture/voiture_modele/data/co2_ademe.py depuis ademe/resultat.json (voir rapprocher_ademe.py).
Usage depuis dBSolutionV3 : python3 -B "Claude outputs/co2_adac/ecrire_ademe.py" [ecrire]"""
import sys,json,re,collections,statistics as S
sys.path.insert(0,'.'); sys.dont_write_bytecode=True
from voiture.voiture_modele.data.modeles import MODELES
from voiture.voiture_modele.data import co2 as C
R={tuple(r[:5]):r[5] for r in json.load(open('Claude outputs/co2_adac/ademe/resultat.json'))}
D={(m,d['modele'],d.get('generation') or '',str(d.get('phase')),d['variante']):d for m,l in MODELES.items() for d in l if d.get('variante')}
# rapprochements ecartes a la relecture : autre modele ou autre moteur dans le libelle
EXCLUS={('Porsche','911 GT3 R'),('Audi','A8','D2','1','4.2 V8 300'),('Audi','A6','C5','1','1.8 T 180'),('Fiat','Bravo','182','1','1.4 80'),('Hyundai','Atos','MX','1','1.0 58'),('Nissan','Micra','K12','1','1.0 65')}
def disp(t): return [float(x.replace(',','.')) for x in re.findall(r'(?<![\d.,])(\d[.,]\d)(?!\d)',t) if .5<float(x.replace(',','.'))<9]
def filtre(k,L):
    if any(k[:len(e)]==e for e in EXCLUS) or not re.fullmatch(r'\d+',k[3]): return []
    nom=(k[1]+' '+k[4]).lower(); dv=disp(k[4]); o=[]
    for x in L:
        t=x[6].lower(); dt=disp(t)
        if dv and dt and all(abs(a-b)>.11 for a in dv for b in dt): continue
        if any(w in t and w not in nom for w in('picasso','custom','ambulance')): continue
        if k[0]=='Volvo' and (g:=re.search(r'\b([td]\d)\b',t)) and g.group(1) not in nom: continue
        o.append(x)
    for teste in (lambda x:x[4], lambda x:x[5], lambda x:bool(re.search('gpl|thanol|biopower',x[6].lower()))):
        o=[x for x in o if not teste(x)] or o
    return o
def regle(L):
    """valeur la plus basse publiee (regle de co2.py) ; None si elle est isolee loin sous les autres"""
    v=sorted(x[1] for x in L); return None if v[0]<.78*S.median(v) else round(v[0])
def valeurs(k):
    L=filtre(k,R[k]); fin=D[k].get('annee_fin') or 9999
    for n in(('WLTP','NEDC') if fin>=2018 else('NEDC',)):
        X=[x for x in L if x[3]==n]
        if X and regle(X): yield regle(X),n,min(X,key=lambda x:x[1]),len(X)
SRC={2026:'ADEME Car Labelling (véhicules neufs)'}
if __name__=='__main__':
    e=[]
    for k in R:
        c=C.co2_variante(k[0],D[k])
        if c:
            for v,n,x,_ in valeurs(k):
                if n==c[1]: e.append(abs(v-c[0])/c[0]*100)
    print('controle',len(e),*['<=%d%%: %.0f%%'%(s,100*sum(x<=s for x in e)/len(e)) for s in(1,5,10,20)])
    o=collections.defaultdict(list); n=0; an=collections.Counter()
    for k in sorted(R):
        if C.co2_variante(k[0],D[k]) is not None: continue
        for v,no,x,_ in valeurs(k):
            if (D[k].get('annee_fin') or 9999)<C.ANNEE_MINI: break
            o[k[0]].append((*k[1:],v,no,SRC.get(x[0],f'ADEME Car Labelling {x[0]}'))); n+=1; an[no]+=1; break
    print('nouvelles',n,dict(an),{b:len(l) for b,l in sorted(o.items(),key=lambda z:-len(z[1]))})
    if sys.argv[1:]==['ecrire']:
        T='"""\nTaux de CO2 (g/km) des variantes, lus dans les fichiers officiels de l\'ADEME (Car Labelling, data.gouv.fr :\néditions 2001 à 2015, et véhicules neufs actuels).\n\nFICHIER GÉNÉRÉ par Claude outputs/co2_adac/ecrire_ademe.py. Ne remplit que les variantes sans autre source :\nco2.py, co2_vca.py et co2_adac.py priment. Valeur retenue : la plus basse publiée pour la motorisation.\nDernier champ : édition du fichier ADEME.\n"""\n\nCO2_ADEME = {\n'
        for b in sorted(o): T+='    %s: [\n'%json.dumps(b,ensure_ascii=False)+''.join('        ('+', '.join(json.dumps(y,ensure_ascii=False) for y in r)+'),\n' for r in o[b])+'    ],\n'
        open('voiture/voiture_modele/data/co2_ademe.py','w',encoding='utf-8').write(T+'}\n')
