"""Variantes vendues depuis 1996 sans CO2 et sans fiche ADAC connue, par generation. Usage : python3 -B inconnues.py [N] [Marque]"""
import sys
from collections import defaultdict
sys.path.insert(0,'.'); sys.path.insert(0,__file__.rsplit('/',1)[0])
import couverture_co2 as C
N=int(sys.argv[1]) if len(sys.argv)>1 else 30; M=sys.argv[2] if len(sys.argv)>2 else None
G=defaultdict(list); MQ=defaultdict(int); src=defaultdict(int)
for b,l in C.MODELES.items():
    for x in l:
        if not x.get('variante') or str(x.get('phase')) not in '123456789' or not C.per(x): continue
        if int(x.get('annee_fin') or 2026)<1997 or C.co2_variante(b,x) is not None: continue
        s=C.idx.get((C.P._cle(b),)+tuple(C.P._cle(x.get(t)) for t in('modele','generation','phase','variante')))
        if s and 'adac.de' in s[1]: continue
        e=(x['variante'],x.get('annee_debut'),x.get('annee_fin'))
        G[(b,x['modele'],x.get('generation'),str(x['phase']))].append(e); MQ[b]+=1; src['poids connu' if s else 'sans poids']+=1
if __name__=='__main__':
    print(sum(MQ.values()),dict(src)); print(sorted(MQ.items(),key=lambda t:-t[1])[:45])
    L=[(k,v) for k,v in G.items() if not M or k[0]==M]; L.sort(key=lambda t:-len(t[1]))
    for k,v in L[:N]: print(len(v),'|'.join(map(str,k)),v[0][1],v[0][2],[a[0] for a in v][:14])
