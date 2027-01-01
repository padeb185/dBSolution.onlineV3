LOT="Lot 473 (1er janv. 2027) : Ram et Toyota USA, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
D="Ram"; F="Toyota USA"
C19="https://www.ramtrucks.com/content/dam/fca-brands/na/ramtrucks/en_us/towing/2019_Ram_1500_Classic.pdf"
C25="https://s3.amazonaws.com/chryslermedia.iconicweb.com/mediasite/specs/2025_Ram_1500_Towingo641sfdhdb3h854lbudqh2hi23.pdf"
C12="https://FifthWheelSt.com/documents/ram/2012RAM.2500.3500.Towing.Specs.pdf"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(D,"1500 Classic","DS","2","5.7 Hemi V8 395",4730.35,2146,"CONSTRUCTEUR:tableau de remorquage Ram 1500 Classic 2019, Base Weight, cabine simple ST 4x2 benne 6 pieds 4",C19),
(D,"1500 Classic","DS","2","3.0 EcoDiesel V6 243",5087.73,2308,"CONSTRUCTEUR:tableau de remorquage Ram 1500 Classic 2019, Base Weight, cabine simple ST 4x2 benne 8 pieds",C19),
(D,"1500","DT","2","3.0 Hurricane Biturbo 426",5033,2283,"CONSTRUCTEUR:tableau de remorquage Ram 1500 2025, Base Weight, Quad Cab Tradesman 4x2 benne 6 pieds 4",C25),
(D,"1500","DT","2","3.0 Hurricane HO Biturbo 548",5721,2595,"CONSTRUCTEUR:tableau de remorquage Ram 1500 2025, Base Weight, Crew Cab Limited 4x4 benne 6 pieds 4 (valeur la plus basse lue pour ce moteur)",C25),
(D,"2500","DJ","1","6.7 Cummins 355",6346,2878,"CONSTRUCTEUR:tableau de remorquage Ram 2500 2012 (copie fifthwheelst.com), Base Weight, cabine simple ST 4x2, boite auto 68RFE ; 6445 lb en manuelle",C12),
(D,"3500","D2","1","6.7 Cummins 355",6818,3093,"CONSTRUCTEUR:tableau de remorquage Ram 3500 2012 (copie fifthwheelst.com), Base Weight, cabine simple ST 4x2, roues arriere jumelees, boite auto 68RFE ; 6901 lb en manuelle",C12),
(F,"Tundra","Tundra I","1","3.4 V6 193",3795,1721,"Tundra 2000 cabine simple V6 2 roues motrices ; kbb et cars.com (2239 + 1556 lb) concordants","https://www.kbb.com/toyota/tundra-regular-cab/2000/specs"),
(F,"4Runner","N180","1","2.7 152",3440,1560,"4Runner 2000 de base 2 roues motrices ; edmunds et cars.com concordants","https://edmunds.com/toyota/4runner/2000/st-11110/features-specs"),
(F,"Sienna","XL10","1","3.0 V6 197",3759,1705,"Sienna CE 2000 ; cars.com 3759 lb, edmunds et iseecars 3760 lb","https://www.cars.com/research/toyota-sienna-2000/specs"),
(F,"Sienna","XL10","1","3.0 V6 213",3919,1778,"Sienna CE 2001 ; cars.com, edmunds et iseecars concordants","https://www.cars.com/research/toyota-sienna-2001/specs"),
(F,"Camry","XV20","1","2.2 132",2998,1360,"Camry CE 2000 manuelle ; cars.com, edmunds et iseecars concordants ; puissance 2000 : 133 hp (kbb) ou 136 hp (cars.com)","https://www.cars.com/research/toyota-camry-2000/specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l473"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
