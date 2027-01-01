LOT="Lot 454 (1er janv. 2027) : Chevrolet, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, catalogues et version, url
("Chevrolet","Trax","GB","2","1.2 Turbo 139",2983,1353,_i+", Trax 2025 LS",I+"2025-chevrolet-trax-specs"),
("Chevrolet","SS","VF","1","6.2 V8 421",3975,1803,_i+", SS 2015",I+"2015-chevrolet-ss-specs"),
("Chevrolet","Cavalier","J-body III","1","2.2 Ecotec 142",2676,1214,_i+" (coupe a 2617 lb), Cavalier berline 2003 de base",I+"2003-chevrolet-cavalier-specs"),
("Chevrolet","Traverse","C1XX","2","2.5 Turbo 333",4504,2043,_i+", Traverse 2025 LT, traction",I+"2025-chevrolet-traverse-specs"),
("Chevrolet","Equinox","D2UX","1","1.5 Turbo 177",3428,1555,_i+", Equinox 2025 LT, traction",I+"2025-chevrolet-equinox-specs"),
("Chevrolet","Blazer EV","BEV3","B","RWD 345",5591,2536,_i+", Blazer EV 2024 RS, propulsion",I+"2024-chevrolet-blazer_ev-specs"),
("Chevrolet","Blazer EV","BEV3","B","AWD 293",5337,2421,_i+", Blazer EV 2024 LT, 4 roues motrices",I+"2024-chevrolet-blazer_ev-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="%s_%02d_l454"%(b.lower(),i)
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
