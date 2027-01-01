LOT="Lot 456 (1er janv. 2027) : Jeep, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, catalogues et version, url
("Jeep","Wrangler","TJ","1","2.4 152",3235,1467,_i+", Wrangler 2003 SE",I+"2003-jeep-wrangler-specs"),
("Jeep","Wrangler","TJ","1","4.0 I6 193",3407,1545,_i+", Wrangler 2003 X",I+"2003-jeep-wrangler-specs"),
("Jeep","Commander","XK","1","3.7 V6 213",4581,2078,_i+", Commander 2006 de base, propulsion",I+"2006-jeep-commander-specs"),
("Jeep","Commander","XK","1","5.7 V8 362",5065,2297,_i+", Commander 2009 Overland, propulsion",I+"2009-jeep-commander-specs"),
("Jeep","Grand Cherokee","WL","2","3.6 V6 297",4238,1922,_i+", Grand Cherokee 2025 Laredo, propulsion",I+"2025-jeep-grand_cherokee-specs"),
("Jeep","Grand Wagoneer","WS","1","3.0 Hurricane HO 517",6412,2908,_i+" (version de base a 6340 lb chez iseecars.com seul), Grand Wagoneer 2024 Obsidian, 4 roues motrices",I+"2024-jeep-grand_wagoneer-specs"),
("Jeep","Wagoneer S","KM","1","AWD 608",5667,2571,"iseecars.com et arenaev.com, Wagoneer S 2024 Launch Edition, 4 roues motrices",I+"2024-jeep-wagoneer_s-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="%s_%02d_l456"%(b.lower(),i)
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
