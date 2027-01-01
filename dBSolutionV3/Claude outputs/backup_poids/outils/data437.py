LOT="Lot 437 (1er janv. 2027) : Toyota USA, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("Camry","XV30","1","LE 2.4 159",3142,1425,"kbb.com et cars.com, Camry 2002 LE automatique","https://www.cars.com/research/toyota-camry-2002/specs/1556/"),
("Camry","XV30","1","LE 2.4 156",3108,1410,_i+", Camry 2005 LE manuelle",I+"2005-toyota-camry-specs"),
("Camry","XV30","1","3.0 V6 193",3296,1495,_i+", Camry 2002 LE V6",I+"2002-toyota-camry-specs"),
("Camry","XV30","1","3.0 V6 213",3340,1515,_i+", Camry 2005 LE V6",I+"2005-toyota-camry-specs"),
("Camry","XV30","1","SE 3.3 V6 213",3450,1565,_i+", Camry 2005 SE V6",I+"2005-toyota-camry-specs"),
("Camry","XV40","1","2.4 160",3263,1480,_i+", Camry 2007 CE et LE manuelle",I+"2007-toyota-camry-specs"),
("Camry","XV40","1","2.5 171",3263,1480,_i+", Camry 2010 manuelle",I+"2010-toyota-camry-specs"),
("Camry","XV40","1","SE 2.5 180",3285,1490,_i+", Camry 2010 SE manuelle",I+"2010-toyota-camry-specs"),
("Camry","XV40","1","3.5 V6 272",3461,1570,"autopadre.com et cars.com, Camry 2007 LE V6","https://www.cars.com/research/toyota-camry-2007/specs/282496"),
("Camry","XV40","1","Hybride 2.4 190",3637,1650,"kbb.com et cars.com, Camry Hybrid 2007","https://www.cars.com/research/toyota-camry_hybrid-2007/specs"),
("Camry","XV50","1","3.5 V6 272",3395,1540,_i+", Camry 2012 XLE V6 (valeur la plus basse)",I+"2012-toyota-camry-specs"),
("Highlander","XU20","1","2.4 156",3520,1597,_i+", Highlander 2004, 2 roues motrices",I+"2004-toyota-highlander-specs"),
("Highlander","XU20","1","3.3 V6 233",3650,1656,_i+", Highlander 2004 V6, 2 roues motrices",I+"2004-toyota-highlander-specs"),
("Highlander","XU20","1","Hybride 3.3 272",4070,1846,_i+", Highlander Hybrid 2006, 2 roues motrices",I+"2006-toyota-highlander_hybrid-specs"),
("Highlander","XU40","1","Hybride 3.5 284",4641,2105,_i+", Highlander Hybrid 2011 de base, 4 roues motrices",I+"2011-toyota-highlander_hybrid-specs"),
("Highlander","XU50","1","3.5 V6 274",4244,1925,_i+", Highlander 2014 LE V6, 2 roues motrices",I+"2014-toyota-highlander-specs"),
("Highlander","XU50","1","3.5 V6 299",4370,1982,_i+", Highlander 2017 LE V6, 2 roues motrices",I+"2017-toyota-highlander-specs"),
("Sienna","XL20","1","3.3 V6 233",4120,1869,_i+", Sienna 2004 CE, 2 roues motrices",I+"2004-toyota-sienna-specs"),
("Sienna","XL30","1","2.7 190",4275,1939,_i+", Sienna 2011 de base, 2 roues motrices",I+"2011-toyota-sienna-specs"),
("4Runner","N210","1","4.0 V6 248",4025,1826,_i+", 4Runner 2003 SR5 V6, 2 roues motrices",I+"2003-toyota-4runner-specs"),
("4Runner","N210","1","4.7 V8 235",4155,1885,_i+", 4Runner 2003 SR5 V8, 2 roues motrices",I+"2003-toyota-4runner-specs"),
("4Runner","N210","1","4.7 V8 274",4225,1916,_i+", 4Runner 2005 SR5 V8, 2 roues motrices",I+"2005-toyota-4runner-specs"),
]
S=[];V={"Toyota USA":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="toyota_usa_%02d_l437"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Toyota USA"].append((m,g,p,v,kg,k))
