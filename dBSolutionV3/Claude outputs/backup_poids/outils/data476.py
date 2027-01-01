LOT="Lot 476 (1er janv. 2027) : Ford USA, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
U="Ford USA"
T="https://www.ford-trucks.com/"
P="https://www.forestriverforums.com/attachments/200909/"
N9="CONSTRUCTEUR:fiche technique Ford F-150 2009 reproduite par ford-trucks.com, Base Curb Weight, cabine simple 4x2"
N5="CONSTRUCTEUR:guide Ford Super Duty 2005 (copie forestriverforums.com), Base Curb Weight, cabine simple 4x2 empattement 137 pouces, roues arriere simples, boite manuelle"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(U,"F-150","PN96","1","4.2 V6 208",3923,1779,"CONSTRUCTEUR:fiche technique Ford F-150 2000 reproduite par ford-trucks.com, cabine simple 4x2 (moteur non precise) ; cars.com 2000 : 3923 lb avec le 4.2 V6",T+"specs/2000-2/2000-f150-specifications/"),
(U,"F-150","P221","1","4.2 V6 205",4524,2052,"CONSTRUCTEUR:fiche technique Ford F-150 2008 reproduite par ford-trucks.com, Base curb weight, 4.2 V6 4x2 ; en-tetes de colonnes peu lisibles, cabine simple deduite du tableau",T+"?p=2523"),
(U,"F-150","P221","1","4.6 V8 234",4788,2172,"CONSTRUCTEUR:fiche technique Ford F-150 2004 reproduite par ford-trucks.com, Base curb weight, cabine simple 4x2 ; kbb 4758 lb",T+"specs/2004/2004_f150_7.html"),
(U,"F-150","P221","1","5.4 V8 3V 304",4925,2234,"CONSTRUCTEUR:fiche technique Ford F-150 2004 reproduite par ford-trucks.com, Base curb weight, cabine simple 4x2 ; fiche 2008 : 4763 lb",T+"specs/2004/2004_f150_7.html"),
(U,"F-150","P415","1","4.6 V8 251",4743,2151,N9+" empattement 126 pouces ; kbb 4707 lb",T+"?p=1292"),
(U,"F-150","P415","1","4.6 V8 296",4903,2224,N9+" empattement 145 pouces",T+"?p=1292"),
(U,"F-150","P415","1","5.4 V8 314",4985,2261,N9+" empattement 145 pouces",T+"?p=1292"),
(U,"F-250","1999","2","5.4 V8 3V 304",5648,2562,N5,P),
(U,"F-250","1999","2","6.8 V10 3V 367",5771,2618,N5,P),
(U,"F-250","1999","2","Diesel 6.0 V8 Power Stroke 330",6291,2854,N5,P),
(U,"F-350","1999","2","5.4 V8 3V 304",5696,2584,N5,P),
(U,"F-350","1999","2","6.8 V10 3V 367",5819,2639,N5,P),
(U,"F-350","1999","2","Diesel 6.0 V8 Power Stroke 330",6339,2875,N5,P),
(U,"F-250","2011","1","6.2 V8 390",5855,2656,"F-250 XL 2011 cabine simple 2 roues motrices, 385 hp ; cars.com et kbb concordants","https://www.cars.com/research/ford-f_250-2011/specs/323273/"),
(U,"F-350","2023","1","7.3 V8 Godzilla 436",6068,2752,"CONSTRUCTEUR:fiche technique Ford Super Duty 2025, cabine simple 4x2, roues arriere simples, jantes 18 pouces (jantes 17 pouces non proposees)","https://www.fromtheroad.ford.com/content/dam/fordmediasite/us/en/library/2025/specs/2025-Ford-Super-Duty-Technical-Specs.pdf"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l476"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
