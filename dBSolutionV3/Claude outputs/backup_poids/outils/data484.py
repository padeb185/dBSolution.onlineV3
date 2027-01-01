LOT="Lot 484 (1er janv. 2027) : Toyota USA et Dodge, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
Y="Toyota USA"; D="Dodge"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(Y,"bZ","XEAM10","2","bZ FWD 167",4057,1840,"2026 XLE traction, 168 hp : 4057 lb chez cars.com, Auto123 et KBB","https://www.auto123.com/en/specs/toyota/bz/toyota-bz-2026-xle-fwd-477375/"),
(Y,"Highlander","XU50","1","Hybride 3.5 310",4825,2189,"2017 LE, 306 hp : 4825 lb chez cars.com et KBB ; iSeeCars : 4398","https://www.cars.com/research/toyota-highlander_hybrid-2017/specs"),
(D,"Avenger","JS","1","3.6 V6 287",3603,1634,"CONSTRUCTEUR: fiche Dodge Avenger 2011 reproduite par manualshive.com, Heat 3.6 V6 : 3603 lb (1634 kg)","https://manualshive.com/en/manual/dodge/avenger-2011/2515705?page=3"),
(D,"Charger","LB","1","R/T Sixpack 426",4816,2185,"CONSTRUCTEUR: fiche Dodge Charger Sixpack 2026 citee par cars.com : 4816 lb, un seul poids pour R/T et Scat Pack","https://www.cars.com/articles/2026-dodge-charger-sixpack-are-six-cylinders-enough-or-does-it-need-a-v-8-514232"),
(D,"Charger","LB","1","Scat Pack Sixpack 558",4816,2185,"CONSTRUCTEUR: fiche Dodge Charger Sixpack 2026 citee par cars.com : 4816 lb, un seul poids pour R/T et Scat Pack","https://www.cars.com/articles/2026-dodge-charger-sixpack-are-six-cylinders-enough-or-does-it-need-a-v-8-514232"),
(D,"Durango","WD","1","R/T 392 6.4 V8 482",5378,2439,"2026 AWD, 475 hp : 5378 lb chez cars.com et J.D. Power ; KBB 2027 : 5378","https://www.cars.com/research/dodge-durango-2026/specs/485036/"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l484"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
