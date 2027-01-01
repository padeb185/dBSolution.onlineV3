LOT="Lot 617 (1er janv. 2027) : Fiat 132, Regata, 850, 125, X1/9, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Fiat', '132', '132', '1', '2.0 112', None, 1140, 'ADAC Herstellerangabe, 132 2000 113 PS 1977-1981, boite manuelle, Leergewicht (EU) : 1140 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/132/1generation-facelift-2/265286/'),
('Fiat', '132', '132', '1', '2.5 D 72', None, 1280, 'ADAC Herstellerangabe, 132 2500 Diesel 72 PS 1979-1980, boite manuelle, Leergewicht (EU) : 1280 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/132/1generation-facelift-2/265290/'),
('Fiat', 'Regata', '138 R', '1', 'Turbo D 1.9 80', None, 1050, 'ADAC Herstellerangabe, Regata Turbo Diesel Super 80 PS 1986-1988, boite manuelle, Leergewicht (EU) : 1050 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/regata/138-facelift/263139/'),
('Fiat', '850', '100G', '1', '0.8 34', None, 670, 'ADAC Herstellerangabe, 850 N 34 PS 1964-1968, boite manuelle, Leergewicht (EU) : 670 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/850/100g/286791/'),
('Fiat', '850', '100G', '1', 'Super 0.8 37', None, 670, 'ADAC Herstellerangabe, 850 S 37 PS 1964-1968, boite manuelle, Leergewicht (EU) : 670 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/850/100g/286789/'),
('Fiat', '125', '125', '1', '1.6 90', None, 1030, 'ADAC Herstellerangabe, 125 90 PS 1967-1972, boite manuelle, Leergewicht (EU) : 1030 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/125/1generation/350528/'),
('Fiat', 'X1/9', '128 AS', '1', '1.3 75', None, 880, 'ADAC Herstellerangabe, X1/9 1290 cm3 75 PS 1973-1976, boite manuelle, Leergewicht (EU) : 880 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/x1-9/128/265238/'),
('Fiat', 'X1/9', '128 AS', '1', '1.5 85', None, 920, 'ADAC Herstellerangabe, X1/9 Five-Speed 86 PS 1978-1982, boite manuelle, Leergewicht (EU) : 920 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/fiat/x1-9/128-facelift/265235/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l617"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
