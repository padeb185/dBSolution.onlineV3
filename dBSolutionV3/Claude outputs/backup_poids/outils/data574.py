LOT="Lot 574 (1er janv. 2027) : Opel Calibra, Corsa A, Ascona A et B, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Opel', 'Calibra', 'Calibra', '1', '2.0 115', None, 1170, 'ADAC Herstellerangabe, Calibra 2.0 1990, 115 PS, boite manuelle, Leergewicht (EU) : 1170 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/calibra/1generation/252582/'),
('Opel', 'Calibra', 'Calibra', '1', '2.0 16V 150', None, 1250, 'ADAC Herstellerangabe, Calibra 2.0 16V 1990, 150 PS, boite manuelle, Leergewicht (EU) : 1250 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/calibra/1generation/252584/'),
('Opel', 'Calibra', 'Calibra', '1', '2.0 16V 136', None, 1250, 'ADAC Herstellerangabe, Calibra 2.0 16V 1994, 136 PS, boite manuelle, Leergewicht (EU) : 1250 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/calibra/1generation/252587/'),
('Opel', 'Calibra', 'Calibra', '1', 'Turbo 4x4 2.0 204', None, 1350, 'ADAC Herstellerangabe, Calibra 2.0 Turbo 16V 4x4 1992, 204 PS, boite manuelle, Leergewicht (EU) : 1350 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/calibra/1generation/252585/'),
('Opel', 'Calibra', 'Calibra', '1', '2.5 V6 170', None, 1325, 'ADAC Herstellerangabe, Calibra 2.5 V6 1993, 170 PS, boite manuelle, Leergewicht (EU) : 1325 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/calibra/1generation/252586/'),
('Opel', 'Corsa', 'Corsa A', '1', '1.4 60', None, 760, 'ADAC Herstellerangabe, Corsa 1.4i Swing 1990, 60 PS, 3 portes, boite manuelle, Leergewicht (EU) : 760 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/corsa/a-facelift-2/252919/'),
('Opel', 'Corsa', 'Corsa A', '1', '1.5 TD 67', None, 840, 'ADAC Herstellerangabe, Corsa 1.5 TD Eco 1991, 67 PS, 3 portes, boite manuelle, Leergewicht (EU) : 840 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/corsa/a-facelift-2/252926/'),
('Opel', 'Ascona', 'Ascona A', '1', '1.6 68', None, 930, 'ADAC Herstellerangabe, Ascona 1600 N 1970, 68 PS, 4 portes, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/ascona/a/265649/'),
('Opel', 'Ascona', 'Ascona A', '1', '1.9 90', None, 960, 'ADAC Herstellerangabe, Ascona 1900 S 1971, 90 PS, 4 portes, boite manuelle, Leergewicht (EU) : 960 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/ascona/a/265657/'),
('Opel', 'Ascona', 'Ascona B', '1', '1.6 75', None, 980, 'ADAC Herstellerangabe, Ascona 1.6 S 1975, 75 PS, 2 portes, boite manuelle, Leergewicht (EU) : 980 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/ascona/b/265643/'),
('Opel', 'Ascona', 'Ascona B', '1', '1.9 90', None, 980, 'ADAC Herstellerangabe, Ascona 1.9 S 1975, 90 PS, 2 portes, boite manuelle, Leergewicht (EU) : 980 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/ascona/b/265630/'),
('Opel', 'Ascona', 'Ascona B', '1', '2.0 E 110', None, 1000, 'ADAC Herstellerangabe, Ascona 2.0 E 1980, 110 PS, 2 portes, boite manuelle, Leergewicht (EU) : 1000 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/ascona/b/265624/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l574"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
