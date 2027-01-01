LOT="Lot 485 (1er janv. 2027) : Ferrari, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
F="Ferrari"
_o=" ; ordre de marche, conducteur non precise"
_s="https://sbraceengineering.co.uk/ferrari-specialists/ferrari-models-2010-to-2019/"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(F,"550","F133","1","Barchetta 485",None,1690,"kerb weight 1690 kg chez carsales, encycarpedia et SB Race Engineering ; ferrari.com : meme poids que la 550 Maranello"+_o,"https://www.ferrari.com/en-EN/auto/550-barchetta-pininfarina"),
(F,"575M","F133","2","Superamerica 540",None,1790,"Minimum kerbweight 1790 kg chez Top Gear, 1790 chez Parkers et SB Race Engineering ; carsales : 1895"+_o,"https://www.topgear.com/car-reviews/ferrari/superamerica-2dr/spec"),
(F,"599","F141","1","SA Aperta 670",None,1705,"Kerb weight 1705 kg (dry weight 1595) dans la fiche technique reproduite par motorward.com et myautoworld.com"+_o,"https://www.motorward.com/2010/09/ferrari-sa-aperta-technical-specs/"),
(F,"F12","F152","1","F12tdf 780",None,1520,"Kerb weight 1520 kg (dry weight 1415) chez SB Race Engineering, supercars.net et cars.com"+_o,_s+"ferrari-f12-tdf"),
(F,"360","F131","1","Challenge Stradale 425",None,1280,"1280 kg chez cars.co.za (360 Modena : 1390) et auto-data.net ; ferrari.com : 110 kg de moins que la 360 Modena ; 1180 = poids a sec"+_o,"https://ferrari.com/en-GB/auto/challenge-stradale"),
(F,"F430","F131 EVO","1","Scuderia 510",None,1350,"Kerb weight 1350 kg (dry weight 1250) dans la fiche technique recopiee sur flickr.com, 1350 aussi chez auto-data.net"+_o,"https://flic.kr/photos/bob_karol/2075311258"),
(F,"F430","F131 EVO","1","Scuderia Spider 16M 510",None,1440,"CONSTRUCTEUR: communique Ferrari Scuderia Spider 16M du 09/11/2008 recopie sur acurazine.com, kerb weight 1440 kg (dry weight 1340)"+_o,"https://acurazine.com/forums/automotive-news-6/ferrari-f430-news-%2A%2Asp1-news-page-12-%2A%2A-107548/page11"),
(F,"458","F142","1","Spider 570",None,1535,"Kerb weight 1535 kg (dry weight 1430) chez SB Race Engineering et carsales"+_o,_s+"ferrari-458-spider"),
(F,"458","F142","1","Speciale 605",None,1395,"Kerb weight 1395 kg (dry weight 1290) chez SB Race Engineering, 1395 chez Top Gear et carsales"+_o,_s+"ferrari-458-speciale/"),
(F,"458","F142","1","Speciale A 605",None,1445,"Kerb weight 1445 kg chez carsales et auto-data.net"+_o,"https://www.carsales.com.au/research/ferrari/458-speciale/2015/a"),
(F,"488","F142M","1","Pista 720",None,1385,"Kerb weight 1385 kg chez CarExpert et CarsGuide (poids a sec annonce : 1280)"+_o,"https://www.carexpert.com.au/ferrari/488/2019-pista-js5okgwo20190701"),
(F,"488","F142M","1","Pista Spider 720",None,1485,"Minimum kerbweight 1485 kg chez Top Gear, 1485 chez CarExpert"+_o,"https://www.topgear.com/car-reviews/ferrari/2dr-auto/spec-3"),
(F,"Monza","F176","1","SP1 810",None,1500,"CONSTRUCTEUR: fiche Ferrari Monza SP1 et SP2 reprise par conceptcarz.com ; ATTENTION base differente : dry weight (poids a sec, avec options d allegement), seule masse imprimee par Ferrari","https://www.conceptcarz.com/w28839/ferrari-monza-sp1.aspx"),
(F,"Monza","F176","1","SP2 810",None,1520,"CONSTRUCTEUR: fiche Ferrari Monza SP1 et SP2 reprise par conceptcarz.com ; ATTENTION base differente : dry weight (poids a sec, avec options d allegement), seule masse imprimee par Ferrari","https://www.conceptcarz.com/w28839/ferrari-monza-sp1.aspx"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l485"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
