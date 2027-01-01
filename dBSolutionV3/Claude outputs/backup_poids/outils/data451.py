LOT="Lot 451 (1er janv. 2027) : Chrysler, Mercury et Rivian, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, catalogues et version, url
("Chrysler","Town & Country","RT","T","3.6 V6 287",4652,2110,_i+" (meme poids pour toutes les versions), Town & Country 2011",I+"2011-chrysler-town_and_country-specs"),
("Chrysler","200","UF","1","3.6 V6 299",3795,1721,_i+", 200 S 2015, 4 roues motrices",I+"2015-chrysler-200-specs"),
("Chrysler","300","LD","1","SRT8 6.4 V8 476",4365,1980,_i+", 300 SRT8 2012, propulsion",I+"2012-chrysler-300-specs"),
("Mercury","Sable","Sable","2","3.0 V6 Duratec 203",3313,1503,_i+", Sable berline 2003 LS Premium",I+"2003-mercury-sable-specs"),
("Rivian","R1T","R1T Gen 1","1","Quad-Motor Large 847",7148,3242,_i+" (meme poids pour toutes les versions), R1T 2023 Adventure Quad-Motor",I+"2023-rivian-r1t-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="%s_%02d_l451"%(b.lower(),i)
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
