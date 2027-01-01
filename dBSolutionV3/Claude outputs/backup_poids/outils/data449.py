LOT="Lot 449 (1er janv. 2027) : Cadillac, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("CT5","Alpha","5","2.0 Turbo 241",3659,1660,_i+", CT5 2020 Luxury, propulsion",I+"2020-cadillac-ct5-specs"),
("CT6","Omega","1","2.0 Turbo 269",3647,1654,_i+", CT6 2016 2.0T de base, propulsion",I+"2016-cadillac-ct6-specs"),
("CT6","Omega","1","3.6 V6 340",3925,1780,_i+", CT6 2016 3.6L de base, 4 roues motrices (seule transmission listee)",I+"2016-cadillac-ct6-specs"),
("XTS","Epsilon II","1","3.6 V6 309",4006,1817,_i+", XTS 2013 de base, traction",I+"2013-cadillac-xts-specs"),
("SRX","Theta","1","3.6 V6 312",4277,1940,_i+", SRX 2012 de base, traction",I+"2012-cadillac-srx-specs"),
("DTS","G-body","2","4.6 V8 279",4009,1818,_i+" (meme poids pour toutes les versions), DTS 2006 Luxury / Base",I+"2006-cadillac-dts-specs"),
("DTS","G-body","2","4.6 V8 296",4009,1818,_i+" (meme poids pour toutes les versions), DTS 2006 Performance",I+"2006-cadillac-dts-specs"),
("XT4","E2XX","1","2.0 Turbo 241",3660,1660,_i+", XT4 2019 Luxury, traction",I+"2019-cadillac-xt4-specs"),
("ELR","Voltec","1","ELR 210",4050,1837,_i+", ELR 2014 de base",I+"2014-cadillac-elr-specs"),
]
S=[];V={"Cadillac":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="cadillac_%02d_l449"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Cadillac"].append((m,g,p,v,kg,k))
