# variantes vides dont la meme voiture (modele + variante, annees qui se recoupent) a deja un poids sous une autre marque ou generation
import sys; sys.path.insert(0,'.'); sys.dont_write_bytecode=True
from collections import defaultdict
from voiture.voiture_modele.data.modeles import MODELES
from voiture.voiture_modele.data.poids import poids_variante, POIDS
I=defaultdict(list)
for b,l in POIDS.items():
    for m,g,p,v,kg,s in l:
        for d in MODELES[b]:
            if (d['modele'],d.get('generation'),d.get('phase'),d.get('variante'))==(m,g,p,v): I[(m.lower(),v)].append((b,g,p,d['annee_debut'],d.get('annee_fin'),kg,s)); break
n=0
for b,L in MODELES.items():
    for d in L:
        if poids_variante(b,d): continue
        f=d.get('annee_fin')
        if f and int(f)<2000: continue
        for c in I.get((d['modele'].lower(),d.get('variante')),[]):
            if c[0]==b and c[1]==d.get('generation'): pass
            if int(c[3])<=int(f or 2030) and int(d['annee_debut'])<=int(c[4] or 2030):
                n+=1; print(b,d['modele'],d.get('generation'),d.get('phase'),d['annee_debut'],f,d.get('variante'),'<=',*c)
print(n)
