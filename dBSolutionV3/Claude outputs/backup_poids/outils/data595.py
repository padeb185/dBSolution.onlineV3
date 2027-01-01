LOT="Lot 595 (1er janv. 2027) : BMW Serie 6, Renault Clio 1 et 5, ADAC, sites officiels et musees"
_f=" ; ATTENTION base differente : curb weight americain (sans conducteur) ; bases mixtes acceptees par l utilisateur le 25/12/2026"
_i="autopadre.com et iseecars.com"
I="https://www.iseecars.com/car/"
R=[ # marque, modele, generation, phase, variante, livres, kg, note, url
('BMW', 'Série 6', 'E24', '1', '633CSi 197', None, 1470, 'ADAC Herstellerangabe, 633 CSi 197 PS 1979-1982, boite manuelle, Leergewicht (EU) : 1470 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/6er-reihe/e24/264947/'),
('BMW', 'Série 6', 'E24', '1', '630CS 185', None, 1450, 'ADAC Herstellerangabe, 630 CS 184 PS 1975-1979, boite manuelle, Leergewicht (EU) : 1450 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/bmw/6er-reihe/e24/264949/'),
('Renault', 'Clio', '57', '1', '1.2 55', None, 825, 'ADAC Herstellerangabe, Clio 1.2 54 PS 3 portes 1992-1994, boite manuelle, Leergewicht (EU) : 825 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/clio/i/277695/'),
('Renault', 'Clio', '57', '1', '1.4 75', None, 850, 'ADAC Herstellerangabe, Clio 1.4 RN 75 PS 3 portes 1990-1994, boite manuelle, Leergewicht (EU) : 850 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/clio/i/255547/'),
('Renault', 'Clio', '57', '2', '1.8 110', None, 946, 'ADAC Herstellerangabe, Clio 1.8 RSi 109 PS 3 portes 1993-1995, boite manuelle, Leergewicht (EU) : 946 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/clio/i/255558/'),
('Renault', 'Clio', '57', '2', '1.9 D 64', None, 915, 'ADAC Herstellerangabe, Clio 1.9 D Campus 64 PS 3 portes 1995-1996, boite manuelle, Leergewicht (EU) : 915 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/clio/i/255578/'),
('Renault', 'Clio', '57', '3', '1.2 60', None, 930, 'ADAC Herstellerangabe, Clio 1.2 Campus 60 PS 3 portes 1997-1998, boite manuelle, Leergewicht (EU) : 930 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/clio/i-facelift/255538/'),
('Renault', 'Clio', '57', '3', '1.4 75', None, 960, 'ADAC Herstellerangabe, Clio 1.4 RT 75 PS 3 portes 1996-1997, boite manuelle, Leergewicht (EU) : 960 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/clio/i-facelift/255532/'),
('Renault', 'Clio', '57', '3', '1.9 D 65', None, 1010, 'ADAC Herstellerangabe, Clio 1.9 D Campus 64 PS 3 portes 1996-1998, boite manuelle, Leergewicht (EU) : 1010 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/clio/i-facelift/981364/'),
('Renault', '5', 'R1220', '1', '845 36', None, 730, 'ADAC Herstellerangabe, R5 850, 845 cm3, 37 PS 3 portes 1975-1981, boite manuelle, Leergewicht (EU) : 730 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r5/i/263458/'),
('Renault', '5', 'R1220', '1', '1.3 TS 64', None, 800, 'ADAC Herstellerangabe, R5 1.3 LS 1289 cm3 64 PS 3 portes 1974-1975, boite manuelle, Leergewicht (EU) : 800 kg', 'https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/renault/r5/i/263469/'),
]
S=[];V={}
for i,(b,m,g,p,v,lb,kg,n,u) in enumerate(R):
    assert lb is None or abs(lb*0.45359237-kg)<=0.51,(m,v)
    k="%s_%02d_l595"%(b.lower().replace(' ','_').replace('-','_'),i)
    S.append((k,("Constructeur, lu le 01/01/2027 : "+n[13:] if n.startswith("CONSTRUCTEUR:") else n if n.startswith(("Minimum reglementaire","Poids d homologation","Wikipedia")) else "Catalogues tiers concordants, lus le 01/01/2027 : "+n)+(", curb weight %g lb = %d kg"%(lb,kg)+_f if lb else ", %d kg ; bases mixtes acceptees par l utilisateur le 25/12/2026"%kg),u)); V.setdefault(b,[]).append((m,g,p,v,kg,k))
