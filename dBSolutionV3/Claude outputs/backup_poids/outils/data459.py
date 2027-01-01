LOT="Lot 459 (1er janv. 2027) : Dodge SRT, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
DS="Dodge SRT"
R=[ # marque, modele, generation, phase, variante, livres, kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(DS,"Charger SRT","LD","1","SRT8 6.4 V8 476",4365,1980,_i+", Charger SRT8 2012",I+"2012-dodge-charger-specs"),
(DS,"Charger SRT","LD","1","SRT 392 6.4 V8 492",4410,2000,_i+", Charger SRT 392 2015",I+"2015-dodge-charger-specs"),
(DS,"Charger SRT","LD","1","SRT Hellcat 6.2 V8 Compresseur 717",4575,2075,_i+", Charger SRT Hellcat 2015",I+"2015-dodge-charger-specs"),
(DS,"Challenger SRT","LC","1","SRT8 392 6.4 V8 476",4160,1887,_i+" (4170 lb chez autopadre.com), Challenger SRT8 392 2011",I+"2011-dodge-challenger-specs"),
(DS,"Challenger SRT","LC","1","SRT 392 6.4 V8 492",4279,1941,_i+", Challenger SRT 392 2018",I+"2018-dodge-challenger-specs"),
(DS,"Challenger SRT","LC","1","SRT Hellcat 6.2 V8 Compresseur 717",4429,2009,_i+" (4448 lb en 2018), Challenger SRT Hellcat 2020",I+"2020-dodge-challenger-specs"),
(DS,"Challenger SRT","LC","1","SRT Demon 6.2 V8 Compresseur 852",4280,1941,_i+", Challenger SRT Demon 2018",I+"2018-dodge-challenger-specs"),
(DS,"Viper","ZB","2","SRT-10 8.4 V10 608",3424,1553,_i+" (coupe a 3445 lb), Viper SRT-10 roadster 2008",I+"2008-dodge-viper-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="%s_%02d_l459"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+", curb weight %g lb = %d kg"%(lb,kg)+_f,u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
