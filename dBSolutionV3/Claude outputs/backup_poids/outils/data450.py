LOT="Lot 450 (1er janv. 2027) : Cadillac, catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # modele, generation, phase, variante, livres, kg, catalogues et version, url
("CT4","Alpha","4","2.0 Turbo 241",3422,1552,_i+", CT4 2021 Luxury, propulsion",I+"2021-cadillac-ct4-specs"),
("XT6","C1XX","6","3.6 V6 314",4441,2014,_i+", XT6 2020 Premium Luxury, traction",I+"2020-cadillac-xt6-specs"),
("XTS","Epsilon II","1","V-Sport 3.6 V6 Twin Turbo 416",4215,1912,_i+" (meme poids que le 3.6 atmospherique 4 roues motrices), XTS 2014 V-Sport, 4 roues motrices",I+"2014-cadillac-xts-specs"),
("CTS","Alpha","1","3.6 V6 340",3753,1702,_i+", CTS berline 2016 3.6L Luxury, propulsion",I+"2016-cadillac-cts-specs"),
("CTS","Alpha","1","V-Sport 3.6 V6 Twin Turbo 426",3952,1793,_i+", CTS berline 2014 V-Sport, propulsion",I+"2014-cadillac-cts-specs"),
("DeVille","G-body","1","Northstar 4.6 V8 279",3978,1804,_i+", DeVille 2002 de base (275 hp)",I+"2002-cadillac-deville-specs"),
("DeVille","G-body","1","DTS 4.6 V8 304",4047,1836,_i+", DeVille 2002 DTS (300 hp)",I+"2002-cadillac-deville-specs"),
("Eldorado","E-body","1","Northstar 4.6 V8 279",3814,1730,_i+", Eldorado 2002 ESC (275 hp)",I+"2002-cadillac-eldorado-specs"),
("Eldorado","E-body","1","ETC 4.6 V8 304",3865,1753,_i+", Eldorado 2002 ETC (300 hp)",I+"2002-cadillac-eldorado-specs"),
("Lyriq","BEV3","1","RWD 345",5688,2580,_i+", Lyriq 2023 Luxury, propulsion",I+"2023-cadillac-lyriq-specs"),
("Lyriq","BEV3","1","AWD 507",5915,2683,_i+", Lyriq 2023 Luxury, 4 roues motrices",I+"2023-cadillac-lyriq-specs"),
("ATS","Alpha","A","2.5 205",3319,1505,_i+", ATS berline 2016 2.5L de base, propulsion",I+"2016-cadillac-ats-specs"),
("ATS","Alpha","A","3.6 V6 340",3461,1570,_i+", ATS berline 2016 3.6L Luxury, propulsion",I+"2016-cadillac-ats-specs"),
]
S=[];V={"Cadillac":[]}
for i,(m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="cadillac_%02d_l450"%i
    S.append((k,"Catalogues tiers concordants, lus le 01/01/2027 : "+n+", curb weight %d lb = %d kg"%(lb,kg)+_f,u)); V["Cadillac"].append((m,g,p,v,kg,k))
