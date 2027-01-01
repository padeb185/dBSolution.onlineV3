LOT="Lot 438 (1er janv. 2027) : Toyota USA, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("Avalon","XX20","1","3.0 V6 213",3417,1550,_i+", Avalon 2002 XL",I+"2002-toyota-avalon-specs"),
("Avalon","XX30","1","3.5 V6 284",3490,1583,_i+", Avalon 2005 XL",I+"2005-toyota-avalon-specs"),
("Avalon","XX30","1","3.5 V6 272",3490,1583,_i+", Avalon 2006 XL",I+"2006-toyota-avalon-specs"),
("Tundra","Tundra I","1","4.0 V6 239",3935,1785,_i+", Tundra 2005 cabine simple, 2 roues motrices",I+"2005-toyota-tundra-specs"),
("Tundra","Tundra II","1","4.0 V6 239",4610,2091,_i+", Tundra 2007 cabine simple, 2 roues motrices",I+"2007-toyota-tundra-specs"),
("Sequoia","Sequoia I","1","4.7 V8 243",5070,2300,_i+", Sequoia 2002 SR5, 2 roues motrices",I+"2002-toyota-sequoia-specs"),
("Sequoia","Sequoia II","1","4.7 V8 280",5680,2576,_i+", Sequoia 2008 SR5, 2 roues motrices",I+"2008-toyota-sequoia-specs"),
("Sequoia","Sequoia II","1","4.6 V8 314",5680,2576,_i+", Sequoia 2010 SR5, 2 roues motrices",I+"2010-toyota-sequoia-specs"),
("Solara","XV30","1","2.4 156",3175,1440,_i+", Camry Solara 2004 SE coupe",I+"2004-toyota-camry_solara-specs"),
("Solara","XV30","1","3.3 V6 228",3439,1560,_i+", Camry Solara 2004 SLE V6 coupe",I+"2004-toyota-camry_solara-specs"),
("Matrix","E130","1","1.8 132",2679,1215,_i+", Matrix 2003 de base, traction",I+"2003-toyota-matrix-specs"),
("Matrix","E130","1","XRS 1.8 182",2800,1270,_i+", Matrix 2003 XRS",I+"2003-toyota-matrix-specs"),
("FJ Cruiser","FJ Cruiser","1","4.0 V6 242",4050,1837,_i+", FJ Cruiser 2007, 2 roues motrices",I+"2007-toyota-fj_cruiser-specs"),
("Venza","AV10","1","3.5 V6 272",3870,1755,_i+", Venza 2009 V6, traction",I+"2009-toyota-venza-specs"),
]
S=[];V={"Toyota USA":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="toyota_usa_%02d_l438"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Toyota USA"].append((m,g,p,v,kg,k))
