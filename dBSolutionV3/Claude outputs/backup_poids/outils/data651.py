LOT="Lot 651 (1er janv. 2027) : Suzuki Swift, Vitara, Subaru Legacy, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Suzuki', 'Swift', 'SA', '1', '1.0 50', None, 680, 'ADAC Herstellerangabe, Swift 1.0 GA 50 PS 3 portes 1987-1988, boite manuelle, Leergewicht (EU) : 680 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/suzuki/swift/1generation-facelift/258680/'),
('Suzuki', 'Swift', 'SA', '1', '1.3 68', None, 680, 'ADAC Herstellerangabe, Swift 1.3 GL 68 PS 3 portes 1988-1989, boite manuelle, Leergewicht (EU) : 680 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/suzuki/swift/1generation-facelift/258681/'),
('Suzuki', 'Swift', 'SA', '1', 'GTi 1.3 101', None, 730, 'ADAC Herstellerangabe, Swift 1.3 GTi 101 PS 3 portes 1986-1989, boite manuelle, Leergewicht (EU) : 730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/suzuki/swift/1generation-facelift/258673/'),
('Suzuki', 'Swift', 'AA/AB', '1', 'GTi 1.3 101', None, 785, 'ADAC Herstellerangabe, Swift 1.3 U-Kat. GTi 101 PS 3 portes 1989-1991, boite manuelle, Leergewicht (EU) : 785 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/suzuki/swift/2generation/258682/'),
('Suzuki', 'Vitara', 'ET/TA', '1', '1.6 80', None, 990, 'ADAC Herstellerangabe, Vitara 1.6 80 PS 3 portes 1991-1995, boite manuelle, Leergewicht (EU) : 990 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/suzuki/vitara/1generation/350539/'),
('Suzuki', 'Vitara', 'ET/TA', '1', '1.6 16V 97', None, 1105, 'ADAC Herstellerangabe, Vitara 1.6 de Luxe 97 PS 3 portes 1995-1998, boite manuelle, Leergewicht (EU) : 1105 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/suzuki/vitara/1generation/983593/'),
('Subaru', 'Legacy', 'BC', '1', '1.8 103', None, 1250, 'ADAC Herstellerangabe, Legacy 1800 103 PS 1989-1991, boite manuelle, Leergewicht (EU) : 1250 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/subaru/legacy/i/261222/'),
('Subaru', 'Legacy', 'BC', '1', '2.0 116', None, 1275, 'ADAC Herstellerangabe, Legacy 2000 115 PS 1991-1994, boite manuelle, Leergewicht (EU) : 1275 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/subaru/legacy/i/261224/'),
('Subaru', 'Legacy', 'BC', '1', '2.2 136', None, 1285, 'ADAC Herstellerangabe, Legacy 2200 136 PS 1989-1991, boite manuelle, Leergewicht (EU) : 1285 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/subaru/legacy/i/261223/'),
('Subaru', 'Legacy', 'BC', '1', 'Turbo 2.0 200', None, 1375, 'ADAC Herstellerangabe, Legacy 2000 Turbo 16V 200 PS 1991-1994, boite manuelle, Leergewicht (EU) : 1375 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/subaru/legacy/i/261226/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l651"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
