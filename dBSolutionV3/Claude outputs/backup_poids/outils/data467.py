LOT="Lot 467 (1er janv. 2027) : Chevrolet, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
F="Chevrolet"; CC="https://www.cars.com/research/"; AP="https://www.autopadre.com/vehicle-weight/"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(F,"Monte Carlo","Monte Carlo VII","1","3.5 V6 213",3354,1521,"cars.com et truecar.com (3461 lb chez edmunds.com et iseecars.com), Monte Carlo LS 2006",CC+"chevrolet-monte_carlo-2006/specs/278853"),
(F,"Monte Carlo","Monte Carlo VII","1","SS 5.3 V8 307",3480,1579,"autopadre.com et autobytel.com (3549 lb chez edmunds.com), Monte Carlo SS 2006",AP+"chevrolet-monte-carlo/2006-ss-16869"),
(F,"Cavalier","J-body III","1","2.2 122",2676,1214,"iseecars.com, edmunds.com et cars.com, Cavalier berline 2002 (115 hp annonces, soit environ 117 ch ; coupe 2617 lb)",I+"2002-chevrolet-cavalier-specs"),
(F,"SSR","GMT368","1","5.3 V8 304",4740,2150,"autopadre.com et cars.com (4760 lb chez edmunds.com, kbb.com et iseecars.com), SSR 2004",AP+"chevrolet-ssr"),
(F,"SSR","GMT368","1","6.0 V8 395",4740,2150,"autopadre.com et cars.com (4760 lb chez kbb.com), SSR 2005",AP+"chevrolet-ssr"),
(F,"HHR","Delta","1","2.4 174",3208,1455,"cars.com (LT 2LT 2009) et auto-data.net (1455 kg, 2.4 175 ch), HHR 2.4 (2.2 de base a 3155 lb)",CC+"chevrolet-hhr-2009/specs/301198/"),
(F,"Cobalt","Delta","1","2.2 145",2868,1301,"edmunds.com et iseecars.com (2991 lb chez cars.com), Cobalt berline de base 2005 (2824 lb pour le LS chez les memes)",I+"2005-chevrolet-cobalt-specs"),
(F,"Sonic","Gamma II","1","1.4 Turbo 140",2806,1273,"jdpower.com et cars.com, Sonic LTZ berline 1.4 Turbo 2015","https://www.jdpower.com/cars/2015/chevrolet/sonic/sedan-4d-ltz-i4-turbo/specs"),
(F,"Impala","10e gén.","1","2.5 199",3679,1669,"autopadre.com, jdpower.com et truecar.com (3800 lb chez iseecars.com), Impala LS 2014",AP+"chevrolet-impala/2014-ls-15605"),
(F,"Impala","10e gén.","1","3.6 V6 309",3785,1717,"autopadre.com et autobytel.com (3800 lb chez iseecars.com), Impala V6 2014","https://autobytel.com/chevrolet/impala/2014"),
(F,"Avalanche","GMT800 / GMT900","1","5.3 V8 299",5250,2381,"autopadre.com et cars.com (5400 lb chez edmunds.com et iseecars.com), Avalanche 1500 2002, 2 roues motrices (285 hp annonces en 2002)",CC+"chevrolet-avalanche-2002/specs"),
(F,"Avalanche","GMT800 / GMT900","1","8.1 V8 345",6175,2801,"autopadre.com et cars.com (6353 lb chez iseecars.com), Avalanche 2500 2002, 2 roues motrices",CC+"chevrolet-avalanche-2002/specs/6891/"),
(F,"S-10","S-10 II","1","2.2 120",3040,1379,"autopadre.com et cars.com (3016 lb chez iseecars.com, moteur non precise), S-10 cabine simple 2002",CC+"chevrolet-s_10-2002/specs/4204"),
(F,"Astro","M-body","1","4.3 V6 193",4323,1961,"kbb.com (4323 lb) et autopadre.com (4324 lb), Astro Passenger 2002, 2 roues motrices (version tolee plus legere)",AP+"chevrolet-astro/2002-passenger-lt-17383"),
(F,"Colorado","GMT700","2","2.5 203",3960,1796,"autopadre.com, iseecars.com et cars.com, Colorado Base cabine allongee 2015, 2 roues motrices",I+"2015-chevrolet-colorado-specs"),
(F,"Colorado","GMT700","2","3.6 V6 312",4230,1919,"iseecars.com (4230 lb) et cars.com (4240 lb), Colorado LT double cabine benne longue V6 2015, 2 roues motrices",CC+"chevrolet-colorado-2015/specs/368610/"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l467"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
