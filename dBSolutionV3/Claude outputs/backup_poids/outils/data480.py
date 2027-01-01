LOT="Lot 480 (1er janv. 2027) : Saturn, Pontiac, Oldsmobile et Corvette, site constructeur ou catalogues americains concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
V="Saturn"; P="Pontiac"; O="Oldsmobile"; K="Chevrolet Corvette"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(V,"L-Series","L-Series","1","2.2 139",2989,1356,"2002 L100, 135 hp : 2989 lb chez cars.com, 2990 chez Edmunds (137 ch contre 139 dans le referentiel)","https://www.cars.com/research/saturn-l-2002/specs"),
(V,"Ion","Ion","1","Red Line 2.0 Compresseur 208",2945,1336,"2006 Red Line, 205 hp : 2945 lb chez cars.com et Edmunds","https://www.cars.com/research/saturn-ion-2006/specs/278428"),
(V,"Vue","Vue","1","3.0 V6 184",3491,1583,"2003 AWD, 181 hp : 3491 lb chez cars.com, Edmunds et KBB ; iSeeCars 2002 : 3470","https://www.cars.com/research/saturn-vue-2003/specs/102025"),
(V,"Vue","Vue","2","Green Line 2.4 172",3788,1718,"2009 hybride traction, 172 hp : 3788 lb chez autopadre, J.D. Power et Autoblog","https://www.autopadre.com/vehicle-weight/saturn-vue/2009-green-line-4-cyl-42806"),
(V,"Relay","Relay","1","3.9 V6 243",4268,1936,"2007, 240 hp : 4268 lb chez KBB et TrueCar (Relay 3 : 4381)","https://www.kbb.com/saturn/relay/2007/specs"),
(V,"Aura","Aura","1","3.5 V6 227",3529,1601,"2007 XE, 224 hp : 3529 lb chez cars.com ; communique Saturn preliminaire repris par cheersandgears.com : 3528.5 lb ; KBB et iSeeCars : 3578","https://www.cars.com/research/saturn-aura-2007/specs"),
(V,"Aura","Aura","1","XR 3.6 V6 256",3647,1654,"CONSTRUCTEUR: communique Saturn preliminaire 2007 repris par cheersandgears.com, XR : 3647.1 lb (1654.3 kg) ; KBB et iSeeCars : 3660","https://www.cheersandgears.com/forums/topic/7711-2007-saturn-aura-preliminary-specifications/"),
(V,"Aura","Aura","1","2.4 171",3439,1560,"2008 XE 2.4 : 1560 kg chez Auto123 ; iSeeCars, releve lors du lot 443 : 3446 lb","https://www.auto123.com/en/new-cars/technical-specs/saturn/aura/2008/base/xe"),
(P,"Grand Am","N-body 1999","1","2.4 Twin Cam 152",3066,1391,"2000 SE, 150 hp : 3066 lb chez cars.com et iSeeCars","https://www.cars.com/research/pontiac-grand_am-2000/specs/"),
(P,"Sunfire","J-body","1","2.4 Twin Cam 152",2771,1257,"2000 GT coupe, 150 hp : 2771 lb chez cars.com et Edmunds","https://www.cars.com/research/pontiac-sunfire-2000/specs/11568"),
(P,"G8","Zeta","1","GXP 6.2 V8 421",4050,1837,"2009 GXP, 415 hp : 4050 lb chez cars.com et Edmunds","https://www.cars.com/research/pontiac-g8-2009/specs/308408/"),
(P,"Firebird","F-body 1993","1","Formula 5.7 V8 309",3341,1515,"2000 Formula coupe, 305 hp : 3341 lb chez cars.com et Edmunds","https://www.cars.com/research/pontiac-firebird-2000/specs/11588"),
(O,"Silhouette","U-body 1997","1","3.4 V6 187",3948,1791,"2001 GLS version longue, 185 hp : 3948 lb chez cars.com et Edmunds","https://www.cars.com/research/oldsmobile-silhouette-2001/specs/6701/"),
(O,"Bravada","S-body","2","4.3 V6 193",4068,1845,"2001 AWD, 190 hp : 4068 lb chez cars.com et Edmunds ; cars.com 2000 : 4049","https://www.cars.com/research/oldsmobile-bravada-2001/specs"),
(K,"Corvette","C5","1","Z06 5.7 V8 390",3130,1420,"2001 Z06, 385 hp : 3130 lb chez Edmunds, iSeeCars et corvetteactioncenter.com","https://www.edmunds.com/chevrolet/corvette/2001/z06/features-specs"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l480"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
