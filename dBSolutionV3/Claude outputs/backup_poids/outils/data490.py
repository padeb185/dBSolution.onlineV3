LOT="Lot 490 (1er janv. 2027) : Mercedes-Benz, fiches constructeur reproduites ou catalogues concordants"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
M="Mercedes-Benz"
_d=" ; base DIN (sans conducteur), comme les variantes voisines"
_e=" ; ATTENTION base differente : EG (avec conducteur 68 kg et bagages 7 kg)"
_p="https://mercedes-benz-publicarchive.com/marsClassic/en/instance/ko/"
R=[ # marque, modele, generation, phase, variante, livres (None si fiche europeenne), kg, note (prefixe CONSTRUCTEUR: si donnees constructeur), url
(M,"Classe C","W202","2","C 230 150",None,1410,"CONSTRUCTEUR: archives publiques Mercedes-Benz, C 230 / W 202 E 23 (07.1997-06.1998) : kerb weight 1410 kg ; auto-data.net : 1410 kg (5G-TRONIC) ; ATTENTION base (DIN ou EG) non vue, les voisines cars-data sont environ 100 kg plus bas",_p+"C-230.xhtml?oid=5495"),
(M,"Classe C","W203","1","C 230 Kompressor 197",None,1425,"Sportcoupe CL203 : auto-data.net 1425 kg (5G-TRONIC) ; autoplenum.de 1500 kg (boite manuelle), soit 75 kg d ecart (EG)"+_d,"https://www.auto-data.net/en/mercedes-benz-c-class-sport-coupe-cl203-c-230-kompressor-197hp-automatic-41117"),
(M,"Classe C","W203","2","C 160 Kompressor 122",None,1390,"Sportcoupe CL203 : auto-data.net 1390 kg ; ultimatespecs 1465 kg, soit 75 kg d ecart (EG)"+_d,"https://www.auto-data.net/en/mercedes-benz-c-class-sport-coupe-cl203-facelift-2004-c-160-122hp-12604"),
(M,"CLA","C117","1","CLA 220 184",None,1455,"CLA 220 4MATIC DCT : auto-data.net 1455 kg (fiche facelift 2016) ; autoplenum.de 1530 kg (2013-2016), soit 75 kg d ecart (EG)"+_d,"https://www.auto-data.net/en/mercedes-benz-cla-coupe-c117-facelift-2016-cla-220-184hp-4matic-dct-23524"),
(M,"CLA","C174","1","CLA 220 190",None,1705,"CONSTRUCTEUR: ADAC (Herstellerangabe), CLA 220 AMG Line Plus 8G-eDCT, traction, moteur 190 PS : Leergewicht (EU) 1705 kg ; angurten.de : 1705 kg ; base EU (avec conducteur)","https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/mercedes-benz/cla/174-178/346580/"),
(M,"Classe S","W220","1","S 280 204",None,1770,"auto-data.net (1998-2002) et ultimatespecs : 1770 kg ; meme valeur aux archives Mercedes-Benz pour 2002-2005, en EC 92/21"+_e,"https://www.auto-data.net/en/mercedes-benz-s-class-w220-s-280-v6-204hp-5g-tronic-13056"),
(M,"Classe S","W220","2","S 280 204",None,1770,"CONSTRUCTEUR: archives publiques Mercedes-Benz, S 280 / W 220 E 28 (2002-2005) : 1770 kg selon EC 92/21"+_e,_p+"S-280.xhtml?oid=2461746"),
(M,"SLK","R170","1","SLK 200 Kompressor 192",None,1250,"auto-data.net : 1250 kg ; archives publiques Mercedes-Benz : 1325 kg selon EC 92/21, soit 75 kg d ecart"+_d,"https://www.auto-data.net/en/mercedes-benz-slk-r170-slk-200-kompressor-192hp-41298"),
("Mercedes-AMG","C 30 CDI","W203","1","C 30 CDI 231",None,1580,"auto-data.net : 1580 kg ; archives publiques Mercedes-Benz : 1655 kg selon EC 92/21, soit 75 kg d ecart"+_d,"https://www.auto-data.net/de/mercedes-benz-c-class-w203-amg-c-30-cdi-231hp-automatic-12580"),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l490"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
