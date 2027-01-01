# usage : python3 lot_adac.py NUMERO "titre" < lignes « marque|modele|generation|phase|variante|kg|chemin apres marken-modelle/|description »
import sys,re; sys.path.insert(0,'.'); sys.dont_write_bytecode=True
from voiture.voiture_modele.data.modeles import MODELES
O="Claude outputs/backup_poids/outils/"; n=int(sys.argv[1]); titre=sys.argv[2]
A="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/"
R=[]
for l in sys.stdin.read().strip().split("\n"):
    b,mo,g,p,v,k,u,d=l.split("|")
    h=[x for x in MODELES[b] if x["modele"]==mo and str(x.get("generation"))==g and str(x.get("phase"))==p and x.get("variante")==v]
    if len(h)!=1: sys.exit("?? %s %d"%(l,len(h)))
    R.append((b,mo,g,p,v,None,int(k),"ADAC Herstellerangabe, %s, boite manuelle, Leergewicht (EU) : %s kg"%(d,k),A+u+"/"))
t=open(O+"data565.py").read()
i=t.index('R=[ #'); j=t.index("\nS=[]")
t=t[:i]+"R=[ # marque, modele, generation, phase, variante, livres, kg, note, url\n"+"".join(repr(r)+",\n" for r in R)+"]"+t[j:]
t=t.replace("Lot 565","Lot %d"%n).replace("_l565","_l%d"%n).replace("Volkswagen Passat B4, Vento, ADAC",titre)
open(O+"data%d.py"%n,"w").write(t); print(len(R))
