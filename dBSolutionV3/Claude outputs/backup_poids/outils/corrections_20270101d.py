# Suite approuvee par l'utilisateur le 01/01/2027 (14 h 37) : cars-data.com -> archives Mercedes-Benz.
import re,sys
F="voiture/voiture_modele/data/poids.py"; t=open(F).read()
MB="https://mercedes-benz-publicarchive.com/marsClassic/en/instance/ko/"
C=[("Classe S","W220","2","S 320 CDI 204",1825,1925,"S 320 CDI W 220 2002-2005, 204 hp, EC 92/21 conducteur compris","S-320-CDI--W-220-DE-32-LA-2002---2005.xhtml?oid=2461742")]
S="    # --- Corrections du 1er janv. 2027, derniere, approuvees par l utilisateur\n"; vieux=set()
for n,(mo,g,p,v,a,b,x,u) in enumerate(C):
    k="mercedes_benz_%02d_corrd"%n
    r=re.compile(r'^( *)\("'+re.escape(mo)+'", "'+g+'", "'+p+'", "'+re.escape(v)+'", '+str(a)+r', "([^"]+)"\),$',re.M)
    m=r.findall(t)
    if len(m)!=1 or "carsdata" not in m[0][1]: sys.exit("?? %s %s"%(v,m))
    vieux.add(m[0][1]); t=r.sub(lambda z:'%s("%s", "%s", "%s", "%s", %d, "%s"),'%(z.group(1),mo,g,p,v,b,k),t)
    S+='    "%s": ("Correction du 01/01/2027 (etait %d kg) : archives publiques Mercedes-Benz, %s, kerb weight %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026", "%s"),\n'%(k,a,x,b,MB+u)
i=t.index("\nPOIDS = {"); j=t.rindex("\n}",0,i)+1; t=t[:j]+S+t[j:]
open(F,"w").write(t); print("ok",len(C)); print("sources encore citees:",{k:t.count('"%s"'%k)-1 for k in vieux})
