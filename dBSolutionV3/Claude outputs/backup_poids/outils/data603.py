LOT="Lot 603 (1er janv. 2027) : Renault Express, Fregate, Peugeot 205, 504, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Renault', 'Express', 'F40', '1', '1.9 D 64', None, 935, 'ADAC Herstellerangabe, Rapid Combi RN64 1870 cm3 64 PS 3 portes 1991-1998, boite manuelle, Leergewicht (EU) : 935 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/rapid/1generation-facelift/984427/'),
('Renault', 'Frégate', 'R1100', '1', 'Étendard 2.1 77', None, 1310, 'ADAC Herstellerangabe, Fregate Grand Luxe 2126 cm3 77 PS 1956-1960, boite manuelle, Leergewicht (EU) : 1310 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/fregate/1generation/350109/'),
('Peugeot', '205', '205', '1', '1.0 45', None, 742, 'ADAC Herstellerangabe, 205 1.0 GL 45 PS 5 portes 1983-1984, boite manuelle, Leergewicht (EU) : 742 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/205/1generation/256638/'),
('Peugeot', '205', '205', '1', '1.1 55', None, 745, 'ADAC Herstellerangabe, 205 1.1 XE 54 PS 3 portes 1989, boite manuelle, Leergewicht (EU) : 745 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/205/1generation/256650/'),
('Peugeot', '205', '205', '1', '1.4 75', None, 810, 'ADAC Herstellerangabe, 205 1.4 Kat. XS 75 PS 3 portes 1989-1990, boite manuelle, Leergewicht (EU) : 810 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/205/1generation/256641/'),
('Peugeot', '504', '504', '1', '1.8 79', None, 1160, 'ADAC Herstellerangabe, 504 1.8 L 79 PS 1974, boite manuelle, Leergewicht (EU) : 1160 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/504/1generation/350245/'),
('Peugeot', '504', '504', '1', '2.0 93', None, 1230, 'ADAC Herstellerangabe, 504 2.0 93 PS 1970-1973, boite manuelle, Leergewicht (EU) : 1230 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/504/1generation/350236/'),
('Peugeot', '504', '504', '1', '2.1 D 65', None, 1280, 'ADAC Herstellerangabe, 504 2.1 Diesel 65 PS 1971-1973, boite manuelle, Leergewicht (EU) : 1280 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/504/1generation/350237/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l603"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
