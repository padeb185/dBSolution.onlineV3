LOT="Lot 501 (1er janv. 2027) : Peugeot, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Peugeot"
_d=" ; base sans conducteur"
_v=" ; les voisines viennent de cars-data.com, souvent plus basses"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"107","PN","1","1.4 HDi 54",None,890,"caroom.fr (2005-2011) : 890 kg ; autoscout24.fr : poids maximum 1245 moins charge 355 = 890 kg (5 portes)"+_v,"https://www.caroom.fr/fiche-technique/peugeot/107/poids"),
(M,"107","PN","2","1.4 HDi 54",None,890,"caroom.fr : 890 kg pour 2005-2011, donc les deux phases ; autoscout24.fr : 1245 moins 355 = 890 kg"+_v,"https://www.caroom.fr/fiche-technique/peugeot/107/poids"),
(M,"206","206","2","2.0 RC 177",None,1100,"zeperfs : 1100 kg DIN annonce par le constructeur ; caradisiac et auto-data.net : 1100 kg"+_d,"https://zeperfs.com/fiche1101-peugeot-206-rc.htm"),
(M,"207","A7","1","GTi 1.6 THP 175",None,1250,"meme voiture que la 207 RC, nom utilise hors de France ; zeperfs : 1250 kg DIN ; auto-data.net : 1250 kg"+_d+" ; la ligne RC en place indique 1225 kg (cars-data.com)","https://zeperfs.com/fiche1366-peugeot-207-rc.htm"),
(M,"207","A7","2","1.4 HDi 68",None,1207,"auto-selection.com (HDi70 FAP Envy 5 portes, 2010) : 1207 kg ; fiches-auto.fr : 1213 kg"+_v,"https://www.auto-selection.com/fiche-technique/peugeot/207/2010/14-hdi70-fap-envy-5p-1031247"),
(M,"2008","A94","1","1.4 HDi 68",None,1090,"caroom.fr et fiches-auto.fr : 1090 kg","https://www.caroom.fr/fiche-technique/peugeot/2008/poids"),
(M,"2008","A94","2","1.6 BlueHDi 75",None,1160,"caroom.fr et fiches-auto.fr : 1160 kg ; largus.fr : 1235 kg, soit 75 kg d ecart"+_d,"https://www.caroom.fr/fiche-technique/peugeot/2008/poids"),
(M,"508","R8","1","PSE Hybrid4 360",None,1850,"zeperfs : 1850 kg DIN, 1925 kg UE ; largus.fr : 1850 kg sans passagers ; fiches-auto.fr : 1925 kg avec conducteur"+_d,"https://zeperfs.com/fiche8788-peugeot-508-ii-pse.htm"),
(M,"306","N3","2","GTi-6 2.0 16v 167",None,1160,"zeperfs : 1160 kg DIN ; fiches-auto.fr : 1160 kg (2.0 boite 6)"+_d,"https://zeperfs.com/fiche287-peugeot-306-s16-premium-gti.htm"),
(M,"Traveller","K0","1","e-Traveller 136 75 kWh",None,2131,"L2 75 kWh ; nextpit.de : 2131 kg ; ev-database (Weight Unladen EU) : 4698 lb = 2131 kg ; base avec conducteur, comme les voisines ADAC","https://www.nextpit.de/e-autos/peugeot-e-traveller-l2-75kwh"),
(M,"Traveller","K0","2","e-Traveller 136",None,2211,"L2 75 kWh ; ev-database (Weight Unladen EU) : 2211 kg ; auto-data.net : a partir de 2136 kg, soit 75 kg d ecart ; base avec conducteur, comme la voisine ADAC","https://ev-database.org/car/2258/Peugeot-e-Traveller-L2-75-kWh"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l501"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
