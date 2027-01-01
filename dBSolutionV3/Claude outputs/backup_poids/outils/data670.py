LOT="Lot 670 (1er janv. 2027) : Glas Isar, DKW, Borgward, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Glas', 'Isar', 'T', '1', 'T 600 0.6 20', None, 650, 'ADAC Herstellerangabe, Goggomobil T 600 20 PS 1958-1959, boite manuelle, Leergewicht (EU) : 650 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/glas/goggomobil-isar/1generation/283620/'),
('DKW', 'F12', 'F12', '1', '0.9 45', None, 770, 'ADAC Herstellerangabe, F12 45 PS 1965, boite manuelle, Leergewicht (EU) : 770 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/dkw/f-11-f-12/1generation/283468/'),
('DKW', 'F89 Meisterklasse', 'F89', '1', '0.7 23', None, 860, 'ADAC Herstellerangabe, Meisterklasse Limousine F 89 P 23 PS 1950-1954, boite manuelle, Leergewicht (EU) : 860 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/dkw/meisterklasse/1generation/348063/'),
('DKW', 'F91 Sonderklasse', 'F91', '1', '0.9 34', None, 910, 'ADAC Herstellerangabe, Sonderklasse Limousine Normal 34 PS 1953-1955, boite manuelle, Leergewicht (EU) : 910 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/dkw/sonderklasse/1generation/348056/'),
('DKW', 'Munga', 'Munga', '1', '0.9 40', None, 1085, 'ADAC Herstellerangabe, Munga Wanne F91/4 40 PS 1956-1958, boite manuelle, Leergewicht (EU) : 1085 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/dkw/munga/1generation/283472/'),
('Borgward', 'Isabella', 'Isabella', '1', '1.5 60', None, 1070, 'ADAC Herstellerangabe, Isabella 60 PS 1954-1961, boite manuelle, Leergewicht (EU) : 1070 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/borgward/isabella/1generation/283672/'),
('Borgward', 'Isabella', 'Isabella', '1', 'TS 1.5 75', None, 1090, 'ADAC Herstellerangabe, Isabella TS 75 PS 1955-1961, boite manuelle, Leergewicht (EU) : 1090 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/borgward/isabella/1generation/283673/'),
('Borgward', 'P100', 'P100', '1', '2.2 L6 100', None, 1340, 'ADAC Herstellerangabe, P 100 100 PS 1959-1961, boite manuelle, Leergewicht (EU) : 1340 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/borgward/p-100/1generation/283685/'),
('Borgward', 'Hansa 1500', 'Hansa 1500', '1', '1.5 48', None, 1110, 'ADAC Herstellerangabe, Hansa 1500 2 portes 48 PS 1949-1950, boite manuelle, Leergewicht (EU) : 1110 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/borgward/hansa-1500-1800/1generation/283696/'),
('Borgward', 'Hansa 1800', 'Hansa 1800', '1', '1.8 60', None, 1140, 'ADAC Herstellerangabe, Hansa 1800 2 portes 60 PS 1952-1953, boite manuelle, Leergewicht (EU) : 1140 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/borgward/hansa-1500-1800/1generation/283698/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l670"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
