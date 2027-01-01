LOT="Lot 475 (1er janv. 2027) : GMC, Chevrolet, Toyota USA et Ford USA, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
G="GMC"; C="Chevrolet"; F="Toyota USA"; U="Ford USA"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(G,"Hummer EV","BT1","H","Pickup Edition 1 1014",9063,4111,"CONSTRUCTEUR:Hummer EV Pickup Edition 1 2022, curb weight du dossier EPA de General Motors, rapporte par insideevs.com et gmauthority.com","https://insideevs.com/news/567829/gmc-hummerev-weight-efficiency-specs/about:blank"),
(C,"Colorado","31XX","1","2.7 Turbo 240",4270,1937,"Colorado Work Truck 2023 2 roues motrices ; kbb et gmauthority concordants ; cars.com et auto123 : 4164 lb, fiche GM preliminaire : 4716 lb","https://www.kbb.com/chevrolet/colorado/2023/"),
(C,"Colorado","31XX","1","2.7 Turbo 314",4640,2105,"Colorado Z71 2023 Turbo Plus 4 roues motrices ; kbb, gmauthority et edmunds concordants ; fiche GM preliminaire : 4971 lb","https://gmauthority.com/blog/2023/01/2023-chevy-colorado-vs-2022-colorado-spec-comparison/"),
(F,"bZ","XEAM10","2","bZ FWD 224",4156,1885,"bZ XLE Plus FWD 2026 ; cars.com et kbb concordants","https://www.cars.com/research/toyota-bz-2026/specs/475990"),
(U,"Fusion","CD4","1","2.0 EcoBoost 243",3526,1599,"Fusion Titanium 2014 traction avant ; cars.com et edmunds concordants","https://www.cars.com/research/ford-fusion-2014/specs/360661/"),
(U,"F-150 Lightning","P702 EV","1","Électrique 131 kWh 588",6893,3127,"F-150 Lightning Platinum 2022 (seule finition lue avec cette batterie) ; iseecars et theautopian concordants","https://www.iseecars.com/car/2022-ford-f__150_lightning-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l475"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
