LOT="Lot 448 (1er janv. 2027) : GMC, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("Acadia","Lambda","1","3.6 V6 279",4722,2142,_i+", Acadia 2007 SLE, traction",I+"2007-gmc-acadia-specs"),
("Acadia","Lambda","1","3.6 V6 292",4720,2141,_i+" (4722 lb chez autopadre.com), Acadia 2009 SLE, traction",I+"2009-gmc-acadia-specs"),
("Acadia","C1XX","1","2.5 196",3956,1794,_i+" (meme poids pour toutes les versions), Acadia 2017 SL, traction",I+"2017-gmc-acadia-specs"),
("Acadia","C1XX","1","2.0 Turbo 233",4031,1828,_i+", Acadia 2020 SLT, traction",I+"2020-gmc-acadia-specs"),
("Terrain","Theta","1","2.4 185",3853,1748,_i+", Terrain 2013 SLE, traction",I+"2013-gmc-terrain-specs"),
("Terrain","D2XX","1","1.5 Turbo 172",3449,1564,_i+", Terrain 2018 SL, traction",I+"2018-gmc-terrain-specs"),
("Terrain","D2XX","1","2.0 Turbo 256",3635,1649,_i+", Terrain 2018 Denali, traction",I+"2018-gmc-terrain-specs"),
("Terrain","D2XX","1","1.6 Diesel 139",3632,1647,_i+", Terrain 2018 SLE Diesel, traction",I+"2018-gmc-terrain-specs"),
("Yukon","K2XL","1","5.3 V8 360",5308,2408,_i+", Yukon 2015 SLE, propulsion",I+"2015-gmc-yukon-specs"),
]
S=[];V={"GMC":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="gmc_%02d_l448"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["GMC"].append((m,g,p,v,kg,k))
