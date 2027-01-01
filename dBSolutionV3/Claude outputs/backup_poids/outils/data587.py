LOT="Lot 587 (1er janv. 2027) : Audi 100 C2 et C1, A6 C4, 90, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Audi', '100', 'C2', '1', '2.1 115', None, 1170, 'ADAC Herstellerangabe, Audi 100 5S 2144 cm3 115 PS 2 portes 1978-1979, boite manuelle, Leergewicht (EU) : 1170 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c2/263191/'),
('Audi', '100', 'C2', '1', '2.1 136', None, 1170, 'ADAC Herstellerangabe, Audi 100 5E 2144 cm3 136 PS 2 portes 1976-1979, boite manuelle, Leergewicht (EU) : 1170 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c2/263189/'),
('Audi', '100', 'C2', '1', '2.0 D 70', None, 1210, 'ADAC Herstellerangabe, Audi 100 2.0 Diesel 5D 70 PS 2 portes 1978-1979, boite manuelle, Leergewicht (EU) : 1210 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c2/263211/'),
('Audi', '100', 'C1', '1', '1.8 80', None, 1050, 'ADAC Herstellerangabe, Audi 100 1.8 80 PS 2 portes 1968-1971, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c1/264900/'),
('Audi', '100', 'C1', '1', '1.8 90', None, 1060, 'ADAC Herstellerangabe, Audi 100 1.8 S 90 PS 2 portes 1968-1971, boite manuelle, Leergewicht (EU) : 1060 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/100/c1/264895/'),
('Audi', 'A6', 'C4', '1', '1.8 125', None, 1370, 'ADAC Herstellerangabe, A6 1.8 125 PS 1995-1997, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/a6/c4/973880/'),
('Audi', 'A6', 'C4', '1', '2.0 115', None, 1355, 'ADAC Herstellerangabe, A6 2.0 115 PS 1996-1997, boite manuelle, Leergewicht (EU) : 1355 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/a6/c4/952975/'),
('Audi', 'A6', 'C4', '1', '1.9 TDI 90', None, 1400, 'ADAC Herstellerangabe, A6 1.9 TDI 90 PS 1994-1997, boite manuelle, Leergewicht (EU) : 1400 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/a6/c4/972993/'),
('Audi', 'A6', 'C4', '1', '2.5 TDI 140', None, 1460, 'ADAC Herstellerangabe, A6 2.5 TDI 140 PS 1994-1997, boite manuelle, Leergewicht (EU) : 1460 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/a6/c4/973006/'),
('Audi', '90', 'B3', '1', '2.0 115', None, 1110, 'ADAC Herstellerangabe, Audi 90 2.0 E 115 PS 1987-1991, boite manuelle, Leergewicht (EU) : 1110 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/90/b3/253733/'),
('Audi', '90', 'B3', '1', '2.3 136', None, 1170, 'ADAC Herstellerangabe, Audi 90 2.3 E 136 PS 1987-1989, boite manuelle, Leergewicht (EU) : 1170 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/90/b3/253738/'),
('Audi', '90', 'B3', '1', '2.3 20V 170', None, 1200, 'ADAC Herstellerangabe, Audi 90 2.3 20V 170 PS 1989-1990, boite manuelle, Leergewicht (EU) : 1200 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/90/b3/253734/'),
('Audi', '90', 'B2', '1', '2.0 115', None, 1060, 'ADAC Herstellerangabe, Audi 90 2.0 115 PS 1984-1986, boite manuelle, Leergewicht (EU) : 1060 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/audi/90/b2/254051/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l587"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
