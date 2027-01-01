LOT="Lot 669 (1er janv. 2027) : Glas Goggomobil, DKW, Auto Union 1000, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Glas', 'Goggomobil T 250', 'T', '1', '250 2T 14', None, 415, 'ADAC Herstellerangabe, Goggomobil 250 14 PS 1955-1969, boite manuelle, Leergewicht (EU) : 415 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/glas/goggomobil/1generation/283613/'),
('DKW', 'F93', 'F93', '1', '0.9 38', None, 930, 'ADAC Herstellerangabe, DKW 3=6 Limousine Normal 2 portes 38 PS 1955-1957, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/dkw/36/1generation/283491/'),
('DKW', 'F93', 'F93', '1', '0.9 40', None, 950, 'ADAC Herstellerangabe, DKW 3=6 Limousine Spezial 2 portes 40 PS 1957-1959, boite manuelle, Leergewicht (EU) : 950 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/dkw/36/1generation/283496/'),
('DKW', 'Junior', 'Junior', '1', '0.75 34', None, 700, 'ADAC Herstellerangabe, Junior 34 PS 1959-1962, boite manuelle, Leergewicht (EU) : 700 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/dkw/junior/1generation/283464/'),
('DKW', 'Junior', 'Junior', '1', 'de Luxe 0.8 34', None, 710, 'ADAC Herstellerangabe, Junior de Luxe 34 PS 1961-1963, boite manuelle, Leergewicht (EU) : 710 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/dkw/junior/1generation/283465/'),
('DKW', 'F12', 'F12', '1', '0.9 40', None, 750, 'ADAC Herstellerangabe, F12 40 PS 1963-1965, boite manuelle, Leergewicht (EU) : 750 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/dkw/f-11-f-12/1generation/283467/'),
('DKW', 'F102', 'F102', '1', '1.2 60', None, 910, 'ADAC Herstellerangabe, F 102 2 portes 60 PS 1964-1966, boite manuelle, Leergewicht (EU) : 910 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/dkw/f-102/1generation/283470/'),
('Auto Union', '1000', '1000', '1', '1000 44', None, 970, 'ADAC Herstellerangabe, Auto Union 1000 4 portes 44 PS 1958-1961, boite manuelle, Leergewicht (EU) : 970 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/auto-union/1000/1generation/283487/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l669"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
