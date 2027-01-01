LOT="Lot 488 (1er janv. 2027) : Bentley, Aston Martin, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
B_="Bentley"; A="Aston Martin"
_k=" ; poids en ordre de marche"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(B_,"Azure","SZ","2","Azure 6.75 385",None,2610,"carsales.com.au et auto123.com : 2610 kg ; supercars.net : 2610 kg, 385 bhp"+_k,"https://www.carsales.com.au/research/bentley/azure/1995/no-badge"),
(B_,"Continental GT","3W","1","Continental GT Speed W12 625",None,2320,"supercars.net et auto-data.net : 2320 kg ; fiche Bentley Japon 625 PS : 2320 kg"+_k,"https://www.supercars.net/blog/2012-bentley-continental-gt-speed"),
(B_,"Continental GT","3W","1","Continental GT Speed W12 642",None,2320,"encycarpedia.com (642 ps) : 2320 kg ; carsales.com.au MY17 : 2320 kg"+_k,"https://www.encycarpedia.com/bentley/16-continental-gt-speed-coupe"),
(B_,"Continental GT","3W","1","Continental GT3-R V8 580",None,2195,"topspeed.com : kerb weight (EU) 2195 kg ; pistonheads.com : 2195 kg","https://www.pistonheads.com/news/ph-britishcars/bentley-continental-gt3-r-confirmed/30184"),
(B_,"Flying Spur","3S","2","Flying Spur Speed W12 635",None,2437,"carsales.com.au et autoexpress.co.uk : 2437 kg"+_k,"https://www.carsales.com.au/research/bentley/flying-spur/2022/speed/"),
(B_,"Batur","3S","4","Batur W12 750",None,2233,"autocar.co.uk et encycarpedia.com : 2233 kg"+_k,"https://images.cdn.autocar.co.uk/car-review/bentley/batur"),
(A,"Virage","Virage","1","V8 Vantage 5.3 550",None,1990,"carsales.com.au et carexpert.com.au : 1990 kg"+_k,"https://www.carsales.com.au/research/aston-martin/v8/1996/vantage/"),
(A,"Virage","Virage","1","V8 Coupé 5.3 355",None,1950,"astonmartins.com : kerb weight 1950 kg ; ultimatespecs.com : 1950 kg (bas de fourchette de la gamme)","https://astonmartins.com/?p=1204"),
(A,"DB7","DB7","2","DB7 Zagato 5.9 440",None,1740,"autobild.de : 1740 kg, 440 PS ; supercars.net : 1740 kg, boite manuelle"+_k,"https://www.autobild.de/artikel/aston-martin-db7-zagato-38093.html"),
(A,"DB9","VH","2","DB9 GT 5.9 547",None,1785,"supercars.net et auto-data.net : 1785 kg, 547 PS"+_k,"https://www.supercars.net/blog/2015-aston-martin-db9-gt"),
(A,"DBS Superleggera","DBS","1","DBS 770 Ultimate 770",None,1845,"CONSTRUCTEUR: fiche Aston Martin reprise par autointernational.com.my : EU Cert Kerb 1845 kg (coupe) ; autotijd.be : 1845 kg (DIN)","https://autotijd.be/en/weight/aston-martin/dbs/770-ultimate-4333"),
(A,"DB12","DB12","1","DB12 S 700",None,1820,"CONSTRUCTEUR: astonmartin.com : EU kerb weight 1820 kg","https://www.astonmartin.com/en/models/db12-s"),
(A,"Valkyrie","Valkyrie","1","Valkyrie 1155",None,1355,"topgear.com : 1355 kg (DIN) ; manuel du proprietaire cite sur germancarforum.com : unladen mass 1355 kg","https://www.topgear.com/car-news/supercars/aston-martin-valkyrie-all-stats-and-facts-v12-f1-car-road"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l488"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
