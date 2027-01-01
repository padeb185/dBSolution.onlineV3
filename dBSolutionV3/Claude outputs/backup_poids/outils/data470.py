LOT="Lot 470 (1er janv. 2027) : Dodge, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
F="Dodge"; CC="https://www.cars.com/research/"; AP="https://www.autopadre.com/vehicle-weight/"; CH="https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/2006Charger_specs.pdf"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(F,"Neon","PL","2","R/T 2.0 152",2651,1202,"autopadre.com et cars.com (2712 lb chez edmunds.com et iseecars.com), Neon R/T 2003",CC+"dodge-neon-2003/specs/101019"),
(F,"Charger","LX","1","3.5 V6 254",3820,1733,"CONSTRUCTEUR:fiche technique Dodge Charger 2006 (Chrysler media), SE et SXT 3.5, poids annonce comme estime (3685 lb chez cars.com)",CH),
(F,"Charger","LX","1","R/T 5.7 V8 345",4100,1860,"CONSTRUCTEUR:fiche technique Dodge Charger 2006 (Chrysler media), R/T 5.7 340 hp, poids annonce comme estime (3995 lb chez cars.com, 4031 lb chez edmunds.com et autoblog.com)",CH),
(F,"Challenger","LC","1","3.5 V6 254",3623,1643,"cars.com et jdpower.com (3720 lb chez iseecars.com, 3819 lb chez edmunds.com ; 3720 lb chez cars.com pour 2010), Challenger SE 2009",CC+"dodge-challenger-2009/specs"),
(F,"Journey","JC","1","3.5 V6 239",3897,1768,"autopadre.com et cars.com (4001 lb chez edmunds.com et cars.com pour 2010), Journey SXT 2009, traction",CC+"dodge-journey-2009/specs/295771"),
(F,"Grand Caravan","RT","1","3.3 V6 177",4217,1913,"autopadre.com et cars.com (4321 lb chez edmunds.com, iseecars.com et kbb.com), Grand Caravan SE 2008",CC+"dodge-grand_caravan-2008/specs/291514"),
(F,"Grand Caravan","RT","1","3.8 V6 200",4378,1986,"autopadre.com et cars.com (4483 lb chez edmunds.com, iseecars.com et kbb.com), Grand Caravan SXT 2008",CC+"dodge-grand_caravan-2008/specs/291515"),
(F,"Stratus","JA / JR","1","2.0 134",2940,1334,"cars.com, edmunds.com et iseecars.com, Stratus SE 2000",CC+"dodge-stratus-2000/specs/4991"),
(F,"Stratus","JA / JR","1","2.5 V6 170",3058,1387,"cars.com, edmunds.com et iseecars.com (3169 lb chez kbb.com), Stratus ES 2000",CC+"dodge-stratus-2000/specs/4992/"),
(F,"Dakota","AN / ND","1","3.9 V6 177",3626,1645,"truecar.com et cars.com (3645 lb chez iseecars.com), Dakota Club Cab SLT 2002, 2 roues motrices","https://www.truecar.com/dodge/dakota/2002/slt-club-cab-regular-bed-2wd/specs/"),
(F,"Charger","LB","1","Daytona R/T 462",5698,2585,"cars.com et cargurus.com (5838 lb sur la fiche technique preliminaire Dodge), Charger Daytona R/T 2024, 4 roues motrices",CC+"dodge-charger_daytona-2024/specs"),
(F,"Charger","LB","1","Daytona Scat Pack 680",5767,2616,"cars.com et edmunds.com (5747 lb chez cargurus.com, 5838 lb chez iseecars.com et sur la fiche technique preliminaire Dodge), Charger Daytona Scat Pack 2024, 4 roues motrices",CC+"dodge-charger_daytona-2024/specs/464975"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l470"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
