LOT="Lot 605 (1er janv. 2027) : Peugeot 204, 309, 505, 604, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Peugeot', '204', '204', '1', '1.1 53', None, 880, 'ADAC Herstellerangabe, 204 1.1 53 PS 1965-1969, boite manuelle, Leergewicht (EU) : 880 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/204/1generation/350167/'),
('Peugeot', '309', '10C', '1', '1.1 55', None, 870, 'ADAC Herstellerangabe, 309 1.1 Basis 54 PS 5 portes 1986-1987, boite manuelle, Leergewicht (EU) : 870 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/309/1generation/258202/'),
('Peugeot', '309', '10C', '1', '1.3 64', None, 870, 'ADAC Herstellerangabe, 309 1.3 Basis 64 PS 5 portes 1986-1988, boite manuelle, Leergewicht (EU) : 870 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/309/1generation/258203/'),
('Peugeot', '309', '10C', '2', '1.1 60', None, 870, 'ADAC Herstellerangabe, 309 1.1 Kat. Graffic 60 PS 3 portes 1990-1993, boite manuelle, Leergewicht (EU) : 870 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/309/1generation-facelift/258273/'),
('Peugeot', '309', '10C', '2', '1.4 75', None, 890, 'ADAC Herstellerangabe, 309 1.4 Kat. Graffic 75 PS 3 portes 1989-1990, boite manuelle, Leergewicht (EU) : 890 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/309/1generation-facelift/258267/'),
('Peugeot', '309', '10C', '2', '1.6 88', None, 930, 'ADAC Herstellerangabe, 309 1.6 Kat. XS 88 PS 3 portes 1989-1993, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/309/1generation-facelift/258271/'),
('Peugeot', '309', '10C', '2', '1.9 122', None, 930, 'ADAC Herstellerangabe, 309 1.9 Kat. GTi 121 PS 3 portes 1989-1993, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/309/1generation-facelift/258283/'),
('Peugeot', '505', '551A', '1', '2.0 96', None, 1210, 'ADAC Herstellerangabe, 505 2.0 GL 97 PS 1984-1985, boite manuelle, Leergewicht (EU) : 1210 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/505/1generation/262786/'),
('Peugeot', '604', '604', '1', 'V6 2.7 136', None, 1415, 'ADAC Herstellerangabe, 604 SL 136 PS 1975-1981, boite manuelle, Leergewicht (EU) : 1415 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/604/1generation/266452/'),
('Peugeot', '604', '604', '1', 'V6 2.7 144', None, 1410, 'ADAC Herstellerangabe, 604 Ti 144 PS 1977-1980, boite manuelle, Leergewicht (EU) : 1410 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/peugeot/604/1generation/266456/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l605"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
