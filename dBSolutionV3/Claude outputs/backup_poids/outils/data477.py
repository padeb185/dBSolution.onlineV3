LOT="Lot 477 (1er janv. 2027) : Ford USA, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
U="Ford USA"
T="https://www.ford-trucks.com/"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(U,"F-250","1999","1","5.4 V8 264",5058,2294,"CONSTRUCTEUR:tableau Ford Super Duty 2001 reproduit par ford-trucks.com, F-250 cabine simple 4x2 (moteur non precise) ; kbb 2001 : 5058 lb avec le 5.4 V8",T+"specs/2001_superduty_1.html"),
(U,"F-350","1999","1","5.4 V8 264",5195,2356,"CONSTRUCTEUR:fiche technique Ford Super Duty 2000 reproduite par ford-trucks.com, F-350 cabine simple roues arriere simples (moteur non precise) ; cars.com 2002 : 5195 lb avec le 5.4 V8",T+"?p=2291"),
(U,"F-250","2008","1","5.4 V8 3V 304",5675,2574,"F-250 XL 2008 cabine simple 2 roues motrices ; cars.com et autoblog concordants ; fiche Ford 2008 sans moteur : 5633 lb","https://www.cars.com/research/ford-f_250-2008/specs"),
(U,"Explorer Sport Trac","Sport Trac","1","4.0 V6 208",4117,1867,"CONSTRUCTEUR:fiche technique Ford Explorer Sport Trac 2001 reproduite par ford-trucks.com, Base curb weight 4x2 ; cars.com 4103 lb",T+"articles/august-31-1999-2000-ford-explorer/"),
(U,"E-Transit","V363 EV","1","Électrique 89 kWh 270",6189,2807,"CONSTRUCTEUR:fiche technique Ford E-Transit 2025, Base curb weight, fourgon long toit bas (version la plus legere de la fiche)","https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2025/specs/2025-Transit-Technical-Specs.pdf"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l477"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
