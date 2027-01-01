LOT="Lot 468 (1er janv. 2027) : GMC, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
F="GMC"; CC="https://www.cars.com/research/"; AP="https://www.autopadre.com/vehicle-weight/"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(F,"Envoy","GMT360","1","4.2 I6 279",4313,1956,"autopadre.com et cars.com (4417 lb chez iseecars.com), Envoy SLE 2002, 2 roues motrices (270 hp annonces en 2002)",CC+"gmc-envoy-2002/specs/7240"),
(F,"Envoy","GMT360","1","4.2 I6 295",4323,1961,"autopadre.com et cars.com (4404 lb chez iseecars.com), Envoy SLE 2006, 2 roues motrices",CC+"gmc-envoy-2006/specs/277540"),
(F,"Canyon","GMT355","1","2.9 187",3265,1481,"autopadre.com et cars.com (3337 lb chez iseecars.com et kbb.com), Canyon cabine simple 2009, 2 roues motrices",CC+"gmc-canyon-2009/specs"),
(F,"Canyon","GMT700","2","2.5 203",3920,1778,"iseecars.com et edmunds.com (3944 lb chez kbb.com et equipmentworld.com), Canyon cabine allongee 2015, 2 roues motrices",I+"2015-gmc-canyon-specs"),
(F,"Canyon","GMT700","2","3.6 V6 312",4266,1935,"kbb.com et equipmentworld.com (4266 lb), cars.com et iseecars.com (4270 lb), Canyon double cabine benne longue V6 2015, 2 roues motrices","https://www.equipmentworld.com/trucks/pickups/article/15046188/2015-gmc-canyon-specifications"),
(F,"Yukon","GMT900","1","5.3 V8 324",5137,2330,"autopadre.com et cars.com (5273 lb chez iseecars.com), Yukon 2007, 2 roues motrices",CC+"gmc-yukon-2007/specs"),
(F,"Yukon","GMT900","1","Denali 6.2 V8 409",5491,2491,"autopadre.com et cars.com, Yukon Denali 2013, 2 roues motrices",CC+"gmc-yukon-2013/specs/350221/"),
(F,"Yukon","K2XL","1","Denali 6.2 V8 426",5496,2493,"autopadre.com et autoblog.com (5533 lb chez iseecars.com), Yukon Denali 2015, 2 roues motrices","https://www.autoblog.com/buy/2015-GMC-Yukon-Denali__4x2/specs/"),
(F,"Yukon","T1XX","Y","5.3 V8 360",5356,2429,"autopadre.com, cars.com et jdpower.com (5490 lb chez iseecars.com), Yukon 2021, 2 roues motrices","https://www.jdpower.com/cars/2021/gmc/yukon/utility-4d-slt-2wd/specs"),
(F,"Acadia","C1XX","2","2.5 Turbo 333",4502,2042,"iseecars.com (2024) et cars.com (2025), Acadia Elevation, traction",CC+"gmc-acadia-2025/specs/"),
(F,"Jimmy","S-15","1","4.3 V6 193",3887,1763,"edmunds.com et iseecars.com (3710 lb chez cars.com), Jimmy 5 portes 2001, 2 roues motrices","https://www.edmunds.com/gmc/jimmy/2001/st-100001109/features-specs"),
(F,"Safari","M-body","1","4.3 V6 193",4323,1961,"kbb.com et iseecars.com, Safari Passenger 2002, 2 roues motrices (version tolee plus legere)",I+"2002-gmc-safari-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l468"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
