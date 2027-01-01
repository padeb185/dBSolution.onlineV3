LOT="Lot 441 (1er janv. 2027) : Chevrolet, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("Cobalt","Delta","1","2.4 174",2815,1277,_i+", Cobalt 2008 Sport coupe",I+"2008-chevrolet-cobalt-specs"),
("Cobalt","Delta","1","SS 2.0 Compresseur 208",2991,1357,_i+", Cobalt 2006 SS coupe 2.0 compresseur",I+"2006-chevrolet-cobalt-specs"),
("Cobalt","Delta","1","SS 2.0 Turbo 264",2975,1349,_i+", Cobalt 2008 SS coupe",I+"2008-chevrolet-cobalt-specs"),
("HHR","Delta","1","2.2 145",3155,1431,_i+", HHR 2006 LS",I+"2006-chevrolet-hhr-specs"),
("HHR","Delta","1","SS 2.0 Turbo 264",3280,1488,_i+", HHR 2008 SS",I+"2008-chevrolet-hhr-specs"),
("Equinox","D2XX","1","1.5 Turbo 172",3274,1485,_i+", Equinox 2018 L et LS, traction",I+"2018-chevrolet-equinox-specs"),
("Equinox","D2XX","1","2.0 Turbo 256",3448,1564,_i+", Equinox 2018 LT 2.0T, traction (moteur precise par autopadre.com seulement)",I+"2018-chevrolet-equinox-specs"),
("Equinox","D2XX","1","1.6 Diesel 139",3485,1581,_i+", Equinox 2018 LT diesel, traction (moteur precise par autopadre.com seulement)",I+"2018-chevrolet-equinox-specs"),
("Monte Carlo","Monte Carlo V-VI","1","3.4 V6 182",3340,1515,_i+", Monte Carlo 2002 LS",I+"2002-chevrolet-monte_carlo-specs"),
("Monte Carlo","Monte Carlo V-VI","1","3.8 V6 203",3395,1540,_i+", Monte Carlo 2002 SS",I+"2002-chevrolet-monte_carlo-specs"),
("Monte Carlo","Monte Carlo V-VI","1","SS 3.8 V6 Compresseur 243",3522,1598,_i+", Monte Carlo 2004 SS Supercharged",I+"2004-chevrolet-monte_carlo-specs"),
("Camaro","5e gén.","1","3.6 V6 309",3780,1715,_i+", Camaro 2010 LS coupe",I+"2010-chevrolet-camaro-specs"),
("Sonic","Gamma II","1","1.8 140",2690,1220,_i+", Sonic 2012 LS 5 portes",I+"2012-chevrolet-sonic-specs"),
]
S=[];V={"Chevrolet":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="chevrolet_%02d_l441"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Chevrolet"].append((m,g,p,v,kg,k))
