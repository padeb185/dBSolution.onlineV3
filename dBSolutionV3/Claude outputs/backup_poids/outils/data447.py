LOT="Lot 447 (1er janv. 2027) : Mercury, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("Grand Marquis","Panther","2","4.6 V8 227",3957,1795,_i+", Grand Marquis 2003 GS",I+"2003-mercury-grand_marquis-specs"),
("Milan","CD3","1","2.3 162",3117,1414,_i+", Milan 2006 4 cylindres, traction",I+"2006-mercury-milan-specs"),
("Milan","CD3","1","3.0 V6 224",3303,1498,_i+", Milan 2006 V6, traction",I+"2006-mercury-milan-specs"),
("Milan","CD3","1","2.5 177",3308,1500,_i+", Milan 2010 4 cylindres de base, traction",I+"2010-mercury-milan-specs"),
("Mariner","Mariner","1","2.3 155",3282,1489,_i+" (3285 lb chez iseecars.com), Mariner 2006 de base, traction",I+"2006-mercury-mariner-specs"),
("Mariner","Mariner","1","3.0 V6 203",3322,1507,_i+" (3328 lb chez iseecars.com), Mariner 2006 Luxury, traction",I+"2006-mercury-mariner-specs"),
("Montego","D3","1","3.0 V6 206",3680,1669,_i+", Montego 2005 Luxury, traction",I+"2005-mercury-montego-specs"),
]
S=[];V={"Mercury":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="mercury_%02d_l447"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Mercury"].append((m,g,p,v,kg,k))
