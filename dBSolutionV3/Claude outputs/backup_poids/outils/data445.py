LOT="Lot 445 (1er janv. 2027) : Buick, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("LaCrosse","W-body","1","3.8 V6 203",3495,1585,_i+", LaCrosse 2008 CX",I+"2008-buick-lacrosse-specs"),
("LaCrosse","W-body","1","3.6 V6 243",3568,1618,_i+", LaCrosse 2008 CXS",I+"2008-buick-lacrosse-specs"),
("LaCrosse","W-body","1","Super 5.3 V8 304",3770,1710,_i+", LaCrosse 2008 Super",I+"2008-buick-lacrosse-specs"),
("LaCrosse","Epsilon II","1","2.4 eAssist 185",3829,1737,_i+" (3835 lb chez iseecars.com), LaCrosse 2012 de base",I+"2012-buick-lacrosse-specs"),
("LaCrosse","Epsilon II","1","3.6 V6 308",4045,1835,_i+", LaCrosse 2012 Touring, traction",I+"2012-buick-lacrosse-specs"),
("LaCrosse","P2XX","1","2.5 eAssist 197",3490,1583,_i+", LaCrosse 2018 de base",I+"2018-buick-lacrosse-specs"),
("Lucerne","G-body","2","3.8 V6 200",3764,1707,_i+", Lucerne 2006 CX",I+"2006-buick-lucerne-specs"),
("Lucerne","G-body","2","3.9 V6 230",3764,1707,_i+", Lucerne 2009 CX",I+"2009-buick-lucerne-specs"),
("Lucerne","G-body","2","4.6 V8 279",3969,1800,_i+", Lucerne 2006 CXL V8",I+"2006-buick-lucerne-specs"),
("Enclave","Lambda","1","3.6 V6 279",4780,2168,_i+", Enclave 2008 CX, traction",I+"2008-buick-enclave-specs"),
("Enclave","C1XX","1","3.6 V6 314",4359,1977,_i+", Enclave 2018 de base, traction",I+"2018-buick-enclave-specs"),
("Regal","W-body","1","3.8 V6 198",3438,1559,_i+", Regal 2002 LS",I+"2002-buick-regal-specs"),
("Regal","W-body","1","GS 3.8 V6 Supercharged 243",3543,1607,_i+", Regal 2002 GS",I+"2002-buick-regal-specs"),
("Regal","Epsilon II","1","2.4 185",3600,1633,_i+", Regal 2012 de base",I+"2012-buick-regal-specs"),
("Regal","Epsilon II","1","Turbo 2.0 223",3671,1665,_i+", Regal 2012 Premium 1 Turbo",I+"2012-buick-regal-specs"),
("Park Avenue","C-body","2","3.8 V6 208",3788,1718,_i+", Park Avenue 2002 de base",I+"2002-buick-park_avenue-specs"),
("Park Avenue","C-body","2","Ultra 3.8 V6 Supercharged 243",3884,1762,_i+", Park Avenue 2002 Ultra",I+"2002-buick-park_avenue-specs"),
("Rainier","GMT360","1","4.2 I6 279",4442,2015,_i+", Rainier 2004 CXL, propulsion (moteur precise par autopadre.com seulement)",I+"2004-buick-rainier-specs"),
("Rendezvous","U-body","1","3.4 V6 188",4024,1825,_i+", Rendezvous 2002 CX, traction",I+"2002-buick-rendezvous-specs"),
]
S=[];V={"Buick":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="buick_%02d_l445"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Buick"].append((m,g,p,v,kg,k))
