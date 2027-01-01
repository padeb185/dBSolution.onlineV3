LOT="Lot 604 (1er janv. 2027) : Peugeot 104, 205, 304, 305, 504, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Peugeot', '205', '205', '1', '1.8 D 60', None, 846, 'ADAC Herstellerangabe, 205 1.8 D GL 60 PS 5 portes 1983-1989, boite manuelle, Leergewicht (EU) : 846 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/205/1generation/256628/'),
('Peugeot', '504', '504', '1', '2.3 D 70', None, 1300, 'ADAC Herstellerangabe, 504 2.3 Diesel GL 70 PS 1976-1979, boite manuelle, Leergewicht (EU) : 1300 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/504/1generation-facelift-2/350265/'),
('Peugeot', '504', '504', '1', 'Injection 2.0 106', None, 1230, 'ADAC Herstellerangabe, 504 2.0 TI 106 PS 1976-1979, boite manuelle, Leergewicht (EU) : 1230 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/504/1generation-facelift-2/350266/'),
('Peugeot', '104', '104', '1', '954 46', None, 770, 'ADAC Herstellerangabe, 104 954 cm3 46 PS 4 portes 1972-1974, boite manuelle, Leergewicht (EU) : 770 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/104/1generation/350166/'),
('Peugeot', '104', '104', '1', '1.1 57', None, 815, 'ADAC Herstellerangabe, 104 GL6 1124 cm3 57 PS 4 portes 1976-1979, boite manuelle, Leergewicht (EU) : 815 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/104/1generation-facelift/266444/'),
('Peugeot', '305', '581', '1', '1.5 74', None, 915, 'ADAC Herstellerangabe, 305 1.5 GR 73 PS 1978-1985, boite manuelle, Leergewicht (EU) : 915 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/305/1generation/263388/'),
('Peugeot', '305', '581', '2', '1.5 74', None, 915, 'ADAC Herstellerangabe, 305 1.5 GR 73 PS 1978-1985, boite manuelle, Leergewicht (EU) : 915 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/305/1generation/263388/'),
('Peugeot', '305', '581', '2', '1.9 D 65', None, 1010, 'ADAC Herstellerangabe, 305 1.9 Diesel GRD 65 PS 1983-1985, boite manuelle, Leergewicht (EU) : 1010 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/305/1generation/263377/'),
('Peugeot', '304', '304', '1', '1.3 65', None, 900, 'ADAC Herstellerangabe, 304 1.3 65 PS 1969-1972, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/304/1generation/295702/'),
('Peugeot', '304', '304', '1', '1.3 S 75', None, 930, 'ADAC Herstellerangabe, 304 1.3 S 75 PS 1974-1976, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/304/1generation/295715/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l604"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
