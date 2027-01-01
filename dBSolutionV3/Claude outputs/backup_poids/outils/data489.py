LOT="Lot 489 (1er janv. 2027) : Mercedes-AMG, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Mercedes-AMG"
_d=" ; base DIN (sans conducteur), comme les variantes voisines"
_e=" ; ATTENTION base differente : poids sans doute EG (avec conducteur, 75 kg de plus que DIN), alors que les voisines sont en DIN"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"C 63","W204","1","C 63 Performance 487",None,1655,"auto-data.net (version 2011, 487 ch) : 1655 kg ; zeperfs.com (487 ch, 2009-2015) : 1730 kg, soit 75 kg de plus avec conducteur ; meme valeur que la C 63 457 de la phase"+_d,"https://zeperfs.com/en/fiche3573-mercedes-c-63-amg-ppp.htm"),
(M,"C 63","W204","2","C 63 Performance 487",None,1655,"auto-data.net : 1655 kg ; zeperfs.com : 1730 kg, soit 75 kg de plus avec conducteur"+_d,"https://www.auto-data.net/en/mercedes-benz-c-class-w204-facelift-2011-amg-c-63-performance-package-v8-487hp-amg-speedshift-mct-47340"),
(M,"C 63","W204","2","C 63 Black Series 517",None,1635,"autobild.de : 1635 kg (DIN) ; auto-motor-und-sport.de : 1710 kg, soit 75 kg de plus avec conducteur"+_d,"https://www.autobild.de/artikel/mercedes-amg-c-63-black-series-v8-517-ps-300-km-h-c-klasse-21515535.html"),
(M,"E 53","W213","1","E 53 435",None,1870,"auto-data.net : 1870 kg ; autoplenum.de : 1945 kg, soit 75 kg de plus avec conducteur"+_d,"https://www.auto-data.net/en/mercedes-benz-e-class-w213-amg-e-53-435hp-eq-boost-4matic-amg-speedshift-tct-35215"),
(M,"E 63","W213","1","E 63 571",None,1875,"CONSTRUCTEUR: tableau Mercedes-AMG repris par echo24.de : 1875 kg DIN, 1950 kg EG"+_d,"https://www.echo24.de/leben/auto/mercedes-amg-e-63-s-2017-ist-neu-motor-design-zr-7031587.html"),
(M,"E 63","W213","1","E 63 S 612",None,1880,"CONSTRUCTEUR: tableau Mercedes-AMG repris par echo24.de : 1880 kg DIN, 1955 kg EG ; la phase 2 de ce fichier est en EG (2010 kg)","https://www.echo24.de/leben/auto/mercedes-amg-e-63-s-2017-ist-neu-motor-design-zr-7031587.html"),
(M,"S 65","W220","2","S 65 612",None,2220,"encycarpedia.com et autoplenum.de : 2220 kg, 612 PS"+_e,"https://www.encycarpedia.com/de/mercedes/03-s-65-amg-lwb-limousine"),
(M,"CLK 63","C209","2","CLK 63 Black Series 507",None,1760,"auto-motor-und-sport.de et autoplenum.de : 1760 kg"+_e,"https://www.auto-motor-und-sport.de/test/mercedes-clk-63-amg-black-series-auf-nordschleife-und-hockenheimring/technische-daten/"),
(M,"SLC 43","R172","2","SLC 43 367",None,1520,"auto-data.net : 1520 kg ; motorspec.net : 1595 kg, soit 75 kg de plus avec conducteur"+_d,"https://www.auto-data.net/en/mercedes-benz-slc-r172-facelift-2016-amg-slc-43-v6-367hp-9g-tronic-22634"),
(M,"SLC 43","R172","2","SLC 43 390",None,1520,"auto-data.net : 1520 kg ; ultimatespecs.com : 1595 kg, soit 75 kg de plus avec conducteur"+_d,"https://www.auto-data.net/en/mercedes-benz-slc-r172-facelift-2016-amg-slc-43-v6-390hp-9g-tronic-37920"),
(M,"SLS","C197","1","SLS Black Series 631",None,1550,"CONSTRUCTEUR: communique Mercedes repris par motorsport.com : DIN kerb weight 1550 kg"+_d,"https://www.motorsport.com/automotive/news/the-new-mercedes-benz-sls-amg-coup-black-series/?t=amg&s=1"),
(M,"GT","C190","2","GT Black Series 730",None,1540,"mbpassion.de : 1540 kg DIN, 1615 kg UE ; autobild.de : 1540 kg DIN ; adac.de : 1615 kg (UE)"+_d,"https://mbpassion.de/2020/08/technische-superlative-der-mercedes-amg-gt-black-series/"),
(M,"GL 63","X166","1","GL 63 557",None,2505,"auto-data.net : 2505 kg ; auto-motor-und-sport.de : 2580 kg (haut de gamme GL X166), soit 75 kg de plus avec conducteur"+_d,"https://www.auto-data.net/en/compare&carId1=18790&carId2=&carId3="),
(M,"ONE","C298","1","1.6 V6 Turbo Hybride 1063",None,1695,"CONSTRUCTEUR: mercedes-amg.com : kerb weight according to DIN 1695 kg","https://mercedes-amg.com/en/vehicles/amg-one/hypercar.html"),
(M,"SL 73","R129","2","SL 73 525",None,1975,"encycarpedia.com : 1975 kg ; auto-motor-und-sport.de : 2050 kg, soit 75 kg de plus avec conducteur"+_d,"https://www.encycarpedia.com/mercedes/99-sl-73-amg-spider"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l489"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
