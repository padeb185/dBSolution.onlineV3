LOT="Lot 571 (1er janv. 2027) : Opel Astra F, Vectra A, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Opel', 'Astra', 'Astra F', '1', '1.4 60', None, 940, 'ADAC Herstellerangabe, Astra 1.4 GL 1991, 60 PS, 3 portes, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/astra/f/253265/'),
('Opel', 'Astra', 'Astra F', '1', '1.6 75', None, 940, 'ADAC Herstellerangabe, Astra 1.6 GL 1991, 75 PS, 3 portes, boite manuelle, Leergewicht (EU) : 940 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/astra/f/253275/'),
('Opel', 'Astra', 'Astra F', '1', '1.7 D 60', None, 1010, 'ADAC Herstellerangabe, Astra 1.7 D GL 1993, 60 PS, 3 portes, boite manuelle, Leergewicht (EU) : 1010 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/astra/f/253278/'),
('Opel', 'Astra', 'Astra F', '1', '1.7 TD 82', None, 1045, 'ADAC Herstellerangabe, Astra 1.7 TD GL 1992, 82 PS, 3 portes, boite manuelle, Leergewicht (EU) : 1045 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/astra/f/253280/'),
('Opel', 'Astra', 'Astra F', '1', '1.6 16V 101', None, 1120, 'ADAC Herstellerangabe, Astra 1.6 16V Sunshine 1995, 100 PS, 3 portes, boite manuelle, Leergewicht (EU) : 1120 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/astra/f-facelift/275152/'),
('Opel', 'Astra', 'Astra F', '1', '1.8 16V 116', None, 1170, 'ADAC Herstellerangabe, Astra 1.8 16V Season 1996, 115 PS, 3 portes, boite manuelle, Leergewicht (EU) : 1170 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/astra/f-facelift/275182/'),
('Opel', 'Astra', 'Astra F', '1', '2.0 16V 136', None, 1150, 'ADAC Herstellerangabe, Astra 2.0 16V Motion 1996, 136 PS, 3 portes, boite manuelle, Leergewicht (EU) : 1150 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/astra/f-facelift/983568/'),
('Opel', 'Astra', 'Astra F', '1', '1.7 TDS 68', None, 1140, 'ADAC Herstellerangabe, Astra 1.7 TD GL 1994, 68 PS, 3 portes, boite manuelle, Leergewicht (EU) : 1140 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/astra/f-facelift/252452/'),
('Opel', 'Vectra', 'Vectra A', '1', '1.6 75', None, 1110, 'ADAC Herstellerangabe, Vectra 1.6i GL 1989, 75 PS, 5 portes, boite manuelle, Leergewicht (EU) : 1110 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/vectra/a/252637/'),
('Opel', 'Vectra', 'Vectra A', '1', '1.8 90', None, 1165, 'ADAC Herstellerangabe, Vectra 1.8i GL 1990, 90 PS, 5 portes, boite manuelle, Leergewicht (EU) : 1165 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/vectra/a/252651/'),
('Opel', 'Vectra', 'Vectra A', '1', '2.0 115', None, 1190, 'ADAC Herstellerangabe, Vectra 2.0i GL 1989, 115 PS, 5 portes, boite manuelle, Leergewicht (EU) : 1190 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/vectra/a/252639/'),
('Opel', 'Vectra', 'Vectra A', '1', '1.7 TD 82', None, 1175, 'ADAC Herstellerangabe, Vectra 1.7 TD GL 1991, 82 PS, 5 portes, boite manuelle, Leergewicht (EU) : 1175 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/vectra/a/252664/'),
('Opel', 'Vectra', 'Vectra A', '1', '2.5 V6 170', None, 1320, 'ADAC Herstellerangabe, Vectra 2.5i V6 1994, 170 PS, 5 portes, boite manuelle, Leergewicht (EU) : 1320 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/vectra/a-facelift/252769/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l571"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
