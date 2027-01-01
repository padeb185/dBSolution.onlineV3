# Suite approuvee par l'utilisateur le 01/01/2027 (14 h 37) : cars-data.com -> archives Mercedes-Benz.
import re,sys
F="voiture/voiture_modele/data/poids.py"; t=open(F).read()
MB="https://mercedes-benz-publicarchive.com/marsClassic/en/instance/ko/"
C=[("Classe C","W202","2","C 230 Kompressor 193",1320,1420,"C 230 Compressor W 202 1997-2000, 193 hp","C-230-Compressor.xhtml?oid=5487"),
("Classe C","W202","2","C 220 CDI 125",1315,1410,"C 220 CDI W 202 1997-2000","C-220-CDI.xhtml?oid=5490"),
("Classe C","W202","2","C 200 CDI 102",1315,1410,"C 200 CDI W 202 1998-2000, 102 hp","C-200-CDI.xhtml?oid=5494"),
("Classe E","W210","2","E 200 Kompressor 163",1440,1540,"E 200 Compressor W 210 2000-2002, 163 hp","E-200-Compressor.xhtml?oid=5364"),
("Classe E","W210","2","E 320 CDI 197",1560,1660,"E 320 CDI W 210 1999-2002","E-320-CDI.xhtml?oid=5349"),
("Classe S","W220","1","S 600 367",1935,2035,"S 600 long V 220 2000-2002","S-600-long-wheelbase.xhtml?oid=4962"),
("Classe S","W220","1","S 400 CDI 250",1870,1970,"S 400 CDI W 220 2000-2002","S-400-CDI.xhtml?oid=4966"),
("Classe S","W220","1","S 320 CDI 197",1805,1905,"S 320 CDI W 220 1999-2002","S-320-CDI.xhtml?oid=4960"),
("Classe S","W220","2","S 500 306",1775,1875,"S 500 W 220 2002-2005, 306 hp","S-500.xhtml?oid=2461756"),
("SL","R129","2","SL 500 306",1795,1890,"SL 500 (M 113) R 129 1998-2001, 306 hp","SL-500-M-113-engine.xhtml?oid=4732")]
S="    # --- Corrections du 1er janv. 2027, suite, approuvees par l utilisateur\n"; vieux=set()
for n,(mo,g,p,v,a,b,x,u) in enumerate(C):
    k="mercedes_benz_%02d_corrb"%n
    r=re.compile(r'^( *)\("'+re.escape(mo)+'", "'+g+'", "'+p+'", "'+re.escape(v)+'", '+str(a)+r', "([^"]+)"\),$',re.M)
    m=r.findall(t)
    if len(m)!=1 or "carsdata" not in m[0][1]: sys.exit("?? %s %s"%(v,m))
    vieux.add(m[0][1]); t=r.sub(lambda z:'%s("%s", "%s", "%s", "%s", %d, "%s"),'%(z.group(1),mo,g,p,v,b,k),t)
    S+='    "%s": ("Correction du 01/01/2027 (etait %d kg) : archives publiques Mercedes-Benz, %s, kerb weight %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026", "%s"),\n'%(k,a,x,b,MB+u)
i=t.index("\nPOIDS = {"); j=t.rindex("\n}",0,i)+1; t=t[:j]+S+t[j:]
open(F,"w").write(t); print("ok",len(C)); print("sources encore citees:",{k:t.count('"%s"'%k)-1 for k in vieux})
