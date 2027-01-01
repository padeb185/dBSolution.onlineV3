LOT="Lot 466 (1er janv. 2027) : Ford USA, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
F="Ford USA"; CC="https://www.cars.com/research/"; ED="https://www.edmunds.com/ford/"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(F,"F-150","PN96","1","SVT Lightning 5.4 V8 Compresseur 385",4670,2118,"iseecars.com et cars.com, F-150 SVT Lightning 2002, 2 roues motrices",CC+"ford-f_150-2002/specs/10328"),
(F,"F-150","P552","1","Raptor 3.5 EcoBoost 456",5525,2506,"edmunds.com et f150hub.com, F-150 Raptor SuperCab 2017, 4 roues motrices",ED+"f-150/2017/st-401665717/features-specs"),
(F,"Thunderbird","DEW98","1","3.9 V8 256",3775,1712,"edmunds.com, kbb.com, cars.com et iseecars.com (3863 lb chez autopadre.com), Thunderbird 2002","https://www.kbb.com/ford/thunderbird/2002/specs"),
(F,"Crown Victoria","Panther","2","4.6 V8 227",3942,1788,"cars.com et autoblog.com (4057 lb chez iseecars.com et kbb.com), Crown Victoria Standard 2003",CC+"ford-crown_victoria-2003/specs"),
(F,"Escort","NA","2","ZX2 2.0 132",2464,1118,"edmunds.com, kbb.com et iseecars.com (2478 lb chez cars.com), ZX2 coupe 2002","https://www.kbb.com/ford/zx2/2002/specs"),
(F,"Mustang","S197","1","GT 4.6 V8 319",3534,1603,"cars.com, jdpower.com et lmr.com, Mustang GT coupe 2010 (3401 lb chez edmunds.com et iseecars.com, poids du coupe V6 selon lmr.com, non retenu)",CC+"ford-mustang-2010/specs/309018"),
(F,"Escape","ZA / ZB","1","3.0 V6 203",3247,1473,"edmunds.com et iseecars.com (3330 lb chez cars.com et autopadre.com), Escape XLT V6 2002, traction",I+"2002-ford-escape-specs"),
(F,"Windstar","Windstar","1","3.8 V6 203",4017,1822,"autopadre.com, kbb.com et truecar.com (4058 lb chez edmunds.com et iseecars.com), Windstar LX 2002","https://www.autopadre.com/vehicle-weight/ford-windstar/2002-lx-23940"),
(F,"Expedition","U222","1","4.6 V8 235",5267,2389,"ford-trucks.com, edmunds.com et iseecars.com (5296 lb chez cars.com et autopadre.com), Expedition 2003, 2 roues motrices","https://www.ford-trucks.com/?p=2372"),
(F,"Expedition","U222","1","5.4 V8 264",5416,2457,"ford-trucks.com et edmunds.com, Expedition 2003, 2 roues motrices","https://www.ford-trucks.com/?p=2372"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l466"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
