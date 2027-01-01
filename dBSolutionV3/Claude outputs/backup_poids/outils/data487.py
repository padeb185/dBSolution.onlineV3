LOT="Lot 487 (1er janv. 2027) : McLaren, Lamborghini, Maserati, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="McLaren"; L="Lamborghini"; A="Maserati"
_n=" ; base DIN (pleins faits, sans conducteur), comme les variantes voisines"
_s=" ; ATTENTION base differente : dry weight (poids a sec), comme les Lamborghini voisines de ce fichier"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"MP4-12C","P11","1","3.8 V8 Biturbo 600",None,1434,"CONSTRUCTEUR: fiche McLaren du 14/02/2011 reprise par allcarindex.com : DIN weight 1434 kg, dry weight 1336 kg","https://allcarindex.com/blog/official-performance-data-and-technical-specification-for-new-mclaren-mp4-12c-announced"),
(M,"MP4-12C Spider","P11","1","3.8 V8 Biturbo 625",None,1474,"zeperfs.com : 1474 kg (DIN) ; auto-data.net : 1474 kg"+_n,"https://zeperfs.com/it/fiche4461-mclaren-mp4-12c-spider.htm"),
(M,"675LT Spider","P11","3","3.8 V8 Biturbo 675",None,1368,"encycarpedia.com et auto-data.net : 1368 kg ; 1270 kg a sec selon McLaren"+_n,"https://www.encycarpedia.com/mclaren/16-675lt-spider-cabrio"),
(M,"570S","P13","1","620R 3.8 V8 Biturbo 620",None,1386,"caradvice.com.au : 1386 kg (1282 kg a sec) ; auto-data.net et cityam.com : 1386 kg"+_n,"https://www.caradvice.com.au/876883/2020-mclaren-620r-review/"),
(M,"Speedtail","BP23","1","4.0 V8 Biturbo Hybride 1070",None,1597,"CONSTRUCTEUR: cars.mclaren.com : DIN kerb weight 1597 kg (1499 kg a sec sur cette page)","https://cars.mclaren.com/gb-en/ultimate-models/mclaren-speedtail/specification"),
(M,"Elva","P17","1","4.0 V8 Biturbo 815",None,1269,"CONSTRUCTEUR: cars.mclaren.com : DIN kerb weight 1269 kg (1148 kg a sec)","https://cars.mclaren.com/en/ultimate-models/mclaren-elva"),
(L,"Murciélago","Murciélago","2","LP670-4 SV 6.5 V12 670",None,1565,"fiche technique reprise par promotor.ro : dry weight 1565 kg ; lambocars.com : 1565 kg"+_s,"https://www.lambocars.com/murcielago-lp670-4-superveloce-specs-performance/"),
(L,"Reventón","Murciélago","1","6.5 V12 650",None,1665,"autoevolution.com et zeperfs.com : 1665 kg, meme valeur que la Murcielago LP640 de ce fichier"+_s,"https://www.autoevolution.com/engine/lamborghini-reventon-2008-65-v12.html"),
(L,"Aventador","LB834","1","LP750-4 SV 6.5 V12 750",None,1525,"autocar.co.uk : Lamborghini annonce 1525 kg a sec ; carexpert.com.au et autoexpress.co.uk : 1525 kg"+_s,"https://www.autocar.co.uk/node/66414"),
(L,"Sian","LB834","1","FKP 37 6.5 V12 Hybride 819",None,1595,"italpassion.fr et encycarpedia.com : 1595 kg ; evo.co.uk : 1600 kg a sec"+_s,"https://www.italpassion.fr/en/cars/lamborghini-sian-fkp-37/"),
(L,"Veneno","LB834","1","6.5 V12 750",None,1450,"communique repris par supercars.net : dry weight 1450 kg ; lambocars.com : 1450 kg"+_s,"https://www.supercars.net/blog/?p=227995"),
(L,"Huracán","LB724","2","Sterrato 5.2 V10 610",None,1470,"carsales.com.au et evo.co.uk : 1470 kg a sec selon Lamborghini"+_s,"https://www.carsales.com.au/editorial/details/2023-lamborghini-huracan-sterrato-up-close-138866"),
(L,"Sesto Elemento","Sesto Elemento","1","5.2 V10 570",None,999,"CONSTRUCTEUR: lamborghini.com : curb weight 999 kg ; lambocars.com parle de poids a sec","https://www.lamborghini.com/en-en/history/few-off/sesto-elemento"),
(A,"GranCabrio","M145","1","Sport 4.7 V8 450",None,1980,"autocar.co.uk et carexpert.com.au : 1980 kg, 450 ch ; meme valeur que la 440 de ce fichier","https://www.autocar.co.uk/node/245940"),
(A,"MC20 Cielo","M240","1","3.0 V6 Nettuno 630",None,1534,"adac.de : 1534 kg (Leergewicht EU) ; auto-data.net : 1540 kg ; meme source que le coupe de ce fichier","https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/maserati/mc20/1generation/340254/"),
(A,"MCPura Cielo","M240","2","3.0 V6 Nettuno 630",None,1560,"CONSTRUCTEUR: catalogue Maserati : homologated weight 3439 lb ; auto-data.net : 1560 kg","https://www.maserati.com/content/dam/maserati/worldwide/brochures/catalogues/mcpura/mcpura-digital-catalogue-us.pdf"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l487"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
