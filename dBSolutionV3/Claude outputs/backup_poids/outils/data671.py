LOT="Lot 671 (1er janv. 2027) : Lloyd, Goliath, Borgward Hansa 1800 Diesel, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Borgward', 'Hansa 1800', 'Hansa 1800', '1', '1.8 Diesel 42', None, 1230, 'ADAC Herstellerangabe, Hansa 1800 Diesel 2 portes 42 PS 1952-1954, boite manuelle, Leergewicht (EU) : 1230 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/borgward/hansa-1500-1800/1generation/283699/'),
('Lloyd', 'LP 300', 'LP 300', '1', '0.3 10', None, 480, 'ADAC Herstellerangabe, LP 300 10 PS 1950-1952, boite manuelle, Leergewicht (EU) : 480 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lloyd/300/1generation/349479/'),
('Lloyd', 'LP 400', 'LP 400', '1', '0.4 13', None, 510, 'ADAC Herstellerangabe, LP 400 13 PS 1953-1957, boite manuelle, Leergewicht (EU) : 510 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lloyd/400/1generation/349482/'),
('Lloyd', 'LP 600 Alexander', 'LP 600', '1', '0.6 19', None, 540, 'ADAC Herstellerangabe, LP 600 19 PS 1955-1961, boite manuelle, Leergewicht (EU) : 540 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lloyd/600-alexander/1generation/349485/'),
('Lloyd', 'Arabella', 'Arabella', '1', '0.9 38', None, 730, 'ADAC Herstellerangabe, Arabella 38 PS 1959-1961, boite manuelle, Leergewicht (EU) : 730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/lloyd/arabella/1generation/349492/'),
('Goliath', '1100', '1100', '1', '1.1 40', None, 900, 'ADAC Herstellerangabe, GP 1100 40 PS 1957-1958, boite manuelle, Leergewicht (EU) : 900 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/goliath/gp-1100/1generation/349512/'),
('Goliath', '1100', '1100', '1', 'TS 1.1 55', None, 940, 'ADAC Herstellerangabe, GP 1100 Luxus 55 PS 1957-1958, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/goliath/gp-1100/1generation/349513/'),
('Goliath', 'GP 700', 'GP 700', '1', '0.7 2T 24', None, 940, 'ADAC Herstellerangabe, GP 700 24 PS 1950-1955, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/goliath/gp-700-900/1generation/349517/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l671"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
