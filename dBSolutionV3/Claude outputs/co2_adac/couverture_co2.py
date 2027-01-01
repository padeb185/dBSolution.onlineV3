"""Bilan CO2 1987-2026 (hors course). Usage : python3 -B ce_fichier [liste N]"""
import sys,json
from collections import Counter
sys.path.insert(0,'.')
from voiture.voiture_modele.data.modeles import MODELES
from voiture.voiture_modele.data.co2 import co2_variante
from voiture.voiture_modele.data import poids as P
def url(b,x):
    k=P._cle
    for m,l in P.POIDS.items():
        if k(m)!=k(b): continue
        for r in l:
            if k(r[0])==k(x['modele']) and k(r[1])==k(x.get('generation')) and k(r[2])==k(x.get('phase')) and k(r[3])==k(x['variante']):
                u=P.SOURCES[r[5]]; return u
    return None
idx={}
for m,l in P.POIDS.items():
    for r in l: idx[(P._cle(m),)+tuple(P._cle(t) for t in r[:4])]=P.SOURCES[r[5]]
def per(x):
    d=int(x.get('annee_debut') or 0); f=int(x.get('annee_fin') or 2026)
    return None if f<1987 else 'fin 1987-1995' if f<1996 else 'fin 1996-1999' if f<2000 else 'debut <2000, fin 2000+' if d<2000 else '2000-2017' if d<2018 else '2018+'
T=Counter();R=Counter();A=Counter();MB=Counter();L=[]
for b,l in MODELES.items():
    for x in l:
        if not x.get('variante') or str(x.get('phase')) not in '123456789': continue
        p=per(x)
        if not p: continue
        T[p]+=1
        if co2_variante(b,x) is not None: R[p]+=1; continue
        MB[b]+=1
        s=idx.get((P._cle(b),)+tuple(P._cle(x.get(t)) for t in('modele','generation','phase','variante')))
        if s and 'adac.de' in s[1]:
            A[p]+=1; L.append((b,x['modele'],x.get('generation'),str(x['phase']),x['variante'],x.get('annee_debut'),x.get('annee_fin'),s[1]))
if __name__=='__main__':
    for p in T: print(f"{p:26} total {T[p]:5} remplies {R[p]:5} vides {T[p]-R[p]:5} dont fiche ADAC connue {A[p]:5}")
    print('TOTAL',sum(T.values()),sum(R.values()),'vides',sum(T.values())-sum(R.values()),'ADAC',sum(A.values()))
    print(MB.most_common(25))
    json.dump(L,open('/tmp/co2_adac.json','w'))
    c=Counter((e[0],) for e in L if (e[6] or 2026)>=1996); print(c.most_common(30))
