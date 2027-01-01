LOT="Lot 464 (1er janv. 2027) : Ford USA, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
F="Ford USA"; CC="https://www.cars.com/research/"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(F,"Taurus","1996","1","3.0 V6 147",3355,1522,_i+", Taurus SE berline 2002, V6 Vulcan, traction (LX a 3326 lb chez autopadre.com seul)",I+"2002-ford-taurus-specs"),
(F,"Taurus","1996","1","3.0 V6 Duratec 203",3408,1546,_i+", Taurus SEL berline 2002, V6 Duratec, traction",I+"2002-ford-taurus-specs"),
(F,"Explorer","U152","1","4.0 V6 213",4440,2014,_i+", Explorer 2006 V6, 2 roues motrices (annee modele 2002 plus legere mais catalogues en desaccord : XLS 4094 et 4164 lb)",I+"2006-ford-explorer-specs"),
(F,"Explorer","U152","1","4.6 V8 296",4531,2055,"iseecars.com (2006) et cars.com (2007), Explorer XLT V8, 2 roues motrices",I+"2006-ford-explorer-specs"),
(F,"Explorer Sport Trac","Sport Trac","1","4.6 V8 296",4618,2095,"iseecars.com et cars.com, Explorer Sport Trac V8 2007, 2 roues motrices",CC+"ford-explorer_sport_trac-2007/specs/281772/"),
(F,"Freestar","Windstar","2","3.9 V6 196",4275,1939,_i+", Freestar S 2004 (4263 lb en 2005 chez autopadre.com)",I+"2004-ford-freestar-specs"),
(F,"Freestar","Windstar","2","4.2 V6 204",4364,1979,_i+", Freestar SEL 2005 (en 2004 les deux catalogues donnent 4275 lb pour tous les moteurs, non retenu)",I+"2005-ford-freestar-specs"),
(F,"Excursion","Excursion","1","5.4 V8 259",6650,3016,_i+", Excursion 2002 5.4 V8, 2 roues motrices",I+"2002-ford-excursion-specs"),
(F,"Excursion","Excursion","1","6.8 V10 314",7190,3261,_i+", Excursion Limited 2002, V10, 4 roues motrices",I+"2002-ford-excursion-specs"),
(F,"Expedition","U553","1","Platinum 3.5 EcoBoost 406",5443,2469,_i+", Expedition Platinum 2018, 2 roues motrices (meme poids pour toutes les finitions)",I+"2018-ford-expedition-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l464"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
