LOT="Lot 453 (1er janv. 2027) : Chevrolet et Buick, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, catalogues et version, url
("Chevrolet","Cruze","J400","1","1.4 Turbo 155",2835,1286,_i+", Cruze berline 2017 LS, boite manuelle",I+"2017-chevrolet-cruze-specs"),
("Chevrolet","Malibu","9e gén.","1","2.0 Turbo 253",3388,1537,_i+", Malibu 2016 Premier",I+"2016-chevrolet-malibu-specs"),
("Chevrolet","Spark","M400","1","1.4 99",2266,1028,_i+" (LS manuelle a 2246 lb chez iseecars.com seul), Spark 2016 LT, boite manuelle",I+"2016-chevrolet-spark-specs"),
("Chevrolet","Volt","Voltec","2","Volt 151",3543,1607,_i+", Volt 2016 LT",I+"2016-chevrolet-volt-specs"),
("Chevrolet","Blazer","C1XX","B","2.5 196",3782,1715,_i+", Blazer 2019 L, traction",I+"2019-chevrolet-blazer-specs"),
("Chevrolet","Blazer","C1XX","B","2.0 Turbo 233",3920,1778,_i+", Blazer 2020 2LT, traction",I+"2020-chevrolet-blazer-specs"),
("Buick","Envision","D2XX","1","2.5 199",3755,1703,_i+", Envision 2017 de base, traction",I+"2017-buick-envision-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="%s_%02d_l453"%(b.lower(),i)
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
