LOT="Lot 632 (1er janv. 2027) : Porsche 968, 928, 911 G et 993, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('Porsche', '968', '968', '1', '968 240', None, 1370, 'ADAC Herstellerangabe, 968 Coupe 240 PS 1991-1995, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/968/1generation/253440/'),
('Porsche', '968', '968', '1', '968 Club Sport 240', None, 1320, 'ADAC Herstellerangabe, 968 CS Coupe 240 PS 1993-1995, boite manuelle, Leergewicht (EU) : 1320 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/968/1generation/253444/'),
('Porsche', '928', '928', '1', '928 240', None, 1525, 'ADAC Herstellerangabe, 928 240 PS 1977-1979, boite manuelle, Leergewicht (EU) : 1525 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/928/1generation/253453/'),
('Porsche', '928', '928', '1', '928 S 300', None, 1575, 'ADAC Herstellerangabe, 928 S 300 PS 1980-1983, boite manuelle, Leergewicht (EU) : 1575 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/928/1generation/253451/'),
('Porsche', '928', '928', '1', '928 S 310', None, 1605, 'ADAC Herstellerangabe, 928 S 310 PS 1983-1986, boite manuelle, Leergewicht (EU) : 1605 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/928/1generation/253454/'),
('Porsche', '911', 'G', '1', '911 2.7 150', None, 1075, 'ADAC Herstellerangabe, 911 Coupe 150 PS 1973-1975, boite manuelle, Leergewicht (EU) : 1075 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/g-serie/265779/'),
('Porsche', '911', 'G', '1', '911 S 2.7 175', None, 1075, 'ADAC Herstellerangabe, 911 Coupe S 175 PS 1974-1975, boite manuelle, Leergewicht (EU) : 1075 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/g-serie/265781/'),
('Porsche', '911', '993', '1', 'Carrera 272', None, 1370, 'ADAC Herstellerangabe, 911 Carrera Coupe 272 PS 1993-1995, boite manuelle, Leergewicht (EU) : 1370 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/993/253483/'),
('Porsche', '911', '993', '1', 'Carrera 4 272', None, 1420, 'ADAC Herstellerangabe, 911 Carrera Coupe 4 272 PS 1994-1995, boite manuelle, Leergewicht (EU) : 1420 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/993/253484/'),
('Porsche', '911', '993', '1', 'Carrera 4 285', None, 1450, 'ADAC Herstellerangabe, 911 Carrera Coupe 4 285 PS 1995-1998, boite manuelle, Leergewicht (EU) : 1450 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/993/253482/'),
('Porsche', '911', '993', '1', 'Carrera S 285', None, 1400, 'ADAC Herstellerangabe, 911 Carrera Coupe S 285 PS 1996-1998, boite manuelle, Leergewicht (EU) : 1400 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/993/985004/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l632"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
