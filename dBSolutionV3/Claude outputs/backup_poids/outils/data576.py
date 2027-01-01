LOT="Lot 576 (1er janv. 2027) : Opel Senator, Monza, GT, Frontera, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Opel', 'Senator', 'Senator A', '1', '2.5 136', None, 1370, 'ADAC Herstellerangabe, Senator 2.5 E 1981, 136 PS, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/senator/a/298471/'),
('Opel', 'Senator', 'Senator A', '1', '2.8 140', None, 1370, 'ADAC Herstellerangabe, Senator 2.8 S 1978, 140 PS, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/senator/a/298473/'),
('Opel', 'Senator', 'Senator A', '1', '3.0 E 180', None, 1370, 'ADAC Herstellerangabe, Senator 3.0 E 1978, 180 PS, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/senator/a/298474/'),
('Opel', 'Senator', 'Senator B', '1', '2.6 150', None, 1530, 'ADAC Herstellerangabe, Senator 2.6i 1990, 150 PS, boite manuelle, Leergewicht (EU) : 1530 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/senator/b-facelift/253126/'),
('Opel', 'Senator', 'Senator B', '1', '3.0 177', None, 1530, 'ADAC Herstellerangabe, Senator 3.0i 1988, 177 PS, boite manuelle, Leergewicht (EU) : 1530 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/senator/b/341436/'),
('Opel', 'Senator', 'Senator B', '1', '3.0 24V 204', None, 1570, 'ADAC Herstellerangabe, Senator 3.0i 24V 1989, 204 PS, boite manuelle, Leergewicht (EU) : 1570 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/senator/b-facelift/253124/'),
('Opel', 'Monza', 'Monza', '1', '2.5 136', None, 1370, 'ADAC Herstellerangabe, Monza 2.5 E 1981, 136 PS, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/monza/a/286218/'),
('Opel', 'Monza', 'Monza', '1', '3.0 E 180', None, 1375, 'ADAC Herstellerangabe, Monza 3.0 E 1978, 180 PS, boite manuelle, Leergewicht (EU) : 1375 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/monza/a/286216/'),
('Opel', 'GT', 'GT', '1', '1.1 60', None, 845, 'ADAC Herstellerangabe, GT 1100 1968, 60 PS, boite manuelle, Leergewicht (EU) : 845 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/gt/1generation/265574/'),
('Opel', 'GT', 'GT', '1', '1.9 90', None, 940, 'ADAC Herstellerangabe, GT 1900, 90 PS, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/gt/1generation/265575/'),
('Opel', 'Frontera', 'Frontera A', '1', '2.4 125', None, 1723, 'ADAC Herstellerangabe, Frontera 2.4 1992, 125 PS, 5 portes, boite manuelle, Leergewicht (EU) : 1723 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/frontera/a/286210/'),
('Opel', 'Frontera', 'Frontera A', '1', '2.3 TD 100', None, 1784, 'ADAC Herstellerangabe, Frontera 2.3 TD 1992, 100 PS, 5 portes, boite manuelle, Leergewicht (EU) : 1784 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/frontera/a/286211/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l576"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
