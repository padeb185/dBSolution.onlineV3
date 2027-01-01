LOT="Lot 596 (1er janv. 2027) : Renault Megane, Laguna, R19, Twingo, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Renault', 'Mégane', 'BA', '1', '1.4 75', None, 1075, 'ADAC Herstellerangabe, Megane 1.4 eco 75 PS 5 portes 1997-1999, boite manuelle, Leergewicht (EU) : 1075 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/megane/i/983959/'),
('Renault', 'Mégane', 'BA', '1', '1.6 90', None, 1115, 'ADAC Herstellerangabe, Megane 1.6e RT 90 PS 5 portes 1996-1999, boite manuelle, Leergewicht (EU) : 1115 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/megane/i/983962/'),
('Renault', 'Mégane', 'BA', '1', '1.9 D 65', None, 1165, 'ADAC Herstellerangabe, Megane 1.9 D RN 64 PS 5 portes 1996-1999, boite manuelle, Leergewicht (EU) : 1165 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/megane/i/984746/'),
('Renault', 'Laguna', 'B56', '1', '1.8 90', None, 1315, 'ADAC Herstellerangabe, Laguna 1.8 RN 90 PS 5 portes 1994-1998, boite manuelle, Leergewicht (EU) : 1315 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/laguna/i/982919/'),
('Renault', 'Laguna', 'B56', '1', '2.0 16V 140', None, 1360, 'ADAC Herstellerangabe, Laguna 2.0 16V RXE 139 PS 5 portes 1995-1998, boite manuelle, Leergewicht (EU) : 1360 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/laguna/i/983416/'),
('Renault', 'Laguna', 'B56', '1', '2.2 D 83', None, 1410, 'ADAC Herstellerangabe, Laguna 2.2 D RN 83 PS 5 portes 1995-1998, boite manuelle, Leergewicht (EU) : 1410 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/laguna/i/983415/'),
('Renault', '19', 'B53', '1', '1.7 73', None, 984, 'ADAC Herstellerangabe, R19 1.7 Kat. GTS 73 PS 3 portes 1990, boite manuelle, Leergewicht (EU) : 984 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r19/1generation/255749/'),
('Renault', '19', 'B53', '1', '1.9 D 64', None, 1027, 'ADAC Herstellerangabe, R19 1.9d TDE 64 PS 5 portes 1989-1991, boite manuelle, Leergewicht (EU) : 1027 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r19/1generation/255747/'),
('Renault', '19', 'B53', '2', '1.8 90', None, 1055, 'ADAC Herstellerangabe, R19 1.8s RT 90 PS 3 portes 1994-1995, boite manuelle, Leergewicht (EU) : 1055 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r19/1generation-facelift/255630/'),
('Renault', '19', 'B53', '2', '1.9 dT 90', None, 1065, 'ADAC Herstellerangabe, R19 1.9dT RN 90 PS 3 portes 1992-1994, boite manuelle, Leergewicht (EU) : 1065 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r19/1generation-facelift/942038/'),
('Renault', 'Twingo', 'C06', '1', '1.2 55', None, 810, 'ADAC Herstellerangabe, Twingo (fiche nommee 1.3) 1239 cm3 54 PS 3 portes 1993-1996, boite manuelle, Leergewicht (EU) : 810 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/twingo/i/255507/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l596"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
