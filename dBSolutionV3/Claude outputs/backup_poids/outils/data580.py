LOT="Lot 580 (1er janv. 2027) : Ford Escort CE14, Sierra, Mondeo CDW27, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Ford', 'Escort', 'CE14', '1', '1.6 16V 90', None, 1039, 'ADAC Herstellerangabe, Escort 1.6 16V CL 90 PS 3 portes 1992-1995, boite manuelle, Leergewicht (EU) : 1039 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/escort/v-facelift/255330/'),
('Ford', 'Escort', 'CE14', '1', 'XR3i 1.8 16V 130', None, 1100, 'ADAC Herstellerangabe, Escort 1.8 16V XR3i 131 PS 3 portes 1992-1993, boite manuelle, Leergewicht (EU) : 1100 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/escort/v-facelift/255336/'),
('Ford', 'Sierra', 'Mk1', '1', '1.6 75', None, 990, 'ADAC Herstellerangabe, Sierra 1.6 75 PS 3 portes 1983-1985, boite manuelle, Leergewicht (EU) : 990 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/sierra/i/260507/'),
('Ford', 'Sierra', 'Mk1', '1', '1.8 90', None, 1040, 'ADAC Herstellerangabe, Sierra 1.8 90 PS 3 portes 1984-1985, boite manuelle, Leergewicht (EU) : 1040 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/sierra/i/260492/'),
('Ford', 'Sierra', 'Mk1', '1', '2.0 i 115', None, 1060, 'ADAC Herstellerangabe, Sierra 2.0i S 116 PS 3 portes 1985-1987, boite manuelle, Leergewicht (EU) : 1060 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/sierra/i/260477/'),
('Ford', 'Sierra', 'Mk1', '1', 'XR4i 2.8 150', None, 1175, 'ADAC Herstellerangabe, Sierra XR4i 150 PS 3 portes 1983-1985, boite manuelle, Leergewicht (EU) : 1175 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/sierra/i/260505/'),
('Ford', 'Sierra', 'Mk1', '1', '2.3 D 67', None, 1155, 'ADAC Herstellerangabe, Sierra 2.3 Diesel 67 PS 3 portes 1983-1985, boite manuelle, Leergewicht (EU) : 1155 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/sierra/i/260473/'),
('Ford', 'Sierra', 'Mk1', '1', '1.8 TD 75', None, 1165, 'ADAC Herstellerangabe, Sierra 1.8 TD CLX 75 PS 5 portes 1990-1993, boite manuelle, Leergewicht (EU) : 1165 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/sierra/ii-facelift/260670/'),
('Ford', 'Mondeo', 'CDW27', '1', '1.6 16V 90', None, 1239, 'ADAC Herstellerangabe, Mondeo 1.6 CLX 90 PS 5 portes 1993-1994, boite manuelle, Leergewicht (EU) : 1239 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/mondeo/i/255353/'),
('Ford', 'Mondeo', 'CDW27', '1', '1.8 16V 115', None, 1236, 'ADAC Herstellerangabe, Mondeo 1.8 CLX 115 PS 5 portes 1993-1996, boite manuelle, Leergewicht (EU) : 1236 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/mondeo/i/255354/'),
('Ford', 'Mondeo', 'CDW27', '1', '2.0 16V 136', None, 1265, 'ADAC Herstellerangabe, Mondeo 2.0 CLX 136 PS 5 portes 1993-1996, boite manuelle, Leergewicht (EU) : 1265 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/mondeo/i/255369/'),
('Ford', 'Mondeo', 'CDW27', '1', '2.5 V6 170', None, 1320, 'ADAC Herstellerangabe, Mondeo 2.5 V6 24V 170 PS 5 portes 1994-1995, boite manuelle, Leergewicht (EU) : 1320 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/mondeo/i/255366/'),
('Ford', 'Mondeo', 'CDW27', '1', '1.8 TD 90', None, 1280, 'ADAC Herstellerangabe, Mondeo 1.8 TD CLX 90 PS 5 portes 1996, boite manuelle, Leergewicht (EU) : 1280 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/ford/mondeo/i/255361/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l580"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
