LOT="Lot 469 (1er janv. 2027) : Lincoln, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
F="Lincoln"; CC="https://www.cars.com/research/"; Z="Zephyr (nouvelle génération)"; FM="https://media.ford.com/content/dam/lincolnmedia/lna/us/product/2016/2016_Lincoln_MKX_Tech_Specs_HR.pdf"; XR="https://xr793.com/wp-content/uploads/2025/02/"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(F,"Town Car","Panther","3","4.6 V8 242",4308,1954,"edmunds.com, iseecars.com et kbb.com (4015 lb chez cars.com, poids du millesime 2002, non retenu), Town Car Executive 2003",I+"2003-lincoln-town_car-specs"),
(F,"LS","DEW98","1","3.0 V6 213",3593,1630,"autopadre.com et truecar.com (3640 lb chez iseecars.com et kbb.com), LS V6 2002 (220 hp annonces en 2002)","https://www.truecar.com/lincoln/ls/2002/specs/"),
(F,"LS","DEW98","1","3.9 V8 256",3692,1675,"autopadre.com et cars.com (3734 lb chez iseecars.com et kbb.com), LS V8 2002",CC+"lincoln-ls-2002/specs/7510"),
(F,"LS","DEW98","1","3.0 V6 235",3674,1666,"iseecars.com, edmunds.com et kbb.com (3720 lb chez cars.com et autopadre.com), LS V6 2003",I+"2003-lincoln-ls-specs"),
(F,"LS","DEW98","1","3.9 V8 284",3811,1729,"autopadre.com et cars.com (3755 lb chez iseecars.com seul), LS V8 Sport 2003",CC+"lincoln-ls-2003/specs/102792"),
(F,"Blackwood","Blackwood","1","5.4 V8 304",5580,2531,"cars.com, kbb.com, edmunds.com, iseecars.com et autopadre.com, Blackwood 2002","https://www.kbb.com/lincoln/blackwood/2002/specs"),
(F,"Navigator","U228","1","5.4 V8 304",5822,2641,"iseecars.com et edmunds.com, Navigator 2003, 2 roues motrices",I+"2003-lincoln-navigator-specs"),
(F,"Navigator","U326","1","3.5 V6 EcoBoost 385",5830,2644,"fiche technique Lincoln reproduite par autoevolution.com, edmunds.com, cars.com et iseecars.com, Navigator 2015, 2 roues motrices","https://www.autoevolution.com/pdf/news_attachements/2015-lincoln-navigator-pricing-starts-at-62475-photo-gallery-86329.pdf"),
(F,"Navigator","U554","1","3.5 V6 EcoBoost 456",5673,2573,"iseecars.com (2018) et cars.com (2019) (5645 lb chez edmunds.com), Navigator, 2 roues motrices",I+"2018-lincoln-navigator-specs"),
(F,"Aviator","UN152","1","4.6 V8 DOHC 306",4805,2180,"edmunds.com et autoblog.com (4818 lb chez iseecars.com), Aviator Luxury 2003, 2 roues motrices","https://www.edmunds.com/lincoln/aviator/2003/st-100139005/features-specs"),
(F,Z,"CD338","1","Zephyr 3.0 V6 224",3406,1545,"kbb.com, edmunds.com et iseecars.com, Zephyr 2006","https://www.kbb.com/lincoln/zephyr/2006/specs"),
(F,Z,"CD338","1","MKZ 3.5 V6 267",3469,1574,"autopadre.com, cars.com et kbb.com (3533 lb chez iseecars.com et edmunds.com), MKZ 2007, traction","https://www.kbb.com/lincoln/mkz/2007/specs/"),
(F,Z,"CD338","1","MKZ Hybrid 2.5 194",3752,1702,"iseecars.com et autoblog.com (3756 lb chez kbb.com), MKZ Hybrid 2011",I+"2011-lincoln-mkz_hybrid-specs"),
(F,Z,"CD533","1","MKZ Hybrid 2.0 191",3828,1736,"iseecars.com, cars.com et autoblog.com, MKZ Hybrid 2013",CC+"lincoln-mkz_hybrid-2013/specs/"),
(F,"Continental","D544","1","2.7 V6 EcoBoost 340",4346,1971,"fiche technique Lincoln 2017 reproduite par xr793.com et autopadre.com (4224 lb chez iseecars.com, poids du 3.7), Continental 2.7",XR+"2017-Lincoln-Continental-Tech-Specs.pdf"),
(F,"Continental","D544","1","3.0 V6 EcoBoost 406",4547,2062,"fiche technique Lincoln 2017 reproduite par xr793.com (cars.com : 4523 lb pour le Black Label 4 roues motrices), Continental 3.0, 4 roues motrices",XR+"2017-Lincoln-Continental-Tech-Specs.pdf"),
(F,"Nautilus","U540","1","MKX 3.7 V6 307",4168,1891,"CONSTRUCTEUR:fiche technique Lincoln MKX 2016 (media.ford.com), 3.7 traction",FM),
(F,"Nautilus","U540","1","2.7 V6 EcoBoost 340",4258,1931,"CONSTRUCTEUR:fiche technique Lincoln MKX 2016 (media.ford.com), 2.7 EcoBoost traction",FM),
(F,"Corsair","CX483","1","2.0 EcoBoost 254",3691,1674,"iseecars.com et cars.com (3702 lb chez edmunds.com), Corsair 2020, traction",I+"2020-lincoln-corsair-specs"),
(F,"MKC","MKC","1","2.3 EcoBoost 289",3989,1809,"fiche technique Lincoln 2015 (preliminaire) reproduite par xr793.com, foxbusiness.com et wardsauto.com, MKC 2.3, 4 roues motrices",XR+"2015-Lincoln-MKC-Tech-Specs.pdf"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l469"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
