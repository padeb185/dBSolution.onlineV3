LOT="Lot 452 (1er janv. 2027) : Buick, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, catalogues et version, url
("Buick","Encore","Gamma II","1","1.4 Turbo 140",3190,1447,_i+", Encore 2013 de base, traction",I+"2013-buick-encore-specs"),
("Buick","Encore","Gamma II","1","1.4 Turbo 155",3237,1468,_i+" (meme poids pour toutes les versions a traction, puissance non precisee), Encore 2017",I+"2017-buick-encore-specs"),
("Buick","Envision","D2XX","1","2.0 Turbo 256",4047,1836,_i+", Envision 2016 Premium I, 4 roues motrices (seule transmission listee)",I+"2016-buick-envision-specs"),
("Buick","Envision","E2","1","2.0 Turbo 231",3692,1675,_i+", Envision 2021 Preferred, traction",I+"2021-buick-envision-specs"),
("Buick","Envista","GEM","E","1.2 Turbo 139",3030,1374,_i+", Envista 2024 Preferred",I+"2024-buick-envista-specs"),
("Buick","LeSabre","H-body","2","3.8 V6 208",3567,1618,_i+", LeSabre 2002 Custom",I+"2002-buick-lesabre-specs"),
("Buick","Terraza","U-body","2","3.5 V6 203",4470,2028,_i+", Terraza 2005 CX, traction",I+"2005-buick-terraza-specs"),
("Buick","Cascada","Delta II","C","1.6 Turbo 203",3979,1805,_i+", Cascada 2016",I+"2016-buick-cascada-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="%s_%02d_l452"%(b.lower(),i)
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
