LOT="Lot 455 (1er janv. 2027) : Pontiac et Chevrolet, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, catalogues et version, url
("Pontiac","GTO","Monaro","1","5.7 V8 355",3725,1690,_i+", GTO 2004",I+"2004-pontiac-gto-specs"),
("Pontiac","Grand Am","N-body 1999","1","2.2 Ecotec 142",3116,1413,_i+" (coupe a 3066 lb), Grand Am berline 2002 de base",I+"2002-pontiac-grand_am-specs"),
("Pontiac","Sunfire","J-body","1","2.2 122",2644,1199,_i+" (coupe a 2606 lb), Sunfire berline 2002 de base",I+"2002-pontiac-sunfire-specs"),
("Pontiac","Aztek","U-body","1","3.4 V6 188",3779,1714,_i+", Aztek 2003, traction",I+"2003-pontiac-aztek-specs"),
("Pontiac","Torrent","Theta","1","3.4 V6 188",3660,1660,_i+", Torrent 2006, traction",I+"2006-pontiac-torrent-specs"),
("Pontiac","G8","Zeta","1","3.6 V6 260",3885,1762,_i+", G8 2008 de base",I+"2008-pontiac-g8-specs"),
("Pontiac","G8","Zeta","1","GT 6.0 V8 366",3995,1812,_i+", G8 2008 GT",I+"2008-pontiac-g8-specs"),
("Chevrolet","Blazer EV","BEV3","B","SS 624",5730,2599,_i+", Blazer EV 2025 SS, 4 roues motrices",I+"2025-chevrolet-blazer_ev-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="%s_%02d_l455"%(b.lower(),i)
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
