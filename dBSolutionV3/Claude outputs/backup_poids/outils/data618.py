LOT="Lot 618 (1er janv. 2027) : Fiat 125, 130, 500, Dino, 124 Spider, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Fiat', '125', '125', '1', 'Special 1.6 100', None, 1040, 'ADAC Herstellerangabe, 125 Special 100 PS 1967-1972, boite manuelle, Leergewicht (EU) : 1040 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/125/1generation/350529/'),
('Fiat', '130', '130', '1', '3.2 V6 165', None, 1615, 'ADAC Herstellerangabe, 130 3.2 V6 Automatik 165 PS 1971-1976, boite automatique, Leergewicht (EU) : 1615 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/130/1generation/265284/'),
('Fiat', '500', '110', '1', '500 D 18', None, 500, 'ADAC Herstellerangabe, 500 D 18 PS 1960-1965, boite manuelle, Leergewicht (EU) : 500 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/500/110-120/286781/'),
('Fiat', '500', '110', '1', '500 F 18', None, 530, 'ADAC Herstellerangabe, 500 F 18 PS 1969-1972, boite manuelle, Leergewicht (EU) : 530 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/500/110-facelift/286782/'),
('Fiat', '500', '110', '1', '500 R 18', None, 525, 'ADAC Herstellerangabe, 500 R 594 cm3 18 PS 1972-1975, boite manuelle, Leergewicht (EU) : 525 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/500/110-facelift/286784/'),
('Fiat', 'Dino', '135', '1', '2.0 V6 160', None, 1280, 'ADAC Herstellerangabe, Dino Coupe 2.0 V6 160 PS 1967-1968, boite manuelle, Leergewicht (EU) : 1280 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/dino/135/265246/'),
('Fiat', 'Dino', '135', '1', '2.4 V6 180', None, 1380, 'ADAC Herstellerangabe, Dino Coupe 2.4 V6 180 PS 1969-1972, boite manuelle, Leergewicht (EU) : 1380 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/dino/135/265247/'),
('Fiat', '124 Sport Spider', '124 AS', '1', '1.4 90', None, 945, 'ADAC Herstellerangabe, 124 Sport Spider 1400 90 PS 1966-1969, boite manuelle, Leergewicht (EU) : 945 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/124-spider/as/265245/'),
('Fiat', '124 Sport Spider', '124 AS', '1', '1.6 110', None, 955, 'ADAC Herstellerangabe, 124 Sport Spider 1600 110 PS 1970-1971, boite manuelle, Leergewicht (EU) : 955 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/124-spider/bs-cs-facelift/265243/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l618"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
