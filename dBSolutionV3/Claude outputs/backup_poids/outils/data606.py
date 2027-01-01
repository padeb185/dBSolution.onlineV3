LOT="Lot 606 (1er janv. 2027) : Peugeot 405, 505, 604, 605, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Peugeot', '505', '551A', '1', '2.0 110', None, 1210, 'ADAC Herstellerangabe, 505 2.0 TI 110 PS 1979-1982, boite manuelle, Leergewicht (EU) : 1210 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/505/1generation/262788/'),
('Peugeot', '505', '551A', '1', '2.5 D 76', None, 1305, 'ADAC Herstellerangabe, 505 2.5 D GRD 75 PS 1981-1982, boite manuelle, Leergewicht (EU) : 1305 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/505/1generation/262794/'),
('Peugeot', '604', '604', '1', '2.3 TD 80', None, 1465, 'ADAC Herstellerangabe, 604 D Turbo 80 PS 1979-1980, boite manuelle, Leergewicht (EU) : 1465 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/604/1generation/266457/'),
('Peugeot', '405', '15B', '1', '1.9 110', None, 1040, 'ADAC Herstellerangabe, 405 1.9 GRi 109 PS 1989-1992, boite manuelle, Leergewicht (EU) : 1040 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/405/1generation/258148/'),
('Peugeot', '405', '15B', '1', '1.9 D 70', None, 1080, 'ADAC Herstellerangabe, 405 1.9 D GL 69 PS 1988-1989, boite manuelle, Leergewicht (EU) : 1080 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/405/1generation/258147/'),
('Peugeot', '405', '15B', '2', '1.9 TD 90', None, 1150, 'ADAC Herstellerangabe, 405 1.9 DT GL Bolero 90 PS 1994-1995, boite manuelle, Leergewicht (EU) : 1150 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/405/1generation/258165/'),
('Peugeot', '605', 'Z6', '1', '2.0 122', None, 1515, 'ADAC Herstellerangabe, 605 2.0 SRi 121 PS 1990-1994, boite manuelle, Leergewicht (EU) : 1515 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation/258119/'),
('Peugeot', '605', 'Z6', '1', '3.0 V6 24v 200', None, 1615, 'ADAC Herstellerangabe, 605 3.0 V6 24V SV 200 PS 1990-1994, boite manuelle, Leergewicht (EU) : 1615 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation/258116/'),
('Peugeot', '605', 'Z6', '1', '2.1 TD 110', None, 1575, 'ADAC Herstellerangabe, 605 2.1 DT SR 109 PS 1993-1994, boite manuelle, Leergewicht (EU) : 1575 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation/258110/'),
('Peugeot', '605', 'Z6', '2', '2.0 Turbo 147', None, 1590, 'ADAC Herstellerangabe, 605 2.0 Turbo SRTi 147 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1590 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation-facelift/983103/'),
('Peugeot', '605', 'Z6', '2', '3.0 V6 190', None, 1615, 'ADAC Herstellerangabe, 605 3.0 V6 24V 191 PS 1997-1998, boite manuelle, Leergewicht (EU) : 1615 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation-facelift/981402/'),
('Peugeot', '605', 'Z6', '2', '2.1 TD 110', None, 1575, 'ADAC Herstellerangabe, 605 2.1 DT SL 109 PS 1994-1997, boite manuelle, Leergewicht (EU) : 1575 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation-facelift/981427/'),
('Peugeot', '605', 'Z6', '2', '2.5 TD 129', None, 1675, 'ADAC Herstellerangabe, 605 2.5 DT SR 129 PS 1994-1996, boite manuelle, Leergewicht (EU) : 1675 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/605/1generation-facelift/983107/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l606"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
