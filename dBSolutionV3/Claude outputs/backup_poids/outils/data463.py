LOT="Lot 463 (1er janv. 2027) : Ford USA, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
F="Ford USA"; CC="https://www.cars.com/research/"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(F,"Fusion","CD3","1","2.3 162",3101,1407,"iseecars.com et edmunds.com (3151 lb chez cars.com et autopadre.com), Fusion 2006 2.3, traction",I+"2006-ford-fusion-specs"),
(F,"Fusion","CD3","1","3.0 V6 224",3280,1488,"iseecars.com et edmunds.com (3354 lb chez autopadre.com), Fusion 2006 V6, traction",I+"2006-ford-fusion-specs"),
(F,"Fusion","CD3","1","Hybrid 2.5 194",3720,1687,"iseecars.com et cars.com, Fusion Hybrid 2010",I+"2010-ford-fusion_hybrid-specs"),
(F,"Fusion","CD4","1","Sport 2.7 EcoBoost 330",3982,1806,"iseecars.com et kbb.com (3681 lb chez cars.com et autopadre.com, comme les autres versions 4 roues motrices), Fusion Sport 2017, 4 roues motrices","https://www.kbb.com/ford/fusion/2017/specs/"),
(F,"Taurus","D3","2","SHO 3.5 EcoBoost 370",4368,1981,"autopadre.com, edmunds.com et cars.com (4224 lb chez iseecars.com), Taurus SHO 2010, 4 roues motrices","https://www.edmunds.com/ford/taurus/2010/sho/features-specs"),
(F,"Mustang","S197","1","GT 5.0 V8 418",3605,1635,"autopadre.com, edmunds.com et cars.com, Mustang GT coupe 2011, boite manuelle",CC+"ford-mustang-2011/specs/323818/"),
(F,"Mustang","SN95","1","Cobra 4.6 V8 Compresseur 395",3665,1662,"autopadre.com, edmunds.com et iseecars.com, Mustang SVT Cobra coupe 2003",I+"2003-ford-mustang_svt_cobra-specs"),
(F,"Edge","CD3","1","2.0 EcoBoost 243",3998,1813,"essais autoblog.com et Associated Press (ktar.com), Edge 2012 2.0 EcoBoost, traction (V6 a 4056 lb)","https://www.autoblog.com/es-us/buy/2012-Ford-Edge/review/"),
(F,"Freestyle","D3","1","3.5 V6 267",4033,1829,"iseecars.com et cars.com (3959 lb chez edmunds.com), Taurus X 2008 SEL, traction",I+"2008-ford-taurus_x-specs"),
(F,"Explorer","U625","1","Plug-in Hybrid 3.0 457",None,2466,"largus.fr et autotijd.be, Explorer Plug-in Hybrid 2020 Platinum, fiche europeenne (2391 kg chez auto-data.net, sans doute sans conducteur)","https://www.largus.fr/actualite-automobile/ford-explorer-hybride-rechargeable-v6-457-ch-et-zero-malus-10340390_p_2.html"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l463"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
