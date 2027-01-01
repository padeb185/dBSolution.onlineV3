LOT="Lot 462 (1er janv. 2027) : secondes sources pour Toyota USA, Infiniti, Chevrolet, Cadillac, Buick et Genesis, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
T="Toyota USA"; G="Genesis"; VS="Cadillac V-Series"; CC="https://www.cars.com/research/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(T,"Corolla iM","E180","1","1.8 139",2943,1335,"iseecars.com et edmunds.com, Corolla iM 2017, boite manuelle",I+"2017-toyota-corolla_im-specs"),
(T,"Yaris iA","DJ","1","1.5 107",2385,1082,"CONSTRUCTEUR:Yaris iA 2017, boite manuelle, fiche produit Toyota deposee chez regulations.gov ; meme valeur chez iseecars.com","https://downloads.regulations.gov/NHTSA-2018-0067-12584/attachment_1.pdf"),
(T,"Prius c","NHP10","1","Hybride 1.5 100",2500,1134,"CONSTRUCTEUR:Prius c 2012, pressroom.toyota.com ; meme valeur chez iseecars.com","https://pressroom.toyota.com/toyota-prius-c-completes-prius-family-vehicles"),
(T,"GR Corolla","GR Corolla","2","GR Corolla 304",3274,1485,"iseecars.com et auto123.com, GR Corolla 2025 de base, boite manuelle",I+"2025-toyota-gr_corolla-specs"),
(T,"Crown Signia","Crown Signia","1","Hybride 2.5 248",4210,1910,"CONSTRUCTEUR:Crown Signia 2025 XLE, toyota.com ; meme valeur chez iseecars.com et edmunds.com","https://www.toyota.com/crownsignia/compare"),
("Infiniti","Q70L","Y51L","1","3.7 V6 335",3957,1795,"iseecars.com, edmunds.com et kbb.com, Q70L 2015 3.7, propulsion",I+"2015-infiniti-q70l-specs"),
("Infiniti","Q70L","Y51L","1","5.6 V8 426",4129,1873,"iseecars.com, edmunds.com et kbb.com, Q70L 2015 5.6, propulsion",I+"2015-infiniti-q70l-specs"),
("Chevrolet","Bolt EV","BEV2","1","Bolt EV 203",3563,1616,"autopadre.com et cars.com (3580 lb / 1625 kg dans les donnees preliminaires GM et chez iseecars.com), Bolt EV 2017 LT",CC+"chevrolet-bolt_ev-2017/specs"),
("Cadillac","ELR","Voltec","1","ELR 237",4065,1844,"autopadre.com, edmunds.com et cars.com, ELR 2016",CC+"cadillac-elr-2016/specs"),
(VS,"CT4-V","Alpha","4","CT4-V 2.7 Turbo 330",3616,1640,"iseecars.com et cars.com, CT4-V 2022, propulsion",I+"2022-cadillac-ct4__v-specs"),
(VS,"CT4-V","Alpha","4","Blackwing 3.6 V6 Twin Turbo 479",3860,1751,"iseecars.com et edmunds.com, CT4-V Blackwing 2022, boite manuelle",I+"2022-cadillac-ct4__v-specs"),
("Buick","Encore GX","GEM","1","1.2 Turbo 139",3025,1372,"iseecars.com et gmauthority.com, Encore GX 2020 Preferred 1.2, traction",I+"2020-buick-encore_gx-specs"),
(G,"GV70","JK1 EV","1","Electrified AWD 435",4982,2260,"iseecars.com et cars.com, Electrified GV70 2023, 4 roues motrices",I+"2023-genesis-electrified_gv70-specs"),
(G,"G80 Electrified","RG3 EV","1","AWD 370",5038,2285,"edmunds.com et cars.com, Electrified G80 2023, 4 roues motrices",CC+"genesis-electrified_g80-2023/specs/"),
(G,"Genesis Coupe","BK","1","2.0 Turbo 213",3294,1494,"iseecars.com et cars.com, Hyundai Genesis Coupe 2010 2.0T, boite manuelle",I+"2010-hyundai-genesis_coupe-specs"),
(G,"Genesis Coupe","BK","1","3.8 V6 303",3389,1537,"cars.com et kbb.com, Hyundai Genesis Coupe 2010 3.8 (306 hp aux Etats-Unis)","https://www.kbb.com/hyundai/genesis-coupe/2010/specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert abs(lb*0.45359237-kg)<=0.51,(m,v,lb*0.45359237)
    k="%s_%02d_l462"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+", curb weight %g lb = %d kg"%(lb,kg)+_f,u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
