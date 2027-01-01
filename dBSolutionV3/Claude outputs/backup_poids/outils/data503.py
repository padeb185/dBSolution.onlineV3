LOT="Lot 503 (1er janv. 2027) : Mini et Peugeot, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Mini"
_d=" ; valeur DIN, sans conducteur, comme les autres fiches constructeur Mini"
_p="https://www.press.bmwgroup.com/"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"Cooper","R56","2","John Cooper Works GP 1.6 218",None,1160,"CONSTRUCTEUR: BMW Group PressClub, Technische Daten MINI John Cooper Works GP 07/2012, 160 kW / 218 PS, 2 places : Leergewicht nach DIN/EU 1160 / 1235 kg"+_d,_p+"deutschland/article/attachment/T0135151DE/204505"),
(M,"Cooper","F65","1","Cooper S 2.0 204",None,1355,"CONSTRUCTEUR: BMW Group PressClub, Technical specifications MINI Cooper S 5 door 07/2024 : Curb weight DIN/EU 1355 / 1430 kg ; autotijd.be (204 PS) : 1355 DIN et 1430 EU"+_d,_p+"global/article/attachment/T0448165EN/628270"),
(M,"Cooper","J01","1","Cooper E 184",None,1540,"CONSTRUCTEUR: BMW Group PressClub, Technical specifications MINI Cooper E 11/2023 : Curb weight DIN/EU 1540 / 1615 kg ; auto-data.net (184 ch) et ev-database.org : 1615 EU"+_d,_p+"global/article/attachment/T0448246EN/628481"),
(M,"Convertible","F57","1","John Cooper Works 2.0 231",None,1310,"CONSTRUCTEUR: BMW Group PressClub, Technische Daten MINI John Cooper Works Cabrio 03/2016, 170 kW / 231 PS, boite manuelle : Leergewicht nach DIN/EU 1310 / 1385 kg (automatique 1320 / 1395)"+_d,_p+"deutschland/article/attachment/T0252650DE/353095"),
(M,"Paceman","R61","1","John Cooper Works 1.6 218",None,1400,"CONSTRUCTEUR: BMW Group PressClub, Technical specifications MINI John Cooper Works Paceman 04/2014 valable des 07/2014, boite manuelle : Unladen weight according to DIN/EU 1400 / 1475 kg (automatique 1420 / 1495)"+_d,_p+"bulgaria/article/attachment/T0178335BG/263601"),
(M,"John Cooper Works WRC","R60","R","1.6 Turbo 300",None,1200,"voiture de course ; supercars.net : curb weight 1200 kg ; wikipedia : 1200 kg ; puissance non indiquee par ces pages ; juwra.com donne aussi 1200 kg mais equipage compris","https://www.supercars.net/blog/?p=237680"),
(M,"All4 Racing / JCW Rally","Dakar","R","3.0 D Biturbo 340",None,1952,"voiture de course ; completecar.ie, MINI JCW Rally 340 ch : 1952 kg ; x-raid.de (constructeur), MINI ALL4 Racing 320 ch : poids a vide 1953 kg ; equipage et carburant non precises","https://www.completecar.ie/amp/car_news/6640/.html"),
("Peugeot","Boxer","250","2","2.2 BlueHDi 180",None,2105,"CONSTRUCTEUR: ADAC (Herstellerangabe), Boxer Kastenwagen L2H2 3,5t 2.2 Diesel 180 des 07/2024, boite manuelle : Leergewicht (EU) 2105 kg, PTAC 3500, charge 1395 ; ATTENTION base differente des voisines : conducteur compris, et fourgon L2H2","https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/boxer/2generation-facelift-2/337987/"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l503"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
