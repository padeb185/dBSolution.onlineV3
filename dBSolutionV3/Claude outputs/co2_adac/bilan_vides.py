import sys; sys.path.insert(0,'.'); sys.path.insert(0,'Claude outputs/co2_adac'); sys.dont_write_bytecode=True
from couverture_co2 import per,MODELES,co2_variante
from collections import Counter,defaultdict
T=defaultdict(Counter)
for b,l in MODELES.items():
  for x in l:
    if not x.get('variante') or str(x.get('phase')) not in '123456789': continue
    p=per(x)
    if p and co2_variante(b,x) is None: T['A fin avant 1996' if p=='fin 1987-1995' else 'B fin 1996-1999' if p=='fin 1996-1999' else 'C 2000+'][b]+=1
for p in sorted(T): print(p,sum(T[p].values()),T[p].most_common(75))
