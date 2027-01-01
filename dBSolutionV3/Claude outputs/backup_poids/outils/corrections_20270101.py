# Corrections approuvees par l'utilisateur le 01/01/2027 (13 h 56) ; remplace 14 valeurs, en efface 1.
import re,sys
F="voiture/voiture_modele/data/poids.py"; t=open(F).read(); n0=t.count("\n")
MB="https://mercedes-benz-publicarchive.com/marsClassic/en/instance/ko/"
EC="EC 92/21, conducteur et bagages compris (75 kg)"
C=[ # marque, modele, gen, phase, variante, avant, apres, cle, texte, url
("Classe C","W202","2","C 180 122",1250,1350,"mercedes_benz_00_corr","archives publiques Mercedes-Benz, C 180 W 202 de 1997, kerb weight 1350 kg (fiche vue au lot 550)","https://mercedes-benz-publicarchive.com/"),
("Classe C","W202","2","C 280 197",1330,1430,"mercedes_benz_01_corr","archives publiques Mercedes-Benz, C 280 V6 W 202 1997-2000, kerb weight 1430 kg",MB+"C-280-V6-engine.xhtml?oid=5492"),
("Classe E","W210","2","E 240 170",1480,1580,"mercedes_benz_02_corr","archives publiques Mercedes-Benz, E 240 W 210 1999-2000, kerb weight 1580 kg",MB+"E-240.xhtml?oid=5347"),
("Classe E","W210","2","E 280 204",1510,1610,"mercedes_benz_03_corr","archives publiques Mercedes-Benz, E 280 W 210 1999-2002, kerb weight 1610 kg",MB+"E-280.xhtml?oid=5353"),
("Classe E","W210","2","E 320 224",1530,1630,"mercedes_benz_04_corr","archives publiques Mercedes-Benz, E 320 W 210 1999-2002, kerb weight 1630 kg",MB+"E-320.xhtml?oid=5348"),
("Classe E","W210","2","E 220 CDI 143",1490,1590,"mercedes_benz_05_corr","archives publiques Mercedes-Benz, E 220 CDI W 210 1999-2002, kerb weight 1590 kg ; "+EC,MB+"E-220-CDI.xhtml?oid=5345"),
("Classe S","W220","2","S 350 245",1710,1810,"mercedes_benz_06_corr","archives publiques Mercedes-Benz, S 350 W 220 2002-2005, 245 hp, kerb weight 1810 kg ; "+EC,MB+"S-350.xhtml?oid=2461748"),
("SL","R129","2","SL 280 204",1715,1810,"mercedes_benz_07_corr","archives publiques Mercedes-Benz, SL 280 V6 R 129 1998-2001, kerb weight 1810 kg ; "+EC,MB+"SL-280-V6-engine.xhtml?oid=4731"),
("SL","R129","2","SL 320 224",1735,1830,"mercedes_benz_08_corr","archives publiques Mercedes-Benz, SL 320 V6 R 129 1998-2001, kerb weight 1830 kg ; "+EC,MB+"SL-320-V6-engine.xhtml?oid=4729"),
("SL","R129","2","SL 600 394",1955,2050,"mercedes_benz_09_corr","archives publiques Mercedes-Benz, SL 600 R 129 1995-1998, kerb weight 2050 kg ; "+EC,MB+"SL-600.xhtml?oid=4687"),
("Classe G","W463","1","G 300 Turbodiesel 177",2145,2350,"mercedes_benz_10_corr","archives publiques Mercedes-Benz, G 300 Turbodiesel empattement long 5 portes 1996-2000, 177 ch, 2350 kg (court 3 portes : 2245 kg)",MB+"G-300-Turbodiesel-long-wheelbase-1996---2000.xhtml?oid=191039019"),
("S6 e-tron","PPE","1","S6 e-tron 551",2400,2325,"audi_s_00_corr","Audi, fiche S6 Sportback e-tron : 2325 kg sans conducteur (2400 kg avec), meme base que les A6 e-tron voisines","https://www.audi-mediacenter.com/de/audi-s6-sportback-e-tron-16111"),
("Twingo","CN0","1","RS 1.6 133",1024,1049,"renault_00_corr","catalogues concordants zeperfs.com (poids annonce DIN 1049 kg, 2008 a 2013) et topgear.com (1050 kg)","https://zeperfs.com/fiche1889-renault-twingo-ii-rs.htm"),
("Explorer","U152","1","4.0 V6 213",2014,1857,"ford_usa_00_corr","tableau Base Curb Weight Ford reproduit par ford-trucks.com, Explorer 2002 4.0L manuelle 2 roues motrices, 4094 lb = 1857 kg (4RM 1966) ; ATTENTION base differente : curb weight americain (sans conducteur)","https://www.ford-trucks.com/specs/2002_explorer_6.html"),
]
S="    # --- Corrections du 1er janv. 2027, approuvees par l utilisateur\n"
vieux=set()
for mo,g,p,v,a,b,k,x,u in C:
    r=re.compile(r'^( *)\("%s", "%s", "%s", "%s", %d, "([^"]+)"\),$'%tuple(map(re.escape,(mo,g,p,v)))[:0]+r"") if 0 else re.compile(r'^( *)\("'+re.escape(mo)+r'", "'+re.escape(g)+r'", "'+p+r'", "'+re.escape(v)+r'", '+str(a)+r', "([^"]+)"\),$',re.M)
    m=r.findall(t)
    if len(m)!=1: sys.exit("?? %s %d"%(v,len(m)))
    vieux.add(m[0][1]); t=r.sub(lambda z:'%s("%s", "%s", "%s", "%s", %d, "%s"),'%(z.group(1),mo,g,p,v,b,k),t)
    S+='    "%s": ("Correction du 01/01/2027 (etait %d kg) : %s ; bases mixtes acceptees par l utilisateur le 25/12/2026", "%s"),\n'%(k,a,x,u)
L='        ("V8", "AM V8", "1", "V8 Vantage 5.3 380", 1990, "aston_martin_22_l557"),\n'
if t.count(L)!=1: sys.exit("?? vantage")
t=t.replace(L,""); vieux.add("aston_martin_22_l557")
i=t.index("\nPOIDS = {"); j=t.rindex("\n}",0,i)+1; t=t[:j]+S+t[j:]
for k in sorted(vieux):
    if t.count('"%s"'%k)==1:
        t,c=re.subn(r'^    "'+re.escape(k)+r'": \(.*\),\n',"",t,flags=re.M); print("source devenue inutile retiree :",k,c)
open(F,"w").write(t); print("ok",len(C),"remplacees, 1 effacee")
