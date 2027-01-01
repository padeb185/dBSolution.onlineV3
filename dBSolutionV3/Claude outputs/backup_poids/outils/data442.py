LOT="Lot 442 (1er janv. 2027) : Pontiac, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("Grand Prix","W-body 1997","1","3.1 V6 162",3384,1535,_i+", Grand Prix 2002 SE berline",I+"2002-pontiac-grand_prix-specs"),
("Grand Prix","W-body 1997","1","3.8 V6 198",3429,1555,_i+", Grand Prix 2002 GT coupe",I+"2002-pontiac-grand_prix-specs"),
("Grand Prix","W-body 1997","1","GTP 3.8 V6 Supercharged 243",3494,1585,_i+" (3495 lb chez autopadre.com), Grand Prix 2002 GTP coupe",I+"2002-pontiac-grand_prix-specs"),
("Grand Prix","W-body 2004","1","3.8 V6 203",3477,1577,_i+", Grand Prix 2005 de base",I+"2005-pontiac-grand_prix-specs"),
("Grand Prix","W-body 2004","1","GTP 3.8 V6 Supercharged 264",3583,1625,_i+", Grand Prix 2005 GTP",I+"2005-pontiac-grand_prix-specs"),
("Grand Prix","W-body 2004","1","GXP 5.3 V8 307",3600,1633,_i+", Grand Prix 2005 GXP",I+"2005-pontiac-grand_prix-specs"),
("GTO","Monaro","1","6.0 V8 406",3725,1690,_i+", GTO 2005",I+"2005-pontiac-gto-specs"),
("Firebird","F-body 1993","1","3.8 V6 203",3319,1505,_i+" (3327 lb chez iseecars.com), Firebird 2002 coupe de base",I+"2002-pontiac-firebird-specs"),
("G6","Epsilon","1","2.4 167",3305,1499,_i+", G6 2008 berline de base",I+"2008-pontiac-g6-specs"),
("G6","Epsilon","1","3.5 V6 204",3415,1549,_i+", G6 2006 GT coupe",I+"2006-pontiac-g6-specs"),
("G6","Epsilon","1","3.9 V6 230",3525,1599,_i+", G6 2006 GTP coupe",I+"2006-pontiac-g6-specs"),
("G6","Epsilon","1","GXP 3.6 V6 256",3487,1582,_i+", G6 2008 GXP coupe",I+"2008-pontiac-g6-specs"),
("Solstice","Kappa","1","2.4 179",2860,1297,_i+", Solstice 2007",I+"2007-pontiac-solstice-specs"),
("Solstice","Kappa","1","GXP 2.0 Turbo 264",2976,1350,_i+", Solstice 2007 GXP",I+"2007-pontiac-solstice-specs"),
("Bonneville","G-body","1","3.8 V6 208",3633,1648,_i+", Bonneville 2002 SE",I+"2002-pontiac-bonneville-specs"),
("Bonneville","G-body","1","SSEi 3.8 V6 Supercharged 243",3716,1686,_i+", Bonneville 2002 SSEi",I+"2002-pontiac-bonneville-specs"),
("Bonneville","G-body","1","GXP 4.6 V8 279",3790,1719,_i+", Bonneville 2004 GXP",I+"2004-pontiac-bonneville-specs"),
("Vibe","E130","1","1.8 132",2700,1225,_i+", Vibe 2003, traction",I+"2003-pontiac-vibe-specs"),
("Vibe","E130","1","GT 1.8 182",2780,1261,_i+", Vibe 2003 GT",I+"2003-pontiac-vibe-specs"),
("Vibe","E140","1","1.8 134",2856,1295,_i+", Vibe 2009 1.8, traction",I+"2009-pontiac-vibe-specs"),
("Vibe","E140","1","2.4 160",3075,1395,_i+", Vibe 2009 GT, traction",I+"2009-pontiac-vibe-specs"),
]
S=[];V={"Pontiac":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="pontiac_%02d_l442"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Pontiac"].append((m,g,p,v,kg,k))
