LOT="Lot 439 (1er janv. 2027) : Ford USA, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("Mustang","SN95","1","3.8 V6 193",3066,1391,_i+", Mustang 2002 coupe de base",I+"2002-ford-mustang-specs"),
("Mustang","SN95","1","GT 4.6 V8 264",3241,1470,_i+", Mustang 2002 GT coupe",I+"2002-ford-mustang-specs"),
("Mustang","S197","1","4.0 V6 213",3300,1497,_i+", Mustang 2005 V6 coupe",I+"2005-ford-mustang-specs"),
("Mustang","S197","1","GT 4.6 V8 304",3450,1565,_i+", Mustang 2005 GT coupe",I+"2005-ford-mustang-specs"),
("Mustang","S197","1","3.7 V6 309",3501,1588,_i+", Mustang 2013 V6 coupe",I+"2013-ford-mustang-specs"),
("Mustang","S197","1","GT 5.0 V8 426",3618,1641,_i+", Mustang 2013 GT coupe",I+"2013-ford-mustang-specs"),
("Fusion","CD3","1","2.5 177",3285,1490,_i+", Fusion 2010 S",I+"2010-ford-fusion-specs"),
("Fusion","CD3","1","Sport 3.5 V6 267",3591,1629,_i+", Fusion 2010 Sport, traction",I+"2010-ford-fusion-specs"),
("Escape","ZA / ZB","1","2.3 155",3180,1442,_i+" (3183 lb chez autopadre.com), Escape 2005 XLS, traction",I+"2005-ford-escape-specs"),
("Escape","ZA / ZB","1","Hybrid 2.3 157",3620,1642,_i+" (3627 lb chez iseecars.com), Escape Hybrid 2005, traction",I+"2005-ford-escape-specs"),
("Escape","ZC / ZD","1","2.3 155",3272,1484,_i+", Escape 2008 XLS, traction",I+"2008-ford-escape-specs"),
("Edge","CD3","1","3.5 V6 269",4082,1852,_i+", Edge 2011 SE, traction",I+"2011-ford-edge-specs"),
("Edge","CD3","1","Sport 3.7 V6 309",4291,1946,_i+", Edge 2011 Sport, traction",I+"2011-ford-edge-specs"),
("Taurus","D3","1","3.5 V6 267",3741,1697,_i+", Taurus 2008 SEL, traction",I+"2008-ford-taurus-specs"),
("Taurus","D3","2","3.5 V6 267",4015,1821,_i+", Taurus 2010 SE, traction",I+"2010-ford-taurus-specs"),
]
S=[];V={"Ford USA":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="ford_usa_%02d_l439"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Ford USA"].append((m,g,p,v,kg,k))
