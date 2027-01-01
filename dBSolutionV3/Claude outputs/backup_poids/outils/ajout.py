# usage (depuis dBSolutionV3) : python3 ajout.py dataNNN.py  (definit LOT, S, V)
import json,sys
exec(open(sys.argv[1],encoding='utf-8').read())
P='voiture/voiture_modele/data/poids.py'; s=open(P,encoding='utf-8').read()
q=lambda x: json.dumps(x,ensure_ascii=False)
sys.path.insert(0,'.'); sys.dont_write_bytecode=True
from voiture.voiture_modele.data.modeles import MODELES
def tr(m,x): return [d for d in MODELES[m] if (d.get('modele'),d.get('generation'),str(d.get('phase')),d.get('variante'))==x[:4]]
for m,L in V.items():
    for x in L: assert len(tr(m,x))==1,x
i=s.index("\n}\n\nPOIDS = {"); add="\n    # --- "+LOT
for k,t,u in S: assert f'"{k}"' not in s,k; add+=f"\n    {q(k)}: ({q(t)}, {q(u)}),"
s=s[:i]+add+s[i:]
for m,L in V.items():
    z=s.index("\nPOIDS = {")
    if f'\n    "{m}": [' not in s[z:]:  # marque absente : bloc cree en fin de POIDS
        f=s.index("\n}",z); s=s[:f]+f'\n    "{m}": [\n    ],'+s[f:]
    a=s.index(f'\n    "{m}": [',z); e=s.index("\n    ],",a)
    s=s[:e]+"".join("\n        ("+", ".join(q(y) for y in x)+")," for x in L)+s[e:]
ns={}; exec(compile(s,P,'exec'),ns)
n=0
for m,L in V.items():
    c=[tuple(x[:4]) for x in ns['POIDS'][m]]; assert len(c)==len(set(c)),m
    for x in L: assert ns['poids_variante'](m,tr(m,x)[0])==x[4],x; n+=1
assert all(len(l)==6 and l[5] in ns['SOURCES'] and 300<=l[4]<=4500 for L in ns['POIDS'].values() for l in L)
open(P,'w',encoding='utf-8').write(s); print('ok',n)
