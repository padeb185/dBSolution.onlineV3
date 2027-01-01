LOT="Lot 635 (1er janv. 2027) : Saab 99, 900, 9000, Rover 600, 200, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Saab', '99', '99', '1', '2.0 100', None, 1115, 'ADAC Herstellerangabe, 99 2.0 100 PS 2 portes 1978-1979, boite manuelle, Leergewicht (EU) : 1115 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/saab/99/1generation-facelift-3/350304/'),
('Saab', '99', '99', '1', 'EMS 2.0 118', None, 1150, 'ADAC Herstellerangabe, 99 2.0 EMS 118 PS 2 portes 1976-1978, boite manuelle, Leergewicht (EU) : 1150 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/saab/99/1generation-facelift-3/350310/'),
('Saab', '99', '99', '1', 'Turbo 2.0 145', None, 1160, 'ADAC Herstellerangabe, 99 2.0 Turbo 145 PS 2 portes 1979-1980, boite manuelle, Leergewicht (EU) : 1160 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/saab/99/1generation-facelift-3/350302/'),
('Saab', '900', '900 classique', '1', '2.0 100', None, 1205, 'ADAC Herstellerangabe, 900 2.0 CC GL 100 PS 3 portes 1979-1984, boite manuelle, Leergewicht (EU) : 1205 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/saab/900/1generation/268162/'),
('Saab', '900', '900 classique', '1', 'Turbo 2.0 145', None, 1280, 'ADAC Herstellerangabe, 900 2.0i Turbo CC 145 PS 3 portes 1978-1985, boite manuelle, Leergewicht (EU) : 1280 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/saab/900/1generation/268155/'),
('Saab', '9000', '9000', '1', 'Turbo 2.0 16V 175', None, 1325, 'ADAC Herstellerangabe, 9000 Turbo 16 175 PS 1985-1988, boite manuelle, Leergewicht (EU) : 1325 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/saab/9000/1generation/260771/'),
('Rover', '600', 'RH', '1', '620 2.0 131', None, 1330, 'ADAC Herstellerangabe, 620Si Lux 131 PS 1993-1999, boite manuelle, Leergewicht (EU) : 1330 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/600/rh/984397/'),
('Rover', '600', 'RH', '1', '623 2.3 158', None, 1395, 'ADAC Herstellerangabe, 623Si Sport 158 PS 1993-1995, boite manuelle, Leergewicht (EU) : 1395 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/600/rh/268979/'),
('Rover', '600', 'RH', '1', '620 SDi 2.0 105', None, 1380, 'ADAC Herstellerangabe, 620 SDi 105 PS 1995-1999, boite manuelle, Leergewicht (EU) : 1380 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/600/rh/983671/'),
('Rover', '200', 'R3', '1', '214 1.4 75', None, 1060, 'ADAC Herstellerangabe, 214i 75 PS 3 portes 1996-1999, boite manuelle, Leergewicht (EU) : 1060 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/200/rf/984384/'),
('Rover', '200', 'R3', '1', '214 16V 1.4 103', None, 1075, 'ADAC Herstellerangabe, 214Si 103 PS 3 portes 1997-1999, boite manuelle, Leergewicht (EU) : 1075 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/200/rf/984383/'),
('Rover', '200', 'R3', '1', '220 SDi 2.0 105', None, 1210, 'ADAC Herstellerangabe, 220 SDi 105 PS 3 portes 1998-1999, boite manuelle, Leergewicht (EU) : 1210 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/rover/200/rf/985563/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l635"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
