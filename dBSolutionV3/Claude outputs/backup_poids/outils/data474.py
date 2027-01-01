LOT="Lot 474 (1er janv. 2027) : Ram et Toyota USA, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
D="Ram"; F="Toyota USA"
K="https://www.cars.com/research/toyota-"
C21="https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/towing/Ram_LD_DT_Trailer-Tow-Weight-Chart_MY21_R1.pdf"
C27="https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/2027_Ram_1500_Towingvs06868lji37m4gt38vun0re6.pdf"
C20="https://pictures.dealer.com/ccigeorgetown/ca80b3ad0a0e09a740e4ce78b3801e5b.pdf"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(D,"1500","DT","1","5.7 Hemi V8 eTorque 401",5055,2293,"CONSTRUCTEUR:tableau de remorquage Ram 1500 2021, Base Weight, ligne HEMI BSG la plus legere (PTAC 6900 lb) ; en-tete de cabine non lu sur la page, configuration a 12750 lb de remorquage",C21),
(D,"1500","DT","2","5.7 Hemi V8 eTorque 401",5215,2365,"CONSTRUCTEUR:tableau de remorquage Ram 1500 2027, Base Weight, Crew Cab Tradesman 4x2 benne 5 pieds 7, ligne HEMI W/ BSG",C27),
(D,"3500","D2","2","6.4 Hemi V8 416",6056.26,2747,"CONSTRUCTEUR:tableau Ram 3500 2020, Base Weight, cabine simple Tradesman 4x2 benne 8 pieds, roues arriere simples",C20),
(D,"3500","D2","2","6.7 Cummins HO 406",7000.99,3176,"CONSTRUCTEUR:tableau Ram 3500 2020, Base Weight, cabine simple Tradesman 4x2 benne 8 pieds, roues arriere simples",C20),
(F,"Solara","XV20","1","2.2 137",3120,1415,"Camry Solara SE coupe 2000 manuelle ; cars.com et edmunds concordants",K+"camry_solara-2000/specs"),
(F,"Camry","XV20","1","3.0 V6 197",3175,1440,"Camry LE V6 2000 ; cars.com (manuelle) et iseecars concordants",K+"camry-2000/specs/7625/"),
(F,"4Runner","N180","1","3.4 V6 186",3600,1633,"4Runner SR5 2000 2 roues motrices ; cars.com et iseecars concordants",K+"4runner-2000/specs/5529"),
(F,"Tacoma","Tacoma I","1","2.7 152",3035,1377,"Tacoma PreRunner 2000 cabine simple auto 2 roues motrices ; cars.com et iseecars concordants",K+"tacoma-2000/specs/5550/"),
(F,"Tacoma","Tacoma I","1","3.4 V6 193",2910,1320,"Tacoma XtraCab V6 2000 manuelle 2 roues motrices ; cars.com et iseecars concordants",K+"tacoma-2000/specs/5555/"),
(F,"Tundra","Tundra I","1","4.7 V8 248",4276,1940,"Tundra SR5 V8 2000 2 roues motrices, cabine allongee ; cars.com et iseecars concordants",K+"tundra-2000/specs/5539"),
(F,"Tundra","Tundra II","1","4.6 V8 314",4728.92,2145,"Tundra 2010 cabine simple 2 roues motrices ; auto-data.net 2145 kg, iseecars 4730 lb","https://www.auto-data.net/en/toyota-tundra-ii-regular-cab-facelift-2010-4.6-v8-32v-310hp-automatic-30926"),
(F,"bZ","XEAM10","2","bZ AWD 343",4376,1985,"bZ XLE AWD 2026 ; cars.com et kbb concordants",K+"bz-2026/specs/475995/"),
(F,"bZ Woodland","XEAM10","1","bZ Woodland AWD 380",4442,2015,"bZ Woodland de base ; auto123 (2026) et kbb (2027) 4442 lb ; kbb 2026 : 4500 lb","https://www.kbb.com/toyota/bz-woodland/2027/"),
(F,"C-HR","C-HR BEV","1","C-HR AWD 343",4366,1980,"C-HR XSE AWD 2026 ; cars.com et kbb concordants ; version SE non lue",K+"c_hr-2026/specs/482996/"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l474"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
