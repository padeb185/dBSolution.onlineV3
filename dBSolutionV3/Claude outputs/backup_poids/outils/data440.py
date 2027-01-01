LOT="Lot 440 (1er janv. 2027) : Ford USA, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("Expedition","UN93","1","4.6 V8 218",4891,2219,_i+", Expedition 2002 Eddie Bauer, 2 roues motrices",I+"2002-ford-expedition-specs"),
("Expedition","UN93","1","5.4 V8 264",5468,2480,_i+", Expedition 2002 Eddie Bauer, 4 roues motrices (moteur precise par autopadre.com seulement)",I+"2002-ford-expedition-specs"),
("Expedition","U222","1","5.4 V8 3V 304",5352,2428,_i+", Expedition 2005 XLS, 2 roues motrices",I+"2005-ford-expedition-specs"),
("Expedition","U324","1","5.4 V8 314",5573,2528,_i+" (5578 lb chez iseecars.com), Expedition 2007 XLT, 2 roues motrices",I+"2007-ford-expedition-specs"),
("Expedition","U324","1","3.5 EcoBoost 370",5600,2540,_i+", Expedition 2015 XLT, 2 roues motrices",I+"2015-ford-expedition-specs"),
("Thunderbird","DEW98","1","3.9 V8 284",3775,1712,_i+", Thunderbird 2003 Deluxe",I+"2003-ford-thunderbird-specs"),
("Crown Victoria","Panther","2","4.6 V8 203",3942,1788,_i+", Crown Victoria 2002 de base",I+"2002-ford-crown_victoria-specs"),
("Five Hundred","D3","1","3.0 V6 206",3643,1652,_i+", Five Hundred 2005 SEL, traction",I+"2005-ford-five_hundred-specs"),
("Flex","D4","1","3.5 V6 266",4498,2040,_i+", Flex 2009 SE, traction",I+"2009-ford-flex-specs"),
("Freestyle","D3","1","3.0 V6 206",3959,1796,_i+", Freestyle 2005 SE, traction",I+"2005-ford-freestyle-specs"),
]
S=[];V={"Ford USA":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="ford_usa_%02d_l440"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Ford USA"].append((m,g,p,v,kg,k))
