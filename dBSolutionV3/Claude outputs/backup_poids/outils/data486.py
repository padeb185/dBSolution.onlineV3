LOT="Lot 486 (1er janv. 2027) : Porsche, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
P="Porsche"
_d=" ; base DIN (sans conducteur), comme les variantes voisines"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(P,"911","996","2","Turbo 420",None,1540,"autozine.org : 1540 kg (Turbo 996, 420 ch) ; meme voiture et meme valeur que la phase 1 deja en place"+_d,"https://www.autozine.org/Archive/Porsche/old/996_Turbo.html"),
(P,"911","997","1","Targa 4 325",None,1510,"auto-data.net : 1510 kg (boite manuelle) ; encycarpedia.com : 1585 kg, soit 75 kg de plus (norme CE avec conducteur)"+_d,"https://www.auto-data.net/en/porsche-911-targa-997-targa-4-3.6-325hp-36753"),
(P,"911","997","1","GT3 RS 415",None,1375,"carsales.com.au : 1375 kg ; Porsche Classic : 20 kg de moins que la GT3 (1395 kg dans ce fichier)"+_d,"https://www.carsales.com.au/research/porsche/911/2006/gt3-rs/268756ec-5d84-4fe3-988f-c2a4f7391082/"),
(P,"911","991","1","Targa 4 350",None,1540,"CONSTRUCTEUR: fiche Porsche USA 2014 : 3395 lb boite manuelle ; auto-data.net : 1540 kg","https://www.newsroom.porsche.com/dam/jcr:77b0aa7b-528a-44a0-9ee9-ea21d8fdf206/2014_Tech_Specs_Porsche_911_Targa_Models.pdf.PDF"),
(P,"911","991","1","Targa 4S 400",None,1555,"CONSTRUCTEUR: fiche Porsche USA 2014 : 3428 lb boite manuelle","https://www.newsroom.porsche.com/dam/jcr:77b0aa7b-528a-44a0-9ee9-ea21d8fdf206/2014_Tech_Specs_Porsche_911_Targa_Models.pdf.PDF"),
(P,"911","992","1","Sport Classic 550",None,1570,"autodata1.com : 1570 kg ; fiche Porsche USA 2023 : 3468 lb (1573 kg), boite manuelle"+_d,"https://www.autodata1.com/en/car/porsche/911/911-992-sport-classic-37-550-hp"),
(P,"911","992","2","GT3 S/C 510",None,1497,"CONSTRUCTEUR: porsche.com : unladen weight (DIN) 1497 kg","https://www.porsche.com/australia/models/911/911-gt3-s-c/911-gt3-s-c/"),
(P,"911","992","2","Spirit 70 541",None,1675,"CONSTRUCTEUR: fiche Porsche : unladen weight (DIN) 1675 kg, (EU) 1750 kg","https://configurator.porsche.cn/en-WW/model-start/911/992352/technical-data"),
(P,"Boxster","987","1","Boxster RS 60 Spyder 303",None,1355,"zeperfs.com : 1355 kg (DIN), 1430 kg (UE) ; autoplenum.de : 1355 kg"+_d,"https://zeperfs.com/fiche2240-porsche-boxster-ii-rs-60.htm"),
(P,"Cayman","981c","1","Cayman GTS 340",None,1345,"CONSTRUCTEUR: fiche Porsche USA 2015 : 2965 lb boite manuelle (bas de fourchette) ; auto-data.net : 1345 kg","https://newsroom.porsche.com/dam/jcr:edba1e37-315e-4dc2-bf1c-84fac14ab621/2015_Boxster_GTS_and_Cayman_GTS_Technical_Specifications.pdf.PDF"),
(P,"Cayenne","92A","1","Cayenne Turbo 500",None,2170,"auto-data.net et autozine.nl : 2170 kg (Tiptronic, seule boite)"+_d,"https://www.auto-data.net/en/porsche-cayenne-ii-turbo-4.8-v8-500hp-tiptronic-31402"),
(P,"Panamera","971","1","Panamera Turbo S E-Hybrid 680",None,2310,"kfz-auskunft.de : 2310 kg ; vision-mobility.de : 2310 kg, mais libelle EG (avec conducteur) : base a confirmer","https://www.kfz-auskunft.de/news/24003.html"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l486"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
