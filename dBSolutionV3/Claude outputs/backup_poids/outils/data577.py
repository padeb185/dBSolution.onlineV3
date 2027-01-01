LOT="Lot 577 (1er janv. 2027) : Opel Rekord A, Olympia A, Admiral, Commodore, Frontera, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Opel', 'Rekord', 'Rekord A-B', '1', '1.5 55', None, 965, 'ADAC Herstellerangabe, Rekord A 1.5 55 PS 2 portes 03/1963-07/1965, boite manuelle, Leergewicht (EU) : 965 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/rekord/a/346112/'),
('Opel', 'Rekord', 'Rekord A-B', '1', '1.7 60', None, 965, 'ADAC Herstellerangabe, Rekord A 1.7 60 PS 2 portes 03/1963-07/1965, boite manuelle, Leergewicht (EU) : 965 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/rekord/a/346118/'),
('Opel', 'Olympia', 'Olympia A', '1', '1.7 S 75', None, 880, 'ADAC Herstellerangabe, Olympia A 1.7 S 75 PS 2 portes 1967-1970, boite manuelle, Leergewicht (EU) : 880 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/olympia-a/1generation/345521/'),
('Opel', 'Admiral', 'Admiral A', '1', '2.6 100', None, 1370, 'ADAC Herstellerangabe, Admiral A 2.6 100 PS 1964-1965, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/admiral/a/282816/'),
('Opel', 'Admiral', 'Admiral B', '1', '2.8 132', None, 1475, 'ADAC Herstellerangabe, Admiral B, fiche nommee 2800 S, 132 PS 1969-1975, boite manuelle, Leergewicht (EU) : 1475 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/admiral/b/266184/'),
('Opel', 'Commodore', 'Commodore', '1', '2.5 115', None, 1130, 'ADAC Herstellerangabe, Commodore A 2500 S 115 PS 2 portes 1967-1969, boite manuelle, Leergewicht (EU) : 1130 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/commodore/a/282830/'),
('Opel', 'Commodore', 'Commodore', '1', 'GS/E 2.8 160', None, 1265, 'ADAC Herstellerangabe, Commodore B 2.8 GS/E 160 PS 4 portes 1972-1975, boite manuelle, Leergewicht (EU) : 1265 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/commodore/b/266168/'),
('Opel', 'Frontera', 'Frontera A', '1', '2.8 TD 113', None, 1920, 'ADAC Herstellerangabe, Frontera A 2.8 TDi 113 PS, version 5 portes 1995-1996, boite manuelle, Leergewicht (EU) : 1920 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/opel/frontera/a-facelift/286148/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l577"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
