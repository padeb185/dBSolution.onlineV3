LOT="Lot 446 (1er janv. 2027) : Lincoln, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("Navigator","U326","1","5.4 V8 304",5872,2663,_i+", Navigator 2007, propulsion",I+"2007-lincoln-navigator-specs"),
("Zephyr (nouvelle génération)","CD533","1","MKZ 2.0 EcoBoost 243",3719,1687,_i+", MKZ 2013 de base, traction",I+"2013-lincoln-mkz-specs"),
("MKC","MKC","1","2.0 EcoBoost 248",3791,1720,_i+", MKC 2015 de base, traction",I+"2015-lincoln-mkc-specs"),
("Continental","D544","1","3.7 V6 309",4224,1916,_i+", Continental 2017 Select, traction",I+"2017-lincoln-continental-specs"),
("Aviator","U611","1","3.0 V6 EcoBoost 406",4764,2161,_i+" (4774 lb chez autopadre.com), Aviator 2020 Standard, propulsion",I+"2020-lincoln-aviator-specs"),
]
S=[];V={"Lincoln":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="lincoln_%02d_l446"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Lincoln"].append((m,g,p,v,kg,k))
