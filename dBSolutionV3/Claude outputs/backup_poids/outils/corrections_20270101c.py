# Suite approuvee par l'utilisateur le 01/01/2027 (14 h 37) : cars-data.com -> archives Mercedes-Benz.
import re,sys
F="voiture/voiture_modele/data/poids.py"; t=open(F).read()
MB="https://mercedes-benz-publicarchive.com/marsClassic/en/instance/ko/"
C=[("Classe C","W202","2","C 240 170",1320,1420,"C 240 W 202 1997-2000","C-240.xhtml?oid=5488"),
("Classe E","W210","2","E 200 CDI 116",1490,1590,"E 200 CDI W 210 1999-2002, 85 kW","E-200-CDI.xhtml?oid=5344"),
("Classe E","W210","2","E 270 CDI 170",1530,1630,"E 270 CDI W 210 1999-2002, 170 hp","E-270-CDI.xhtml?oid=5346"),
("Classe S","W220","2","S 430 279",1775,1875,"S 430 W 220 2002-2005, 279 hp, EC 92/21 conducteur compris","S-430--W-220-E-43-2002---2005.xhtml?oid=2461752"),
("Classe S","W220","2","S 600 500",2035,2135,"S 600 long V 220 2002-2005, 500 hp, EC 92/21 conducteur compris","S-600-long-wheelbase--V-220-E-55-LA-2002---2005.xhtml?oid=2461760")]
S="    # --- Corrections du 1er janv. 2027, fin, approuvees par l utilisateur\n"; vieux=set()
for n,(mo,g,p,v,a,b,x,u) in enumerate(C):
    k="mercedes_benz_%02d_corrc"%n
    r=re.compile(r'^( *)\("'+re.escape(mo)+'", "'+g+'", "'+p+'", "'+re.escape(v)+'", '+str(a)+r', "([^"]+)"\),$',re.M)
    m=r.findall(t)
    if len(m)!=1 or "carsdata" not in m[0][1]: sys.exit("?? %s %s"%(v,m))
    vieux.add(m[0][1]); t=r.sub(lambda z:'%s("%s", "%s", "%s", "%s", %d, "%s"),'%(z.group(1),mo,g,p,v,b,k),t)
    S+='    "%s": ("Correction du 01/01/2027 (etait %d kg) : archives publiques Mercedes-Benz, %s, kerb weight %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026", "%s"),\n'%(k,a,x,b,MB+u)
i=t.index("\nPOIDS = {"); j=t.rindex("\n}",0,i)+1; t=t[:j]+S+t[j:]
open(F,"w").write(t); print("ok",len(C)); print("sources encore citees:",{k:t.count('"%s"'%k)-1 for k in vieux})
